"""
Samaya Investment Company — Technical Office DOCX Template
==========================================================
Implements Samaya_Doc_Style_Guide_v1.0 for python-docx.

Usage:
    from samaya_doc_template import SamayaDoc, SamayaColors
    doc = SamayaDoc()
    doc.create_header('Aseer Museum', 'ASR-SAM-XXX-001', 'RPT', 'A', 'Jun 2026')
    doc.add_h1('DOCUMENT TITLE')
    doc.add_body('Your text here.')
    doc.save('output.docx')
"""

import datetime
from docx import Document
from docx.shared import Pt, Cm, RGBColor, Emu, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_ORIENT
from docx.oxml.ns import qn, nsdecls
from docx.oxml import parse_xml, OxmlElement
import docx.oxml

# ─── Color Palette ────────────────────────────────────────────

class SamayaColors:
    NAVY        = RGBColor(0x1E, 0x29, 0x3B)
    ACCENT_RED  = RGBColor(0xB0, 0x1E, 0x2F)
    WHITE       = RGBColor(0xFF, 0xFF, 0xFF)
    DARK_GRAY   = RGBColor(0x33, 0x41, 0x55)
    MEDIUM_GRAY = RGBColor(0x64, 0x74, 0x8B)
    LIGHT_GRAY  = RGBColor(0xF1, 0xF5, 0xF9)
    BORDER_GRAY = RGBColor(0xCB, 0xD5, 0xE1)
    MUTED_BG    = RGBColor(0xF8, 0xFA, 0xFC)
    BLACK       = RGBColor(0x00, 0x00, 0x00)

    @staticmethod
    def hex_to_rgb(hex_color):
        h = hex_color.lstrip('#')
        return RGBColor(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))


# ─── Low-level helpers ────────────────────────────────────────

def _set_font(run, name='Calibri', size=11, bold=False, italic=False, color=None):
    run.font.name = name
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic
    if color:
        run.font.color.rgb = color


def _add_bottom_border(paragraph, color='CBD5E1', size=4):
    pPr = paragraph._p.get_or_add_pPr()
    pBdr = OxmlElement('w:pBdr')
    bottom = OxmlElement('w:bottom')
    bottom.set(qn('w:val'), 'single')
    bottom.set(qn('w:sz'), str(size))
    bottom.set(qn('w:space'), '1')
    bottom.set(qn('w:color'), color)
    pBdr.append(bottom)
    pPr.append(pBdr)


def _add_top_border(paragraph, color='CBD5E1', size=4):
    pPr = paragraph._p.get_or_add_pPr()
    pBdr = OxmlElement('w:pBdr')
    top = OxmlElement('w:top')
    top.set(qn('w:val'), 'single')
    top.set(qn('w:sz'), str(size))
    top.set(qn('w:space'), '1')
    top.set(qn('w:color'), color)
    pBdr.append(top)
    pPr.append(pBdr)


def _add_field(paragraph, field_code):
    """Insert a Word field (PAGE, NUMPAGES, etc.)."""
    run = paragraph.add_run()
    fld_char_begin = OxmlElement('w:fldChar')
    fld_char_begin.set(qn('w:fldCharType'), 'begin')
    run._r.append(fld_char_begin)
    run2 = paragraph.add_run()
    instr_text = OxmlElement('w:instrText')
    instr_text.set(qn('xml:space'), 'preserve')
    instr_text.text = field_code
    run2._r.append(instr_text)
    run3 = paragraph.add_run()
    fld_char_end = OxmlElement('w:fldChar')
    fld_char_end.set(qn('w:fldCharType'), 'end')
    run3._r.append(fld_char_end)


def _set_tab_stops(paragraph, center_twips=5670, right_twips=11340):
    pPr = paragraph._p.get_or_add_pPr()
    tabs = OxmlElement('w:tabs')
    tab1 = OxmlElement('w:tab')
    tab1.set(qn('w:val'), 'center')
    tab1.set(qn('w:pos'), str(center_twips))
    tabs.append(tab1)
    tab2 = OxmlElement('w:tab')
    tab2.set(qn('w:val'), 'right')
    tab2.set(qn('w:pos'), str(right_twips))
    tabs.append(tab2)
    pPr.append(tabs)


