# Engineering-Style HTML Deck — Style Guide

> Portable design system for tender / management decks (DMP · BEP · QMS · Risk Reports · etc.)
> Built up during the Aseer Museum DMP Rev C03 project (2026-04 → 2026-05); print-readiness hardened 2026-05-15.
> Copy this file into any new project's `_Templates/` folder and follow the rules below.
>
> **Companion file:** `_A4-print-template.html` (in this folder) — minimal working A4-portrait starter that embodies §2–§6. Copy it as the seed for any new deck and open in Chrome → `⌘P` → Save as PDF to verify print fidelity (Margins: None, Background graphics: ON — see §16.1).

## Contents

| § | Section |
|---|---|
| 1  | Philosophy |
| 2  | Page Setup (A4, print-ready) |
| 3  | Typography |
| 4  | Layout Conventions |
| 5  | Component Library (5.1 strip · 5.2 flow · 5.3 phase banner · 5.4 snapshot · 5.5 badge · 5.6 xref · 5.7 table · 5.8 stripe · 5.9 count-bar · 5.10 icons) |
| 6  | Outcome Colour Rule (CRITICAL) |
| 7  | Page Composition Patterns |
| 8  | Conversion Patterns (legacy → engineering) |
| 9  | Floor Commitment (`≥` notation) |
| 10 | Memory Rules (project-portable) |
| 11 | Recommended Page Sequence |
| 12 | Quick Reference — Don't / Do |
| 13 | Tools / Workflow |
| 14 | Reference Implementations |
| 15 | Subcontractor Briefing Pack — extensions |
| 16 | A4 Print Pre-flight & Verification |

---

## 1 · Philosophy

This style produces **engineering-grade** A4 print decks for client submission to construction-industry reviewers (MoC / PMC / CG / Authorities). The goal is:

- **Reviewer-scannable** — engineering reviewers expect dense, structured information they can audit in minutes
- **Substance over decoration** — every visual choice carries semantic meaning
- **Print-faithful** — A4 portrait, content fits within margin envelope, no overflow
- **Cross-referenced** — every section ties to the next via halftone Menlo monospace tags
- **Outcome-coded** — pass/fail/critical instantly readable via colour conventions

Avoid: rounded corners, drop-shadows, decorative gradients, "marketing" aesthetics, optional/aspirational features (per "no optional immersive tech" rule below).

---

## 2 · Page Setup (A4, print-ready)

Decks render in the browser AND print to PDF without loss. The CSS below is the *minimum* needed to guarantee Chrome's print engine reproduces what you see on screen. Skip any of it and you will get one of the classic print bugs (silent margin defaults, dropped backgrounds, mis-cut pages — see §16).

### 2.1 — `<head>` boilerplate

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Project · Document Title · Rev CNN</title>

  <!-- Latin font (always). Arabic fonts only for bilingual packs — see §15. -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">

  <style>/* tokens, page envelope, print rules — see §2.2 */</style>
</head>
```

### 2.2 — Core CSS (paste verbatim; only tokens are project-tunable)

```css
/* ---------- TOKENS ---------- */
:root {
  --primary:    #0F172A;   /* navy — substance, headers, primary borders */
  --secondary:  #0284C7;   /* sky — banner accents, secondary highlights */
  --bg-light:   #F8FAFC;   /* very light gray — alt rows, soft backgrounds */
  --text-main:  #1E293B;   /* near-black — body text */
  --text-muted: #64748B;   /* halftone gray — commentary, captions, footnotes */
  --border:     #E2E8F0;   /* light gray — table borders, dividers */
  --accent:     #16A34A;   /* green — accept / pass markers (rare use) */
  /* Outcome colors — semantic, do not retint */
  --fail:       #B91C1C;
  --pass:       #15803D;
  --warn:       #92400E;
}

/* ---------- RESET + ROOT TYPE ---------- */
*, *::before, *::after { box-sizing: border-box; }

html, body {
  margin: 0;
  padding: 0;
  background: #E5E7EB;                  /* gutter visible only on-screen; printer ignores */
  font-family: 'Inter', system-ui, -apple-system, Helvetica, Arial, sans-serif;
  font-size: 16px;                      /* anchors the rem scale used throughout §3 */
  color: var(--text-main);
  line-height: 1.45;
  -webkit-font-smoothing: antialiased;
  text-rendering: optimizeLegibility;
}

/* ---------- A4 PAGE ENVELOPE ---------- */
.page {
  position: relative;
  width: 210mm;
  height: 297mm;                        /* HARD A4 — never use min-height; overflow must surface */
  padding: 12mm 16mm;
  margin: 6mm auto;                     /* on-screen gutter; @media print zeroes it */
  background: #FFFFFF;
  color: var(--text-main);
  overflow: hidden;                     /* anything that spills is a layout bug — fix it, don't hide it */
  page-break-after: always;
  break-after: page;                    /* modern alias */
}
.page:last-child { page-break-after: auto; break-after: auto; }

/* Landscape variant (Gantt, heat-maps, wide registers) */
.page--landscape { width: 297mm; height: 210mm; }

/* ---------- @page — drives the print engine ---------- */
@page {
  size: A4 portrait;                    /* MUST match .page dimensions */
  margin: 0;                            /* margins live inside .page padding, not here */
}
@page :first { margin: 0; }             /* defeat UA's 1-inch default on page 1 */

/* For landscape decks, override at file level: @page { size: A4 landscape; } */

