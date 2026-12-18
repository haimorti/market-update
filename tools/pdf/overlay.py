"""Merge a header/footer layer onto a body PDF page by page. Usage: overlay.py body.pdf layer.pdf out.pdf"""
import sys
from pypdf import PdfReader, PdfWriter
body, layer, out = sys.argv[1:4]
b, l = PdfReader(body), PdfReader(layer)
assert len(b.pages) == len(l.pages), (len(b.pages), len(l.pages))
w = PdfWriter()
for pb, pl in zip(b.pages, l.pages):
    pb.merge_page(pl)
    w.add_page(pb)
with open(out, 'wb') as f:
    w.write(f)
