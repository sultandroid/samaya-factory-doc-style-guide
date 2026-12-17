---
name: Samaya Factory - Technical Document Style Guide (docx)
version: 1.0.0
owner: Mohamed Sultan Abbas Issa (Factory Executive Director)
applies_to: Samaya Factory technical documents in English - structural calculation notes, design reports, method statements, technical submittals
derived_from: general/docx/Samaya_Doc_Style_Guide_v1.0.md (Samaya Investment Technical Office, v1.1)
palette_from: samaya-workspace/_Style-Guides/SAMAYA_FACTORY_DOC_STYLE_GUIDE_v1.0.md (samaya-factory.com palette)
last_updated: 2026-11-06
status: active
---

# Samaya Factory - Technical Document Style Guide

The Technical Office docx guide, made for the factory. Same page, type and table rules as the
parent guide; the factory palette and the **Samaya Factory logo** replace the Samaya Investment ones.
Use it for every English technical document the factory issues, and above all for **structural
calculation notes** (section 10).

| Use this guide for | Use another guide for |
|---|---|
| Structural calculation notes (hoardings, frames, showcases, fixings) | Arabic-first factory forms and registers: `SAMAYA_FACTORY_DOC_STYLE_GUIDE_v1.0.md` |
| Design reports, method statements, technical submittals by the factory | Samaya Investment / CG-PMC letters: `general/docx/Samaya_Doc_Style_Guide_v1.0.md` |

Where this guide is silent, the parent guide applies.

---

## 1. Brand and logo

| Item | Rule |
|---|---|
| Company name | **Samaya Factory** (samaya-factory.com). Never "Samaya" alone, never "Samaya Investment" on a factory document. |
| Logo | `assets/logos/samaya-factory-logo.png` (black lockup, Arabic + "samaya factory"). Cover: 70 mm wide, centred. Header strip: 25 mm wide, left. |
| Client logo | On the cover only, under the word CLIENT, 50 mm wide. Taken from the project folder, never redrawn. |
| Stamp | Only on an issued record, bottom-left of the last page, 34 mm (see the factory forms guide, section 7). Never on a draft or a "for review" issue. |

The logo appears only on documents that belong to the factory (owner rule).

## 2. Page setup

Same as the parent guide: A4 portrait; margins top 25 mm, bottom 20 mm, left 25 mm, right 20 mm;
header 15 mm and footer 12 mm from the edge. Usable width **165 mm**. Landscape pages only for
wide result tables, as their own section.

## 3. Typography

Calibri throughout (Arabic lines too). Arial is not used.

| Element | Size | Weight / case | Colour | Space before / after |
|---|---|---|---|---|
| Cover title | 24 pt | Bold, UPPERCASE | Navy | - / 6 pt |
| H1 section (1, 2, 3) | 14 pt | Bold, UPPERCASE, numbered `1  DESIGN BASIS` | Navy, 0.75 pt rule under in Rule Gray | 18 / 6 pt, starts a new page |
| H2 subsection (1.1) | 11.5 pt | Bold, sentence case | Accent | 12 / 4 pt |
| H3 (1.1.1) | 10.5 pt | Bold | Dark Gray | 8 / 3 pt |
| Body | 10 pt | Regular, justified | Black | 0 / 6 pt, line 1.15 |
| Table header | 8.5 pt | Bold | White on Navy | - |
| Table data | 8.5 pt (7.5 pt allowed for wide result tables) | Regular | Black | - |
| Caption | 9 pt | Italic | Muted | 2 / 8 pt, centred, "Figure 2.3  ..." / "Table 3.1  ..." |
| Header strip / footer | 7.5 / 8 pt | Regular | Muted | - |

Headings are never left alone at a page foot (keep with next). Numbers keep their units in
the table header, so table headers are **not** forced to UPPERCASE (kN would read KN).

## 4. Colour palette (samaya-factory.com)

| Name | Hex | Word BGR (COM) | Use |
|---|---|---|---|
| Navy | `#061428` | `0x281406` | Table header fill, title, H1 |
| Accent | `#1E5A9E` | `0x9E5A1E` | H2, key figures, cover rules |
| Accent Light | `#3B82C4` | `0xC4823B` | Note box left border |
| Dark Gray | `#334155` | `0x554133` | H3, secondary text |
| Muted | `#6B6B6B` | `0x6B6B6B` | Captions, header strip, footer |
| Band | `#F1F5F9` | `0xF9F5F1` | Even table rows |
| Rule Gray | `#CBD5E1` | `0xE1D5CB` | Table borders, heading rules |
| Pass | `#1E7B34` | `0x347B1E` | "OK" in result columns (bold) |
| Fail | `#B01E2F` | `0x2F1EB0` | "FAILS" / "NOT OK" in result columns (bold) |