# ─── Cell formatting ──────────────────────────────────────────

def set_cell_shading(cell, color_hex):
    shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{color_hex}" w:val="clear"/>')
    cell._tc.get_or_add_tcPr().append(shading)


def set_cell_margins(cell, top=28, bottom=28, left=56, right=56):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(
        f'<w:tcMar {nsdecls("w")}>'
        f'  <w:top w:w="{top}" w:type="dxa"/>'
        f'  <w:bottom w:w="{bottom}" w:type="dxa"/>'
        f'  <w:start w:w="{left}" w:type="dxa"/>'
        f'  <w:end w:w="{right}" w:type="dxa"/>'
        f'</w:tcMar>'
    )
    tcPr.append(tcMar)


def set_cell_border(cell, color='CBD5E1', size=4):
    tcPr = cell._tc.get_or_add_tcPr()
    tcBorders = parse_xml(
        f'<w:tcBorders {nsdecls("w")}>'
        f'  <w:top w:val="single" w:sz="{size}" w:space="0" w:color="{color}"/>'
        f'  <w:left w:val="single" w:sz="{size}" w:space="0" w:color="{color}"/>'
        f'  <w:bottom w:val="single" w:sz="{size}" w:space="0" w:color="{color}"/>'
        f'  <w:right w:val="single" w:sz="{size}" w:space="0" w:color="{color}"/>'
        f'</w:tcBorders>'
    )
    tcPr.append(tcBorders)


def format_header_cell(cell, text):
    set_cell_shading(cell, '1E293B')
    set_cell_margins(cell)
    set_cell_border(cell)
    cell.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
    pf = cell.paragraphs[0].paragraph_format
    pf.space_before = Pt(1)
    pf.space_after = Pt(1)
    pf.line_spacing = Pt(11)
    pf.line_spacing_rule = WD_LINE_SPACING.EXACTLY
    p = cell.paragraphs[0]
    # clear default run
    for r in p.runs:
        r.clear()
    run = p.add_run(text.upper())
    _set_font(run, size=9.5, bold=True, color=SamayaColors.WHITE)
    return p


def format_data_cell(cell, text, align=WD_ALIGN_PARAGRAPH.LEFT):
    set_cell_margins(cell)
    set_cell_border(cell)
    cell.paragraphs[0].alignment = align
    pf = cell.paragraphs[0].paragraph_format
    pf.space_before = Pt(1)
    pf.space_after = Pt(1)
    pf.line_spacing = Pt(11)
    pf.line_spacing_rule = WD_LINE_SPACING.EXACTLY
    p = cell.paragraphs[0]
    for r in p.runs:
        r.clear()
    run = p.add_run(str(text))
    _set_font(run, size=9.5, color=SamayaColors.BLACK)
    return p


# ─── Main Template Class ──────────────────────────────────────

from pathlib import Path
LOGO_PATH = str(Path(__file__).resolve().parents[2] / 'assets/logos/samaya-factory-logo.png')

DEFAULT_HEADER_FIELDS = {
    'project_name': 'Project Name',
    'doc_ref': 'REF-001',
    'doc_type': 'RPT',
    'revision': 'A',
    'date': None,  # auto = today
    'doc_number': 'SAM-REF-001',
}


