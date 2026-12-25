"""Hand-built look for Ohm GTM docs: real heading styles, calm spacing, light tables, page numbers."""
from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, Cm, RGBColor
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

INK = RGBColor(0x1F, 0x1F, 0x1F)
MUTED = RGBColor(0x5F, 0x63, 0x68)
ACCENT = RGBColor(0x1A, 0x4D, 0x7A)
FONT = "Arial"


def _font(run, size=None, bold=None, italic=None, color=None):
    run.font.name = FONT
    run._element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
    if size:
        run.font.size = Pt(size)
    if bold is not None:
        run.bold = bold
    if italic is not None:
        run.italic = italic
    if color is not None:
        run.font.color.rgb = color


def _style(d, name, size, bold=False, color=INK, before=0, after=4, keep=False):
    st = d.styles[name]
    st.font.name = FONT
    st.element.get_or_add_rPr()
    rf = st.element.rPr.find(qn("w:rFonts"))
    if rf is None:
        rf = OxmlElement("w:rFonts")
        st.element.rPr.append(rf)
    for a in ("w:asciiTheme", "w:hAnsiTheme", "w:eastAsiaTheme", "w:cstheme"):
        if rf.get(qn(a)) is not None:
            del rf.attrib[qn(a)]
    for a in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
        rf.set(qn(a), FONT)
    st.font.size = Pt(size)
    st.font.bold = bold
    st.font.italic = False
    st.font.color.rgb = color
    pf = st.paragraph_format
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    pf.line_spacing = 1.15
    if keep:
        pf.keep_with_next = True


def _page_number_footer(section, label):
    p = section.footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    r = p.add_run(f"{label}   ·   Page ")
    _font(r, 8, color=MUTED)
    r2 = p.add_run()
    for tag, text in (("begin", None), (None, "PAGE"), ("end", None)):
        if tag:
            fc = OxmlElement("w:fldChar")
            fc.set(qn("w:fldCharType"), tag)
            r2._r.append(fc)
        else:
            it = OxmlElement("w:instrText")
            it.set(qn("xml:space"), "preserve")
            it.text = text
            r2._r.append(it)
    _font(r2, 8, color=MUTED)


def new_doc(title, subtitle, meta, footer_label):
    d = Document()
    for s in d.sections:
        s.page_width, s.page_height = Cm(21), Cm(29.7)
        s.left_margin = s.right_margin = Cm(2.2)
        s.top_margin = Cm(2.0)
        s.bottom_margin = Cm(1.8)
        _page_number_footer(s, footer_label)
    _style(d, "Normal", 10, before=0, after=5)
    _style(d, "Title", 20, bold=True, color=INK, after=2)
    _style(d, "Subtitle", 11, color=MUTED, after=2)
    _style(d, "Heading 1", 13, bold=True, color=ACCENT, before=18, after=4, keep=True)
    _style(d, "Heading 2", 10.5, bold=True, color=INK, before=10, after=3, keep=True)
    for nm in ("List Bullet", "List Number"):
        _style(d, nm, 10, after=2)
    # remove Title's bottom border that Word adds
    tpPr = d.styles["Title"].element.get_or_add_pPr()
    for b in tpPr.findall(qn("w:pBdr")):
        tpPr.remove(b)

    d.add_paragraph(title, style="Title")
    d.add_paragraph(subtitle, style="Subtitle")
    p = d.add_paragraph()
    r = p.add_run(meta)
    _font(r, 8.5, color=MUTED)
    p.paragraph_format.space_after = Pt(10)
    rule(d)
    return d


def rule(d):
    p = d.add_paragraph()
    pPr = p._p.get_or_add_pPr()
    bdr = OxmlElement("w:pBdr")
    b = OxmlElement("w:bottom")
    b.set(qn("w:val"), "single")
    b.set(qn("w:sz"), "6")
    b.set(qn("w:space"), "1")
    b.set(qn("w:color"), "D0D4D9")
    bdr.append(b)
    pPr.append(bdr)
    p.paragraph_format.space_after = Pt(8)


def contents(d, items):
    p = d.add_paragraph()
    r = p.add_run("Contents")
    _font(r, 10, bold=True)
    p.paragraph_format.space_after = Pt(3)
    for i, it in enumerate(items, 1):
        q = d.add_paragraph()
        q.paragraph_format.left_indent = Cm(0.4)
        q.paragraph_format.space_after = Pt(1)
        r = q.add_run(f"{i}.  {it}")
        _font(r, 9.5, color=INK)
    rule(d)


def h1(d, text):
    d.add_paragraph(text, style="Heading 1")


def h2(d, text):
    d.add_paragraph(text, style="Heading 2")


def brief(d, text):
    p = d.add_paragraph()
    r = p.add_run("Brief: ")
    _font(r, 10, bold=True, color=MUTED)
    r2 = p.add_run(text)
    _font(r2, 10, italic=True, color=MUTED)
    p.paragraph_format.space_after = Pt(8)
    p.paragraph_format.keep_with_next = True


def para(d, text, lead=None, size=10, color=INK, after=5, keep=False):
    p = d.add_paragraph()
    p.paragraph_format.keep_with_next = keep
    if lead:
        _font(p.add_run(lead), size, bold=True, color=color)
    _font(p.add_run(text), size, color=color)
    p.paragraph_format.space_after = Pt(after)
    return p


