"""Generic one-page CV and cover letter builder (reportlab).

Everything personal comes from a profile JSON file (see profile.example.json).
Nothing about any specific person is hard-coded here.

Usage from a script:
    from cv_builder import load_profile, build_cv, build_letter
    p = load_profile("../profile.json")
    build_cv("out/CV.pdf", p, headline="...", summary="...",
             skills=[("Group", "a, b, c")], bullets={"acme": ["...", "..."]},
             projects=["proj1"])
    build_letter("out/Letter.pdf", p, recipient=["Company", "Team", "City"],
                 subject="Application for ...", salutation="Dear Hiring team,",
                 paragraphs=["...", "..."], enclosures=["Curriculum vitae"])

Every CV must stay on ONE page: check with `pdfinfo file.pdf | grep Pages`.
"""
import json
import re
import datetime
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, KeepTogether
from reportlab.platypus.flowables import HRFlowable

INK = colors.HexColor("#1d1d1b")
MUTED = colors.HexColor("#5f5e59")
ACCENT = colors.HexColor("#2f5d50")
LINK = "#2f5d50"
W = A4[0] - 30 * mm

_base = ParagraphStyle("base", fontName="Helvetica", fontSize=9.4, leading=12.2, textColor=INK)
S = {
    "name": ParagraphStyle("name", parent=_base, fontName="Helvetica-Bold", fontSize=20, leading=24),
    "headline": ParagraphStyle("headline", parent=_base, fontSize=10.5, leading=14, textColor=ACCENT),
    "small": ParagraphStyle("small", parent=_base, fontSize=8.6, leading=11.5, textColor=MUTED),
    "h": ParagraphStyle("h", parent=_base, fontName="Helvetica-Bold", fontSize=10, leading=13, textColor=ACCENT, spaceBefore=7, spaceAfter=2),
    "body": _base,
    "role": ParagraphStyle("role", parent=_base, fontName="Helvetica-Bold"),
    "right": ParagraphStyle("right", parent=_base, alignment=2, textColor=MUTED, fontSize=8.8),
    "bullet": ParagraphStyle("bullet", parent=_base, leftIndent=9, bulletIndent=1),
    "para": ParagraphStyle("para", parent=_base, fontSize=10.5, leading=15, spaceAfter=9),
    "meta": ParagraphStyle("meta", parent=_base, fontSize=10.5, leading=14),
    "tiny": ParagraphStyle("tiny", parent=_base, fontSize=7.5, leading=9, textColor=MUTED),
    "subj": ParagraphStyle("subj", parent=_base, fontName="Helvetica-Bold", fontSize=11, leading=15),
}
S["date"] = ParagraphStyle("date", parent=S["meta"], alignment=2)

# Style rules for letters (plain, human tone). Remove items here if your
# profile's writing style allows them.
BANNED = [";", " – ", "—", "--"]


def load_profile(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def _esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def _contact_lines(p):
    c = p["contact"]
    line1 = " &nbsp;·&nbsp; ".join(x for x in [c.get("city"), c.get("email"), c.get("phone")] if x)
    links = []
    for label, url in c.get("links", {}).items():
        links.append(f'<a href="{url}" color="{LINK}">{_esc(label)}</a>')
    return line1, " &nbsp;·&nbsp; ".join(links)


def _header(p, headline=None):
    s = [Paragraph(_esc(p["name"]), S["name"])]
    if headline:
        s.append(Paragraph(headline, S["headline"]))
    l1, l2 = _contact_lines(p)
    s.append(Paragraph(l1, S["small"]))
    if l2:
        s.append(Paragraph(l2, S["small"]))
    s.append(Spacer(1, 4))
    s.append(HRFlowable(width=W, thickness=0.8, color=ACCENT))
    return s


def _two_col(left, right):
    t = Table([[Paragraph(left, S["role"]), Paragraph(right, S["right"])]], colWidths=[W * 0.72, W * 0.28])
    t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0),
                           ("RIGHTPADDING", (0, 0), (-1, -1), 0), ("TOPPADDING", (0, 0), (-1, -1), 0),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), 1)]))
    return t


def _doc(out, story, title, author):
    d = SimpleDocTemplate(out, pagesize=A4, leftMargin=15 * mm, rightMargin=15 * mm,
                          topMargin=13 * mm, bottomMargin=11 * mm, title=title, author=author)
    d.build(story)


