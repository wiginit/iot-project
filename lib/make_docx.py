import os
import re
import struct
import zipfile
import html

SRC = "projects/iot-project/final/proposal.md"
OUT = "exports/iot-project.docx"
BASE_DIR = os.path.abspath(os.path.dirname(SRC))


def image_size(path):
    """Return (width_px, height_px) for PNG/JPEG, or a fallback."""
    try:
        with open(path, "rb") as f:
            data = f.read(32)
        if data[:8] == b"\x89PNG\r\n\x1a\n":
            w, h = struct.unpack(">II", data[16:24])
            return w, h
        # JPEG: scan for SOF marker
        with open(path, "rb") as f:
            data = f.read()
        i = 0
        n = len(data)
        while i < n - 9:
            if data[i] == 0xFF and data[i + 1] in (0xC0, 0xC1, 0xC2):
                h, w = struct.unpack(">HH", data[i + 5:i + 9])
                return w, h
            i += 1
    except Exception:
        pass
    return 640, 480


def resolve_image(src):
    if os.path.isabs(src):
        return src
    return os.path.normpath(os.path.join(BASE_DIR, src))


# First pass: collect images in document order.
images = []  # list of (rel_path, abs_path, alt)
image_map = {}  # src -> index
lines = open(SRC, encoding="utf-8").read().splitlines()

for line in lines:
    m = re.match(r"^!\[([^\]]*)\]\(([^)]+)\)\s*$", line.strip())
    if m:
        alt, src = m.group(1), m.group(2)
        if src not in image_map:
            image_map[src] = len(images)
            images.append((src, resolve_image(src), alt))

# Build document body.
body_parts = []
# map src -> rId (1-based after base rels)
for line in lines:
    text = line.rstrip()
    if text == "":
        body_parts.append("<w:p/>")
        continue

    m = re.match(r"^(#{1,6})\s+(.*)$", text)
    if m:
        level = len(m.group(1))
        content = m.group(2)
        body_parts.append(
            f'<w:p><w:pPr><w:pStyle w:val="Heading{level}"/></w:pPr>'
            f'<w:r><w:t xml:space="preserve">{html.escape(content)}</w:t></w:r></w:p>'
        )
        continue

    m = re.match(r"^!\[([^\]]*)\]\(([^)]+)\)\s*$", text.strip())
    if m:
        alt, src = m.group(1), m.group(2)
        idx = image_map[src]
        r_id = f"rId{idx + 10}"  # leave room for base rels
        w, h = image_size(resolve_image(src))
        cx = int(w / 96 * 914400)
        cy = int(h / 96 * 914400)
        # cap width to 6.5in
        max_cx = int(6.5 * 914400)
        if cx > max_cx:
            scale = max_cx / cx
            cx = max_cx
            cy = int(cy * scale)
        body_parts.append(
            f'<w:p><w:r><w:drawing>'
            f'<wp:inline distT="0" distB="0" distL="0" distR="0" '
            f'xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing">'
            f'<wp:extent cx="{cx}" cy="{cy}"/>'
            f'<wp:docPr id="{idx + 1}" name="Image{idx + 1}"/>'
            f'<a:graphic xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main">'
            f'<a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture">'
            f'<pic:pic xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture">'
            f'<pic:nvPicPr><pic:cNvPr id="{idx + 1}" name="Image{idx + 1}"/><pic:cNvPicPr/></pic:nvPicPr>'
            f'<pic:blipFill><a:blip r:embed="{r_id}"/><a:stretch><a:fillRect/></a:stretch></pic:blipFill>'
            f'<pic:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm>'
            f'<a:prstGeom prst="rect"><a:avLst/></a:prstGeom></pic:spPr>'
            f'</pic:pic></a:graphicData></a:graphic>'
            f'</wp:inline></w:drawing></w:r></w:p>'
        )
        continue

    if re.match(r"^\|[-:\s|]+\|$", text):
        continue

    if text.startswith("|") and text.endswith("|"):
        cells = [c.strip() for c in text.strip("|").split("|")]
        text = " | ".join(cells)

    if text.strip().startswith("```"):
        continue

    # inline images -> alt text
    text = re.sub(r"!\[([^\]]*)\]\([^)]+\)", r"\1", text)
    body_parts.append(
        f'<w:p><w:r><w:t xml:space="preserve">{html.escape(text)}</w:t></w:r></w:p>'
    )

document_xml = (
    '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
    '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"'
    ' xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"'
    ' xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"'
    ' xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"'
    ' xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture">'
    f'<w:body>{"".join(body_parts)}<w:sectPr><w:pgSz w:w="12240" w:h="15840"/></w:sectPr></w:body>'
    '</w:document>'
)

# Relationships.
rels = [
    '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>',
    '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">',
    '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>',
    '</Relationships>',
]
# document rels
doc_rels = [
    '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>',
    '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">',
]
for idx, (src, abspath_img, alt) in enumerate(images):
    ext = os.path.splitext(abspath_img)[1].lower().lstrip(".") or "png"
    doc_rels.append(
        f'<Relationship Id="rId{idx + 10}" '
        f'Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" '
        f'Target="media/image{idx + 1}.{ext}"/>'
    )
doc_rels.append("</Relationships>")

content_types = (
    '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
    '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
    '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
    '<Default Extension="xml" ContentType="application/xml"/>'
    '<Default Extension="png" ContentType="image/png"/>'
    '<Default Extension="jpg" ContentType="image/jpeg"/>'
    '<Default Extension="jpeg" ContentType="image/jpeg"/>'
    '<Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>'
    '</Types>'
)

rels_xml = "\n".join(rels)
doc_rels_xml = "\n".join(doc_rels)

os.makedirs("exports", exist_ok=True)
with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
    z.writestr("[Content_Types].xml", content_types)
    z.writestr("_rels/.rels", rels_xml)
    z.writestr("word/_rels/document.xml.rels", doc_rels_xml)
    z.writestr("word/document.xml", document_xml)
    for idx, (src, abspath_img, alt) in enumerate(images):
        ext = os.path.splitext(abspath_img)[1].lower().lstrip(".") or "png"
        with open(abspath_img, "rb") as f:
            z.writestr(f"word/media/image{idx + 1}.{ext}", f.read())

print("wrote", OUT, "with", len(images), "image(s)")
