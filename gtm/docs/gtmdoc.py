"""Shared helpers: compact Google-Docs-style .docx (Arial 10, 9pt tables) + simple flowcharts."""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch


def new_doc(title, subtitle):
    d = Document()
    for s in d.sections:
        s.left_margin = s.right_margin = s.top_margin = s.bottom_margin = Cm(2)
    st = d.styles["Normal"]
    st.font.name = "Arial"
    st.font.size = Pt(10)
    st.element.rPr.rFonts.set(qn("w:eastAsia"), "Arial")
    st.paragraph_format.space_after = Pt(3)
    p = d.add_paragraph()
    r = p.add_run(title)
    r.bold = True
    r.font.size = Pt(15)
    p = d.add_paragraph()
    r = p.add_run(subtitle)
    r.font.size = Pt(9)
    r.font.color.rgb = RGBColor(0x66, 0x66, 0x66)
    return d


def contents(d, items):
    h(d, "Contents", 2)
    for i, it in enumerate(items, 1):
        d.add_paragraph(f"{i}. {it}").paragraph_format.space_after = Pt(1)
    gap(d)


def h(d, text, level=1):
    p = d.add_paragraph()
    p.paragraph_format.space_before = Pt(10 if level == 1 else 6)
    p.paragraph_format.space_after = Pt(3)
    r = p.add_run(text)
    r.bold = True
    r.font.size = Pt(11.5 if level == 1 else 10.5)


def brief(d, text):
    p = d.add_paragraph()
    r = p.add_run("Brief: ")
    r.bold = True
    r2 = p.add_run(text)
    r2.italic = True


def para(d, text, bold_lead=None):
    p = d.add_paragraph()
    if bold_lead:
        p.add_run(bold_lead).bold = True
    p.add_run(text)
    return p


def bullets(d, items):
    for it in items:
        p = d.add_paragraph(style="List Bullet")
        if isinstance(it, tuple):
            p.add_run(it[0]).bold = True
            p.add_run(it[1])
        else:
            p.add_run(it)
        p.paragraph_format.space_after = Pt(1)


def numbered(d, items):
    for it in items:
        p = d.add_paragraph(style="List Number")
        if isinstance(it, tuple):
            p.add_run(it[0]).bold = True
            p.add_run(it[1])
        else:
            p.add_run(it)
        p.paragraph_format.space_after = Pt(1)


def _shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hexcolor)
    tcPr.append(shd)


def table(d, header, rows, widths=None):
    t = d.add_table(rows=1, cols=len(header))
    t.style = "Table Grid"
    for i, txt in enumerate(header):
        c = t.rows[0].cells[i]
        c.text = ""
        r = c.paragraphs[0].add_run(txt)
        r.bold = True
        r.font.size = Pt(9)
        _shade(c, "D9D9D9")
    for row in rows:
        cells = t.add_row().cells
        for i, txt in enumerate(row):
            cells[i].text = ""
            r = cells[i].paragraphs[0].add_run(str(txt))
            r.font.size = Pt(9)
    if widths:
        for row in t.rows:
            for i, w in enumerate(widths):
                row.cells[i].width = Cm(w)
    gap(d, 4)
    return t


def gap(d, pts=8):
    p = d.add_paragraph()
    p.paragraph_format.space_after = Pt(pts)


def flow(path, steps, title=None, rows=1):
    """Left-to-right boxes with arrows. steps: list of short labels."""
    per_row = -(-len(steps) // rows)
    fig_w = min(2.1 * per_row, 17)
    fig, ax = plt.subplots(figsize=(fig_w, 1.35 * rows + (0.35 if title else 0)))
    ax.set_xlim(0, per_row * 2.1)
    ax.set_ylim(0, rows * 1.35)
    ax.axis("off")
    for i, s in enumerate(steps):
        r, c = divmod(i, per_row)
        x = c * 2.1 + 0.1
        y = (rows - 1 - r) * 1.35 + 0.25
        box = FancyBboxPatch((x, y), 1.75, 0.85, boxstyle="round,pad=0.02,rounding_size=0.12",
                             fc="#EEF3F8", ec="#33557A", lw=1.1)
        ax.add_patch(box)
        ax.text(x + 0.875, y + 0.425, s, ha="center", va="center", fontsize=8, family="Arial", wrap=True)
        if c < per_row - 1 and i < len(steps) - 1:
            ax.annotate("", xy=(x + 2.05, y + 0.425), xytext=(x + 1.78, y + 0.425),
                        arrowprops=dict(arrowstyle="->", color="#33557A", lw=1.2))
    if title:
        ax.set_title(title, fontsize=9, family="Arial", loc="left")
    plt.tight_layout()
    plt.savefig(path, dpi=200, bbox_inches="tight")
    plt.close(fig)


def image(d, path, width_cm=17):
    d.add_picture(path, width=Cm(width_cm))
    gap(d, 4)
