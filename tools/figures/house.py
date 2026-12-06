"""Draw Figure 1 of the report, the house of trustworthy essay scoring, as an SVG.

    python3 tools/figures/house.py

It writes report/img/task1_house_page.svg. The figure is 535 pt wide, the width the report PDF gives to
*_page.svg images, so one unit in the SVG is one point on the page.
"""
from pathlib import Path
from xml.sax.saxutils import escape

W, H = 535, 366
FONT = "'Helvetica Neue', Helvetica, Arial, sans-serif"
DARK, GREEN, TEXT, GREY = "#4d6f12", "#84b819", "#22242a", "#4a4d55"

PILLARS = [
    ("P1", ["Human", "agency and", "oversight"], ["An examiner", "decides every", "high-stakes", "mark"]),
    ("P2", ["Technical", "robustness", "and safety"], ["Tested against", "tricks and", "errors"]),
    ("P3", ["Privacy and", "data", "governance"], ["Scripts are", "personal data"]),
    ("P4", ["Transparency"], ["Every score", "is explained"]),
    ("P5", ["Diversity, non-", "discrimination", "and fairness"], ["Fair to every", "group of", "candidates"]),
    ("P6", ["Societal and", "environmental", "well-being"], ["Better", "feedback, no", "writing for", "the machine"]),
    ("P7", ["Accountability"], ["Someone", "answers for", "every mark"]),
]
STEPS = [  # (x inset, fill, label colour, label, content, content size, content weight)
    (10, "#e3f0cf", DARK, "TRUSTWORTHY AI IS", "Lawful\u2002·\u2002Ethical\u2002·\u2002Robust", 9.5, 500),
    (5, "#cfe3a8", DARK, "FOUR ETHICAL PRINCIPLES",
     "Respect for human autonomy\u2002·\u2002Prevention of harm\u2002·\u2002Fairness\u2002·\u2002Explicability", 8.6, 400),
    (0, "#b5d47a", "#3b5510", "FUNDAMENTAL RIGHTS",
     "Human dignity\u2002·\u2002Data protection\u2002·\u2002Education\u2002·\u2002Non-discrimination\u2002·\u2002Effective remedy", 8.6, 400),
]

out = []
def text(x, y, s, size, fill=TEXT, weight=400, anchor="middle", spacing=None):
    sp = f' letter-spacing="{spacing}"' if spacing else ""
    out.append(f'<text x="{x:.2f}" y="{y:.2f}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
               f'text-anchor="{anchor}"{sp}>{s}</text>')

def rect(x, y, w, h, fill, stroke=GREEN, sw=0.8):
    out.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')

# roof
out.append(f'<polygon points="267.5,4 527,84 8,84" fill="{DARK}"/>')
text(267.5, 38, "THE GOAL", 6.6, "#cfe3a8", 700, spacing=1.2)
text(267.5, 58, "Humans with machines assess humans", 12.5, "#ffffff", 500)
text(267.5, 74, "and people never end up serving the machine", 9.5, "#e8f2d8")

# beam: the one model of who marks
rect(14, 88, 507, 40, "#f1f7e6")
text(267.5, 98.5, "ONE MODEL OF WHO MARKS", 6.6, DARK, 700, spacing=0.8)
out.append(f'<text x="267.5" y="110" font-size="8.3" fill="{TEXT}" text-anchor="middle">'
           f'<tspan font-weight="500" fill="{DARK}">High-stakes:</tspan> an examiner marks every script; '
           f'the AES system is at most a second marker</text>')
out.append(f'<text x="267.5" y="121" font-size="8.3" fill="{TEXT}" text-anchor="middle">'
           f'<tspan font-weight="500" fill="{DARK}">Low-stakes:</tspan> the AES system gives scores and feedback; '
           f'teachers check samples</text>')

# seven pillars
x0, pitch, cap_w, shaft_w = 14, 507 / 7, 66, 60
for i, (num, name, rule) in enumerate(PILLARS):
    cx = x0 + pitch / 2 + i * pitch
    rect(cx - shaft_w / 2, 140, shaft_w, 110, "#fbfdf7")
    rect(cx - cap_w / 2, 132, cap_w, 8, "#cfe3a8")
    rect(cx - cap_w / 2, 250, cap_w, 8, "#cfe3a8")
    text(cx, 156, num, 10, DARK, 700)
    for k, line in enumerate(name):
        text(cx, 170 + 9.6 * k, escape(line), 7.8, TEXT, 500)
    out.append(f'<line x1="{cx - 10:.2f}" y1="198" x2="{cx + 10:.2f}" y2="198" stroke="#b5d47a" stroke-width="1"/>')
    for k, line in enumerate(rule):
        text(cx, 209.5 + 9.6 * k, escape(line), 7.4, GREY)

# foundation: three steps, the widest at the bottom
for k, (inset, fill, lab_col, label, content, size, weight) in enumerate(STEPS):
    y = 262 + 34 * k
    rect(inset, y, W - 2 * inset, 32, fill)
    text(267.5, y + 11.5, label, 6.6, lab_col, 700, spacing=0.8)
    text(267.5, y + 25, escape(content), size, TEXT, weight)

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
       f'font-family="{FONT}">\n' + "\n".join(out) + "\n</svg>\n")
out_file = Path(__file__).resolve().parents[2] / "report" / "img" / "task1_house_page.svg"
out_file.write_text(svg, encoding="utf-8")
print("Saved:", out_file)
