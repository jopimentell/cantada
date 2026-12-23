import sys
from pptx import Presentation
from lxml import etree
P = "{http://schemas.openxmlformats.org/presentationml/2006/main}"
prs = Presentation(sys.argv[1])
bad = 0
for i, s in enumerate(prs.slides, 1):
    t = s._element.find(P + "timing")
    xml = etree.tostring(t).decode() if t is not None else ""
    movie = [sh for sh in s.shapes if sh.shape_type == 16 or "movie" in str(sh.shape_type).lower()]
    once = "UMA vez" in s.notes_slide.notes_text_frame.text
    ok = (('repeatCount="indefinite"' in xml) != once) and ("playFrom" in xml)
    bad += (not ok)
    print(i, "OK loop+autoplay" if ok else "PROBLEMA", "| filmes:", len(movie), "|", s.notes_slide.notes_text_frame.text[:60])
print("slides:", len(prs.slides), "problemas:", bad)
