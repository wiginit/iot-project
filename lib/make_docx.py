import zipfile, html, re

src = "projects/iot-project/final/proposal.md"
out = "exports/iot-project.docx"

with open(src, encoding="utf-8") as f:
    lines = f.read().splitlines()

# Build document.xml body
body_parts = []
for line in lines:
    text = line.rstrip()
    if text == "":
        body_parts.append("<w:p/>")
        continue
    # headings
    m = re.match(r"^(#{1,6})\s+(.*)$", text)
    if m:
        level = len(m.group(1))
        content = m.group(2)
        style = f"Heading{level}" if level <= 6 else "Normal"
        body_parts.append(
            f'<w:p><w:pPr><w:pStyle w:val="{style}"/></w:pPr>'
            f'<w:r><w:t xml:space="preserve">{html.escape(content)}</w:t></w:r></w:p>'
        )
        continue
    # table separator lines skip
    if re.match(r"^\|[-:\s|]+\|$", text):
        continue
    # table rows -> plain text paragraph
    if text.startswith("|") and text.endswith("|"):
        cells = [c.strip() for c in text.strip("|").split("|")]
        text = " | ".join(cells)
    # code fence markers skip
    if text.strip().startswith("```"):
        continue
    body_parts.append(
        f'<w:p><w:r><w:t xml:space="preserve">{html.escape(text)}</w:t></w:r></w:p>'
    )

document_xml = (
    '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
    '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
    f'<w:body>{"".join(body_parts)}<w:sectPr><w:pgSz w:w="12240" w:h="15840"/></w:sectPr></w:body>'
    '</w:document>'
)

content_types = (
    '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
    '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
    '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
    '<Default Extension="xml" ContentType="application/xml"/>'
    '<Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>'
    '</Types>'
)

rels = (
    '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
    '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
    '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>'
    '</Relationships>'
)

import os
os.makedirs("exports", exist_ok=True)
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    z.writestr("[Content_Types].xml", content_types)
    z.writestr("_rels/.rels", rels)
    z.writestr("word/document.xml", document_xml)

print("wrote", out)