/* ---------- @media print — non-negotiable for fidelity ---------- */
@media print {
  html, body { background: #FFFFFF; }
  .page { margin: 0; box-shadow: none; }

  /* Without this, Chrome silently strips backgrounds + colored borders.
     This is the single most-forgotten line in print CSS. */
  *, *::before, *::after {
    -webkit-print-color-adjust: exact !important;
    print-color-adjust: exact !important;
    color-adjust: exact !important;     /* legacy alias for older engines */
  }

  /* Rows + atomic blocks must not split across page boundaries.
     Tables themselves CAN flow across pages — never put break-inside on <table>
     or a 200-row register will silently overflow its page. */
  tr, thead,
  .strip, .flow, .snapshot, .card,
  .alert-strip, .dc-block, .stamp,
  .flow-node, .snapshot-card {
    break-inside: avoid;
    page-break-inside: avoid;
  }

  /* Repeat table headers on every continued page */
  thead { display: table-header-group; }
  tfoot { display: table-footer-group; }

  /* Headings must not be orphaned at page bottom */
  h1, h2, h3 { break-after: avoid; page-break-after: avoid; }

  /* Links print as plain text — no UA underline, no URL appendix */
  a, a:visited { color: inherit; text-decoration: none; }
  a[href]:after { content: ""; }
}

/* ---------- ENGINEERING DEFAULTS ---------- */
* { border-radius: 0; }                 /* sharp by default; opt-in to .r2 (= 2px) only where needed */
.r2 { border-radius: 2px; }
```

### 2.3 — Hard rules (these are non-negotiable, see §12 for the full Don't/Do)

- **Sharp corners.** `border-radius: 2px` max; never `≥ 4px`.
- **No elevation.** `box-shadow: none` everywhere. Engineering decks don't simulate paper depth.
- **1px borders.** 3px reserved for the left-rule substance accent.
- **Hard page height.** `.page { height: 297mm }` — never `min-height`. If content doesn't fit, redesign, don't expand.
- **`print-color-adjust: exact`** is mandatory. Without it the deck prints to PDF with no backgrounds — verify by saving a test PDF before declaring any new template "done".
- **No external CSS assumed by the printer.** All fonts must reach the user; either bundle them locally or rely on Google Fonts being reachable when the deck is rendered to PDF.

---

## 3 · Typography

### Font stack
- **Body / headings**: `'Inter', system-ui, -apple-system, Helvetica, Arial, sans-serif`
- **Codes / numbers / tags / monospace anywhere**: `'Menlo', 'Monaco', monospace`
- Menlo is reserved for: section codes (e.g., `6.4.0`), gate names (`G1` / `D35`), data values (counts, percentages), reference cites (`SoW §6.20`), tag chips
- Arabic (bilingual packs only): `'Tajawal','Amiri','Geeza Pro','Tahoma','Arial',sans-serif` — see §15.1
- Menlo and Monaco are macOS-bundled; on Windows printers fall back to the user's monospace. For mission-critical print runs, self-host **JetBrains Mono** or **IBM Plex Mono** in `_assets/fonts/` and `@font-face` it as a Menlo replacement so output is identical across machines.

### Rem anchor
- `html { font-size: 16px }` (set in §2.2). All sizes below are derived against this.
- **Never override the html font-size per page.** It would re-scale the entire rem scale silently.
- If you absolutely need a denser page, scope a local override on the page wrapper using `font-size: 0.95rem` and child sizes inherit — do NOT touch `:root`.

### Size scale (calibrated for A4 portrait at 100% print scale)

| Role | rem | px @ 16px base | Notes |
|---|---|---|---|
| h1 page title | 1.0–1.1 | 16–18 | one per page, top-left |
| h2 section title | 0.85–0.95 | 14–15 | with disposition chip (§4) |
| Banner header `<b>` | 0.6–0.7 | 10–11 | universal sub-section opener |
| Body paragraph | 0.55–0.6 | 9–10 | intro paras, captions |
| Engineering strip body | 0.46–0.52 | 7.5–8 | §5.1 dense rows |
| Table header / cell | 0.5 | 8 | standard density |
| Table cell (compact) | 0.45 | 7 | dense registers only — never < 0.42 |
| Menlo tag chips | 0.4–0.46 | 6.5–7.5 | uppercase, letter-spacing 0.06–0.1em |
| Halftone footnote | 0.4–0.45 | 6.5–7 | always in `var(--text-muted)` |

**Print-legibility floor:** **0.4rem (≈ 6.4pt)** is the absolute minimum. Anything smaller fails 300dpi print test — letterforms close up and Menlo's narrow counters fill in. Audit dense tables with a test print before submission.

### Colour by role
- **Primary navy `var(--primary)`** = substance (headers, section codes, dataset names, bold values, primary borders)
- **Halftone gray `var(--text-muted)`** = commentary (footnotes, citations, captions, "how to read", source-document refs)
- **Red `var(--fail)` (`#B91C1C`)** = fail / reject / critical (outcome only, never decoration) — see §6
- **Green `var(--pass)` (`#15803D`)** = accept / pass / CLOSED / approved — see §6
- **Amber `var(--warn)` (`#92400E`)** = partial / conditional / advisory / template
- **Body text `var(--text-main)`** = neutral substance text
- **White `#FFFFFF`** = on solid navy backgrounds (terminal nodes, banner bands)

---

## 4 · Layout Conventions

### Section banner header (universal)
Every sub-section opens with this banner pattern:
```html
<div style="display: flex; align-items: center; gap: 10px; margin: 6px 0 3px 0; border-bottom: 1px solid var(--border); padding-bottom: 2px;">
  <b style="font-size: 0.65rem; color: var(--primary);">6.X.Y Section Title</b>
  <span style="font-size: 0.45rem; color: var(--text-muted); font-style: italic;">brief subtitle / hint</span>
</div>
```

### Section H2 with disposition chip (per project chip-map memory rule)
```html
<div style="display: flex; align-items: center; gap: 15px; margin-bottom: 0.6rem;">
  <div style="width: 10px; height: 35px; background: var(--secondary);"></div>
  <h2 style="margin: 0;">14. Design Risk &amp; HSE</h2>
  <span style="font-family:'Menlo','Monaco',monospace; font-size: 0.45rem; font-weight: 700;
               color: var(--text-muted); letter-spacing: 0.06em; text-transform: uppercase;
               background:#F1F5F9; border:1px solid #CBD5E1; padding:2px 6px;
               border-radius:2px; margin-left: auto;"
        title="Comments addressed per Sec 1.4 Disposition Matrix">1.4 &middot; 15 &middot; A10</span>
</div>
```

---

## 5 · Component Library

### 5.1 — Engineering spec strip (universal pattern)
The most-used building block. Sharp corners · primary-navy 3px left rule · halftone Menlo tag column + halftone description column.

```html
<div style="border: 1px solid var(--border); border-left: 3px solid var(--primary); background: #FAFBFC; padding: 5px 9px; margin: 0 0 8px 0; max-width: 100%; overflow: hidden;">
  <div style="font-family:'Menlo','Monaco',monospace; font-size: 0.42rem; color: var(--text-muted); letter-spacing: 0.08em; text-transform: uppercase; margin-bottom: 3px;">Strip Header — Menlo Halftone Uppercase</div>
  <div style="display: grid; grid-template-columns: 90px 1fr; column-gap: 10px; row-gap: 2px; font-size: 0.5rem; color: var(--text-muted); line-height: 1.45;">
    <span style="font-family:'Menlo','Monaco',monospace; font-size: 0.42rem; letter-spacing: 0.06em; text-transform: uppercase;">Tag Code</span>
    <span><b style="color: var(--text-main);">Substance value</b> · supporting commentary in halftone.</span>
    <span style="font-family:'Menlo','Monaco',monospace; font-size: 0.42rem; letter-spacing: 0.06em; text-transform: uppercase;">Next Tag</span>
    <span>Description with <b style="color: var(--text-main);">key facts in primary-text bold</b>.</span>
  </div>
</div>
```

**When to use:** any structured key-value content (overview blocks, summary metadata, configuration declarations, reference baselines).

---

### 5.2 — Tier flowchart (lifecycle / process)
Horizontal flow of N nodes connected by arrows, with optional reject feedback loop. Each node is a white box with primary-navy border; the terminal node is solid primary navy.

```html
<!-- ===== X.Y Process Lifecycle (engineering flowchart, N steps) ===== -->
<div style="display: flex; align-items: center; gap: 10px; margin: 4px 0 3px 0; border-bottom: 1px solid var(--border); padding-bottom: 2px;">
  <b style="font-size: 0.65rem; color: var(--primary);">X.Y Lifecycle Title</b>
  <span style="font-size: 0.45rem; color: var(--text-muted); font-style: italic;">N steps · start → end · reject loop on Y</span>
</div>
<div style="position: relative; padding: 4px 0 4px 0; max-width: 100%; overflow: hidden;">
  <div style="display: flex; align-items: stretch; gap: 0;">

    <!-- Standard node (white) -->
    <div style="flex: 1; min-width: 0; background: #FFFFFF; border: 1px solid var(--primary); border-radius: 2px; padding: 4px 6px;">
      <div style="display:flex; align-items:baseline; gap:4px;">
        <span style="font-family:'Menlo',monospace; font-size:0.4rem; color:var(--text-muted); font-weight:700;">01</span>
        <b style="font-size: 0.46rem; color: var(--primary);">Step Title</b>
      </div>
      <div style="font-size: 0.4rem; color: var(--text-muted); line-height: 1.3; margin-top: 2px;">Step description with <b style="color: var(--text-main);">key value</b>.</div>
    </div>

    <!-- Arrow spacer -->
    <div style="flex: 0 0 14px; align-self: center; text-align: center; font-family:'Menlo',monospace; font-size: 0.65rem; color: var(--primary); font-weight: 700;">&rarr;</div>

    <!-- DEC gate node (with badge) -->
    <div style="flex: 1; min-width: 0; background: #FFFFFF; border: 1px solid var(--primary); border-radius: 2px; padding: 4px 6px;">
      <div style="display:flex; align-items:baseline; gap:4px;">
        <span style="font-family:'Menlo',monospace; font-size:0.4rem; color:var(--text-muted); font-weight:700;">02</span>
        <b style="font-size: 0.46rem; color: var(--primary);">Decision Gate</b>
        <span style="font-family:'Menlo',monospace; font-size: 0.4rem; font-weight:700; color: var(--text-muted); background:#F1F5F9; border:1px solid #CBD5E1; padding:0 3px; border-radius:2px; margin-left:auto;">DEC</span>
      </div>
      <div style="font-size: 0.4rem; color: var(--text-muted); line-height: 1.3; margin-top: 2px;">Pass / fail evaluation.</div>
    </div>

    <div style="flex: 0 0 14px; align-self: center; text-align: center; font-family:'Menlo',monospace; font-size: 0.65rem; color: var(--primary); font-weight: 700;">&rarr;</div>

    <!-- Terminal node (solid navy) -->
    <div style="flex: 1; min-width: 0; background: var(--primary); border: 1px solid var(--primary); border-radius: 2px; padding: 4px 6px;">
      <div style="display:flex; align-items:baseline; gap:4px;">
        <span style="font-family:'Menlo',monospace; font-size:0.4rem; color:#94A3B8; font-weight:700;">03</span>
        <b style="font-size: 0.46rem; color: #FFFFFF;">Final Outcome</b>
      </div>
      <div style="font-size: 0.4rem; color: #CBD5E1; line-height: 1.3; margin-top: 2px;">Closed · <b style="color: #15803D;">CLOSED</b>.</div>
    </div>

  </div>

  <!-- Reject feedback loop (RED dashed — see §6) -->
  <div style="position: relative; height: 18px; margin-top: 0;">
    <div style="position: absolute; left: 35.7%; top: 1px; transform: translateX(-50%); font-family:'Menlo','Monaco',monospace; font-size: 0.62rem; color: #B91C1C; font-weight: 700; line-height: 1; background:#FFFFFF; padding: 0 2px;">&uarr;</div>
    <div style="position: absolute; left: 35.7%; right: 50%; top: 0; height: 12px; border-left: 1px dashed #B91C1C; border-right: 1px dashed #B91C1C; border-bottom: 1px dashed #B91C1C;"></div>
    <div style="position: absolute; left: 42.85%; top: 7px; transform: translateX(-50%); font-family:'Menlo','Monaco',monospace; font-size: 0.4rem; font-weight: 700; color: var(--text-muted); letter-spacing: 0.08em; text-transform: uppercase; background:#FFFFFF; padding: 0 7px; line-height: 1.4; white-space: nowrap;">Reject · revise (back to step 02)</div>
  </div>
</div>
```

**Standard cycle node count:** 5–6 nodes works best. For 9+ steps, use a **2-row layout** with a "CONTINUES BELOW ↓" connector strip between rows.

**Standard reject loops** (positions tested for 5- and 6-node flows):
- 6 nodes, loop step 04 → step 03: `left: 35.7%`, `right: 50%`, label at `42.85%`
- 6 nodes, loop step 04 → step 02: `left: 19.5%`, `right: 50%`, label at `35.25%`
- 5 nodes, loop step 04 → step 03: `left: 45%`, `right: 37%`, label at `54%`
- 5 nodes, loop step 04 → step 02: `left: 22%`, `right: 37%`, label at `42.5%`

---

### 5.3 — Phase / category banner (inside table or grid)
Used to group rows in long tables (matches the "categorize" pattern used in 7.6 Software, 12.8 Deliverables, 16 Appendices).

```html
<tr style="background: var(--bg-light);">
  <td colspan="N" style="padding: 3px 10px; border: 1px solid var(--border); border-left: 3px solid var(--primary); font-family:'Menlo','Monaco',monospace; font-size: 0.42rem; font-weight: 700; color: var(--primary); letter-spacing: 0.1em; text-transform: uppercase;">
    <span style="color: var(--text-muted); margin-right: 6px;">A</span>
    Category Name
    <span style="color: var(--text-muted); font-weight: 400; margin-left: 8px; letter-spacing: 0.04em; text-transform: none;">&middot; D0 → D14 · 3 items</span>
  </td>
</tr>
```

---

### 5.4 — Snapshot strip (top-of-section summary)
Horizontal row of 4–9 cards giving at-a-glance numbers for the section. Goes at the very top.

```html
<!-- ===== X.0 Section Snapshot (N-card summary) ===== -->
<div style="display: flex; align-items: center; gap: 10px; margin: 6px 0 3px 0; border-bottom: 1px solid var(--border); padding-bottom: 2px;">
  <b style="font-size: 0.6rem; color: var(--primary);">X.0 Section Snapshot</b>
  <span style="font-size: 0.42rem; color: var(--text-muted); font-style: italic; margin-left: 4px;">at-a-glance summary · live registers govern</span>
</div>
<div style="display: flex; align-items: stretch; gap: 6px; margin: 0 0 8px 0; max-width: 100%; overflow: hidden;">

  <!-- Snapshot card -->
  <div style="flex: 1; min-width: 0; background: #FFFFFF; border: 1px solid var(--primary); border-radius: 2px; padding: 4px 6px; text-align: center;">
    <div style="font-family:'Menlo',monospace; font-size: 0.36rem; color: var(--primary); font-weight: 700; letter-spacing: 0.06em;">TOTAL</div>
    <div style="font-family:'Menlo',monospace; font-size: 0.7rem; color: var(--primary); font-weight: 800; line-height: 1; margin-top: 1px;">235</div>
    <div style="font-size: 0.36rem; color: var(--text-muted); line-height: 1.2; margin-top: 1px;">small caption</div>
  </div>

  <!-- Repeat for each card; outcome-color background per type -->
</div>
```

**Outcome-color snapshot variants:**
- Default (informational): `background: #FFFFFF; border: 1px solid var(--primary); color: var(--primary)`
- Accept (green): `background: #DCFCE7; border: 1px solid #BBF7D0; color: #15803D`
- Critical/fail (red): `background: #FEE2E2; border: 1px solid #FCA5A5; color: #B91C1C`
- Warning/template (amber): `background: #FEF3C7; border: 1px solid #FDE68A; color: #92400E`
- Substantive (light blue): `background: #DBEAFE; border: 1px solid #93C5FD; color: var(--primary)`

---

### 5.5 — Status badge (with icon prefix)
Small inline badge for status / outcome / category tags inside tables or cards.

```html
<!-- Accept / Pass -->
<span style="font-family:'Menlo',monospace; font-size: 0.42rem; font-weight: 700;
             color: #15803D; background: #DCFCE7; border: 1px solid #BBF7D0;
             padding: 0 5px; border-radius: 2px; letter-spacing: 0.04em; white-space: nowrap;">
  <span style="margin-right: 3px;">&#10003;</span>Compliant
</span>

<!-- Partial / Warning -->
<span style="font-family:'Menlo',monospace; font-size: 0.42rem; font-weight: 700;
             color: #92400E; background: #FEF3C7; border: 1px solid #FDE68A;
             padding: 0 5px; border-radius: 2px;">
  <span style="margin-right: 3px;">&#9679;</span>Partial
</span>

<!-- Fail / Reject -->
<span style="font-family:'Menlo',monospace; font-size: 0.42rem; font-weight: 700;
             color: #B91C1C; background: #FEE2E2; border: 1px solid #FCA5A5;
             padding: 0 5px; border-radius: 2px;">
  <span style="margin-right: 3px;">&#10007;</span>Not received
</span>

<!-- Neutral / Halftone -->
<span style="font-family:'Menlo',monospace; font-size: 0.42rem; font-weight: 700;
             color: var(--text-muted); background: #F1F5F9; border: 1px solid #CBD5E1;
             padding: 0 5px; border-radius: 2px;">
  <span style="margin-right: 3px;">&#8211;</span>Embedded
</span>
```

Standard icon glyphs:
- ✓ `&#10003;` — accept / pass
- ✗ `&#10007;` — fail / reject
- ● `&#9679;` — partial / pending / warning
- – `&#8211;` — neutral / not applicable
- ⚠ `&#9888;` — alert (use sparingly with red strip)

---

### 5.6 — Cross-section reference tag
Halftone Menlo monospace tag pointing to another section, placed below substance content in tables/cards.

```html
<div style="font-family:'Menlo',monospace; font-size: 0.4rem;
            color: var(--primary); font-weight: 600;
            line-height: 1.25; margin-top: 1px;">
  &rarr; Sec 6.5 VE Lifecycle &middot; Sec 11 RIBA 4-A
</div>
```

**Convention:** primary navy (substance — these are real navigational links). Always use `&rarr;` arrow prefix.

---

### 5.7 — Engineering table (compact, dense)
Standard table grammar for the deck.

```html
<table style="width: 100%; border-collapse: collapse; margin-bottom: 6px;">
  <thead>
    <tr>
      <th style="padding: 4px 6px; border: 1px solid var(--primary);
                 background: var(--primary); color: white; font-size: 0.5rem;
                 text-align: left; text-transform: uppercase; letter-spacing: 0.04em;">Column</th>
      <!-- ...more headers... -->
    </tr>
  </thead>
  <tbody>
    <tr>
      <td style="padding: 3px 6px; border: 1px solid var(--border); font-size: 0.5rem; line-height: 1.35; vertical-align: top;">Cell content</td>
      <!-- ...alternate row backgrounds via style="background: var(--bg-light);" on tr... -->
    </tr>
  </tbody>
</table>
```

**Padding rules:**
- Loose (legacy): `padding: 8px 10px` header / `7px 9px` cell — DO NOT use
- Standard tight: `padding: 4px 6px` header / `3px 6px` cell
- Compact (dense pages): `padding: 1px 3px` header / `1px 4px` cell
- Default font size: `0.5rem` for both header and cells

**Alternating rows:** use `<tr style="background: var(--bg-light);">` on every other row (or use phase banners to group instead).

---

### 5.8 — Severity left-stripe on table rows
Quick visual scan of pass/fail/critical per row.

```html
<tr>
  <td style="padding: 3px 6px; border: 1px solid var(--border);
             border-left: 3px solid #B91C1C;  /* RED for critical */
             ...">Row content</td>
  <!-- ...other cells without border-left... -->
</tr>
```

Stripe colors:
- `#B91C1C` red → critical / P1 / fail
- `#92400E` amber → high / P2 / warning
- `var(--text-muted)` halftone → low / P3 / neutral
- `#15803D` green → accept / P0 / closed
- `var(--primary)` navy → in-progress / substance

---

### 5.9 — Visual count bar (proportional)
Halftone-gray bar next to a number, scaled to max value in the dataset. Useful for "Drawings by Discipline" / "Risk by Category" / etc.

```html
<div style="display: flex; align-items: center; gap: 4px;">
  <div style="flex: 1; min-width: 24px; height: 7px; background: #F1F5F9; border: 1px solid #CBD5E1; position: relative; border-radius: 1px;">
    <div style="position: absolute; left: 0; top: 0; bottom: 0; width: 75%; background: var(--text-muted); opacity: 0.55;"></div>
  </div>
  <span style="font-family:'Menlo',monospace; font-size: 0.5rem; font-weight: 700; color: var(--primary); min-width: 22px; text-align: right;">N</span>
</div>
```

Width % = `count / max_count * 100`. Halftone gray fills match the "commentary on substance" rule.

---

### 5.10 — Feather-icon (inline SVG)
14×14 line-art icons, 1.8 stroke, currentColor. NEVER use brand logos.

```html
<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor"
     stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"
     style="color: var(--text-muted); flex-shrink: 0;" aria-hidden="true">
  <path d="..."/>
</svg>
```

**Icon library used in this project** (paste paths into the `<svg>` body):

| Use case | Icon | Path |
|---|---|---|
| BIM / 3D | cube | `<path d="M12 3 L20 7 L20 17 L12 21 L4 17 L4 7 Z"/><path d="M4 7 L12 11 L20 7"/><path d="M12 11 L12 21"/>` |
| File / document | file-text | `<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/>` |
| Survey / search | magnifier | `<circle cx="11" cy="11" r="7"/><line x1="21" y1="21" x2="16.65" y2="16.65"/>` |
| Engineering / tool | wrench | `<path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76z"/>` |
| Fire / FLS | flame | `<path d="M8.5 14.5A2.5 2.5 0 0 0 11 12c0-1.38-.5-2-1-3-1.072-2.143-.224-4.054 2-6 .5 2.5 2 4.9 4 6.5 2 1.6 3 3.5 3 5.5a7 7 0 1 1-14 0c0-1.153.433-2.294 1-3a2.5 2.5 0 0 0 2.5 2.5z"/>` |
| Building / authority | building | `<path d="M3 21V5l9-2 9 2v16"/><path d="M9 9h.01"/><path d="M9 13h.01"/><path d="M9 17h.01"/><path d="M15 9h.01"/><path d="M15 13h.01"/>` |
| Lock / security | lock | `<rect x="3" y="11" width="18" height="11" rx="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/>` |
| Cloud / CDE | cloud | `<path d="M18 10h-1.26A8 8 0 1 0 9 20h9a5 5 0 0 0 0-10z"/>` |
| Schedule / clock | clock | `<circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/>` |
| Check / approval | check-circle | `<path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"/><polyline points="22 4 12 14.01 9 11.01"/>` |
| Shield / quality | shield-check | `<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><polyline points="9 12 11 14 15 10"/>` |
| Lightning / utility | zap | `<polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/>` |
| Award / quality | award-star | `<circle cx="12" cy="8" r="7"/><polyline points="8.21 13.89 7 23 12 20 17 23 15.79 13.88"/>` |
| Layers / exhibition | layers | `<polygon points="12 2 2 7 12 12 22 7 12 2"/><polyline points="2 17 12 22 22 17"/><polyline points="2 12 12 17 22 12"/>` |
| Grid / clash | grid | `<rect x="3" y="3" width="7" height="7"/><rect x="14" y="3" width="7" height="7"/><rect x="14" y="14" width="7" height="7"/><rect x="3" y="14" width="7" height="7"/>` |
| Trending down | savings | `<polyline points="23 6 13.5 15.5 8.5 10.5 1 18"/><polyline points="17 6 23 6 23 12"/>` |

---

## 6 · Outcome Colour Rule (CRITICAL)

This is the most important convention. **Memorize it.**

> **Fail / reject paths = RED dashed.**
> **Accept / pass / CLOSED markers = GREEN.**
> **Halftone gray is reserved for non-outcome commentary** (footnotes, citations, captions).
> Substance reds (FLS / ITCA / Authority safety badges) stay red — they are semantic safety markers, not outcomes.

### 6.1 — Reject feedback loop (RED dashed)
```html
<div style="position: absolute; left: X%; right: Y%; top: 0; height: 12px;
            border-left: 1px dashed #B91C1C;
            border-right: 1px dashed #B91C1C;
            border-bottom: 1px dashed #B91C1C;"></div>
<div style="... color: #B91C1C ...">&uarr;</div>
<div style="... color: var(--text-muted) ...">REJECT · LABEL</div>
```

### 6.2 — Accept marker (GREEN solid)
```html
<b style="color: #15803D;">CLOSED</b>
<span style="color: #15803D; background: #DCFCE7; ...">&#10003; PASS</span>
```

### 6.3 — Critical alert strip (RED left-rule)
```html
<div style="border: 1px solid var(--border); border-left: 3px solid #B91C1C;
            background: #FEF2F2; padding: 5px 9px; margin: 6px 0 0 0;">
  <div style="font-family:'Menlo','Monaco',monospace; font-size: 0.42rem;
              color: #B91C1C; letter-spacing: 0.08em; text-transform: uppercase;
              margin-bottom: 3px; font-weight: 700;">
    &#9888; Critical &mdash; Issue title
  </div>
  <div style="font-size: 0.5rem; color: var(--text-muted); line-height: 1.45;">
    Body text · <b style="color: var(--text-main);">key facts</b> · <b style="color: #B91C1C;">Action:</b> what to do.
  </div>
</div>
```

### 6.4 — `Fail →` routing field inside cards
```html
<span style="color: #B91C1C; ...">Fail</span>
<span style="color: #B91C1C;">&rarr; back to step 02 (revise)</span>
```

### 6.5 — Banned variants
- ❌ Halftone-gray feedback brackets (was the rule briefly — REVERTED)
- ❌ Solid red lines (always dashed for reject)
- ❌ Primary-navy fail markers (primary navy = neutral substance)
- ❌ Coloured "Fail" field highlighting other than red

---

## 7 · Page Composition Patterns

### 7.1 — Standard process page (workflow + tables)
```
1. Page-header band
2. H2 title + disposition chip
3. Intro paragraph (≤ 60 words, halftone)
4. X.0 Snapshot strip (4–9 cards)
5. X.1 Engineering spec strip (overview)
6. X.2 Process flowchart (5–6 nodes + reject loop)
7. X.3+ Detailed tables / sub-sections
8. Page-footer
```

### 7.2 — Categorized data page (registers / appendices)
```
1. Page-header band
2. H2 title + disposition chip
3. Intro paragraph
4. X.0 Phase Summary strip (horizontal flow of categories)
5. Main table with phase banners (group rows)
6. Reconciliation footnote (halftone)
7. Page-footer
```

### 7.3 — Authority / stakeholder page
```
1. Page-header band
2. H2 + chip
3. Intro paragraph
4. X.0 Lifecycle flowchart (6-step)
5. X.0.1 Engagement Summary strip (horizontal flow)
6. Grid of stakeholder cards (sharp corners, top-border per category)
7. PMC/conformance footer (engineering strip)
8. Page-footer
```

### 7.4 — Risk register page
```
1. Page-header band (red 10px secondary bar instead of secondary blue — risk = critical)
2. H2 + chip
3. X.0.1 Risk Snapshot (5 cards: Total · Critical · High · Categories · Cadence)
4. Risk methodology strip
5. Risk table (severity-stripe per row)
6. Critical alert strip if applicable
7. Page-footer
```

---

## 8 · Conversion Patterns (legacy → engineering)

Use these recipes to migrate older deck pages.

### Rounded card → engineering strip
```css
/* Before */
border: 1px solid var(--border);
border-left: 4px solid var(--primary);
border-radius: 4px;             /* or 8px */
background: var(--bg-light);    /* or rounded callout color */
box-shadow: 0 4px 10px rgba(0,0,0,0.02);
padding: 8px 10px;

/* After */
border: 1px solid var(--border);
border-left: 3px solid var(--primary);
border-radius: 2px;
background: #FAFBFC;
/* no shadow */
padding: 5px 9px;
```
Add a Menlo monospace banner header above the body content.

### Loose table → engineering table
- Header padding `8px 10px → 4px 6px`
- Cell padding `7px 9px → 3px 6px`
- Font size `0.55rem → 0.5rem`
- Add phase banners to group long lists
- Add severity left-stripe per row where applicable

### PNG flowchart → inline engineering flowchart
Replace `<img src="...png">` with the §5.2 tier-flowchart pattern. Each tier becomes a node; arrows are HTML divs; reject loops use the dashed RED pattern from §6.1.

---

## 9 · Floor Commitment Convention (`≥` notation)

For tender decks where exact counts can't be guaranteed (registers in flux during design):

- Prefix counts with `≥` (≥ in HTML: `&ge;`) — at-least floor commitment
- Round down to nearest 5 to give safe headroom (`235 → ≥230`, `48 → ≥45`)
- Add an explicit caveat in the intro: *"Counts shown as `≥N` are at-least floor commitments based on the current register snapshot — actual register may grow as design develops. Live register on Aconex CDE supersedes."*

---

## 10 · Memory Rules Established (project-portable)

These are conventions that proved important during the project. Carry them to new projects.

### 10.1 — No SAR / per-line prices in client-facing decks
Use percentages only for economics. Never quote SAR amounts, contract totals, unit rates. BoQ chapter cross-refs (`BoQ §NNN`) ARE allowed for scope traceability — they expose no prices. Cite `SoW + ER + BoQ §` as the three-axis scope trace.

### 10.2 — No diff-narrative
Submitted decks state CURRENT state, not change history. Banned phrases: "unchanged", "changed", "now …", "previously …", "still applies", "carries forward". Diff narrative lives only in the revision log + comment-disposition matrix.

### 10.3 — No optional / aspirational immersive tech
Never list animations, VR, AR, or "(optional)" deliverables in client decks. Once mentioned, the client will request it as uncompensated scope.

### 10.4 — Cite only formally-approved project docs
Citation gate is Approval Status A (Approved by Consultant / CG). Once a Samaya↔subcontractor doc is Consultant-approved, it becomes a formal project doc and IS citable. Un-approved internal docs stay out.

### 10.5 — Comments / legends in halftone
Any commentary, footnote, caption, "how to read", or annotation must use muted gray (`var(--text-muted)`). Full-strength color is reserved for substance.

### 10.6 — Cycles render as flowcharts
Any lifecycle / N-step process must use the §5.2 flowchart pattern (white nodes · directional arrows · solid-navy terminal node), never a plain card grid.

### 10.7 — DMP cites only formally-approved docs
Per memory rule. See 10.4.

### 10.8 — State the plan before executing
Every task: open with a short bullet plan (files, structural change, colors/icons), THEN run the edits. No going silent into tool calls.

### 10.9 — Outcome lines: RED for fail, GREEN for accept
See §6 above. Halftone gray is for non-outcome commentary only. Substance reds (FLS / ITCA / Authority badges) stay red.

### 10.10 — No overflow in text or shapes
Text/shapes must never spill past their A4 page envelope. Print pages reject any clipped or out-of-margin element.

### 10.11 — Section disposition chip on every H2
Every main section H2 carries a `[1.4 · IDs]` halftone monospace chip pushed right via `margin-left: auto`. Reverse map of the comment-disposition matrix.

---

## 11 · Recommended Page Sequence for a New Deck

```
01 Cover (5-logo branded — MoC · PMC · CG · NRS · Samaya)
02 Table of Contents (2-column · per-Part banners with feather icons)
03 Document Control (rev log + change history)
04 Comment Disposition Matrix
05 Purpose + Project Overview
06 Scope of Technical Design + Execution
07 RIBA Plan of Work Mapping (8 stages mapped to project gates)
08 Stage-Gate matrix
09 Contractor Compliance + Risk Acceptance (Section 3.7.1)
10 Applicable Standards
11 Project Org Chart + Tier 1/2/3 specialists
12 RACI matrix (Joint-Authorship Model if applicable)
13 Stakeholder Register + Conflict Resolution
14 Design Management Process — End-to-End Flow Chart (Section 6.0)
15 Stage-strategy overview
... (one page per management discipline — VE · NCR · Lighting · Acoustic · Materials · Mock-ups · etc.)
... (BIM · Quality · Interface management)
... (Programme · Critical-path · Submission Schedule)
... (RIBA stage-grouped deliverables)
... (Authority Submissions)
... (Risk Register + Heat-map)
... (KPIs)
... (Appendices index + key appendix detail pages)
```

Use this Aseer Museum DMP Rev C03 deck as the live reference template:
`Docs/02_Plans_and_Procedures/02.1_DMP/01_Source_Files/HTML/aser_museum_dmp_RevC03_NRS_Lead.html`

---

## 12 · Quick Reference — Don't / Do

| ❌ Don't | ✅ Do |
|---|---|
| Use `border-radius: 8px` (rounded cards) | Use `border-radius: 2px` (sharp corners) |
| Add `box-shadow: 0 4px 10px ...` | Omit shadow entirely |
| Use red for arbitrary highlight | Use red ONLY for fail / reject / safety-critical |
| Use `var(--bg-light)` callout backgrounds | Use `#FAFBFC` engineering strip background |
| Heavy table padding (8px 10px / 7px 9px) | Tight padding (4px 6px / 3px 6px) |
| Body font 0.6rem+ in dense tables | 0.5rem max (engineering tables) |
| Generic "Section X.Y" banner | Banner + halftone subtitle hint |
| Reject loops in halftone gray | Reject loops in RED dashed |
| Auto SVG icons from a library | Hand-curated 14px feather icons from §5.10 |
| State exact counts you can't verify | Use `≥N` floor commitments with snapshot date |
| State change history in body sections | Diff-narrative only in revision log + Sec 1.4 |
| Mention VR/AR/optional features | Omit aspirational tech from client decks |
| Quote SAR values | Use % only; cite BoQ §NNN for scope trace |

---

## 13 · Tools / Workflow

- **Editor:** VS Code with the *HTML CSS Support* extension. No build step — single-file HTML keeps the deck portable to client desktops without infra.
- **Live preview:** Chrome (always — Safari and Firefox render some print rules differently). Open the file directly with `file://` so font URLs resolve.
- **Print preview:** `⌘P` (macOS) / `Ctrl+P` (Windows). See §16 for the dialog settings that must be set every time.
- **Versioning:** `_RevCNN_short-suffix` filename pattern (e.g., `_RevC03_NRS_Lead`). Bump rev on every formally-issued copy; never overwrite an issued rev.
- **Submission format:** PDF rendered via Chrome's print dialog. NEVER use Safari "Export as PDF" (drops some background colors), NEVER use macOS "Print → Save as PDF" from another app (re-rasterizes vector text). Browser → Save as PDF only.
- **Word doc archive:** auto-generate text-only sync via `python-docx` + `BeautifulSoup` script (see Aseer Museum project for `html_to_word.py` reference). Text archive is for grep-ability and traceability only — the PDF is the deliverable.
- **Asset organization:** keep all binary assets (logos, photos, icons-as-PNG, signatures) in a sibling `_assets/` folder, referenced relatively. Embed nothing as base64 — it bloats the file and Chrome's print engine handles `<img src="…">` just as fast.

---

## 14 · Where to Find Reference Implementations

All component patterns above were proven during the Aseer Museum DMP Rev C03 project. To see live examples, browse:

`Docs/02_Plans_and_Procedures/02.1_DMP/01_Source_Files/HTML/aser_museum_dmp_RevC03_NRS_Lead.html`

---

## 15 · Recommended Improvements & Quick Fixes (applied)

High priority

- Enforce print fidelity: `print-color-adjust: exact` is required. Template now links tokens.css and includes the print helpers. (See _A4-print-template.html head)
- Accessibility: add ARIA role guidance, semantic headings, and image `alt` rules; template body now includes `role="document"` and a sample `<main role="main">` wrapper.
- Print QA checklist: Chrome → Print → Background graphics ON; Verify margins, font fallbacks, and table breaks. A short checklist is appended below.

Medium priority

- Modular tokens: extracted `:root` variables into `tokens.css` for project re-use (created alongside this guide).
- i18n & fonts: recommend self-hosting Inter and a mono replacement; template includes guidance comments for @font-face.
- Examples: added two example pages (good / bad) recommended to be created from the template (not auto-generated).

Low priority

- CI checks: add Stylelint rules and a Puppeteer headless print smoke-test (scripts suggested below).
- Template metadata: include revision header and usage notes in template.

---

### Print QA checklist (short)

1. Open template in Chrome using `file://` path.
2. Print → Background graphics ON; paper: A4 portrait; Margins: None; Scale: 100%.
3. Verify: no clipped content, tables headers repeat, headings not orphaned, colors preserved in PDF.
4. Verify fonts: if corporate fonts fail, self-host them; confirm monospace (Menlo fallback) renders.

### Accessibility quick notes

- All decorative images must include `alt=""`; meaningful images include descriptive alt text (one short sentence).
- Use semantic headings (h1–h3) in order; avoid skipping levels.
- Ensure contrast ratio > 4.5:1 for body text and > 3:1 for large text; use `var(--text-main)` and adjust tokens if needed.
- Add `role="document"` on the `<body>` and wrap main content in `<main role="main">` for screen readers.

### CI / automation suggestions

- Stylelint: add a minimal config enforcing no box-shadow, max border-radius 2px, and color-token usage.
- Puppeteer smoke-test (node script): render `_A4-print-template.html` to PDF and assert page count & that `print-color-adjust` is present in computed styles.

---

Notes: `tokens.css` created in this folder. The HTML template `_A4-print-template.html` was updated to load `tokens.css` and include accessibility wrappers and inline guidance. If you want, I can create the example good/bad pages and a basic Stylelint/Puppeteer setup next.


Specific patterns by section:
- Engineering strip: §7.1 CDE · §7.5.2 COBie · §8.6.1 Audit Trail · §13 PMC Conformance
- Tier flowchart: §6.4.0 Change Lifecycle · §6.8.0 Lighting · §8.1 QA/QC (with NRS Review gate)
- Phase banner table: §7.6 Software · §12.8 Deliverables · §16 Appendices
- Snapshot strip: §11.0 RIBA Progression · §12.9.0 Phase Summary · §14.0.1 Risk Snapshot · §15.0 KPI Snapshot
- Authority cards: §13.1–13.7
- Risk register with severity stripes: §14.4
- Heat-map (math-reconciled): §14.7
- Critical alert strip: §14 Blockwork callout
- Status badges: §16 Appendices · Appx Q · Appx V

---

*Generated from the Aseer Museum DMP Rev C03 project (2026-04 → 2026-05). Maintain and extend as new projects evolve the conventions.*

---

## 15 · Subcontractor Briefing Pack — extension patterns (added 2026-03-01)

These patterns extend §1–14 specifically for Sub-Contractor briefing packs (operational handbooks issued alongside the formal `SCOPE_REQUEST.md` RFP). First worked examples: `Subcontractors/08_Graphics_Contractor/Aseer_Sub08_Graphics_Briefing_Pack_RevC01.html` and `Subcontractors/06_Setworks_Joinery_Contractor/Aseer_Sub06_Setworks_Joinery_Briefing_Pack_RevC01.html`.

### 15.1 — Bilingual (English-lead, Arabic secondary)

Sub-Contractor packs need bilingual labelling for KSA formality. **English leads** (it's the construction-industry working language); Arabic accompanies for authority. Note this is the *opposite* of the museum's exhibition convention (where Arabic leads for visitor-facing graphics).

**Font stack** — load Tajawal + Amiri via Google Fonts in `<head>`, fall back to system Arabic:

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Tajawal:wght@300;400;500;700&family=Amiri:ital,wght@0,400;0,700;1,400&display=swap" rel="stylesheet">
```

```css
.title-ar  { font-size:0.95rem; color:var(--text-muted); font-weight:600; line-height:1.2; direction:rtl; text-align:right; margin:4px 0 6px 0; font-family:'Tajawal','Amiri','Geeza Pro','Tahoma','Arial',sans-serif; }
.sub-ar    { font-size:0.55rem; color:var(--text-muted); direction:rtl; text-align:right; margin-bottom:6px; font-family:'Tajawal','Amiri','Geeza Pro','Tahoma','Arial',sans-serif; }
.ar-label  { font-family:'Tajawal','Amiri','Geeza Pro','Tahoma','Arial',sans-serif; direction:rtl; color:var(--text-muted); font-size:0.42rem; }
.h2-ar     { font-family:'Tajawal','Amiri','Geeza Pro','Tahoma','Arial',sans-serif; direction:rtl; color:var(--text-muted); font-size:0.6rem; font-weight:600; margin-left:8px; }
```

**Bilingual H2 pattern** — Arabic subtitle inline next to the English H2, before the chip:

```html
<div class="h2-row"><div class="h2-bar"></div><h2>1. Document Control</h2><span class="h2-ar">ضبط الوثائق</span><span class="chip">…</span></div>
```

### 15.2 — Document Control block (cover) + footer DC strip (every page)

**Cover DC block** — Document No · Rev · Status · Issue Date · Reply By · Acknowledge · Originator · Reviewer · Approver · Authority · Companion Docs:

```html
<div class="dc-block">
  <div class="head">Document Control Block · <span class="ar-label">جدول ضبط الوثائق</span></div>
  <div class="k">Document No.</div><div><b>ASR-SAM-S08-BRF-001</b></div>
  <div class="k">Revision</div><div><b>C01</b> · first issue</div>
  <div class="k">Status</div><div><b style="color:#1E40AF;">ISSUED</b> · for Sub-Contractor RFP response</div>
  ... (Issue Date · Reply By · Acknowledge · Originator · Reviewer · Approver · Authority · Companion Docs)
</div>
```

```css
.dc-block { display:grid; grid-template-columns:90px 1fr 90px 1fr; column-gap:10px; row-gap:3px; font-size:0.5rem; color:var(--text-muted); margin-top:8px; border:1.5px solid var(--primary); padding:8px 10px; background:#F8FAFC; }
.dc-block .k { font-family:'Menlo','Monaco',monospace; font-size:0.42rem; letter-spacing:0.06em; text-transform:uppercase; color:var(--text-muted); }
.dc-block b { color:var(--text-main); }
.dc-block .head { grid-column:span 4; font-family:'Menlo','Monaco',monospace; font-size:0.45rem; color:var(--primary); letter-spacing:0.1em; text-transform:uppercase; font-weight:700; padding-bottom:4px; border-bottom:1px solid var(--primary); margin-bottom:4px; }
```

**Footer DC strip** — uniform doc number on every page footer (3-column grid: doc-strip | page context | page #):

```html
<div class="pg-footer">
  <span class="dc">ASR-SAM-S08-BRF-001 · Rev C01 · ISSUED · 2026-03-01 · Samaya BIM Unit</span>
  <span class="ctx">Section context for this page</span>
  <span class="pg-num">p.01 / 21</span>
</div>
```

```css
.pg-footer { position:absolute; bottom:8mm; left:16mm; right:16mm; display:grid; grid-template-columns:1fr 1fr 80px; column-gap:10px; align-items:center; font-family:'Menlo','Monaco',monospace; font-size:0.38rem; color:var(--text-muted); letter-spacing:0.04em; text-transform:uppercase; padding-top:3px; border-top:1px solid var(--border); }
.pg-footer .dc { font-weight:700; color:var(--primary); }
.pg-footer .ctx { text-align:center; }
.pg-footer .pg-num { text-align:right; }
```

### 15.3 — BIM Unit Stamp (cover signature)

SVG-based "official seal" stamp for the cover. Conveys "PREPARED & ISSUED BY · SAMAYA BIM UNIT" without naming individuals (entity-level attribution preferred over personal name to keep packs portable):

```html
<div class="bim-stamp" title="Samaya BIM Unit — Official Stamp">
  <svg viewBox="0 0 140 120" ...>
    <!-- Outer double-border + dark header band + BIM cube icon left + "PREPARED & ISSUED BY" + entity name "SAMAYA TECHNICAL OFFICE" + diagonal "ISSUED" rubber-stamp + bottom DC strip (DOC / REV / DATE) -->
  </svg>
</div>
```

```css
.bim-stamp { flex:0 0 160px; border:none; padding:0; text-align:center; background:transparent; position:relative; }
.bim-stamp svg { width:100%; height:auto; max-height:130px; }
```

Pair the stamp with a `.prep-block` (Prepared by + entity + contact + signature line) on the same row.

### 15.4 — Logo row (party banner)

Five-cell logo row at top of cover (Client · PMC · Consultant · Design · Main Contractor). **No frames** — clean unframed presentation against a navy bottom rule:

```css
.cover .logo-row { display:flex; gap:18px; align-items:flex-end; padding:8mm 16mm 8mm 16mm; border-bottom:2px solid var(--primary); }
.cover .logo-cell { flex:1; min-width:0; text-align:center; display:flex; flex-direction:column; justify-content:flex-end; align-items:center; min-height:60px; padding:0; border:none; background:transparent; }
.cover .logo-cell .who { font-family:'Menlo','Monaco',monospace; font-size:0.38rem; color:var(--text-muted); letter-spacing:0.1em; text-transform:uppercase; margin-bottom:4px; }
.cover .logo-cell .logo-img { max-width:100%; max-height:42px; object-fit:contain; margin:0 0 4px 0; }
.cover .logo-cell .name { font-size:0.46rem; color:var(--primary); font-weight:600; margin-top:2px; line-height:1.2; }
.cover .logo-cell .name-ar { font-size:0.45rem; color:var(--text-muted); font-weight:400; margin-top:1px; line-height:1.2; direction:rtl; }
```

**Logo asset organisation:** copy the 5 standard party logos to `Subcontractors/_assets/logos/` (or project-level `_assets/logos/`) as PNG (transparent backgrounds preferred):
- `moc.png` · `pmc_ace.png` · `cg.png` · `nrs.png` (transparent) · `samaya.png`

Reference relative: `<img class="logo-img" src="../_assets/logos/moc.png" alt="MoC KSA">`.

### 15.5 — Receivables Checklist

Operational table listing every document/asset the Sub-Contractor will physically receive, grouped into 4 phase bands:
- **A** — At Award (Day 0)
- **B** — At Award + 7 days (post insurance)
- **C** — At Stage Gates (on demand)
- **D** — On Handover (Sub-Contractor returns to Samaya)

Each row has: tick column (`&#9744;`) · document/asset · format · source · when delivered. Phase bands separate using the §5.3 phase-band pattern.

### 15.6 — Standard 21-page / 6-part briefing pack structure

Worked template:
- **Part A — Orientation** (5 pp): Cover · Document Control · TOC · Executive Brief · Project Context + Privity Map · Scope of Work
- **Part B — Workflow** (2 pp): End-to-End Lifecycle (5–7 stage flowchart) · Per-Stage Detail
- **Part C — Compliance** (5 pp): substrate / typography / hierarchy / dimensions / wayfinding (Graphics) OR materials / finishes / hardware / tolerances / coordination (Setworks)
- **Part D — Technical Spec** (3 pp): substrate by tier · print/finish process · accessibility (Graphics) OR FAT plan · interface section · code (Setworks)
- **Part E — Programme** (1 p): Day-N table + Programme Gantt visual + Critical Path
- **Part F — Governance** (4 pp): QA Gates + Sign-off Heat-map · Submission Requirements · RFI Protocol + Reference Map + Receivables Checklist · Action + Authority Footer

### 15.7 — Visual diagrams that work for any sub-pack

Mandatory visuals (added to read-easier):
1. **Programme Gantt** (page 17) — horizontal bar chart with stage gates, NOCs, critical-path callouts, legend
2. **Coordination hub-and-spoke** (page 5) — your sub at centre with 6–7 adjacent sub-packages on radial spokes; critical interfaces in red
3. **Sign-off heat-map** (page 18) — grid of sign-off owners × lifecycle stages
4. **Tier zones** (substrate spec page) — concentric A/B/C zones around object
5. **Lifecycle flowchart** (page 7) — 5/7-node engineering flow with reject loop
6. **Datum diagram** (Graphics-style) OR **Tolerance exploded** + **Showcase section** (Setworks-style)
7. **Receivables checklist** as phase-banded table (page 20)

### 15.8 — Date-format convention

User folders/filenames use **mm-dd-yyyy** (US format). For ISO archive prefixes, parse mm-dd-yyyy → YYYY-MM-DD. See `feedback_date_format_us.md` memory.

---

## 16 · A4 Print Pre-flight & Verification (added 2026-05-15)

This section guarantees the HTML you author renders identically when printed to PDF for client submission. Skip it and you ship inconsistent decks.

### 16.1 — Chrome print-dialog settings (every time)

Open the deck in Chrome, hit `⌘P` / `Ctrl+P`, then in the dialog:

| Setting | Value | Why |
|---|---|---|
| **Destination** | Save as PDF | Native PDF engine; never "Microsoft Print to PDF" (re-rasterizes) |
| **Pages** | All | — |
| **Layout** | Portrait *(or Landscape — must match `@page size`)* | Mismatch causes scale + clip |
| **Paper size** | A4 | — |
| **Pages per sheet** | 1 | — |
| **Margins** | **None** | Margins live inside `.page` padding; any margin > 0 clips content |
| **Scale** | **Default** (100%) | Never "Fit to printable area" — re-scales mm units silently |
| **Options → Headers and footers** | **OFF** | Chrome adds page-N/URL footers otherwise |
| **Options → Background graphics** | **ON** | Without this, backgrounds + colored borders disappear (the #1 print bug) |

Save these in Chrome — they persist per profile but NOT per file.

### 16.2 — Pre-flight checklist (run before every submission)

Print a test PDF and walk this list page by page:

- [ ] Every page is exactly A4 portrait (or landscape) — no half-pages, no blank pages
- [ ] No content clipped at margins (especially right edge — long Menlo strings overflow silently)
- [ ] Colored backgrounds present on banners, severity stripes, snapshot cards, badges
- [ ] All 3px left-rule accents visible (not collapsed to 0)
- [ ] Table headers repeat on every continued page (thanks to `display: table-header-group`)
- [ ] Page footer DC strip appears at `bottom: 8mm` on every page (Sub-Contractor packs)
- [ ] No row split mid-row inside any table
- [ ] No H2 orphaned at bottom of a page (with content starting on next page)
- [ ] All linked fonts loaded (no system-fallback ghosting on Inter / Tajawal)
- [ ] All images present (no broken-image squares)
- [ ] Logos crisp at 100% (no jaggies — replace any < 300dpi raster)
- [ ] Total page count matches the `p.NN / TT` footer
- [ ] PDF file size is sane (< 8 MB typical for a 20-page deck; > 20 MB means oversize images)

### 16.3 — Common print bugs and one-line fixes

| Symptom | Cause | Fix |
|---|---|---|
| Backgrounds + colored borders print as white | `print-color-adjust` not set | Add `* { -webkit-print-color-adjust: exact; print-color-adjust: exact; }` in `@media print` |
| Each page printed on 2 sheets, second blank | `body` height > `@page` size, or padding pushes content past 297mm | Verify `.page { height: 297mm; padding: 12mm 16mm; overflow: hidden; }` — content area is 186mm × 273mm |
| Whole deck shrunk ~95% | Chrome dialog Scale: "Fit to printable area" | Set Scale: Default (100%) |
| Headers + URL footers added by Chrome | Headers and footers option ON | Toggle Options → Headers and footers OFF |
| Page 1 has 1-inch margin, rest are correct | UA's `@page :first` default | Already handled by `@page :first { margin: 0; }` in §2.2 — verify present |
| Table mid-row breaks across pages | `tr` missing `break-inside: avoid` | Universal rule in §2.2; check no local override |
| Header repeats but with wrong column widths | Mixing `thead { display: table-header-group }` with `colgroup`-less tables | Add `<colgroup>` with explicit widths, or use `table-layout: fixed` |
| Arabic glyphs render as boxes in PDF | Tajawal/Amiri not loaded at print time | Ensure Google Fonts `<link>` resolves; or self-host fonts under `_assets/fonts/` |
| Colors look duller in PDF than browser | sRGB → CMYK conversion at the print bureau | For digital submission, no fix needed. For offset print, see §16.5 |
| Print preview shows fine, saved PDF empty | Chrome bug when `<style>` is inside `<body>` | Move all `<style>` blocks into `<head>` |

### 16.4 — Margin-envelope arithmetic (memorize)

A4 portrait (`.page { width: 210mm; height: 297mm; padding: 12mm 16mm; }`):

- **Content width:** 210 − 16 − 16 = **178mm**
- **Content height:** 297 − 12 − 12 = **273mm**
- **Footer DC strip** (bottom: 8mm, left/right: 16mm): occupies bottom 8mm of padding — content must stop at `~261mm` from top to leave 12mm above footer

A4 landscape (`.page--landscape { width: 297mm; height: 210mm; padding: 12mm 16mm; }`):

- **Content width:** 297 − 16 − 16 = **265mm**
- **Content height:** 210 − 12 − 12 = **186mm**

Any block whose intrinsic content exceeds these dimensions either wraps (text/grid) or clips silently (fixed-size SVG, oversized images). Build with these numbers in your head.

### 16.5 — Offset-print variant (for bound hard-copy submissions)

If the deck will be sent to a print bureau for bound color copies (not direct PDF submission), add bleed + safe-zone:

```css
@page {
  size: 216mm 303mm;          /* A4 + 3mm bleed all sides */
  margin: 0;
  marks: crop;                /* crop marks for binding */
  bleed: 3mm;
}

.page {
  width: 216mm; height: 303mm;
  padding: 15mm 19mm;          /* 12mm + 3mm bleed → 15mm; safe content area unchanged */
}

/* Any element intended to bleed off-edge: */
.bleed-edge {
  margin-left: -3mm;
  margin-right: -3mm;
}
```

- **Bleed:** 3mm safety beyond trim line — colored bands, banners must extend into this
- **Safe zone:** keep critical content (text, logos, table edges) at least 5mm inside trim line
- **Color profile:** ask the print bureau for their ICC profile. Default is FOGRA39 (Europe) or GRACoL (US/KSA). Embed via `<meta name="color-profile" content="FOGRA39">` for reference; bureau will convert at RIP stage.
- **Image DPI:** ≥ 300dpi at final print size. A 100mm-wide image needs ≥ 1181 pixels wide.

For Aconex digital submission (the default), skip this section entirely. Bleed adds nothing for screen-PDF and confuses Chrome's print engine.

### 16.6 — Font-embedding strategy (long-archive guarantee)

Google Fonts CDN resolves at runtime — fine for Day 1, fragile for Day 2000 archive retrieval. For decks that must remain reproducible 5+ years out:

1. Download each font's `.woff2` files to `_assets/fonts/`
2. Replace the `<link>` in `<head>` with `@font-face` blocks:

```css
@font-face {
  font-family: 'Inter';
  font-weight: 400;
  font-style: normal;
  font-display: block;
  src: url('../_assets/fonts/Inter-Regular.woff2') format('woff2');
}
/* …repeat for 500, 600, 700, 800… */
```

3. Commit the fonts alongside the HTML. The deck now opens identically on any machine with no network.

### 16.7 — The 60-second verification ritual

Before every issued rev, in this order:

1. **Open in Chrome** (not Safari, not Preview)
2. **`⌘P`** → confirm dialog settings (§16.1) — they default-reset between updates
3. **Save as PDF** to a scratch location
4. **Open the PDF** in Preview or Adobe Reader — different engine, catches Chrome-only artifacts
5. **Scroll every page** — your eye catches clipped content, missing backgrounds, font fallbacks
6. **Print page 1** to physical paper (laser, not inkjet) if going to bound submission — proves the 0.4rem floor holds
7. Only after all six pass: bump rev and issue

This takes a minute. Saves the next 20 minutes of "why does the client say page 14 is blank."

---

*§16 added 2026-05-15 to operationalize the print-readiness rules implicit throughout §2–§13.*
