# Samaya Factory Costing & Pricing — Style Guide Overrides

**Project:** Samaya Factory Costing & Pricing (`sultandroid/samaya-costing-pricing`)
**Base Guide:** `general/docx/` (Calibri Navy/Red — A4 portrait) + `general/html-plan/`
**Status:** Active

---

## Purpose

Style rules for **commercial/costing documents** produced by the factory:
- BOQ quantity tables
- Pricing workbooks (Excel)
- Supplier comparison sheets
- RFQ (Request for Quotation) forms
- Cost studies & offers

---

## Brand Identity (Commercial Documents)

| Token | Hex | Usage |
|-------|-----|-------|
| Navy (primary) | `#1E293B` | Headings, table headers, title text |
| Accent Red | `#B01E2F` | Logo, note boxes, revision marks, required fields |
| White | `#FFFFFF` | Page background |
| Gold (highlight) | `#FEF9C3` | Samaya factory scope rows (Section C) |
| Green (total) | `#DCFCE7` | Grand totals, subtotals |
| Dark Gray | `#334155` | Body text alternative |
| Medium Gray | `#64748B` | Metadata, captions |
| Light Gray | `#F1F5F9` | Table alternating rows |
| Border Gray | `#CBD5E1` | Table borders, rule lines |

## Typography

| Role | Font | Size |
|------|------|------|
| Title (H1) | Calibri Bold | 18pt |
| Section (H2) | Calibri Bold | 14pt |
| Subsection (H3) | Calibri Bold | 12pt |
| Body | Calibri Regular | 11pt |
| Table Header | Calibri Bold | 9.5pt |
| Table Data | Calibri Regular | 9.5pt |
| Footer | Calibri Regular | 8pt |

## Page Model

- **Format:** A4 portrait (210×297mm)
- **Direction:** RTL (Arabic primary), LTR for English
- **Margins:** 15mm all sides

## Excel Workbooks (BOQ / Pricing / Comparison)

| Element | Rule |
|---------|------|
| Sheet title | Bold 14pt Navy, merged across columns |
| Column headers | Bold white on Navy fill, centered |
| Samaya scope rows | Gold fill `#FEF9C3` |
| Subtotal / Grand total | Green fill `#DCFCE7`, bold |
| Item totals | Formula-driven (`=qty×rate`), never hardcoded |
| Item numbering | Sequential `#` column for precise reference |
| Competitor prices | In comparison files ONLY, never in Samaya pricing file |

## Logos

| Logo | File | Usage |
|------|------|-------|
| Samaya (light bg) | `assets/logos/samaya-logo-light.png` | Header of RFQ forms, offers, letters |

Reference by relative path: `assets/logos/samaya-logo-light.png`

## RFQ Form (Standard Request for Quotation)

The factory uses a **standardized RFQ form** that sales must complete before any quote request reaches the factory. It enforces:
1. **Design** — shop drawing with real dimensions (AI images NOT accepted)
2. **Materials** — full spec (frame, glass, lighting, finish)
3. **Scope** — fabrication only vs +installation, delivery, timeline
4. **Client-supplied items** — e.g. marble base with dimensions

> **Rule:** Any RFQ without a shop drawing + full material spec is INCOMPLETE — pricing on it is non-binding.

---

## Reference Files

| File | Location | Description |
|------|----------|-------------|
| RFQ form (Excel) | `samaya-costing-pricing/TEMPLATES/نموذج_طلب_تسعير_موحد.xlsx` | Standard RFQ for sales |
| RFQ form (DOCX) | `samaya-costing-pricing/TEMPLATES/نموذج_طلب_تسعير_موحد.docx` | Same form, Word |
| Logo | `assets/logos/samaya-logo-light.png` | Factory docs header |