class SamayaDoc:
    """A Samaya-branded DOCX document following the Technical Office Style Guide."""

    def __init__(self):
        self.doc = Document()
        self._setup_page()
        self._body_count = 0

    def _setup_page(self):
        section = self.doc.sections[0]
        section.page_width = Cm(21.0)
        section.page_height = Cm(29.7)
        section.orientation = WD_ORIENT.PORTRAIT
        section.top_margin = Cm(2.5)
        section.bottom_margin = Cm(2.0)
        section.left_margin = Cm(2.5)
        section.right_margin = Cm(2.0)
        section.header_distance = Cm(1.5)
        section.footer_distance = Cm(1.2)
        # Default style
        style = self.doc.styles['Normal']
        style.font.name = 'Calibri'
        style.font.size = Pt(11)
        style.paragraph_format.space_after = Pt(6)

    # ── Header ────────────────────────────────────────────────

    def create_header(self, project_name, doc_ref, doc_type, revision, date=None):
        """Create the standard Samaya header with logo and doc info strip."""
        if date is None:
            date = datetime.date.today().strftime('%b %Y')
        section = self.doc.sections[0]
        header = section.header
        header.is_linked_to_previous = False
        for p in header.paragraphs:
            p.clear()

        p = header.paragraphs[0]
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(2)

        # Left: Samaya logo
        logo_path = LOGO_PATH
        import os
        if os.path.exists(logo_path):
            run = p.add_run()
            run.add_picture(logo_path, width=Cm(2.5))
            run2 = p.add_run('\t')
            _set_font(run2, size=7.5)
        else:
            run = p.add_run('[SAMAYA]  \t')
            _set_font(run, size=7.5, bold=True, color=SamayaColors.NAVY)

        # Center: project name + doc ref
        run = p.add_run(f'{project_name}\n')
        _set_font(run, size=7.5, color=SamayaColors.DARK_GRAY)
        run = p.add_run(f'Doc Ref: {doc_ref}  |  {doc_type}')
        _set_font(run, size=7.5, color=SamayaColors.MEDIUM_GRAY)

        # Right: revision + date
        run = p.add_run('\t')
        _set_font(run, size=7.5)
        run = p.add_run(f'Rev: {revision}\n')
        _set_font(run, size=7.5, bold=True, color=SamayaColors.NAVY)
        run = p.add_run(date)
        _set_font(run, size=7.5, color=SamayaColors.MEDIUM_GRAY)

        _set_tab_stops(p)
        _add_bottom_border(p, color='CBD5E1', size=4)

    # ── Footer ────────────────────────────────────────────────

    def create_footer(self, doc_number, confidential=True):
        """Create the standard Samaya footer with page numbers."""
        section = self.doc.sections[0]
        footer = section.footer
        footer.is_linked_to_previous = False
        for p in footer.paragraphs:
            p.clear()

        p = footer.paragraphs[0]
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(0)
        _add_top_border(p, color='1E293B', size=8)

        run = p.add_run(doc_number)
        _set_font(run, size=8, color=SamayaColors.MEDIUM_GRAY)

        run = p.add_run('\t')
        _set_font(run, size=8, color=SamayaColors.MEDIUM_GRAY)

        run = p.add_run('Page ')
        _set_font(run, size=8, color=SamayaColors.MEDIUM_GRAY)
        _add_field(p, 'PAGE')
        run = p.add_run(' of ')
        _set_font(run, size=8, color=SamayaColors.MEDIUM_GRAY)
        _add_field(p, 'NUMPAGES')

        run = p.add_run('\t')
        _set_font(run, size=8)
        run = p.add_run('Samaya Investment Company')
        _set_font(run, size=8, color=SamayaColors.MEDIUM_GRAY)

        _set_tab_stops(p)
        # The confidentiality line was removed by the owner's instruction (2026-10-11) and must not
        # be reinstated. The footer carries the document number, the page number and the company
        # name only. The `confidential` argument is accepted and ignored so callers keep working.

    # ── Heading styles ────────────────────────────────────────

    def add_h1(self, text):
        """Document title — 18pt Bold Navy, bottom border. One per document."""
        p = self.doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        pf = p.paragraph_format
        pf.space_before = Pt(18)
        pf.space_after = Pt(12)
        pf.line_spacing = Pt(24)
        pf.line_spacing_rule = WD_LINE_SPACING.EXACTLY
        pf.keep_with_next = True
        run = p.add_run(text.upper())
        _set_font(run, size=18, bold=True, color=SamayaColors.NAVY)
        _add_bottom_border(p, color='1E293B', size=12)
        return p

    def add_h2(self, number, text):
        """Section heading — 14pt Bold Navy, numbered."""
        p = self.doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        pf = p.paragraph_format
        pf.space_before = Pt(18)
        pf.space_after = Pt(6)
        pf.line_spacing = Pt(18)
        pf.line_spacing_rule = WD_LINE_SPACING.EXACTLY
        pf.keep_with_next = True
        run = p.add_run(f'{number}  {text.upper()}')
        _set_font(run, size=14, bold=True, color=SamayaColors.NAVY)
        _add_bottom_border(p, color='CBD5E1', size=6)
        return p

    def add_h2_u(self, text):
        """Unnumbered H2 (for front matter)."""
        p = self.doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        pf = p.paragraph_format
        pf.space_before = Pt(18)
        pf.space_after = Pt(6)
        pf.line_spacing = Pt(18)
        pf.line_spacing_rule = WD_LINE_SPACING.EXACTLY
        pf.keep_with_next = True
        run = p.add_run(text.upper())
        _set_font(run, size=14, bold=True, color=SamayaColors.NAVY)
        _add_bottom_border(p, color='CBD5E1', size=6)
        return p

    def add_h3(self, number, text):
        """Subsection heading — 12pt Bold Dark Gray, numbered."""
        p = self.doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        pf = p.paragraph_format
        pf.space_before = Pt(12)
        pf.space_after = Pt(4)
        pf.line_spacing = Pt(16)
        pf.line_spacing_rule = WD_LINE_SPACING.EXACTLY
        pf.keep_with_next = True
        run = p.add_run(f'{number}  {text.upper()}')
        _set_font(run, size=12, bold=True, color=SamayaColors.DARK_GRAY)
        _add_bottom_border(p, color='CBD5E1', size=4)
        return p

    # ── Body text ─────────────────────────────────────────────

    def add_body(self, text, bold=False, italic=False, size=11, color=None, align=None):
        """Standard body paragraph."""
        p = self.doc.add_paragraph()
        p.alignment = align or WD_ALIGN_PARAGRAPH.JUSTIFY
        pf = p.paragraph_format
        pf.space_before = Pt(0)
        pf.space_after = Pt(6)
        pf.line_spacing = Pt(13)
        pf.line_spacing_rule = WD_LINE_SPACING.EXACTLY
        run = p.add_run(text)
        _set_font(run, size=size, bold=bold, italic=italic, color=color or SamayaColors.BLACK)
        return p

    def add_remark(self, text, align=None):
        """Remark/note paragraph — 9pt halftone gray. Use for compliance remarks, notes, caveats."""
        p = self.doc.add_paragraph()
        p.alignment = align or WD_ALIGN_PARAGRAPH.JUSTIFY
        pf = p.paragraph_format
        pf.space_before = Pt(0)
        pf.space_after = Pt(3)
        pf.line_spacing = Pt(11)
        pf.line_spacing_rule = WD_LINE_SPACING.EXACTLY
        run = p.add_run(text)
        _set_font(run, size=9, italic=True, color=SamayaColors.MEDIUM_GRAY)
        return p

    def add_rich_body(self, segments):
        """Mixed-format body paragraph. segments = [{'text':..., 'bold':..., 'color':...}, ...]"""
        p = self.doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        pf = p.paragraph_format
        pf.space_before = Pt(0)
        pf.space_after = Pt(6)
        pf.line_spacing = Pt(13)
        pf.line_spacing_rule = WD_LINE_SPACING.EXACTLY
        for seg in segments:
            run = p.add_run(seg.get('text', ''))
            _set_font(
                run,
                size=seg.get('size', 11),
                bold=seg.get('bold', False),
                italic=seg.get('italic', False),
                color=seg.get('color', SamayaColors.BLACK),
            )
        return p

    # ── Tables ────────────────────────────────────────────────

    def add_table(self, headers, rows, col_widths_cm=None):
        """Add a styled table with navy header and alternating rows.
        
        Args:
            headers: list of header strings (UPPERCASE)
            rows: list of rows, each row is a list of cell values
            col_widths_cm: optional list of column widths in cm.
                           For A4 portrait with 16.5cm usable width,
                           sum of widths should ~16.5.
                           Defaults to equal distribution if omitted.
        """
        table = self.doc.add_table(rows=1 + len(rows), cols=len(headers))
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        table.autofit = False

        # Apply column widths (required for fixed-width tables)
        if col_widths_cm is None:
            col_widths_cm = [16.5 / len(headers)] * len(headers)
        for row in table.rows:
            for i, w in enumerate(col_widths_cm):
                if i < len(row.cells):
                    row.cells[i].width = Cm(w)

        # Header row
        for i, h in enumerate(headers):
            format_header_cell(table.rows[0].cells[i], h)

        # Data rows
        for r, row_data in enumerate(rows):
            bg = 'F1F5F9' if r % 2 == 1 else 'FFFFFF'
            for c, val in enumerate(row_data):
                cell = table.rows[r + 1].cells[c]
                align = WD_ALIGN_PARAGRAPH.CENTER if c == 0 else WD_ALIGN_PARAGRAPH.LEFT
                format_data_cell(cell, val, align=align)
                set_cell_shading(cell, bg)

        return table

    # ── Utility ───────────────────────────────────────────────

    def line(self):
        """Small spacer paragraph."""
        p = self.doc.add_paragraph()
        pf = p.paragraph_format
        pf.space_before = Pt(0)
        pf.space_after = Pt(0)
        pf.line_spacing = Pt(4)
        pf.line_spacing_rule = WD_LINE_SPACING.EXACTLY
        return p

    def save(self, path):
        """Save with post-processing: pageBreakBefore on H2 headings."""
        # Add pageBreakBefore to all H2 headings (14pt bold navy paragraphs)
        for p in self.doc.paragraphs:
            runs = p.runs
            if runs and runs[0].font.size and runs[0].font.size == Pt(14) and runs[0].font.bold:
                pPr = p._p.get_or_add_pPr()
                pPr.append(OxmlElement('w:pageBreakBefore'))
        self.doc.save(path)
        return path

    def save_temp(self, prefix='samaya_doc_'):
        """Save to /tmp with timestamp and return path."""
        import tempfile, os
        ts = datetime.datetime.now().strftime('%Y%m%d_%H%M%S')
        path = os.path.join('/tmp', f'{prefix}{ts}.docx')
        self.doc.save(path)
        return path


# ─── Quick test ───────────────────────────────────────────────

if __name__ == '__main__':
    doc = SamayaDoc()
    doc.create_header('Aseer Regional Museum', 'ASR-SAM-XXX-001', 'RPT', 'A', 'Jun 2026')
    doc.create_footer('ASR-SAM-XXX-001')
    doc.add_h1('TEST DOCUMENT')
    doc.add_h2('1.0', 'SECTION HEADING')
    doc.add_body('This is a test body paragraph following the Samaya style guide.')
    doc.add_body('''
        This is a longer paragraph that demonstrates how text flows in the Samaya
        document template. All margins, fonts, colors, and spacing follow the
        Samaya Technical Office Document Style Guide v1.0.
    ''')
    doc.add_table(
        ['#', 'Description', 'Value', 'Status'],
        [
            ['1', 'Sample item one', 'SAR 100,000', 'Complete'],
            ['2', 'Sample item two', 'SAR 250,000', 'In Progress'],
            ['3', 'Sample item three', 'SAR 75,000', 'Pending'],
        ],
        col_widths_cm=[1.0, 7.0, 3.0, 3.0]
    )
    path = doc.save_temp()
    print(f'Template test saved: {path}')
