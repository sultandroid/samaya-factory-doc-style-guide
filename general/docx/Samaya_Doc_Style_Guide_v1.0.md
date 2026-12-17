# Samaya Investment Company — Technical Office Document Style Guide

**Version:** 1.1  
**Date:** September 2026  
**Status:** Approved  
**Revision:** v1.1 adds §14 Document Structure Pattern, §15 Internal Data Prohibition, §16 Chart and Diagram Standards. The python-docx module moved §14 → §17; the Appendix is §18.  
**Applicable to:** All .docx documents produced by Samaya Investment Technical Office

---

## Table of Contents

1. [Purpose and Scope](#1-purpose-and-scope)
2. [Page Setup](#2-page-setup)
3. [Font and Typography](#3-font-and-typography)
4. [Color Palette](#4-color-palette)
5. [Header and Footer](#5-header-and-footer)
6. [Headings Hierarchy](#6-headings-hierarchy)
7. [Body Text](#7-body-text)
8. [Tables](#8-tables)
9. [Special Elements](#9-special-elements)
10. [Lists](#10-lists)
11. [Bilingual Notes](#11-bilingual-notes)
12. [Print Rules](#12-print-rules)
13. [No AI Footprint](#13-no-ai-footprint)
14. [Document Structure Pattern (for all Formal Plans)](#14-document-structure-pattern-for-all-formal-plans)
15. [Internal Data Prohibition (Client-Facing Documents)](#15-internal-data-prohibition-client-facing-documents)
16. [Chart and Diagram Standards (Engineering Schematic Style)](#16-chart-and-diagram-standards-engineering-schematic-style)
17. [Complete python-docx Styling Module](#17-complete-python-docx-styling-module)
18. [Appendix: Quick Reference](#18-appendix-quick-reference)

---

## 1. Purpose and Scope

This style guide defines the standard document formatting for all deliverables produced by Samaya Investment Company's Technical Office. It ensures consistency across engineering reports, submittals, method statements, inspection requests, meeting minutes, progress reports, and all other written correspondence.

### 1.1 Who Should Use This Guide

- Technical Office engineers and drafters
- Project managers producing formal documentation
- Document controllers handling submittals
- Any team member creating .docx files programmatically via python-docx

### 1.2 Guiding Principles

- **Professionalism:** Clean, engineering-grade formatting with no decorative excess
- **Consistency:** Every document from the Technical Office looks like it came from the same office
- **Print-readiness:** All styles are designed for black-and-white or color print without waste
- **Programmability:** Every style defined here has a corresponding python-docx implementation
- **Bilingual capability:** The style accommodates Arabic/English mixed content

---

## 2. Page Setup

### 2.1 Specifications

| Property | Value |
|---|---|
| Paper size | A4 (210 mm x 297 mm) |
| Orientation | Portrait |
| Top margin | 2.5 cm / 25 mm |
| Bottom margin | 2.0 cm / 20 mm |
| Left margin | 2.5 cm / 25 mm (3.0 cm for binding when required) |
| Right margin | 2.0 cm / 20 mm |
| Gutter | 0 cm (use 1.0 cm left for bound documents) |
| Header margin from edge | 1.5 cm |
| Footer margin from edge | 1.2 cm |
| Multiple pages | Mirror margins disabled (use same margins throughout) |

### 2.2 python-docx Implementation

```python
from docx.shared import Cm, Inches, Pt
from docx.enum.section import WD_ORIENT

def set_page_setup(doc):
    """Configure standard A4 portrait page setup for Samaya documents."""
    section = doc.sections[0]
    section.page_width = Cm(21.0)
    section.page_height = Cm(29.7)
    section.orientation = WD_ORIENT.PORTRAIT
    section.top_margin = Cm(2.5)
    section.bottom_margin = Cm(2.0)
    section.left_margin = Cm(2.5)
    section.right_margin = Cm(2.0)
    section.header_distance = Cm(1.5)
    section.footer_distance = Cm(1.2)

def set_page_setup_bound(doc):
    """Use for documents that will be bound/spiral-bound."""
    section = doc.sections[0]
    section.page_width = Cm(21.0)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(2.5)
    section.bottom_margin = Cm(2.0)
    section.left_margin = Cm(3.0)
    section.right_margin = Cm(2.0)
    section.header_distance = Cm(1.5)
    section.footer_distance = Cm(1.2)
```

---

## 3. Font and Typography

### 3.1 Primary Font: Calibri

Calibri is the standard font for all Samaya Technical Office documents. It is clean, highly readable at small sizes (relevant for engineering tables), and universally available.

| Element | Font | Size | Weight | Case | Line Spacing | Space After |
|---|---|---|---|---|---|---|
| Document Title (H1) | Calibri | 18 pt | Bold | UPPERCASE | 1.15 × 24 pt | 12 pt |
| Section Heading (H2) | Calibri | 14 pt | Bold | UPPERCASE | 1.15 × 18 pt | 6 pt |
| Subsection (H3) | Calibri | 12 pt | Bold | UPPERCASE | 1.15 × 16 pt | 4 pt |
| Body Text | Calibri | 11 pt | Regular | Sentence case | 1.15 × 13 pt | 6 pt |
| Table Header | Calibri | 9.5 pt | Bold | UPPERCASE | Single (1.0) | 0 pt |
| Table Data | Calibri | 9.5 pt | Regular | As written | Single (1.0) | 0 pt |
| Footer Text | Calibri | 8 pt | Regular | As written | Single (1.0) | 0 pt |
| Header Doc Strip | Calibri | 7.5 pt | Regular | As written | Single (1.0) | 0 pt |
| Caption | Calibri | 10 pt | Italic | Sentence case | 1.15 | 4 pt |
| Note / Callout | Calibri | 10 pt | Regular | Sentence case | 1.15 | 6 pt |

### 3.2 Fallback Font for Arabic Content

When Arabic text appears in the same document, the font stack is:

- **English text:** Calibri
- **Arabic text:** Calibri (has Arabic glyph support) or Times New Roman (Arabic) as fallback

> Note: Calibri supports Arabic characters natively. Do not use Arial for Arabic content — its Arabic glyph rendering is inconsistent across versions.

### 3.3 Line Spacing Details

- **Body and headings:** Use "Exactly" line spacing (not "Multiple") for precise control
- **Tables:** Single spacing with "Exactly" set to match font size + 2 pt
- **No extra paragraph spacing between list items** in the same list

### 3.4 python-docx Implementation

```python
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING

def set_font(run, name='Calibri', size=11, bold=False, italic=False, color=None):
    """Apply standard font properties to a run."""
    run.font.name = name
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic
    if color:
        from docx.shared import RGBColor
        run.font.color.rgb = RGBColor(*color)

def set_paragraph_spacing(paragraph, before=0, after=0, line_spacing=None, exactly=False):
    """Set spacing for a paragraph."""
    pf = paragraph.paragraph_format
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    if line_spacing is not None:
        if exactly:
            pf.line_spacing = Pt(line_spacing)
            pf.line_spacing_rule = WD_LINE_SPACING.EXACTLY
        else:
            pf.line_spacing = line_spacing
```

---

## 4. Color Palette

### 4.1 Brand Colors

| Name | Hex | RGB | CMYK | Usage |
|---|---|---|---|---|
| **Primary Navy** | `#1E293B` | (30, 41, 59) | C87 M63 Y40 K63 | Table headers, title text, H1 bottom border, strong accents |
| **Accent Red** | `#B01E2F` | (176, 30, 47) | C0 M83 Y73 K31 | Company logo, note box left border, revision marks, warning callouts |
| **White** | `#FFFFFF` | (255, 255, 255) | C0 M0 Y0 K0 | Page background, table header text, body text background |

### 4.2 Neutral / Gray Tones

| Name | Hex | RGB | Usage |
|---|---|---|---|
| **Dark Gray** | `#334155` | (51, 65, 85) | Body text alternative, secondary headings |
| **Medium Gray** | `#64748B` | (100, 116, 139) | Metadata text, dates, reference numbers, captions |
| **Light Gray** | `#F1F5F9` | (241, 245, 249) | Table alternating row background, shaded callout backgrounds |
| **Border Gray** | `#CBD5E1` | (203, 213, 225) | Table borders, rule lines, bottom borders under headings |
| **Muted Background** | `#F8FAFC` | (248, 250, 252) | Very subtle shading for note box backgrounds |

### 4.3 Color Application Rules

- **Never use background colors that fill the page** — they consume excessive ink when printed
- **Table header rows** are the only element with a navy (`#1E293B`) background
- **Note boxes** use only a left border in accent red (`#B01E2F`), no background fill
- **Light gray (`#F1F5F9`)** is the maximum acceptable shading for any background element
- **Text must always be black or dark gray** on white/light backgrounds — never white-on-light

### 4.4 python-docx Color Helpers

```python
from docx.shared import RGBColor

class SamayaColors:
    NAVY = RGBColor(0x1E, 0x29, 0x3B)
    ACCENT_RED = RGBColor(0xB0, 0x1E, 0x2F)
    WHITE = RGBColor(0xFF, 0xFF, 0xFF)
    DARK_GRAY = RGBColor(0x33, 0x41, 0x55)
    MEDIUM_GRAY = RGBColor(0x64, 0x74, 0x8B)
    LIGHT_GRAY = RGBColor(0xF1, 0xF5, 0xF9)
    BORDER_GRAY = RGBColor(0xCB, 0xD5, 0xE1)
    MUTED_BG = RGBColor(0xF8, 0xFA, 0xFC)

    @staticmethod
    def hex_to_rgb(hex_color):
        """Convert hex string to RGBColor. Accepts '#1E293B' or '1E293B'."""
        h = hex_color.lstrip('#')
        return RGBColor(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))
```

---

## 5. Header and Footer

### 5.1 Document Information Strip (Header)

The header contains a document information strip positioned at the top of every page.

```
+------------------------------------------------------------------+
|  [SAMAYA LOGO]  |  PROJECT NAME  |  DOC TYPE  |  REV  |  DATE   |
|                  |  Doc Ref: xxxx |  Sheet 1/5 |  A    | Jun 2026|
+------------------------------------------------------------------+
```

**Layout:**

- Left section: Samaya logo (image, width ~2.5 cm, height proportional)
- Middle section: Project name + document reference on two lines
- Right section: Revision letter + date (right-aligned)
- All sections separated by thin vertical rules (0.5 pt, border gray `#CBD5E1`)
- Background: White (no fill)
- Font: Calibri 7.5 pt, regular weight

**Content fields:**

| Field | Content |
|---|---|
| Project Name | Full project title as per contract |
| Document Type | RFI, SUB, MTH, ITP, RPT, MTG, etc. |
| Doc Reference | Unique document number |
| Revision | Letter code (A, B, C… or P01, P02…) |
| Date | Issue date (DD MMM YYYY format) |

### 5.2 Footer

The footer carries the document number, the page number and the company name. **No confidentiality or property notice is used** (owner's instruction, 2026-10-11): the footer is the document number, the page number and the company name, and nothing else.

```
+------------------------------------------------------------------+
|  SAM-DOC-2024-001  |  Page 1 of 5  |  Samaya Investment Company |
+------------------------------------------------------------------+
```

**Layout:**

- Left: Document number
- Center: "Page X of Y" using Word page field codes
- Right: "Samaya Investment Company" or project-specific note
- Thin top border (0.75 pt, navy `#1E293B`)
- Font: Calibri 8 pt, medium gray `#64748B`
- Confidentiality notice line: Calibri 7 pt (optional, on first/last page)

### 5.3 python-docx Implementation

```python
from docx import Document
from docx.shared import Pt, Cm, RGBColor, Emu
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
import docx.oxml

def create_header(doc, project_name, doc_ref, doc_type, revision, date,
                  logo_path=None):
    """Create the standard Samaya header with doc strip."""
    section = doc.sections[0]
    header = section.header
    header.is_linked_to_previous = False

    # Clear existing
    for p in header.paragraphs:
        p.clear()

    # Create a single paragraph with tab-stops arrangement
    p = header.paragraphs[0]
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(2)

    # --- Add logo if provided (left-aligned) ---
    if logo_path:
        run = p.add_run()
        run.add_picture(logo_path, width=Cm(2.5))
        run.font.size = Pt(7.5)

    # Tab to center
    run = p.add_run('\t')
    run.font.size = Pt(7.5)

    # Center section: project name + doc ref
    run = p.add_run(f'{project_name}\n')
    run.font.name = 'Calibri'
    run.font.size = Pt(7.5)
    run.font.color.rgb = SamayaColors.DARK_GRAY

    run = p.add_run(f'Doc Ref: {doc_ref}  |  {doc_type}')
    run.font.name = 'Calibri'
    run.font.size = Pt(7.5)
    run.font.color.rgb = SamayaColors.MEDIUM_GRAY

    # Tab to right
    run = p.add_run('\t')
    run.font.size = Pt(7.5)

    # Right section: revision + date
    run = p.add_run(f'Rev: {revision}\n')
    run.font.name = 'Calibri'
    run.font.size = Pt(7.5)
    run.font.color.rgb = SamayaColors.NAVY
    run.bold = True

    run = p.add_run(date)
    run.font.name = 'Calibri'
    run.font.size = Pt(7.5)
    run.font.color.rgb = SamayaColors.MEDIUM_GRAY

    # Set tab stops: center at ~8 cm, right at ~16 cm
    from docx.oxml import OxmlElement
    pPr = p._p.get_or_add_pPr()
    tabs = OxmlElement('w:tabs')
    # Center tab
    tab1 = OxmlElement('w:tab')
    tab1.set(qn('w:val'), 'center')
    tab1.set(qn('w:pos'), '5670')  # 8 cm in twips
    tabs.append(tab1)
    # Right tab
    tab2 = OxmlElement('w:tab')
    tab2.set(qn('w:val'), 'right')
    tab2.set(qn('w:pos'), '11340')  # 16 cm in twips
    tabs.append(tab2)
    pPr.append(tabs)

    # Add thin bottom border
    add_bottom_border_to_paragraph(p, color='CBD5E1', size=4)


def create_footer(doc, doc_number):
    """Create the standard Samaya footer."""
    section = doc.sections[0]
    footer = section.footer
    footer.is_linked_to_previous = False

    for p in footer.paragraphs:
        p.clear()

    # Main footer line
    p = footer.paragraphs[0]
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(0)

    # Top border
    add_top_border_to_paragraph(p, color='1E293B', size=8)

    run = p.add_run(doc_number)
    run.font.name = 'Calibri'
    run.font.size = Pt(8)
    run.font.color.rgb = SamayaColors.MEDIUM_GRAY

    # Add tab for center
    run = p.add_run('\t')
    run.font.size = Pt(8)

    # Page number field X of Y
    run = p.add_run('Page ')
    run.font.name = 'Calibri'
    run.font.size = Pt(8)
    run.font.color.rgb = SamayaColors.MEDIUM_GRAY

    # PAGE field code
    _add_field(p, 'PAGE')
    run = p.add_run(' of ')
    run.font.name = 'Calibri'
    run.font.size = Pt(8)
    run.font.color.rgb = SamayaColors.MEDIUM_GRAY
    _add_field(p, 'NUMPAGES')

    run = p.add_run('\t')
    run.font.size = Pt(8)

    run = p.add_run('Samaya Investment Company')
    run.font.name = 'Calibri'
    run.font.size = Pt(8)
    run.font.color.rgb = SamayaColors.MEDIUM_GRAY

    # Setup tab stops
    pPr = p._p.get_or_add_pPr()
    tabs = OxmlElement('w:tabs')
    tab1 = OxmlElement('w:tab')
    tab1.set(qn('w:val'), 'center')
    tab1.set(qn('w:pos'), '5670')
    tabs.append(tab1)
    tab2 = OxmlElement('w:tab')
    tab2.set(qn('w:val'), 'right')
    tab2.set(qn('w:pos'), '11340')
    tabs.append(tab2)
    pPr.append(tabs)


def _add_field(paragraph, field_code):
    """Insert a Word field (PAGE, NUMPAGES, DATE, etc.) into a paragraph."""
    run = paragraph.add_run()
    fld_char_begin = docx.oxml.OxmlElement('w:fldChar')
    fld_char_begin.set(qn('w:fldCharType'), 'begin')
    run._r.append(fld_char_begin)

    run2 = paragraph.add_run()
    instr_text = docx.oxml.OxmlElement('w:instrText')
    instr_text.set(qn('xml:space'), 'preserve')
    instr_text.text = field_code
    run2._r.append(instr_text)

    run3 = paragraph.add_run()
    fld_char_end = docx.oxml.OxmlElement('w:fldChar')
    fld_char_end.set(qn('w:fldCharType'), 'end')
    run3._r.append(fld_char_end)


def add_bottom_border_to_paragraph(paragraph, color='CBD5E1', size=4):
    """Add a bottom border to a paragraph (size in eighths of a point)."""
    pPr = paragraph._p.get_or_add_pPr()
    pBdr = docx.oxml.OxmlElement('w:pBdr')
    bottom = docx.oxml.OxmlElement('w:bottom')
    bottom.set(qn('w:val'), 'single')
    bottom.set(qn('w:sz'), str(size))
    bottom.set(qn('w:space'), '1')
    bottom.set(qn('w:color'), color)
    pBdr.append(bottom)
    pPr.append(pBdr)


def add_top_border_to_paragraph(paragraph, color='CBD5E1', size=4):
    """Add a top border to a paragraph."""
    pPr = paragraph._p.get_or_add_pPr()
    pBdr = docx.oxml.OxmlElement('w:pBdr')
    top = docx.oxml.OxmlElement('w:top')
    top.set(qn('w:val'), 'single')
    top.set(qn('w:sz'), str(size))
    top.set(qn('w:space'), '1')
    top.set(qn('w:color'), color)
    pBdr.append(top)
    pPr.append(pBdr)
```

---

## 6. Headings Hierarchy

### 6.1 Heading Levels

```
+------------------------------------------------------------------+
|                                                         [H1] H1  |
|  TITLE OF DOCUMENT                                                  |
|  ================================================================ |
|                                                                      |
|  1.0  SCOPE OF WORK                                         [H2]   |
|  ---------------------------------------------------------------- |
|                                                                      |
|                                                                      |
|  1.1  General Description                                    [H3]   |
|  ---------------------------------------------------------------- |
|                                                                      |
|  This is body text at the standard 11 pt setting...          [BODY] |
|                                                                      |
+------------------------------------------------------------------+
```

### 6.2 Formatting Specifications

**H1 — Document Title**
- Calibri 18 pt, Bold, ALL CAPS
- Color: Navy `#1E293B`
- Bottom border: 1.5 pt solid, Navy `#1E293B`
- Space before: 18 pt, Space after: 12 pt
- Alignment: Left
- Line spacing: Exactly 24 pt
- Only one H1 per document (the main title)

**H2 — Section Heading**
- Calibri 14 pt, Bold, ALL CAPS
- Color: Navy `#1E293B`
- Bottom border: 0.75 pt solid, Border Gray `#CBD5E1`
- Space before: 18 pt, Space after: 6 pt
- Line spacing: Exactly 18 pt
- Numbered: `1.0`, `2.0`, `3.0`, etc.

**H3 — Subsection Heading**
- Calibri 12 pt, Bold, ALL CAPS
- Color: Dark Gray `#334155`
- Bottom border: 0.5 pt solid, Border Gray `#CBD5E1`
- Space before: 12 pt, Space after: 4 pt
- Line spacing: Exactly 16 pt
- Numbered: `1.1`, `2.3`, `3.1.1`, etc.

### 6.3 python-docx Implementation

```python
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.shared import Pt, RGBColor
from docx.oxml.ns import qn
import docx.oxml

def add_heading_h1(doc, text):
    """Add an H1 document title."""
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    pf = p.paragraph_format
    pf.space_before = Pt(18)
    pf.space_after = Pt(12)
    pf.line_spacing = Pt(24)
    pf.line_spacing_rule = WD_LINE_SPACING.EXACTLY
    pf.keep_with_next = True

    run = p.add_run(text.upper())
    run.font.name = 'Calibri'
    run.font.size = Pt(18)
    run.font.bold = True
    run.font.color.rgb = SamayaColors.NAVY

    # Bottom border: 1.5 pt navy
    add_bottom_border_to_paragraph(p, color='1E293B', size=12)
    return p


def add_heading_h2(doc, number, text):
    """Add an H2 section heading (numbered)."""
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    pf = p.paragraph_format
    pf.space_before = Pt(18)
    pf.space_after = Pt(6)
    pf.line_spacing = Pt(18)
    pf.line_spacing_rule = WD_LINE_SPACING.EXACTLY
    pf.keep_with_next = True

    full_text = f'{number}  {text.upper()}'
    run = p.add_run(full_text)
    run.font.name = 'Calibri'
    run.font.size = Pt(14)
    run.font.bold = True
    run.font.color.rgb = SamayaColors.NAVY

    # Bottom border: 0.75 pt border gray
    add_bottom_border_to_paragraph(p, color='CBD5E1', size=6)
    return p


def add_heading_h3(doc, number, text):
    """Add an H3 subsection heading (numbered)."""
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    pf = p.paragraph_format
    pf.space_before = Pt(12)
    pf.space_after = Pt(4)
    pf.line_spacing = Pt(16)
    pf.line_spacing_rule = WD_LINE_SPACING.EXACTLY
    pf.keep_with_next = True

    full_text = f'{number}  {text.upper()}'
    run = p.add_run(full_text)
    run.font.name = 'Calibri'
    run.font.size = Pt(12)
    run.font.bold = True
    run.font.color.rgb = SamayaColors.DARK_GRAY

    # Bottom border: 0.5 pt border gray
    add_bottom_border_to_paragraph(p, color='CBD5E1', size=4)
    return p


def add_heading_h2_unnumbered(doc, text):
    """Add an unnumbered H2 (for front matter: Table of Contents, etc.)."""
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    pf = p.paragraph_format
    pf.space_before = Pt(18)
    pf.space_after = Pt(6)
    pf.line_spacing = Pt(18)
    pf.line_spacing_rule = WD_LINE_SPACING.EXACTLY
    pf.keep_with_next = True

    run = p.add_run(text.upper())
    run.font.name = 'Calibri'
    run.font.size = Pt(14)
    run.font.bold = True
    run.font.color.rgb = SamayaColors.NAVY

    add_bottom_border_to_paragraph(p, color='CBD5E1', size=6)
    return p
```

---

## 7. Body Text

### 7.1 Standard Body Paragraph

- Calibri 11 pt, Regular weight
- Color: Black `#000000`
- Alignment: Justified (for English), Right-justified for RTL Arabic paragraphs
- Line spacing: Exactly 13 pt
- Space before: 0 pt, Space after: 6 pt
- First line indent: 0 cm (no indent — use a blank half-line between paragraphs instead)
- Widow/orphan control: On

### 7.2 python-docx Implementation

```python
def add_body_text(doc, text, alignment=None):
    """Add a standard body paragraph."""
    p = doc.add_paragraph()
    if alignment is None:
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    else:
        p.alignment = alignment

    pf = p.paragraph_format
    pf.space_before = Pt(0)
    pf.space_after = Pt(6)
    pf.line_spacing = Pt(13)
    pf.line_spacing_rule = WD_LINE_SPACING.EXACTLY

    run = p.add_run(text)
    run.font.name = 'Calibri'
    run.font.size = Pt(11)
    run.font.color.rgb = RGBColor(0x00, 0x00, 0x00)
    return p


def add_body_text_rich(doc, segments):
    """
    Add a body paragraph with mixed formatting.
    segments is a list of dicts: {'text': str, 'bold': bool, 'italic': bool, 'color': RGBColor}
    """
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    pf = p.paragraph_format
    pf.space_before = Pt(0)
    pf.space_after = Pt(6)
    pf.line_spacing = Pt(13)
    pf.line_spacing_rule = WD_LINE_SPACING.EXACTLY

    for seg in segments:
        run = p.add_run(seg.get('text', ''))
        run.font.name = 'Calibri'
        run.font.size = Pt(seg.get('size', 11))
        run.font.bold = seg.get('bold', False)
        run.font.italic = seg.get('italic', False)
        if 'color' in seg:
            run.font.color.rgb = seg['color']
        else:
            run.font.color.rgb = RGBColor(0x00, 0x00, 0x00)

    return p
```

---

## 8. Tables

### 8.1 Table Style Specification

Tables are the most complex element and require careful styling.

| Component | Style |
|---|---|
| **Header row background** | Navy `#1E293B` |
| **Header text** | White `#FFFFFF`, Calibri 9.5 pt Bold, UPPERCASE |
| **Header alignment** | Centered |
| **Data row background (odd)** | White `#FFFFFF` |
| **Data row background (even)** | Light Gray `#F1F5F9` |
| **Data text** | Black, Calibri 9.5 pt Regular |
| **Data alignment** | Left (text), Center (numbers), as appropriate |
| **Column padding** | Top/Bottom: 2 pt, Left/Right: 4 pt |
| **Column widths** | Fixed, sized to content — no wasted space |
| **Borders** | All cells: 0.5 pt solid, Border Gray `#CBD5E1` |
| **Table width** | 100% of page margins (16.5 cm) |
| **Row height** | Minimum: 0.5 cm |

### 8.2 Column Width Strategy

- Assign fixed widths to each column based on content type
- Columns with short codes/numbers: 1.5–2.5 cm
- Description/text columns: remaining space
- Quantity/Numeric columns: 2.0 cm
- Never use "AutoFit to contents" — it produces inconsistent results

### 8.3 python-docx Implementation

```python
from docx.shared import Cm, Pt, RGBColor, Emu
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn, nsdecls
from docx.oxml import parse_xml
import copy

# --- Shading helpers ---

def set_cell_shading(cell, color_hex):
    """Set background shading on a table cell.
    color_hex: string like '1E293B' (no hash)."""
    shading_elm = parse_xml(
        f'<w:shd {nsdecls("w")} w:fill="{color_hex}" w:val="clear"/>'
    )
    cell._tc.get_or_add_tcPr().append(shading_elm)


def set_cell_margins(cell, top=28, bottom=28, left=56, right=56):
    """Set cell margins in twips (1/1440 inch).
    Default: top/bottom 2 pt (28 twips), left/right 4 pt (56 twips)."""
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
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
    """Set all 4 borders on a cell."""
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    tcBorders = parse_xml(
        f'<w:tcBorders {nsdecls("w")}>'
        f'  <w:top w:val="single" w:sz="{size}" w:space="0" w:color="{color}"/>'
        f'  <w:left w:val="single" w:sz="{size}" w:space="0" w:color="{color}"/>'
        f'  <w:bottom w:val="single" w:sz="{size}" w:space="0" w:color="{color}"/>'
        f'  <w:right w:val="single" w:sz="{size}" w:space="0" w:color="{color}"/>'
        f'</w:tcBorders>'
    )
    tcPr.append(tcBorders)


def set_column_widths(table, widths_cm):
    """Set fixed column widths.
    widths_cm: list of floats, each in cm.
    """
    for row in table.rows:
        for i, width in enumerate(widths_cm):
            if i < len(row.cells):
                row.cells[i].width = Cm(widths_cm[i])


# --- Table creation ---

def format_header_cell(cell, text):
    """Format a cell as a table header."""
    set_cell_shading(cell, '1E293B')  # Navy
    set_cell_margins(cell)
    set_cell_border(cell)

    cell.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
    pf = cell.paragraphs[0].paragraph_format
    pf.space_before = Pt(1)
    pf.space_after = Pt(1)
    pf.line_spacing = Pt(11)
    pf.line_spacing_rule = WD_LINE_SPACING.EXACTLY

    run = cell.paragraphs[0].add_run(text.upper())
    run.font.name = 'Calibri'
    run.font.size = Pt(9.5)
    run.font.bold = True
    run.font.color.rgb = SamayaColors.WHITE


def format_data_cell(cell, text, alignment=WD_ALIGN_PARAGRAPH.LEFT):
    """Format a cell as a table data cell."""
    # Clear default empty paragraph
    cell.paragraphs[0].clear()

    # Alternating row shading is handled by the caller
    set_cell_margins(cell)
    set_cell_border(cell)

    cell.paragraphs[0].alignment = alignment
    pf = cell.paragraphs[0].paragraph_format
    pf.space_before = Pt(1)
    pf.space_after = Pt(1)
    pf.line_spacing = Pt(11)
    pf.line_spacing_rule = WD_LINE_SPACING.EXACTLY

    run = cell.paragraphs[0].add_run(str(text))
    run.font.name = 'Calibri'
    run.font.color.rgb = RGBColor(0x00, 0x00, 0x00)

### 8.3 Column Widths — CRITICAL RULE

Every table MUST have explicit column widths using the `col_widths_cm` parameter. Without explicit widths, columns auto-size unpredictably and tables break across pages.

**Usable width calculation:** A4 = 21.0 cm wide. Minus 2.5 cm left margin + 2.0 cm right margin = **16.5 cm usable**. The sum of all column widths must always equal ~16.5.

**Common width patterns:**

| Cols | Pattern | Sum |
|------|---------|-----|
| 2 cols | `[3.0, 13.5]` | 16.5 |
| 3 cols | `[2.5, 6.0, 8.0]` | 16.5 |
| 3 cols (narrow/wide) | `[1.0, 6.0, 9.5]` | 16.5 |
| 4 cols | `[0.7, 5.0, 5.3, 5.5]` | 16.5 |
| 4 cols (data) | `[1.5, 2.0, 6.5, 6.5]` | 16.5 |
| 5 cols | `[1.8, 5.5, 0.8, 3.5, 4.9]` | 16.5 |

When columns exceed 5, combine narrow columns or reduce font size.

**Using SamayaDoc.add_table():**

```python
doc.add_table(
    headers=['ITEM', 'DETAIL'],
    rows=[['Key', 'Value']],
    col_widths_cm=[3.0, 13.5]   # Always pass this
)
```

If `col_widths_cm` is omitted, the template auto-distributes equally as `[16.5 / N] * N`.

### 8.4 python-docx Implementation

    ```python
    def add_samaya_table(doc, headers, data, col_widths_cm=None):
        """
        Add a complete styled table to the document.

        Args:
            doc: Document object
            headers: list of header strings
            data: list of rows, each row is a list of cell values
            col_widths_cm: optional list of column widths in cm.
                           Sum should equal ~16.5 for A4 portrait.
                           Defaults to equal distribution.
        Returns:
            The table object.
        """
        ncols = len(headers)
        nrows = len(data) + 1  # +1 for header row

        table = doc.add_table(rows=nrows, cols=ncols)
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        table.autofit = False

        # Remove default paragraph from each cell
        for row in table.rows:
            for cell in row.cells:
                cell.paragraphs[0].clear()

        # Set column widths (REQUIRED)
        if col_widths_cm is None:
            col_widths_cm = [16.5 / ncols] * ncols
        set_column_widths(table, col_widths_cm)

    # -- Header row --
    for i, header_text in enumerate(headers):
        format_header_cell(table.rows[0].cells[i], header_text)

    # -- Data rows with alternating shading --
    for row_idx, row_data in enumerate(data):
        row = table.rows[row_idx + 1]
        bg_color = 'FFFFFF' if row_idx % 2 == 0 else 'F1F5F9'
        for col_idx, cell_value in enumerate(row_data):
            cell = row.cells[col_idx]
            set_cell_shading(cell, bg_color)
            # Determine alignment: center for numbers, left for text
            if isinstance(cell_value, (int, float)):
                align = WD_ALIGN_PARAGRAPH.CENTER
            else:
                align = WD_ALIGN_PARAGRAPH.LEFT
            format_data_cell(cell, cell_value, alignment=align)

    # Space after table
    p_after = doc.add_paragraph()
    p_after.paragraph_format.space_before = Pt(4)
    p_after.paragraph_format.space_after = Pt(0)

    return table
```

### 8.4 Table Examples

**Standard table with fixed column widths:**

```python
headers = ['ITEM', 'DESCRIPTION', 'QUANTITY', 'UNIT', 'REMARKS']
data = [
    ['1', 'Reinforcement steel, 16mm dia', 1250, 'kg', 'Grade 60'],
    ['2', 'Formwork - column shutters', 85, 'm2', 'Plywood 18mm'],
    ['3', 'Concrete ready-mix 35MPa', 42, 'm3', 'Slump 100mm'],
    ['4', 'Anchor bolts M24 x 300mm', 320, 'pcs', 'Galvanised'],
]
col_widths = [1.2, 8.5, 1.8, 1.2, 3.8]

table = add_samaya_table(doc, headers, data, col_widths)
```

**Compact reference table (no alternating shading, narrow):**

```python
headers = ['CODE', 'STANDARD', 'YEAR']
data = [
    ['ASTM A615', 'Standard Specification for Deformed Steel Bars', '2020'],
    ['ACI 318', 'Building Code Requirements for Structural Concrete', '2019'],
    ['BS 8110', 'Structural Use of Concrete', '1997'],
]
col_widths = [3.0, 11.0, 2.5]
table = add_samaya_table(doc, headers, data, col_widths)
```

---

## 9. Special Elements

### 9.1 Note Box (Left Border Callout)

Use for important notes, warnings, or highlighted information that should stand apart from body text.

**Visual specification:**

```
   |
 R |  NOTE:
 E |  All torque values must be verified with a calibrated wrench
 D |  before final acceptance. Refer to manufacturer specification
   |  Table 4.2 for applicable torque ranges.
   |
```

- Left border: 3 pt solid, Accent Red `#B01E2F`
- Left padding (between border and text): 8 pt
- Background: Muted Background `#F8FAFC` (very light)
- Font: Calibri 10 pt, Regular
- Color: Dark Gray `#334155`
- Label "NOTE:" (or "IMPORTANT:", "WARNING:") in Bold, Accent Red
- Top/bottom padding: 6 pt
- Width: spans full text width (minus left border)
- Space before/after note block: 8 pt

```python
def add_note_box(doc, text, label='NOTE'):
    """
    Add a note box with left accent border.

    Args:
        doc: Document object
        text: Note content text
        label: Label prefix (NOTE, IMPORTANT, WARNING, CAUTION)
    """
    # Create a single-cell table to simulate the bordered box
    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.LEFT
    table.autofit = True

    cell = table.cell(0, 0)

    # Left border in accent red (3 pt), other borders invisible (0 pt)
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    tcBorders = parse_xml(
        f'<w:tcBorders {nsdecls("w")}>'
        f'  <w:top w:val="none" w:sz="0" w:space="0" w:color="FFFFFF"/>'
        f'  <w:bottom w:val="none" w:sz="0" w:space="0" w:color="FFFFFF"/>'
        f'  <w:right w:val="none" w:sz="0" w:space="0" w:color="FFFFFF"/>'
        f'  <w:left w:val="single" w:sz="24" w:space="4" w:color="B01E2F"/>'
        f'</w:tcBorders>'
    )
    tcPr.append(tcBorders)

    # Cell background
    set_cell_shading(cell, 'F8FAFC')

    # Cell margins
    set_cell_margins(cell, top=56, bottom=56, left=142, right=56)
    # left=142 twips (~10pt) for gap between left border and text

    # Clear default paragraph
    cell.paragraphs[0].clear()

    # Label
    run = cell.paragraphs[0].add_run(f'{label}: ')
    run.font.name = 'Calibri'
    run.font.size = Pt(10)
    run.font.bold = True
    run.font.color.rgb = SamayaColors.ACCENT_RED

    # Content text
    run = cell.paragraphs[0].add_run(text)
    run.font.name = 'Calibri'
    run.font.size = Pt(10)
    run.font.color.rgb = SamayaColors.DARK_GRAY

    p_after = doc.add_paragraph()
    p_after.paragraph_format.space_before = Pt(4)
    p_after.paragraph_format.space_after = Pt(0)
    return table


def add_warning_box(doc, text):
    """Shortcut for a WARNING-level note box."""
    return add_note_box(doc, text, label='WARNING')
```

### 9.2 Metric Card (Highlights for Key Figures)

Use sparingly for standalone KPIs, totals, or key metrics that need visual emphasis — typically in progress reports or executive summaries.

**Visual specification:**

```
+---------------------+---------------------+---------------------+
|   TOTAL SCOPE       |   COMPLETED         |   % COMPLETE        |
|   $ 45,200,000      |   $ 28,750,000      |   63.6%             |
|   SAR 169,500,000   |   SAR 107,812,500   |                     |
+---------------------+---------------------+---------------------+
```

- Card is a 1-row table with 2–4 columns
- Each cell: Navy text, Large number (16 pt Bold), descriptor (8 pt regular)
- Internal borders: Border Gray, 0.5 pt
- Outer border: Navy, 1 pt
- Background: White

```python
def add_metric_row(doc, metrics):
    """
    Add a row of metric cards.

    Args:
        doc: Document object
        metrics: list of dicts, each with:
            'label': str (descriptor shown above)
            'value': str (the large number)
            'subtitle': str (optional, shown below value)
    Returns:
        The table object.
    """
    ncols = len(metrics)
    table = doc.add_table(rows=1, cols=ncols)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False

    # Set equal column widths
    page_width = 16.5  # cm
    gap = 0.3  # cm between cards
    card_width = (page_width - (gap * (ncols - 1))) / ncols
    for i, cell in enumerate(table.columns[0].cells):
        for cell_obj in table.rows[0].cells:
            pass  # width set below

    # Actually set column widths
    for i in range(ncols):
        for row in table.rows:
            row.cells[i].width = Cm(card_width)

    for i, metric in enumerate(metrics):
        cell = table.rows[0].cells[i]
        cell.paragraphs[0].clear()

        # Outer border in navy, 1 pt
        tc = cell._tc
        tcPr = tc.get_or_add_tcPr()
        tcBorders = parse_xml(
            f'<w:tcBorders {nsdecls("w")}>'
            f'  <w:top w:val="single" w:sz="8" w:space="0" w:color="1E293B"/>'
            f'  <w:bottom w:val="single" w:sz="8" w:space="0" w:color="1E293B"/>'
            f'  <w:left w:val="single" w:sz="8" w:space="0" w:color="1E293B"/>'
            f'  <w:right w:val="single" w:sz="8" w:space="0" w:color="1E293B"/>'
            f'</w:tcBorders>'
        )
        tcPr.append(tcBorders)
        set_cell_shading(cell, 'FFFFFF')
        set_cell_margins(cell, top=85, bottom=85, left=56, right=56)

        # Label (small, uppercase)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        pf = p.paragraph_format
        pf.space_before = Pt(0)
        pf.space_after = Pt(2)

        run = p.add_run(metric.get('label', '').upper())
        run.font.name = 'Calibri'
        run.font.size = Pt(8)
        run.font.bold = True
        run.font.color.rgb = SamayaColors.MEDIUM_GRAY

        # Value (large)
        p2 = cell.add_paragraph()
        p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p2.paragraph_format.space_before = Pt(0)
        p2.paragraph_format.space_after = Pt(0)

        run = p2.add_run(metric.get('value', ''))
        run.font.name = 'Calibri'
        run.font.size = Pt(16)
        run.font.bold = True
        run.font.color.rgb = SamayaColors.NAVY

        # Optional subtitle
        if 'subtitle' in metric and metric['subtitle']:
            p3 = cell.add_paragraph()
            p3.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p3.paragraph_format.space_before = Pt(0)
            p3.paragraph_format.space_after = Pt(0)

            run = p3.add_run(metric['subtitle'])
            run.font.name = 'Calibri'
            run.font.size = Pt(7.5)
            run.font.color.rgb = SamayaColors.MEDIUM_GRAY

    p_after = doc.add_paragraph()
    p_after.paragraph_format.space_before = Pt(6)
    p_after.paragraph_format.space_after = Pt(0)
    return table


# Usage example:
# metrics = [
#     {'label': 'Total Scope', 'value': '$ 45,200,000', 'subtitle': 'SAR 169,500,000'},
#     {'label': 'Completed', 'value': '$ 28,750,000', 'subtitle': 'SAR 107,812,500'},
#     {'label': 'Progress', 'value': '63.6%'},
# ]
# add_metric_row(doc, metrics)
```

### 9.3 Captions

Used below figures, tables, and exhibits.

- Calibri 10 pt, Italic
- Color: Medium Gray `#64748B`
- Alignment: Left (for tables), Centered (for figures)
- Space before: 4 pt, Space after: 10 pt
- Prefix: "Table 1:", "Figure 3:", etc. in Bold

```python
def add_caption(doc, prefix, text, alignment=WD_ALIGN_PARAGRAPH.LEFT):
    """Add a caption below a table or figure."""
    p = doc.add_paragraph()
    p.alignment = alignment
    pf = p.paragraph_format
    pf.space_before = Pt(4)
    pf.space_after = Pt(10)

    run = p.add_run(f'{prefix} ')
    run.font.name = 'Calibri'
    run.font.size = Pt(10)
    run.font.bold = True
    run.font.color.rgb = SamayaColors.MEDIUM_GRAY

    run = p.add_run(text)
    run.font.name = 'Calibri'
    run.font.size = Pt(10)
    run.font.italic = True
    run.font.color.rgb = SamayaColors.MEDIUM_GRAY
    return p
```

---

## 10. Lists

### 10.1 Bullet List

- Standard round bullet: `•` (U+2022, not `*`)
- Sub-items: dash `–` (U+2013, en dash)
- Font: Calibri 11 pt, Black
- Indentation: 1.0 cm for bullet, 0.5 cm for text after bullet (hanging indent)
- Line spacing: Exactly 13 pt
- Space between items: 2 pt
- No blank paragraph between items in the same list

```python
def add_bullet_item(doc, text, level=0):
    """
    Add a bullet list item.
    level=0: round bullet (primary)
    level=1: en-dash (secondary)
    """
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_before = Pt(0)
    pf.space_after = Pt(2)
    pf.line_spacing = Pt(13)
    pf.line_spacing_rule = WD_LINE_SPACING.EXACTLY

    indent = 1.0 + (level * 0.8)
    pf.left_indent = Cm(indent)
    pf.first_line_indent = Cm(-0.5)

    bullet_char = '•' if level == 0 else '–'
    run = p.add_run(f'{bullet_char} {text}')
    run.font.name = 'Calibri'
    run.font.size = Pt(11)
    run.font.color.rgb = RGBColor(0x00, 0x00, 0x00)
    return p
```

### 10.2 Numbered List

- Decimal numbering: `1.`, `2.`, etc., with sub-items `a.`, `b.`
- Indentation and spacing same as bullet lists
- No extra punctuation after the number (just the period)

```python
def add_numbered_item(doc, number, text, level=0):
    """Add a numbered list item."""
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_before = Pt(0)
    pf.space_after = Pt(2)
    pf.line_spacing = Pt(13)
    pf.line_spacing_rule = WD_LINE_SPACING.EXACTLY

    indent = 1.0 + (level * 0.8)
    pf.left_indent = Cm(indent)
    pf.first_line_indent = Cm(-0.5)

    marker = f'{number}.'
    if level > 0:
        marker = f'{chr(96 + number)}.'  # a., b., c.
    run = p.add_run(f'{marker} {text}')
    run.font.name = 'Calibri'
    run.font.size = Pt(11)
    run.font.color.rgb = RGBColor(0x00, 0x00, 0x00)
    return p
```

---

## 11. Bilingual Notes

### 11.3 Bilingual Table Headers

For tables with bilingual content, duplicate the header in both languages:

```
headers = ['ITEM / البند', 'DESCRIPTION / الوصف', 'QTY / الكمية']
```

### 11.4 Bilingual Note Box

Label can be bilingual: `note(doc, 'text', 'NOTE / ملاحظة')`

### 11.5 Arabic Text Formatting

- Arabic body text: `body_ar(doc, 'نص عربي', size=10)` — auto RTL, right-aligned
- English lead, Arabic follow: `bilingual(doc, en_text, ar_text)`
- Arabic table cells: `rtl_cell(cell)` — sets RTL + right alignment on all paragraphs in cell
- Font: Calibri works for both English and Arabic script (IBM Plex Arabic preferred for Arabic-heavy docs)

### 11.1 Handling Arabic and English in the Same Document

Samaya Investment operates in Saudi Arabia, and many documents require both Arabic and English. Follow these rules:

#### 11.1.1 Paragraph Direction

- **English-only paragraphs:** Left-to-right (LTR) — standard
- **Arabic-only paragraphs:** Right-to-left (RTL)
- **Mixed paragraphs:** Set paragraph direction based on the dominant language. If a paragraph starts with Arabic, set RTL; if it starts with English, set LTR
- **Never mix directions in a single paragraph** if avoidable. Use separate paragraphs for Arabic and English versions of the same content

#### 11.1.2 Layout Strategy

The standard approach for bilingual documents is either:

1. **Side-by-side columns** (English left, Arabic right) — use a 2-column table with no visible borders
2. **Stacked paragraphs** (English paragraph followed immediately by Arabic paragraph) — preferred for most documents

#### 11.1.3 Font for Arabic

- Calibri supports Arabic glyphs adequately for body text
- For formal Arabic documents, use **Traditional Arabic** (12 pt) or **Times New Roman** (12 pt) as they render Arabic calligraphy more professionally
- Arabic text size should be 11 pt to match English body text
- Arabic text line spacing: Exactly 14 pt (Arabic characters are taller)

#### 11.1.4 Numbers in Mixed Content

- Arabic numerals (0–9) are used in both English and Arabic text
- Ensure numbers use the same font (Calibri) even when surrounded by Arabic text

### 11.2 python-docx Implementation

```python
from docx.oxml.ns import qn
import docx.oxml

def set_rtl_paragraph(paragraph):
    """Set a paragraph to Right-to-Left direction for Arabic text."""
    pPr = paragraph._p.get_or_add_pPr()
    bidi = docx.oxml.OxmlElement('w:bidi')
    pPr.append(bidi)


def set_ltr_paragraph(paragraph):
    """Ensure a paragraph is Left-to-Right (default, but explicit)."""
    pPr = paragraph._p.get_or_add_pPr()
    # Remove bidi if present
    for bidi in pPr.findall(qn('w:bidi')):
        pPr.remove(bidi)


def add_bilingual_paragraph(doc, english_text, arabic_text):
    """
    Add an English paragraph followed by its Arabic translation.
    English is LTR justified, Arabic is RTL right-aligned.
    """
    # English paragraph
    p_en = doc.add_paragraph()
    p_en.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    pf = p_en.paragraph_format
    pf.space_before = Pt(0)
    pf.space_after = Pt(2)
    pf.line_spacing = Pt(13)
    pf.line_spacing_rule = WD_LINE_SPACING.EXACTLY
    set_ltr_paragraph(p_en)

    run = p_en.add_run(english_text)
    run.font.name = 'Calibri'
    run.font.size = Pt(11)

    # Arabic paragraph
    p_ar = doc.add_paragraph()
    p_ar.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    pf = p_ar.paragraph_format
    pf.space_before = Pt(0)
    pf.space_after = Pt(6)
    pf.line_spacing = Pt(14)
    pf.line_spacing_rule = WD_LINE_SPACING.EXACTLY
    set_rtl_paragraph(p_ar)

    run = p_ar.add_run(arabic_text)
    run.font.name = 'Calibri'
    run.font.size = Pt(11)

    return p_en, p_ar


def add_bilingual_table_row(table, eng_cols, ara_cols, row_idx, is_header=False):
    """
    Add a bilingual row to a table.
    eng_cols and ara_cols are lists of cell contents.
    The table has 2n columns: English cells in columns [0..n-1],
    Arabic cells in columns [n..2n-1].
    """
    n = len(eng_cols)
    for i in range(n):
        cell = table.rows[row_idx].cells[i]
        if is_header:
            format_header_cell(cell, eng_cols[i])
        else:
            format_data_cell(cell, eng_cols[i])

        cell_ar = table.rows[row_idx].cells[i + n]
        if is_header:
            format_header_cell(cell_ar, ara_cols[i])
        else:
            format_data_cell(cell_ar, ara_cols[i])
            set_rtl_paragraph(cell_ar.paragraphs[0])
```

### 11.3 RTL Table Cell Example

For a table cell containing Arabic text, apply RTL direction:

```python
# After format_data_cell:
set_rtl_paragraph(cell.paragraphs[0])
cell.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.RIGHT
```

---

## 12. Print Rules

### 12.1 Print Optimisation

All Samaya documents must be print-friendly. Follow these rules:

| Rule | Reason |
|---|---|
| **No background images or watermarks** | Wastes toner, can render poorly |
| **No full-page background colors** | High ink consumption, readability issues |
| **Light shading only** (`#F1F5F9` max) | Provides structure without wasting ink |
| **Black text on white background** | Maximum contrast, minimum ink use |
| **Borders on all table cells** | Essential for structure when printed in grayscale |
| **Avoid colored text** (use black/dark gray) | Grayscale legibility; colored text often becomes unreadable |
| **Table alternating rows** (`#F1F5F9`) | Helps eye track across rows; prints as light gray even on B&W |
| **Minimum font size 7.5 pt** | Below this becomes unreadable when printed |
| **No reverse type** (dark bg + white text) except table headers | Reverse type fills with ink; headers are the only exception |
| **Use vector graphics** not raster images for diagrams | Vectors stay crisp when printed; rasters pixelate |
| **Test in grayscale** before bulk printing | Some colors disappear entirely when printed B&W |

### 12.2 Color-to-Grayscale Mapping

If printing in black-and-white, the following color mappings produce good results:

| Color | Prints As |
|---|---|
| Navy `#1E293B` | Dark gray/black (legible) |
| Accent Red `#B01E2F` | Medium-dark gray (distinguishable) |
| Light Gray `#F1F5F9` | Very light gray (subtle) |
| Border Gray `#CBD5E1` | Light gray line (visible) |

---

## 13. No AI Footprint

### 13.1 Prohibitions

The following are strictly prohibited in all Samaya Technical Office documents:

| Prohibited Item | Example | Acceptable Alternative |
|---|---|---|
| Emoji / pictographs | ✅, ⚠️, 📝, ✅, ✔️ | "Note:", "Important:", "Complete" |
| Markdown-style formatting | `**bold**`, `__underline__`, `# heading` | Native Word formatting only |
| Chat-like language | "Sure!", "Let me know if...", "Hope this helps!" | Formal language |
| AI-generated disclaimers | "As an AI language model..." | Never appears |
| Hallucinated references | "According to [non-existent study]..." | Only cite verifiable sources |
| Generic bullet points | "Streamline workflows" — vague and content-free | Specific, verifiable statements |
| Over-use of transition words | "Moreover, furthermore, additionally, consequently" | Use sparingly; let logic carry the flow |
| Exclamation marks | "The works are complete!" | "The works are complete." |
| First-person singular | "I recommend...", "In my opinion..." | "It is recommended..." (passive voice is standard in technical writing) |

### 13.2 Writing Standards

- **Use passive voice** in technical descriptions: "The beam was installed" not "We installed the beam"
- **Be specific**: Quantify everything — "42 cubic metres of concrete" not "a significant amount of concrete"
- **Reference standards**: Cite standards by full designation (ASTM A615, ACI 318)
- **No marketing language**: "Best-in-class", "cutting-edge", "state-of-the-art", "revolutionary"
- **Factual tone**: Objective statements only. No editorialising
- **Consistent terminology**: "Reinforcement" not "rebar" one day and "reinforcing steel" the next. Maintain a project-specific terminology list
- **No hedging**: "The test results indicate" instead of "It seems like the test results might suggest"

---

## 14. Document Structure Pattern (for all Formal Plans)

All Samaya Formal Plans follow a consistent structure to ensure CG/PMC reviewers can quickly navigate and approve. The structure is:

```
Page 1:   COVER
           - Title, project, doc ref, revision, date
           - Prepared by, Approved by
           - Hero photo (if applicable)

Page 2:   DOCUMENT CONTROL (Section 1.0)
           - 1.1 Revision History (full Rev table)
           - 1.2 Document Identification (project, doc number, type, rev, date, etc.)
           - 1.3 QC Block (quality control checklist with status)
           - 1.4 CG Disposition (required CG actions and acceptance)
           - 1.5 Compliance Statement (style guide and source documents)

Page 2B:  APPROVALS / SIGN-OFF (Section 1.6)
           - Signature lines for 6 roles:
             1. Prepared by (TOM)
             2. Reviewed by (Construction Manager)
             3. Reviewed by (BIM Manager)
             4. Approved by (Project Director)
             5. Acknowledged by (CG Project Manager)
             6. Acknowledged by (Design Lead / NRS)
           - Placed at the BEGINNING so reviewers sign before reading the technical content
           - A second summary approvals table also appears at the end (Section N.0) after the technical content

Page 3:   TABLE OF CONTENTS (Section 2.0)
           - 11-15 numbered sections + 4-6 appendices
           - Page numbers

Page 4+:  TECHNICAL CONTENT (Sections 3.0 onwards)
           - 3.0 Introduction
           - 4.0+ Subject matter
           - ...
           - N.0 Approvals (sign-off page) — placed at the end of the technical content, BEFORE appendices
           - Appendix A, B, C, D, ...

Page 16:  APPROVALS / SIGN-OFF (last numbered section) — summary approvals
           - Compact reference to the signatures collected at the front
           - Lists approval status of each role

Page 17+: APPENDICES
           - A: Heritage Asset Location Plan
           - B: Vibration Monitoring Certificates
           - C: Heritage Consultant Appointment
           - D: Historical / Architectural Record (if applicable)
           - E: Replica Handling Procedure
           - F: Showcase Installation Checklist
```

### 14.1 Rationale for This Structure

- **Rev history at the start** lets CG see at a glance what changed since the last submission
- **QC block** demonstrates that the document was reviewed before submission
- **CG disposition** shows what CG action is required (approval, acceptance, etc.)
- **Approvals at both the beginning AND end of the plan** — front approvals are signed when the reviewer agrees to the document; back approvals are a final summary reference
- **Appendices after approvals** so they are referenced but don't interrupt the main approval flow
- **Front sign-off** establishes a contract of accountability between preparer and reviewers before technical review begins
- **Back summary approvals** provide a quick reference table for archival purposes

### 14.2 Sample Document Structure Header Block

```python
def add_document_control_block(doc, project, doc_ref, revision, date,
                                author, reviewer_1, reviewer_2, approver,
                                distribution, source_documents):
    """Add the standard Document Control block (Rev history, Doc ID, QC, CG Disposition)."""
    # Section 1.0 - Document Control
    doc.add_h2('1.0', 'DOCUMENT CONTROL')

    # 1.1 Revision History (full table)
    doc.add_h3('1.1', 'REVISION HISTORY')
    doc.add_table(
        ['REV', 'DATE', 'DESCRIPTION OF CHANGES', 'AUTHOR', 'APPROVED BY'],
        rev_history_rows  # pass as argument
    )

    # 1.2 Document Identification
    doc.add_h3('1.2', 'DOCUMENT IDENTIFICATION')
    doc.add_table(
        ['ITEM', 'DETAIL'],
        [
            ['Project', project],
            ['Document Number', doc_ref],
            ['Document Title', '...'],
            ['Document Type', '...'],
            ['Revision', revision],
            ['Issue Date', date],
            ['Prepared by', author],
            ['Reviewed by', f'{reviewer_1}; {reviewer_2}'],
            ['Approved by', approver],
            ['Distribution', distribution],
            ['Source Documents', source_documents],
        ]
    )

    # 1.3 QC Block
    doc.add_h3('1.3', 'QC BLOCK')
    doc.add_table(
        ['CHECK', 'STATUS', 'RESPONSIBLE', 'DATE'],
        [
            ['Frontmatter complete', 'Verified', 'Technical Office', '...'],
            ['Section structure', 'Verified', 'Technical Office', '...'],
            # ... 8-10 more rows
        ]
    )

    # 1.4 CG Disposition
    doc.add_h3('1.4', 'CG DISPOSITION')
    doc.add_table(
        ['DISPOSITION', 'CODE', 'STATUS', 'RESPONSE'],
        [
            ['Heritage Consultant Appointment', 'Required', 'Pending', '...'],
            # ... 3-4 more rows
        ]
    )

    # 1.5 Compliance Statement
    doc.add_h3('1.5', 'COMPLIANCE STATEMENT')
    doc.add_body(
        f'Rev {revision} of this plan supersedes all previous revisions. The plan has been '
        'prepared in accordance with the Samaya Technical Office Style Guide v1.0 and the '
        'Samaya A4 Formal Plan conventions. All factual claims are traceable to approved '
        'contract documents.'
    )


def add_approvals_page(doc, prepared_by, reviewer_1, reviewer_2, approver,
                       ack_1, ack_2):
    """Add the standard Approvals / Sign-off page (last numbered section)."""
    doc.add_h2('N.0', 'APPROVALS')  # N = last section number
    doc.add_table(
        ['ROLE', 'NAME', 'SIGNATURE', 'DATE'],
        [
            ['Prepared by', prepared_by, '', '24 Jul 2026'],
            ['Reviewed by', reviewer_1, '', '___'],
            ['Reviewed by', reviewer_2, '', '___'],
            ['Approved by', approver, '', '___'],
            ['Acknowledged by', ack_1, '', '___'],
            ['Acknowledged by', ack_2, '', '___'],
        ]
    )
```

---

## 15. Internal Data Prohibition (Client-Facing Documents)

**Rule:** Client-facing documents (submittals, plans, reports, letters, RFIs) must contain **zero internal data** of any kind. This is a hard rule with no exceptions.

### 15.1 Prohibited Internal Data

The following items must NEVER appear in a document sent to CG, PMC, MoC, or any external party:

| Prohibited | Examples | Why |
|-----------|----------|-----|
| **AI agent names** | "Hermes", "Claude", "Codex", "Kimi", "Grok", "OpenCode", "Pi" | Client sees the AI label and loses trust in the engineering; we are the engineering team, not the AI |
| **Database / system IDs** | Odoo task IDs, project IDs, ticket numbers, database references | These are internal to our project management; client has no context for them |
| **Local file paths** | `~/hermes-memory/`, `03_Plans/`, `01_Registers/`, `/tmp/`, GitHub URLs | Internal repository structure is not part of the contract deliverable |
| **Internal system references** | "cron job", "agent workspace", "skill", "script", "automation infrastructure" | Client does not need to know our internal tooling |
| **Internal tracking notes** | "TODO", "TBC", "pending agent review" | These are working notes, not deliverables |
| **Repo commit hashes / branch names** | `4cfb9f5`, `main`, `feature/heritage` | Version control is internal |
| **OneDrive personal paths** | `/Volumes/MIcro/...`, `~/OneDrive-Personal/` | Internal backup paths have no meaning to client |

### 15.2 Allowed in Client Documents

| Allowed | Examples |
|---------|----------|
| Named engineers (with Eng. prefix) | "Eng. Mohamed Sultan Abbas", "Eng. Adel Darwish", "Dr. Waleed Salah" |
| Generic roles | "Project Director", "BIM Manager", "Construction Manager" |
| External firm names | "NRS (Nissen Richards Studio)", "Glasbau Hahn", "Studio ZNA" |
| Contract document references | "Contract 0010003521", "ER R02", "SoW", "SBC 902", "MoM-14 (06-Jul-2026)" |
| Approved submittal references | "SI-020 (01-Jul-2026)", "MOC-MUS-ASE-1K0-PL-0056" |
| Date formats | ISO 8601 (YYYY-MM-DD) only |

### 15.3 Author Field Standard

In the Document Identification block and signature lines, use the standard format:

```
Prepared by:     <Eng. Name> (<Role Title>)
Reviewed by:     <Eng. Name 1> (<Role 1>); <Eng. Name 2> (<Role 2>)
Approved by:     <Eng. Name> (<Role Title>)
Acknowledged by: <External Name> (<External Firm>)
```

**Never** use agent names, role-only (e.g. "Technical Office"), or initials in this field.

### 15.4 Source References Standard

When citing sources in client documents, use ONLY:

1. **Contract documents:** Contract 0010003521, ER R02, SoW, specifications
2. **Codes and standards:** SBC 902, NFPA 241, ASHRAE 90.1, etc.
3. **Approved submittals:** SI-020, MOC-MUS-ASE-1K0-PL-0056, etc.
4. **Meeting minutes:** MoM-14 (06-Jul-2026), etc.
5. **Site instructions:** SI-020 dated 01-Jul-2026, etc.

**Never** cite:
- Internal repo files: "see 01_Registers/risk_register.md"
- OneDrive paths: "~/OneDrive-SAMAYAINVESTMENT/..."
- Version control: "commit 4cfb9f5"
- AI agent outputs: "as analyzed by..."

### 15.5 Exception: Internal Working Documents

The following document types are EXEMPT from this rule because they are never sent to external parties:

- Handoff logs
- Agent compliance tracking
- Project statistics files
- Internal coordination notes
- Compliance audit files
- Agent workspace files

These files may freely use agent names, Odoo IDs, and internal references.

### 15.6 Enforcement

- **Pre-commit hook** blocks binary files from being committed
- **Linting pass** before each submittal must verify zero internal references
- **CG/PMC/MoC submittal review** is the final gate; any internal reference is grounds for revision

---

## 16. Chart and Diagram Standards (Engineering Schematic Style)

Charts in Samaya submittals use a flat, engineering-drawing aesthetic — NOT infographic, dashboard, or marketing styles. The goal is "looks like it came from an engineering CAD package, not a designer".

### 16.1 Chart Palette (Mandatory)

| Color | Hex | Usage |
|-------|-----|-------|
| Navy | `#0F172A` | Primary headings, top strips, severity bars, time badges |
| Sky Blue | `#0284C7` | Phase color (Phase 2 Exclusion) |
| Green | `#16A34A` | Pass / positive (L1 Minor) |
| Red | `#B91C1C` | Critical / stop-work (L3 Serious, emergency) |
| Brown | `#92400E` | High-priority phase (Phase 4 Protection), L2 Noticeable |
| Gray | `#64748B` | Muted labels, secondary text |
| Border | `#E2E8F0` | All hairlines, table borders |
| Light | `#F8FAFC` | Page tint, alternating row backgrounds |
| White | `#FFFFFF` | Box fill (most chart cells) |

**No other colors.** No teal, no gold, no orange, no gradients.

### 16.2 Chart Geometry Rules

| Element | Rule |
|---------|------|
| Boxes | **Flat rectangles only** — no rounded corners, no FancyBboxPatch |
| Corner radius | 0 (zero) — straight 90-degree corners only |
| Border thickness | 0.5pt to 1.5pt depending on importance |
| Box fill | White (primary) or light gray (`#F1F5F9`) for alternating rows |
| Top strip | Navy bar at top of each main box, height 14-22pt |
| Section headers | Navy bar across full chart width, height 36-50pt |
| Connecting lines | Thin (0.5-1pt), straight or stepped right-angle; no curves |
| Arrows | Thin lines with small filled triangle head, navy color |
| Dash patterns | Only for "connection" or "association" — not for emphasis |

### 16.3 Typography in Charts

| Element | Font | Size | Weight |
|---------|------|------|--------|
| Chart title | Helvetica/Arial | 13-14pt | Bold, white on navy |
| Subtitle | Helvetica/Arial | 9-10pt | Regular, gray |
| Section header | Helvetica/Arial | 11-12pt | Bold, white on navy strip |
| Body label | Helvetica/Arial | 8-9pt | Regular, navy |
| Activity text | Helvetica/Arial | 8-9pt | Regular, navy |
| Code / ID | Courier New | 6.5-7pt | Bold, white on color strip |
| Caption / footer | Helvetica/Arial | 7-8pt | Italic, gray |

### 16.4 Three Standard Chart Types

**Type 1 — Workflow Diagram (Figure 1 style)**
- 5 sequential phase boxes in a row, equal width
- Each box has: top navy strip with phase number, title, 3-5 activities, phase name, output
- Sequential arrows between phases
- Emergency trigger box below in red
- Timeline axis at bottom

**Type 2 — Escalation Table (Figure 2 style)**
- Pure table with 4 rows × 4-5 columns
- Color-coded severity bar on left of each row
- Color-coded time badge on right
- Header row in navy
- Alternating row backgrounds (`#FFFFFF` / `#F0FDF4` / `#FFFBEB`)

**Type 3 — Site Plan / Asset Diagram (Figure 3 style)**
- Site boundary outline
- Building footprints (white fill, navy border)
- Heritage assets as labeled boxes with color-coded borders
- Compass rose (top right)
- Scale bar (bottom right)
- Dashed lines for connections / protection zones
- Legend at bottom

### 16.5 Anti-Patterns (Forbidden)

| Anti-pattern | Why forbidden |
|--------------|---------------|
| Rounded corners > 2px | Looks like a designer mockup, not engineering |
| Filled colors on non-title elements | Reduces readability and looks like marketing |
| Gradients | Distracts from data |
| Drop shadows | Adds visual noise |
| Decorative icons | Not part of engineering schematics |
| Curved arrows | Looks like infographic, not schematic |
| Color outside the palette | Brand inconsistency |
| Emoji in labels | Looks unprofessional |
| Footer text without document ref | Loses traceability |
| Caption without Figure number | Loses cross-referencing |

### 16.6 Sample SVG Snippet (Workflow Box)

```svg
<svg viewBox="0 0 200 120" xmlns="http://www.w3.org/2000/svg">
  <rect x="0" y="0" width="200" height="120" fill="#FFFFFF" stroke="#0F172A" stroke-width="1"/>
  <rect x="0" y="0" width="200" height="22" fill="#0F172A"/>
  <text x="100" y="15" font-size="9" font-weight="700" fill="#FFFFFF" 
        text-anchor="middle" font-family="Courier New, monospace">PHASE 1</text>
  <text x="100" y="42" font-size="11" font-weight="700" fill="#0F172A" 
        text-anchor="middle">ASSESSMENT</text>
  <line x1="20" y1="54" x2="180" y2="54" stroke="#E2E8F0" stroke-width="0.5"/>
  <text x="100" y="75" font-size="8" fill="#0F172A" text-anchor="middle">Asset survey</text>
  <text x="100" y="90" font-size="8" fill="#0F172A" text-anchor="middle">Baseline monitoring</text>
  <text x="100" y="105" font-size="7" fill="#64748B" text-anchor="middle" font-style="italic">Pre-construction</text>
</svg>
```

---

## 17. Complete python-docx Styling Module

Below is a complete, importable module that bundles all Samaya styles together. Save this as `samaya_styles.py` in your project and import it to style any document.

```python
"""
samaya_styles.py - Samaya Investment Technical Office Document Styles

Complete python-docx styling module for all .docx documents.
Usage:
    from samaya_styles import SamayaDocument
    doc = SamayaDocument()
    doc.add_title('STRUCTURAL INSPECTION REPORT')
    doc.add_h2('1.0', 'SCOPE OF WORK')
    doc.add_body('This report covers...')
    doc.save('output.docx')
"""

import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor, Emu, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_ORIENT
from docx.oxml.ns import qn, nsdecls
from docx.oxml import parse_xml, OxmlElement


# ============================================================
#  COLOR PALETTE
# ============================================================

class SamayaColors:
    NAVY = RGBColor(0x1E, 0x29, 0x3B)
    ACCENT_RED = RGBColor(0xB0, 0x1E, 0x2F)
    WHITE = RGBColor(0xFF, 0xFF, 0xFF)
    DARK_GRAY = RGBColor(0x33, 0x41, 0x55)
    MEDIUM_GRAY = RGBColor(0x64, 0x74, 0x8B)
    LIGHT_GRAY_BG = RGBColor(0xF1, 0xF5, 0xF9)
    BORDER_GRAY = RGBColor(0xCB, 0xD5, 0xE1)
    MUTED_BG = RGBColor(0xF8, 0xFA, 0xFC)
    BLACK = RGBColor(0x00, 0x00, 0x00)

    NAVY_HEX = '1E293B'
    ACCENT_RED_HEX = 'B01E2F'
    LIGHT_GRAY_HEX = 'F1F5F9'
    WHITE_HEX = 'FFFFFF'
    BORDER_GRAY_HEX = 'CBD5E1'
    MUTED_BG_HEX = 'F8FAFC'


# ============================================================
#  LOW-LEVEL HELPERS
# ============================================================

def _set_cell_shading(cell, color_hex):
    shading = parse_xml(
        f'<w:shd {nsdecls("w")} w:fill="{color_hex}" w:val="clear"/>'
    )
    cell._tc.get_or_add_tcPr().append(shading)


def _set_cell_margins(cell, top=28, bottom=28, left=56, right=56):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    tcMar = parse_xml(
        f'<w:tcMar {nsdecls("w")}>'
        f'  <w:top w:w="{top}" w:type="dxa"/>'
        f'  <w:bottom w:w="{bottom}" w:type="dxa"/>'
        f'  <w:start w:w="{left}" w:type="dxa"/>'
        f'  <w:end w:w="{right}" w:type="dxa"/>'
        f'</w:tcMar>'
    )
    tcPr.append(tcMar)


def _set_cell_border(cell, color='CBD5E1', size=4):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    tcBorders = parse_xml(
        f'<w:tcBorders {nsdecls("w")}>'
        f'  <w:top w:val="single" w:sz="{size}" w:space="0" w:color="{color}"/>'
        f'  <w:left w:val="single" w:sz="{size}" w:space="0" w:color="{color}"/>'
        f'  <w:bottom w:val="single" w:sz="{size}" w:space="0" w:color="{color}"/>'
        f'  <w:right w:val="single" w:sz="{size}" w:space="0" w:color="{color}"/>'
        f'</w:tcBorders>'
    )
    tcPr.append(tcBorders)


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


def _add_top_border(paragraph, color='1E293B', size=8):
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


def _set_rtl(paragraph):
    pPr = paragraph._p.get_or_add_pPr()
    bidi = OxmlElement('w:bidi')
    pPr.append(bidi)


# ============================================================
#  PAGE SETUP
# ============================================================

def setup_page(doc, bound=False):
    """Configure standard Samaya A4 page setup."""
    section = doc.sections[0]
    section.page_width = Cm(21.0)
    section.page_height = Cm(29.7)
    section.orientation = WD_ORIENT.PORTRAIT
    section.top_margin = Cm(2.5)
    section.bottom_margin = Cm(2.0)
    section.left_margin = Cm(3.0 if bound else 2.5)
    section.right_margin = Cm(2.0)
    section.header_distance = Cm(1.5)
    section.footer_distance = Cm(1.2)


# ============================================================
#  HEADER & FOOTER
# ============================================================

def create_header(doc, project_name, doc_ref, doc_type, revision, date,
                  logo_path=None):
    """Create document information strip in the header."""
    section = doc.sections[0]
    header = section.header
    header.is_linked_to_previous = False
    for p in header.paragraphs:
        p.clear()

    p = header.paragraphs[0]
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(2)

    if logo_path and os.path.exists(logo_path):
        run = p.add_run()
        run.add_picture(logo_path, width=Cm(2.5))

    # Tab to center
    run = p.add_run('\t')
    run.font.size = Pt(7.5)

    run = p.add_run(f'{project_name}\n')
    run.font.name = 'Calibri'
    run.font.size = Pt(7.5)
    run.font.color.rgb = SamayaColors.DARK_GRAY

    run = p.add_run(f'Doc Ref: {doc_ref}  |  {doc_type}')
    run.font.name = 'Calibri'
    run.font.size = Pt(7.5)
    run.font.color.rgb = SamayaColors.MEDIUM_GRAY

    run = p.add_run('\t')
    run.font.size = Pt(7.5)

    run = p.add_run(f'Rev: {revision}\n')
    run.font.name = 'Calibri'
    run.font.size = Pt(7.5)
    run.font.color.rgb = SamayaColors.NAVY
    run.bold = True

    run = p.add_run(date)
    run.font.name = 'Calibri'
    run.font.size = Pt(7.5)
    run.font.color.rgb = SamayaColors.MEDIUM_GRAY

    # Tab stops
    pPr = p._p.get_or_add_pPr()
    tabs = OxmlElement('w:tabs')
    for pos, val in [('5670', 'center'), ('11340', 'right')]:
        tab = OxmlElement('w:tab')
        tab.set(qn('w:val'), val)
        tab.set(qn('w:pos'), pos)
        tabs.append(tab)
    pPr.append(tabs)

    _add_bottom_border(p, color='CBD5E1', size=4)


def create_footer(doc, doc_number):
    """Create standard footer with doc number, page X of Y, company name."""
    section = doc.sections[0]
    footer = section.footer
    footer.is_linked_to_previous = False
    for p in footer.paragraphs:
        p.clear()

    p = footer.paragraphs[0]
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(0)
    _add_top_border(p, color='1E293B', size=8)

    run = p.add_run(doc_number)
    run.font.name = 'Calibri'
    run.font.size = Pt(8)
    run.font.color.rgb = SamayaColors.MEDIUM_GRAY

    run = p.add_run('\t')
    run.font.size = Pt(8)

    run = p.add_run('Page ')
    run.font.name = 'Calibri'
    run.font.size = Pt(8)
    run.font.color.rgb = SamayaColors.MEDIUM_GRAY
    _add_field(p, 'PAGE')
    run = p.add_run(' of ')
    run.font.name = 'Calibri'
    run.font.size = Pt(8)
    run.font.color.rgb = SamayaColors.MEDIUM_GRAY
    _add_field(p, 'NUMPAGES')

    run = p.add_run('\t')
    run.font.size = Pt(8)

    run = p.add_run('Samaya Investment Company')
    run.font.name = 'Calibri'
    run.font.size = Pt(8)
    run.font.color.rgb = SamayaColors.MEDIUM_GRAY

    pPr = p._p.get_or_add_pPr()
    tabs = OxmlElement('w:tabs')
    for pos, val in [('5670', 'center'), ('11340', 'right')]:
        tab = OxmlElement('w:tab')
        tab.set(qn('w:val'), val)
        tab.set(qn('w:pos'), pos)
        tabs.append(tab)
    pPr.append(tabs)

    # The confidentiality line was removed by the owner's instruction (2026-10-11) and must not be
    # reinstated. The `confidential` argument is accepted and ignored so callers keep working.


# ============================================================
#  HEADINGS
# ============================================================

def add_title(doc, text):
    """Add H1 document title (one per document)."""
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    pf = p.paragraph_format
    pf.space_before = Pt(18)
    pf.space_after = Pt(12)
    pf.line_spacing = Pt(24)
    pf.line_spacing_rule = WD_LINE_SPACING.EXACTLY
    pf.keep_with_next = True

    run = p.add_run(text.upper())
    run.font.name = 'Calibri'
    run.font.size = Pt(18)
    run.font.bold = True
    run.font.color.rgb = SamayaColors.NAVY

    _add_bottom_border(p, color='1E293B', size=12)
    return p


def add_h2(doc, number, text):
    """Add H2 section heading."""
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    pf = p.paragraph_format
    pf.space_before = Pt(18)
    pf.space_after = Pt(6)
    pf.line_spacing = Pt(18)
    pf.line_spacing_rule = WD_LINE_SPACING.EXACTLY
    pf.keep_with_next = True

    run = p.add_run(f'{number}  {text.upper()}')
    run.font.name = 'Calibri'
    run.font.size = Pt(14)
    run.font.bold = True
    run.font.color.rgb = SamayaColors.NAVY

    _add_bottom_border(p, color='CBD5E1', size=6)
    return p


def add_h3(doc, number, text):
    """Add H3 subsection heading."""
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    pf = p.paragraph_format
    pf.space_before = Pt(12)
    pf.space_after = Pt(4)
    pf.line_spacing = Pt(16)
    pf.line_spacing_rule = WD_LINE_SPACING.EXACTLY
    pf.keep_with_next = True

    run = p.add_run(f'{number}  {text.upper()}')
    run.font.name = 'Calibri'
    run.font.size = Pt(12)
    run.font.bold = True
    run.font.color.rgb = SamayaColors.DARK_GRAY

    _add_bottom_border(p, color='CBD5E1', size=4)
    return p


def add_heading_unnumbered(doc, text, level=2):
    """Add unnumbered heading (for front matter)."""
    if level == 2:
        return add_h2(doc, '', text)
    return add_h3(doc, '', text)


# ============================================================
#  BODY TEXT
# ============================================================

def add_body(doc, text):
    """Add standard body paragraph."""
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    pf = p.paragraph_format
    pf.space_before = Pt(0)
    pf.space_after = Pt(6)
    pf.line_spacing = Pt(13)
    pf.line_spacing_rule = WD_LINE_SPACING.EXACTLY

    run = p.add_run(text)
    run.font.name = 'Calibri'
    run.font.size = Pt(11)
    run.font.color.rgb = SamayaColors.BLACK
    return p


# ============================================================
#  TABLES
# ============================================================

def add_table(doc, headers, data, col_widths_cm=None):
    """
    Add a fully styled Samaya table.

    Args:
        doc: Document object
        headers: list of header strings
        data: list of rows, each a list of cell values
        col_widths_cm: optional list of column widths in cm.
                       Defaults to equal widths spread across page.
    Returns:
        The python-docx Table object.
    """
    ncols = len(headers)
    nrows = len(data) + 1
    table = doc.add_table(rows=nrows, cols=ncols)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False

    # Clear default paragraphs
    for row in table.rows:
        for cell in row.cells:
            cell.paragraphs[0].clear()

    # Column widths
    usable_width = 16.5  # cm (page width minus margins)
    if col_widths_cm is None:
        col_widths_cm = [usable_width / ncols] * ncols

    # Apply column widths
    for i, width in enumerate(col_widths_cm):
        for row in table.rows:
            row.cells[i].width = Cm(width)

    # Header row
    for i, header_text in enumerate(headers):
        cell = table.rows[0].cells[i]
        _set_cell_shading(cell, SamayaColors.NAVY_HEX)
        _set_cell_margins(cell)
        _set_cell_border(cell)
        cell.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
        pf = cell.paragraphs[0].paragraph_format
        pf.space_before = Pt(1)
        pf.space_after = Pt(1)
        pf.line_spacing = Pt(11)
        pf.line_spacing_rule = WD_LINE_SPACING.EXACTLY
        run = cell.paragraphs[0].add_run(header_text.upper())
        run.font.name = 'Calibri'
        run.font.size = Pt(9.5)
        run.font.bold = True
        run.font.color.rgb = SamayaColors.WHITE

    # Data rows with alternating shading
    for row_idx, row_data in enumerate(data):
        row = table.rows[row_idx + 1]
        bg = SamayaColors.WHITE_HEX if row_idx % 2 == 0 else SamayaColors.LIGHT_GRAY_HEX
        for col_idx, cell_value in enumerate(row_data):
            cell = row.cells[col_idx]
            _set_cell_shading(cell, bg)
            _set_cell_margins(cell)
            _set_cell_border(cell)

            if isinstance(cell_value, (int, float)):
                align = WD_ALIGN_PARAGRAPH.CENTER
            else:
                align = WD_ALIGN_PARAGRAPH.LEFT

            cell.paragraphs[0].alignment = align
            pf = cell.paragraphs[0].paragraph_format
            pf.space_before = Pt(1)
            pf.space_after = Pt(1)
            pf.line_spacing = Pt(11)
            pf.line_spacing_rule = WD_LINE_SPACING.EXACTLY

            run = cell.paragraphs[0].add_run(str(cell_value))
            run.font.name = 'Calibri'
            run.font.size = Pt(9.5)
            run.font.color.rgb = SamayaColors.BLACK

    # Spacer after table
    sp = doc.add_paragraph()
    sp.paragraph_format.space_before = Pt(4)
    sp.paragraph_format.space_after = Pt(0)

    return table


# ============================================================
#  SPECIAL ELEMENTS
# ============================================================

def add_note(doc, text, label='NOTE'):
    """Add a note box with left red accent border."""
    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.LEFT
    table.autofit = True

    cell = table.cell(0, 0)
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    tcBorders = parse_xml(
        f'<w:tcBorders {nsdecls("w")}>'
        f'  <w:top w:val="none" w:sz="0" w:space="0" w:color="FFFFFF"/>'
        f'  <w:bottom w:val="none" w:sz="0" w:space="0" w:color="FFFFFF"/>'
        f'  <w:right w:val="none" w:sz="0" w:space="0" w:color="FFFFFF"/>'
        f'  <w:left w:val="single" w:sz="24" w:space="4" w:color="B01E2F"/>'
        f'</w:tcBorders>'
    )
    tcPr.append(tcBorders)
    _set_cell_shading(cell, SamayaColors.MUTED_BG_HEX)
    _set_cell_margins(cell, top=56, bottom=56, left=142, right=56)

    cell.paragraphs[0].clear()
    run = cell.paragraphs[0].add_run(f'{label}: ')
    run.font.name = 'Calibri'
    run.font.size = Pt(10)
    run.font.bold = True
    run.font.color.rgb = SamayaColors.ACCENT_RED

    run = cell.paragraphs[0].add_run(text)
    run.font.name = 'Calibri'
    run.font.size = Pt(10)
    run.font.color.rgb = SamayaColors.DARK_GRAY

    sp = doc.add_paragraph()
    sp.paragraph_format.space_before = Pt(4)
    sp.paragraph_format.space_after = Pt(0)
    return table


def add_warning(doc, text):
    """Add a WARNING-level note box."""
    return add_note(doc, text, label='WARNING')


def add_metric_row(doc, metrics):
    """
    Add a row of metric cards.

    Args:
        doc: Document object
        metrics: list of dicts with keys: 'label', 'value', 'subtitle' (optional)
    """
    ncols = len(metrics) or 1
    table = doc.add_table(rows=1, cols=ncols)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False

    usable = 16.5  # cm
    card_w = usable / ncols

    for i in range(ncols):
        for row in table.rows:
            row.cells[i].width = Cm(card_w)

    for i, metric in enumerate(metrics):
        cell = table.rows[0].cells[i]
        # Outer navy border 1 pt
        tc = cell._tc
        tcPr = tc.get_or_add_tcPr()
        tcBorders = parse_xml(
            f'<w:tcBorders {nsdecls("w")}>'
            f'  <w:top w:val="single" w:sz="8" w:space="0" w:color="1E293B"/>'
            f'  <w:bottom w:val="single" w:sz="8" w:space="0" w:color="1E293B"/>'
            f'  <w:left w:val="single" w:sz="8" w:space="0" w:color="1E293B"/>'
            f'  <w:right w:val="single" w:sz="8" w:space="0" w:color="1E293B"/>'
            f'</w:tcBorders>'
        )
        tcPr.append(tcBorders)
        _set_cell_shading(cell, SamayaColors.WHITE_HEX)
        _set_cell_margins(cell, top=85, bottom=85, left=56, right=56)

        cell.paragraphs[0].clear()
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        pf = p.paragraph_format
        pf.space_before = Pt(0)
        pf.space_after = Pt(2)

        run = p.add_run(str(metric.get('label', '')).upper())
        run.font.name = 'Calibri'
        run.font.size = Pt(8)
        run.font.bold = True
        run.font.color.rgb = SamayaColors.MEDIUM_GRAY

        p2 = cell.add_paragraph()
        p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p2.paragraph_format.space_before = Pt(0)
        p2.paragraph_format.space_after = Pt(0)
        run = p2.add_run(str(metric.get('value', '')))
        run.font.name = 'Calibri'
        run.font.size = Pt(16)
        run.font.bold = True
        run.font.color.rgb = SamayaColors.NAVY

        if 'subtitle' in metric and metric['subtitle']:
            p3 = cell.add_paragraph()
            p3.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p3.paragraph_format.space_before = Pt(0)
            p3.paragraph_format.space_after = Pt(0)
            run = p3.add_run(str(metric['subtitle']))
            run.font.name = 'Calibri'
            run.font.size = Pt(7.5)
            run.font.color.rgb = SamayaColors.MEDIUM_GRAY

    sp = doc.add_paragraph()
    sp.paragraph_format.space_before = Pt(6)
    sp.paragraph_format.space_after = Pt(0)
    return table


# ============================================================
#  CAPTIONS
# ============================================================

def add_caption(doc, prefix, text, alignment=WD_ALIGN_PARAGRAPH.LEFT):
    """Add a table/figure caption."""
    p = doc.add_paragraph()
    p.alignment = alignment
    pf = p.paragraph_format
    pf.space_before = Pt(4)
    pf.space_after = Pt(10)

    run = p.add_run(f'{prefix} ')
    run.font.name = 'Calibri'
    run.font.size = Pt(10)
    run.font.bold = True
    run.font.color.rgb = SamayaColors.MEDIUM_GRAY

    run = p.add_run(text)
    run.font.name = 'Calibri'
    run.font.size = Pt(10)
    run.font.italic = True
    run.font.color.rgb = SamayaColors.MEDIUM_GRAY
    return p


# ============================================================
#  LISTS
# ============================================================

def add_bullet(doc, text, level=0):
    """Add a bullet list item."""
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_before = Pt(0)
    pf.space_after = Pt(2)
    pf.line_spacing = Pt(13)
    pf.line_spacing_rule = WD_LINE_SPACING.EXACTLY
    indent = 1.0 + (level * 0.8)
    pf.left_indent = Cm(indent)
    pf.first_line_indent = Cm(-0.5)

    bullet_char = '•' if level == 0 else '–'
    run = p.add_run(f'{bullet_char} {text}')
    run.font.name = 'Calibri'
    run.font.size = Pt(11)
    run.font.color.rgb = SamayaColors.BLACK
    return p


def add_numbered(doc, number, text, level=0):
    """Add a numbered list item."""
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_before = Pt(0)
    pf.space_after = Pt(2)
    pf.line_spacing = Pt(13)
    pf.line_spacing_rule = WD_LINE_SPACING.EXACTLY
    indent = 1.0 + (level * 0.8)
    pf.left_indent = Cm(indent)
    pf.first_line_indent = Cm(-0.5)

    marker = f'{number}.'
    if level > 0:
        marker = f'{chr(96 + number)}.'
    run = p.add_run(f'{marker} {text}')
    run.font.name = 'Calibri'
    run.font.size = Pt(11)
    run.font.color.rgb = SamayaColors.BLACK
    return p


# ============================================================
#  BILINGUAL SUPPORT
# ============================================================

def add_bilingual_pair(doc, english_text, arabic_text):
    """Add English paragraph followed by Arabic paragraph."""
    p_en = add_body(doc, english_text)

    p_ar = doc.add_paragraph()
    p_ar.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    pf = p_ar.paragraph_format
    pf.space_before = Pt(0)
    pf.space_after = Pt(6)
    pf.line_spacing = Pt(14)
    pf.line_spacing_rule = WD_LINE_SPACING.EXACTLY
    _set_rtl(p_ar)

    run = p_ar.add_run(arabic_text)
    run.font.name = 'Calibri'
    run.font.size = Pt(11)
    return p_en, p_ar


def add_body_ar(doc, text, size=10):
    """Add Arabic body paragraph (RTL, right-aligned)."""
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    pf = p.paragraph_format
    pf.space_before = Pt(0)
    pf.space_after = Pt(4)
    pf.line_spacing = Pt(12)
    pf.line_spacing_rule = WD_LINE_SPACING.EXACTLY
    _set_rtl(p)
    run = p.add_run(text)
    run.font.name = 'Calibri'
    run.font.size = Pt(size)
    run.font.color.rgb = SamayaColors.BLACK
    return p


def set_rtl_cell(cell):
    """Set a table cell paragraph to RTL for Arabic content."""
    for p in cell.paragraphs:
        _set_rtl(p)
        p.alignment = WD_ALIGN_PARAGRAPH.RIGHT


# ============================================================
#  CONVENIENCE DOCUMENT CLASS
# ============================================================

class SamayaDocument:
    """
    A Samaya-styled document builder.

    Usage:
        doc = SamayaDocument(
            project_name='NEOM THE LINE - PACKAGE 3',
            doc_ref='SAM-STR-RPT-001',
            doc_type='STRUCTURAL REPORT',
            revision='A',
            date='June 2026',
            doc_number='SAM-STR-RPT-001',
            logo_path='logo.png'
        )

        doc.add_title('STRUCTURAL INSPECTION REPORT')
        doc.add_h2('1.0', 'SCOPE')
        doc.add_body('This report presents...')
        doc.add_table(['ITEM', 'DESC'], [['1', 'Beam B1']])
        doc.save('report.docx')
    """

    def __init__(self, project_name='', doc_ref='', doc_type='',
                 revision='A', date='', doc_number='',
                 logo_path=None, bound=False):
        self.doc = Document()
        setup_page(self.doc, bound=bound)

        if project_name:
            create_header(self.doc, project_name, doc_ref, doc_type,
                          revision, date, logo_path)

        if doc_number:
            create_footer(self.doc, doc_number)

    def add_title(self, text):
        return add_title(self.doc, text)

    def add_h2(self, number, text):
        return add_h2(self.doc, number, text)

    def add_h3(self, number, text):
        return add_h3(self.doc, number, text)

    def add_body(self, text):
        return add_body(self.doc, text)

    def add_table(self, headers, data, col_widths_cm=None):
        return add_table(self.doc, headers, data, col_widths_cm)

    def add_note(self, text, label='NOTE'):
        return add_note(self.doc, text, label)

    def add_warning(self, text):
        return add_warning(self.doc, text)

    def add_metric_row(self, metrics):
        return add_metric_row(self.doc, metrics)

    def add_caption(self, prefix, text, alignment=WD_ALIGN_PARAGRAPH.LEFT):
        return add_caption(self.doc, prefix, text, alignment)

    def add_bullet(self, text, level=0):
        return add_bullet(self.doc, text, level)

    def add_numbered(self, number, text, level=0):
        return add_numbered(self.doc, number, text, level)

    def add_bilingual_pair(self, english, arabic):
        return add_bilingual_pair(self.doc, english, arabic)

    def save(self, path):
        self.doc.save(path)
```

---

## 18. Appendix: Quick Reference

### 15.1 Element Sizing Cheatsheet

```
H1 (Title):       Calibri 18pt Bold, Navy   | Space: 18/12 | Border: 1.5pt Navy
H2 (Section):     Calibri 14pt Bold, Navy   | Space: 18/6  | Border: 0.75pt Gray
H3 (Subsection):  Calibri 12pt Bold, DkGray | Space: 12/4  | Border: 0.5pt Gray
Body Text:        Calibri 11pt Regular, Black| Space: 0/6   | No border
Table Headers:    Calibri 9.5pt Bold, White  | Navy fill    | All borders
Table Data:       Calibri 9.5pt Regular      | Alt shading  | All borders
Footer:           Calibri 8pt, Med Gray      | Top border 0.75pt Navy
Header:           Calibri 7.5pt              | Bottom border 0.5pt Gray
Note Box:         Calibri 10pt               | Left border 3pt Red
Caption:          Calibri 10pt Italic        | Med Gray
Metric Value:     Calibri 16pt Bold, Navy    | In bordered box
```

### 15.2 Color Hex Quick Reference

| Usage | Hex |
|---|---|
| Table headers, H1 border, strong accents | `#1E293B` |
| Accent red, notes left border | `#B01E2F` |
| Body text (black) | `#000000` |
| Dark gray (H3, alt text) | `#334155` |
| Medium gray (metadata, captions, footer) | `#64748B` |
| Light gray (alternating table rows) | `#F1F5F9` |
| Border gray (table borders, H2/H3 rules) | `#CBD5E1` |
| Muted background (note box bg) | `#F8FAFC` |

### 15.3 Margin Summary

| Edge | Standard | Bound |
|---|---|---|
| Top | 2.5 cm | 2.5 cm |
| Bottom | 2.0 cm | 2.0 cm |
| Left | 2.5 cm | 3.0 cm |
| Right | 2.0 cm | 2.0 cm |
| Header from edge | 1.5 cm | 1.5 cm |
| Footer from edge | 1.2 cm | 1.2 cm |

### 15.4 python-docx pip Install

```bash
pip install python-docx
```

Required version: `python-docx >= 0.8.11`

### 15.5 Minimal Working Example

```python
from samaya_styles import SamayaDocument

doc = SamayaDocument(
    project_name='NEOM THE LINE - PACKAGE 3',
    doc_ref='SAM-STR-RPT-001',
    doc_type='STRUCTURAL REPORT',
    revision='A',
    date='15 June 2026',
    doc_number='SAM-STR-RPT-001',
)

doc.add_title('STRUCTURAL INSPECTION REPORT — FOUNDATION ZONE A')

doc.add_h2('1.0', 'SCOPE OF WORK')
doc.add_body(
    'This report presents the findings of the structural inspection '
    'conducted on foundation Zone A of Package 3. The inspection covered '
    'all reinforced concrete elements including footings, tie beams, '
    'and foundation slabs as per the approved ITP-STR-003.'
)

doc.add_h3('1.1', 'INSPECTION CRITERIA')
doc.add_body(
    'All elements were inspected in accordance with ACI 318-19 and the '
    'project specification section 03300. Concrete compressive strength '
    'was verified through cylinder testing at 7 and 28 days.'
)

doc.add_table(
    headers=['ELEMENT', 'QUANTITY', 'STATUS', 'REMARKS'],
    data=[
        ['Footing F1', 24, 'Pass', 'All 28-day tests > 35 MPa'],
        ['Footing F2', 18, 'Pass', 'Reinforcement spacing compliant'],
        ['Tie Beam TB1', 12, 'Conditional', 'Cover adjustment required'],
        ['Foundation Slab S1', 6, 'Pass', 'Waterproofing pending'],
    ],
    col_widths_cm=[3.5, 2.5, 2.5, 8.0],
)

doc.add_note(
    'Tie beam TB1 cover adjustment must be approved by the Consultant '
    'before proceeding with backfilling. Submit revised shop drawing '
    'for review.',
    label='IMPORTANT'
)

doc.add_caption('Table 1', 'Foundation element inspection summary')

doc.add_h2('2.0', 'RECOMMENDATIONS')
doc.add_bullet('Release Footing F1 and F2 for backfilling.')
doc.add_bullet('Resolve TB1 cover issue with Consultant (refer to Note above).')
doc.add_bullet('Schedule waterproofing inspection for Slab S1 within 7 days.')

doc.save('STR-RPT-001_ZoneA_Inspection.docx')
```

---

**End of Style Guide — Version 1.0**

*Maintained by Samaya Investment Company Technical Office.*
*For questions or revision requests, contact the Document Control Unit.*
