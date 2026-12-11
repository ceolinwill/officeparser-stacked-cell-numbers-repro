from pathlib import Path

content = b"""0.5 w
40 40 230 90 re S
160 40 m 160 130 l S
40 104 m 270 104 l S
40 56 m 270 56 l S
BT /F1 10 Tf 49 114 Td (Subject) Tj ET
BT /F1 10 Tf 169 114 Td (Questions) Tj ET
BT /F1 10 Tf 49 91 Td (Physics) Tj 0 -11.5 Td (Chemistry) Tj 0 -11.5 Td (Biology) Tj ET
BT /F1 10 Tf 171 91 Td (14) Tj 0 -11.5 Td (13) Tj 0 -11.5 Td (13) Tj ET
BT /F1 10 Tf 49 45 Td (Same line) Tj ET
BT /F1 10 Tf 171 45 Td (123456) Tj ET
"""
objects = [
    b"<< /Type /Catalog /Pages 2 0 R >>",
    b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
    b"<< /Type /Page /MediaBox [0 0 310 170] /Parent 2 0 R /Resources << /Font << /F1 4 0 R >> >> /Contents 5 0 R >>",
    b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>",
    b"<< /Length %d >>\nstream\n%sendstream" % (len(content), content),
]
pdf = b"%PDF-1.4\n"
offsets = []
for number, obj in enumerate(objects, 1):
    offsets.append(len(pdf))
    pdf += b"%d 0 obj\n%s\nendobj\n" % (number, obj)
xref = len(pdf)
pdf += b"xref\n0 %d\n0000000000 65535 f \n" % (len(objects) + 1)
for offset in offsets:
    pdf += b"%010d 00000 n \n" % offset
pdf += b"trailer\n<< /Size %d /Root 1 0 R >>\nstartxref\n%d\n%%%%EOF\n" % (len(objects) + 1, xref)
Path(__file__).with_name("stacked-counts.pdf").write_bytes(pdf)