def build_cv(out, p, headline, summary, skills, bullets=None, projects=None, n=None, grad=True):
    """Build a one-page CV.

    headline  short line under the name, in the job ad's wording
    summary   2-3 sentence profile, only facts from the profile
    skills    list of (group label, "comma, separated, items"), 3 groups, 12-18 items in total
    bullets   optional {experience_id: [bullet, ...]} to reorder or reword bullets (facts must stay true)
    projects  optional list of project ids from the profile, in order (max 3)
    n         optional {experience_id: max_bullets} to trim and keep one page
    grad      True shows the expected graduation date, False shows "present"
    """
    bullets = bullets or {}
    n = n or {}
    s = _header(p, headline)
    s.append(Paragraph("Profile", S["h"]))
    s.append(Paragraph(summary, S["body"]))

    s.append(Paragraph("Experience", S["h"]))
    for e in p["experience"]:
        bl = bullets.get(e["id"], e.get("bullets", []))
        if e["id"] in n:
            bl = bl[: n[e["id"]]]
        block = [_two_col(f'{_esc(e["title"])}, {_esc(e["company"])}', f'{e["dates"]} · {_esc(e.get("location", ""))}')]
        for b in bl:
            block.append(Paragraph(b, S["bullet"], bulletText="•"))
        block.append(Spacer(1, 3))
        s.append(KeepTogether(block))

    projs = {pr["id"]: pr for pr in p.get("projects", [])}
    chosen = [projs[i] for i in (projects or []) if i in projs]
    if chosen:
        s.append(Paragraph("Projects", S["h"]))
        for pr in chosen:
            link = f' &nbsp;<a href="{pr["url"]}" color="{LINK}">{_esc(pr["url"].replace("https://", ""))}</a>' if pr.get("url") else ""
            s.append(Paragraph(f'<b>{_esc(pr["name"])}</b>{link}', S["body"]))
            s.append(Paragraph(pr["summary"], S["bullet"], bulletText="•"))

    s.append(Paragraph("Education", S["h"]))
    for ed in p["education"]:
        dates = ed["dates"] if grad or not ed.get("current") else ed["dates"].split("–")[0].strip() + " – present"
        s.append(_two_col(f'{_esc(ed["degree"])}, {_esc(ed["school"])}', dates))
        if ed.get("note"):
            s.append(Paragraph(ed["note"], S["bullet"], bulletText="•"))

    s.append(Paragraph("Skills", S["h"]))
    for label, items in skills:
        s.append(Paragraph(f"<b>{label}</b> &nbsp;{items}", S["body"]))
    extra = []
    if p.get("languages_on_cv"):
        extra.append("<b>Languages</b> &nbsp;" + p["languages_on_cv"])
    if p.get("certificates"):
        extra.append("<b>Certificates</b> &nbsp;" + ", ".join(p["certificates"]))
    for x in extra:
        s.append(Paragraph(x, S["body"]))
    _doc(out, s, f'{p["name"]} – CV', p["name"])


def _check(txt):
    plain = re.sub(r"<[^>]+>", "", txt)
    for b in BANNED:
        if b in plain:
            raise ValueError(f"style rule: '{b}' found in: {plain[:80]}")


def build_letter(out, p, recipient, subject, salutation, paragraphs, enclosures, date=None, closing="Kind regards"):
    """One-page cover letter in German business-letter layout (sender, recipient, place/date, subject)."""
    for t in [subject, salutation] + paragraphs:
        _check(t)
    d = date or datetime.date.today()
    c = p["contact"]
    s = _header(p)
    s.append(Spacer(1, 18))
    sender = " &nbsp;·&nbsp; ".join(x for x in [p["name"], c.get("street"), c.get("postcode_city")] if x)
    s.append(Paragraph(sender, S["tiny"]))
    s.append(Spacer(1, 4))
    s.append(Paragraph("<br/>".join(_esc(r) for r in recipient), S["meta"]))
    s.append(Spacer(1, 24))
    s.append(Paragraph(f'{c.get("city", "")}, {d.day} {d.strftime("%B %Y")}', S["date"]))
    s.append(Spacer(1, 16))
    s.append(Paragraph(subject, S["subj"]))
    s.append(Spacer(1, 12))
    s.append(Paragraph(salutation, S["para"]))
    for para in paragraphs:
        s.append(Paragraph(para, S["para"]))
    s.append(Paragraph(closing, S["meta"]))
    s.append(Spacer(1, 20))
    s.append(Paragraph(_esc(p["name"]), S["meta"]))
    if enclosures:
        s.append(Spacer(1, 16))
        s.append(Paragraph("<b>Enclosures</b><br/>" + "<br/>".join(enclosures), S["meta"]))
    _doc(out, s, f'{p["name"]} – Cover Letter', p["name"])