def note(d, text):
    p = para(d, text, size=8.5, color=MUTED, after=8)
    for r in p.runs:
        r.italic = True
    return p


def bullets(d, items, style="List Bullet"):
    for it in items:
        p = d.add_paragraph(style=style)
        if isinstance(it, tuple):
            _font(p.add_run(it[0]), 10, bold=True)
            _font(p.add_run(it[1]), 10)
        else:
            _font(p.add_run(it), 10)
    d.paragraphs[-1].paragraph_format.space_after = Pt(8)


def numbered(d, items):
    bullets(d, items, style="List Number")


def _shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hexcolor)
    tcPr.append(shd)


def _borders(table, color="D0D4D9"):
    tblPr = table._tbl.tblPr
    b = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        e = OxmlElement(f"w:{edge}")
        e.set(qn("w:val"), "single")
        e.set(qn("w:sz"), "4")
        e.set(qn("w:space"), "0")
        e.set(qn("w:color"), color)
        b.append(e)
    tblPr.append(b)
    mar = OxmlElement("w:tblCellMar")
    for side, w in (("top", 70), ("bottom", 70), ("left", 110), ("right", 110)):
        m = OxmlElement(f"w:{side}")
        m.set(qn("w:w"), str(w))
        m.set(qn("w:type"), "dxa")
        mar.append(m)
    tblPr.append(mar)


def _repeat_header(row):
    trPr = row._tr.get_or_add_trPr()
    e = OxmlElement("w:tblHeader")
    e.set(qn("w:val"), "true")
    trPr.append(e)
    cs = OxmlElement("w:cantSplit")
    trPr.append(cs)


def _no_split(row):
    trPr = row._tr.get_or_add_trPr()
    trPr.append(OxmlElement("w:cantSplit"))


def table(d, header, rows, widths, first_col_bold=True, size=9):
    t = d.add_table(rows=1, cols=len(header))
    t.alignment = WD_TABLE_ALIGNMENT.LEFT
    _borders(t)
    for i, txt in enumerate(header):
        c = t.rows[0].cells[i]
        c.text = ""
        _font(c.paragraphs[0].add_run(txt), size, bold=True, color=INK)
        _shade(c, "EEF1F4")
    _repeat_header(t.rows[0])
    for row in rows:
        cells = t.add_row().cells
        _no_split(t.rows[-1])
        for i, txt in enumerate(row):
            cells[i].text = ""
            cells[i].vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.TOP
            par = cells[i].paragraphs[0]
            par.paragraph_format.space_after = Pt(0)
            par.paragraph_format.line_spacing = 1.1
            _font(par.add_run(str(txt)), size, bold=(first_col_bold and i == 0), color=INK)
    t.autofit = False
    tblPr = t._tbl.tblPr
    lay = OxmlElement("w:tblLayout")
    lay.set(qn("w:type"), "fixed")
    tblPr.append(lay)
    grid = t._tbl.tblGrid
    for i, gc in enumerate(grid.findall(qn("w:gridCol"))):
        gc.set(qn("w:w"), str(int(widths[i] * 567)))
    for i, col in enumerate(t.columns):
        col.width = Cm(widths[i])
    for row in t.rows:
        for i, w in enumerate(widths):
            row.cells[i].width = Cm(w)
    sp = d.add_paragraph()
    sp.paragraph_format.space_after = Pt(4)
    return t


def flow(path, steps, highlight=None, width_cm=16.6):
    """Left-to-right step chart, drawn at print size (text ~8pt on the page)."""
    n = len(steps)
    W = width_cm / 2.54
    gap_frac = 0.22
    bw = W / (n + (n - 1) * gap_frac)
    gap = bw * gap_frac
    Hh = 0.95
    fig = plt.figure(figsize=(W, Hh))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, W)
    ax.set_ylim(0, Hh)
    ax.axis("off")
    fs = 7.2 if n >= 6 else 8
    for i, s in enumerate(steps):
        x = i * (bw + gap)
        on = highlight is not None and i == highlight
        fc, tc = ("#1A4D7A", "white") if on else ("#F2F5F8", "#1F1F1F")
        ax.add_patch(FancyBboxPatch((x + 0.02, 0.06), bw - 0.04, Hh - 0.12,
                                    boxstyle="round,pad=0,rounding_size=0.06", fc=fc, ec="#1A4D7A", lw=0.8))
        ax.text(x + 0.08, Hh - 0.16, str(i + 1), fontsize=6, family="Arial", fontweight="bold",
                color="#CFE0EE" if on else "#8A9199", va="center")
        ax.text(x + bw / 2, Hh / 2 - 0.02, s, ha="center", va="center", fontsize=fs, family="Arial",
                color=tc, linespacing=1.2)
        if i < n - 1:
            ax.annotate("", xy=(x + bw + gap - 0.01, Hh / 2), xytext=(x + bw - 0.01, Hh / 2),
                        arrowprops=dict(arrowstyle="-|>", color="#1A4D7A", lw=0.8, mutation_scale=7))
    fig.savefig(path, dpi=250)
    plt.close(fig)


def image(d, path, width_cm=16.6):
    d.add_picture(path, width=Cm(width_cm))
    d.paragraphs[-1].paragraph_format.space_after = Pt(8)
