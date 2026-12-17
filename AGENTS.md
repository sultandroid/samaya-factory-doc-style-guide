# Samaya Factory document rules

Read README.md first. Apply the relevant Factory override before the shared base. Keep shared guides unchanged when updating Factory rules.

<!-- CHARTS-AND-PRINT -->
## Charts & Print — shared layer (mandatory)

`technical-references/_STYLES/_SHARED/CHARTS-AND-PRINT.md` applies to this style in full. Read it before producing any figure or
print-ready page. Summary of what it binds:

- **Drawing engine:** `diagram-design` (shared library `technical-references/SKILLS/diagram-design/`).
  No hand-drawn SVG outside it, no other chart library. Frozen `rcrc-svg-charts` figures stay as they are.
- **Rule 0:** grep this guide for a chart section before drawing — a governed chart palette wins.
- **Figure size is paper size.** Author figures on a `viewBox` **1000 units wide = the content
  width of the sheet** (178 mm portrait / 265 mm landscape), so in-figure type is set in real **points**.
  Minimum legible type **5.5 pt**. Never `device_scale_factor` below 1 or above 4.
- **Renderer decides the engine.** Chromium/PNG/DOCX -> `diagram-design`.
  **WeasyPrint -> `weasyprint-arabic-charts`** (WeasyPrint does not shape Arabic inside SVG `<text>`).
- **Gates before delivery:** `self_check.py`, `check_chart_palette.py`, `audit_rtl_layout.py`,
  `audit_rtl_render.py`, `check_text_fit.py`, `check_numerals.py` — then crop the PNG and read the
  labels by eye.
- **Paper:** A4, `@page { margin: 0 }`, margins live in `.page` padding, `.page` is a HARD height
  (never `min-height`), `overflow: hidden` so spill is visible.
- **Print contract:** `print-color-adjust: exact` is non-negotiable (without it backgrounds print
  white); `thead { display: table-header-group }`; `break-inside: avoid` on rows and atomic
  blocks but **never on `<table>`**.
- **Gate:** `python3 technical-references/_STYLES/_SHARED/audit_print_ready.py <doc.html> --format portrait`

Run it against this style's own output:
`python3 technical-references/_STYLES/_SHARED/audit_print_ready.py document.html --format portrait`


## How agents use this repo

When asked to produce a document for a Samaya Factory project:

1. Check `projects/<project-name>/` for project-specific overrides
2. Fall back to `general/<type>/` for the base style guide
3. Use `templates/` for the starter file
4. Reference logos from `assets/logos/` by relative path