Navy fill is used only on table header rows. No page or paragraph background fills.

## 5. Header and footer

**Header strip (every page but the cover):** a borderless 3-cell row, bottom rule 0.5 pt Rule Gray.

```
[SAMAYA FACTORY LOGO 25 mm] | Project name / Document title        | Doc No. ... |
                            | Client name                           | Rev 02 - 06.11.2026 |
```

**Footer:** top rule 0.75 pt Navy, then `Doc No.` (left) - `Page X of Y` (centre) - `Samaya Factory` (right).
No confidentiality or property notice (owner rule, 2026-10-11).

## 6. Tables

- Explicit column widths that add up to 165 mm. Never auto-fit (it breaks columns into letters).
- Header row: Navy fill, white bold 8.5 pt, centred, repeats on each page.
- Data rows: white / Band alternating; borders 0.5 pt Rule Gray; padding 1.5 pt top/bottom, 4 pt sides.
- Rows never break across pages. Text columns left, number columns centred.
- Result column: OK in Pass green bold, FAILS in Fail red bold. A ratio over 1.00 is printed in Fail red.
- Table number and title above the table as a caption: "Table 5.2  Steel members (AISC 360-16 LRFD)".

## 7. Figures

- Width: full usable width (165 mm) for analysis views; 90-120 mm for sections and details.
- White background, black linework; engineering units in the view (kN, kNm, mm).
- Caption under the figure, numbered by section (Figure 2.4).
- A sketch that still carries old options or notes is cropped to the final scheme or redrawn.

## 8. Note boxes

Left border 3 pt Accent Light, no fill, 8 pt left padding; label **NOTE**, **ASSUMED** or
**OPEN ITEM** in bold Accent. Use for assumptions the client must confirm.

## 9. Writing

Plain English, short sentences, site-engineer tone (5th-grade reading level, owner rule). No
emoji, no chat language, no marketing words. Every value has a unit and a source (code clause,
supplier sheet, or "ASSUMED"). Cite codes by clause: SBC 301-2018 29-8, AISC 360-16 H1-1.

## 10. Structural calculation note - document pattern

```
Cover          Factory logo; STRUCTURAL CALCULATION NOTE; subject; project (Arabic + English);
               project no.; CLIENT + client logo; control table (client, doc no., rev + status,
               date, codes, software, prepared / checked / approved)
Front matter   Revision history table (rev, date, change); contents (2 levels)
1  Design basis      scope, codes, materials, structural system (+ section and fixing figures),
                     loads with clause references, load cases, combinations, analysis model, assumptions
2  Analysis          software, model summary, equilibrium, reactions, result figures
3..n  Checks         one section per element group (members, cladding, foundations / ballast,
                     anchors, doors ...): method line, then a result table with Ratio and Result
n+1  Summary         members table, deflection, stability, conclusions (numbered, one line each)
Appendices     software output (separate document number if issued from the software)
```

Rules for calc notes:

0. Analysis only. No cost, saving or "where we can reduce" content in a structural calculation note (owner, 6 Nov 2026). Report savings separately.
0a. No "ASSUMED", "to be confirmed" or "open items" wording. The note goes to the consultant for approval: state the design values plainly in the design basis; the consultant asks if he wants more.
0b. Tables are never split across pages (each row keeps with the next).
0c. Analysis pictures are captured from the analysis software itself (Robot screen captures, 4096 px, white margin trimmed), not redrawn.
0d. Every element is analysed in the software, doors and gates included (with their jambs, stays, hinges and feet), not only by hand tables.

1. Every check row shows demand, capacity, ratio and OK / FAILS. Ratio <= 1.00 or FS >= 1.0 passes.
2. Inputs that are not confirmed are marked ASSUMED and repeated under open items.
3. A failing item is never hidden: it is shown with the fix, and the fix is checked too.
4. The analysis software's own note is a separate document (e.g. CA-S-0002) with the same header and logo.
5. Status on the cover: "Preliminary - for review" until approved; then "For construction".

## 11. Word COM / python-docx notes

- Word COM colours are BGR integers (table in section 4).
- Build tables cell by cell, then set column widths; do not call AutoFit.
- Header strip: a 1 x 3 table in the primary header, logo in cell 1; first page uses a different
  first-page header (blank) so the cover stays clean.
- Fields: PAGE (33) and NUMPAGES (26) in the footer.
- Reference implementation: `SultanRevitMCP` project scripts `build_note.ps1` (KAC hoarding, Nov 2026).
