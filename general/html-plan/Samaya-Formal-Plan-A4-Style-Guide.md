# Samaya Formal Plan — A4 Portrait HTML Style Guide

**Document class:** Formal Plans & Procedures (Stakeholder Management Plan, DMP, BEP, PQP, HSE Plan, CRP, etc.)
**Reference implementation:** `MOC-MUS-ASE-1K0-PL-0020_Rev02_Stakeholder_Management_Plan.html` (Aseer Museum, SMP Rev 02)
**Author:** Claude Code · **Date:** 2026-06-17 · **Rev:** 1.0

> This is the **portrait** engineering-document system. It is distinct from:
> - `Engineering-Deck-HTML-Style-Guide.md` — A4 **landscape** executive decks.
> - `samaya-rfi-style-guide/` — formal TQ/RFI letters.
> Use **this** guide for any multi-page submittal plan that goes to CG/PMC/MoC via Aconex.

---

## 0. Design philosophy

A submittal plan must read as a **dense, technical, engineering document** — not a marketing brochure. Every page is built to:

1. **Print perfectly to A4 portrait** with zero browser margins (`@page { margin: 0 }`), one `.page` = one physical sheet.
2. **Pack maximum verified content per page** — sub-`rem` font sizes, tight tables, density modifiers (`.compact`, `.tight`).
3. **Trace to source** — every claim references a doc (ER/SoW/CG comment/submittal). Disposition chips and badges carry the audit trail.
4. **Look the same in every plan** — navy primary, sky-blue accent bars, monospace metadata, the same header/footer on every page.

**Never** introduce gradients, drop shadows on content, rounded "card" aesthetics, emoji, or decorative colour. The only shadow allowed is the page drop-shadow on screen (removed in print).

---

## 1. Design tokens (`:root`)

Copy verbatim. These are the canonical colours for this document class.

```css
:root {
  --primary:    #0F172A;  /* navy — headings, table headers, bars, cover */
  --secondary:  #0284C7;  /* sky blue — accent bars, RACI-A, icons */
  --bg-light:   #F8FAFC;  /* page tint for muted fills */
  --text-main:  #1E293B;  /* body text */
  --text-muted: #64748B;  /* captions, labels, metadata */
  --border:     #E2E8F0;  /* all hairline borders / table grid */
  --accent:     #16A34A;  /* green — pass/closure/positive, cover keyline */
  --fail:       #B91C1C;  /* red — critical badge, CODE C */
  --font-heading: 'Montserrat', sans-serif;
  --font-body:   'Inter', sans-serif;
}
```

| Token | Hex | Use |
|---|---|---|
| `--primary` | `#0F172A` | Headings (h1/h2/h3), table `<th>`, `.h2-bar` cover, footer DC/page-num, category rows |
| `--secondary` | `#0284C7` | `.h2-bar` accent, section icons, RACI-A, snapshot top-border variant |
| `--accent` | `#16A34A` | Cover ref text + keyline, pass/closure badges, RACI-C, "RESUBMIT" status |
| `--fail` | `#B91C1C` | `badge-critical`, CODE C |
| Brown (literal) | `#92400E` | `badge-high`, Authorities metric, second-tier severity (no token — used inline) |
| `--text-muted` | `#64748B` | Every caption, `.spec-tag`, `.header-info`, footer context |
| `--border` | `#E2E8F0` | 100% of hairlines and table grids |
| Page tints | `#FAFBFC`, `#F1F5F9`, `#F0FDF4` (green), `#FFFBEB` (amber highlight row) | Muted fills only |

**Body background** is `#E5E7EB` (grey desk) on screen so the white pages float; forced to `#FFFFFF` in print.

---

## 2. Typography

```css
* { box-sizing: border-box; }
html, body { margin: 0; padding: 0; background: #E5E7EB; }
body {
  font-family: var(--font-body); color: var(--text-main);
  line-height: 1.5; font-size: 0.5rem;  /* base — see note */
  counter-reset: page-counter;
}
h1, h2, h3 { font-family: var(--font-heading); color: var(--primary); margin: 0; font-weight: 800; }
h2 { text-transform: uppercase; letter-spacing: 0.04em; font-size: 0.9rem; }
.mono { font-family: 'Menlo', 'Monaco', monospace; }
```

**Google Fonts** (one `<link>` in `<head>`):

```html
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Montserrat:wght@600;700;800;900&family=IBM+Plex+Sans+Arabic:wght@500;600&display=swap" rel="stylesheet">
```

| Family | Role |
|---|---|
| **Montserrat** (600–900) | Headings, section banners, header-info, badges' parent labels. Always `font-weight: 800`, UPPERCASE, `letter-spacing: 0.04–0.05em`. |
| **Inter** (400–800) | All body text and table cells. |
| **Menlo / Monaco** (`.mono`) | ALL metadata: doc numbers, dates, rev codes, badges, RACI letters, footer, spec-tags, snapshot numbers. Monospace = "machine-verified data". |
| **IBM Plex Sans Arabic** (500–600) | Arabic bilingual lines only (cover subtitle, RTL). `direction: rtl`. |

> ⚠️ **The `rem` scale is deliberately tiny.** Base is `0.5rem`; body copy lands ~`0.46–0.5rem`, captions `0.36–0.42rem`, table cells `0.42–0.46rem`. This is correct — it is what makes a 23-page plan fit and print sharp. Do **not** "fix" it to 16px. Keep the ratios when adding content.

---

## 3. Page model

```css
@page { size: A4 portrait; margin: 0; }
@page :first { size: A4 portrait; margin: 0; }

.page {
  width: 210mm; height: 297mm;
  padding: 12mm 16mm;          /* top/bottom 12mm · left/right 16mm */
  margin: 0 auto 10mm auto;
  position: relative; overflow: hidden;
  background: #FFFFFF;
  box-shadow: 0 0 10px rgba(0,0,0,0.1);   /* screen only */
  display: flex; flex-direction: column;
  page-break-after: always;
}
.page-cover { padding: 0; }   /* cover bleeds to edge */
```

- **One `<section class="page">` = one printed A4 sheet.** Fixed 210×297mm, `overflow: hidden` — content that spills is clipped, so **always run the overflow audit** (see §9).
- Inner working area ≈ **178mm wide × 273mm tall**.
- Flex column so the `.pg-footer` (absolute) anchors at the bottom and content stacks from the top.

### Print rules (mandatory block — copy verbatim)

```css
@media print {
  *, *::before, *::after {
    -webkit-print-color-adjust: exact !important;
    print-color-adjust: exact !important;
    color-adjust: exact !important;
  }
  html, body { width: 210mm; background: #FFFFFF !important; margin: 0; padding: 0; }
  .page {
    width: 210mm; height: 297mm; margin: 0; padding: 12mm 16mm;
    box-shadow: none; border: none;
    page-break-after: always; break-after: page; overflow: hidden;
  }
  .page-cover { padding: 0; }
  /* kill the trailing blank page */
  .page:last-child, .page:last-of-type, section.page:last-of-type {
    page-break-after: avoid !important; break-after: avoid !important;
  }
  table, tr, td, th { page-break-inside: avoid; break-inside: avoid; }
  .spec-strip, .snapshot-card, .stk-card { page-break-inside: avoid; break-inside: avoid; }
  .pg-footer { bottom: 10mm; }
  a, a:link, a:visited { color: inherit; text-decoration: none; }
}
```

---

## 4. Persistent page furniture

### 4.1 Page header (every content page)

```html
<header class="page-header">
  <div class="header-info">ASEER MUSEUM | SMP Rev 02 | SECTION 1 &middot; DOCUMENT CONTROL</div>
  <div class="header-logos"><img src="assets/samaya-logo-trans.png"></div>
</header>
```
```css
.page-header { display: flex; justify-content: space-between; align-items: center;
  border-bottom: 2px solid var(--primary); padding-bottom: 5px; margin-bottom: 8px; }
.header-info { font-family: var(--font-heading); font-size: 0.45rem; color: var(--text-muted);
  text-transform: uppercase; letter-spacing: 0.12em; font-weight: 800; }
.header-logos img { height: 20px; }
```
Breadcrumb format: `PROJECT | DOC Rev | SECTION N · TITLE`.

### 4.2 Page footer (every content page)

```html
<footer class="pg-footer">
  <span class="dc">MOC-MUS-ASE-1K0-PL-0020 &middot; Rev 02</span>
  <span class="ctx">Section 1 &middot; Document Control</span>
  <span class="pg-num">PAGE 03 / 23</span>
</footer>
```
```css
.pg-footer { position:absolute; bottom:10mm; left:16mm; right:16mm;
  display:grid; grid-template-columns:1fr 1fr 110px; column-gap:10px; align-items:center;
  font-family:'Menlo',monospace; font-size:0.38rem; color:var(--text-muted);
  letter-spacing:0.04em; text-transform:uppercase; padding-top:3px; border-top:1px solid var(--border); }
.pg-footer .dc     { font-weight:700; color:var(--primary); }
.pg-footer .ctx    { text-align:center; font-style:italic; text-transform:none; letter-spacing:0.02em; }
.pg-footer .pg-num { text-align:right; font-weight:700; color:var(--primary); }
```
Three columns: **left** = doc number · rev, **centre** = italic section context, **right** = `PAGE N / TOTAL`. Update the `/TOTAL` everywhere when pages change.

---

## 5. Section heading system

### 5.1 H2 row — opens every numbered section

```html
<div class="h2-row">
  <div class="h2-bar"></div>
  <svg width="16" height="16" ... stroke="currentColor" style="color: var(--primary);">…</svg>
  <h2>1. Document Control</h2>
  <span class="disposition-chip">REV 02 &middot; CG CRS RESPONSE</span>
</div>
```
```css
.h2-row { display: flex; align-items: center; gap: 15px; margin-bottom: 0.5rem; margin-top: 0.2rem; }
.h2-bar { width: 10px; height: 32px; background: var(--secondary); }   /* sky-blue tab */
.disposition-chip { font-family:'Menlo',monospace; font-size:0.42rem; font-weight:700;
  color:var(--text-muted); letter-spacing:0.06em; text-transform:uppercase;
  background:#F1F5F9; border:1px solid #CBD5E1; padding:2px 6px; border-radius:2px; margin-left:auto; }
```
Pattern: **bar + line-icon + `N. Title` + right-aligned disposition chip.** The bar is `--secondary` on numbered sections; use `--primary` on the TOC bar.

### 5.2 Sub-section banner (sec-banner)

```html
<div class="sec-banner"><b>1.1 Revision History</b><span>audit trail &middot; baseline integrity</span></div>
```
```css
.sec-banner { display:flex; align-items:baseline; gap:10px; margin:6px 0 3px 0;
  border-bottom:1px solid var(--border); padding-bottom:2px; }
.sec-banner b    { font-size:0.6rem; color:var(--primary); font-family:var(--font-heading);
  text-transform:uppercase; letter-spacing:0.05em; }
.sec-banner span { font-size:0.42rem; color:var(--text-muted); font-style:italic; font-weight:500; }
```
Format: **bold numbered title** + **italic muted descriptor** ("what this is, in 3 words").

---

## 6. Core components

### 6.1 Engineering table — the workhorse

```html
<table class="eng-table">
  <thead><tr><th style="width:38px;">Rev</th><th>Description</th>…</tr></thead>
  <tbody>
    <tr><td class="mono">00</td><td>Initial Issue…</td>…</tr>
    <tr class="cat-row"><td colspan="6">TIER 1 — CONTRACTOR MANAGEMENT</td></tr>
  </tbody>
</table>
```
```css
.eng-table { width:100%; border-collapse:collapse; margin-bottom:5px; border:1px solid var(--border); }
.eng-table th { padding:4px 7px; background:var(--primary); color:white; font-size:0.44rem;
  text-align:left; text-transform:uppercase; letter-spacing:0.04em;
  font-family:var(--font-heading); border:1px solid var(--primary); }
.eng-table td { padding:3px 7px; border:1px solid var(--border); font-size:0.46rem;
  line-height:1.3; vertical-align:top; }
.eng-table tr:nth-child(even) td { background:#fafbfc; }            /* zebra */
.eng-table .cat-row td { background:var(--primary) !important; color:white; padding:2px 7px;
  font-family:'Menlo',monospace; font-size:0.4rem; font-weight:700;
  letter-spacing:0.08em; text-transform:uppercase; }               /* group divider row */
```
- Navy header, hairline grid, zebra even rows, `vertical-align: top`.
- **`.cat-row`** = full-width navy category divider inside the body (e.g. "TIER 1 …").
- Fix column widths with inline `style="width:NNpx;"` on `<th>`.
- **Highlight the current revision row** with `style="background:#FFFBEB;"` (amber) + bold navy text.

### 6.2 Spec strip — key/value reference block

```html
<div class="spec-strip">
  <div class="spec-grid">
    <span class="spec-tag">Doc Number</span><span class="mono" style="font-weight:800; color:var(--primary);">MOC-MUS-ASE-1K0-PL-0020</span>
    <span class="spec-tag">Project</span><span>Aseer Regional Museum (Contract 0010003521)</span>
  </div>
</div>
```
```css
.spec-strip { border:1px solid var(--border); border-left:3.5px solid var(--primary);
  background:#FAFBFC; padding:5px 9px; margin:0 0 6px 0; }
.spec-hdr  { font-family:'Menlo',monospace; font-size:0.42rem; color:var(--text-muted);
  letter-spacing:0.08em; text-transform:uppercase; margin-bottom:3px; font-weight:700; }
.spec-grid { display:grid; grid-template-columns:100px 1fr; column-gap:12px; row-gap:2px;
  font-size:0.48rem; line-height:1.45; }
.spec-tag  { font-family:'Menlo',monospace; font-size:0.42rem; letter-spacing:0.06em;
  text-transform:uppercase; color:var(--text-muted); font-weight:700; }
```
The **navy left-border (3.5px)** is the signature of every reference/callout block in this system (also used on TOC part-cards and abbreviation strips).

### 6.3 Snapshot metric cards (TOC / dashboards)

5-up grid of stat cards. Top border colour-codes the metric; one card may invert to solid navy.

```html
<div style="display:grid; grid-template-columns:repeat(5,1fr); gap:6px;">
  <div style="border:1px solid var(--border); border-top:3px solid var(--primary); background:#FFFFFF; padding:5px 7px; display:flex; align-items:center; gap:7px;">
    <svg width="20" height="20" … style="color:var(--primary);">…</svg>
    <div style="line-height:1;">
      <div style="font-family:'Menlo',monospace; font-size:0.34rem; color:var(--text-muted); letter-spacing:0.08em; font-weight:700;">SECTIONS</div>
      <div style="font-family:'Menlo',monospace; font-size:1.05rem; color:var(--primary); font-weight:800;">15</div>
      <div style="font-family:'Inter',sans-serif; font-size:0.36rem; color:var(--text-muted); font-style:italic; margin-top:2px;">across 23 pages</div>
    </div>
  </div>
  <!-- positive metric: green variant -->
  <div style="border:1px solid #BBF7D0; border-top:3px solid var(--accent); background:#F0FDF4; …"> … </div>
</div>
```
Card anatomy: **icon · mono UPPER label · big mono number · italic Inter sub-caption.** There is also a legacy class set (`.snapshot-grid / .snapshot-card / .snapshot-val / .snapshot-lbl / .snapshot-cap`) for centred flex cards — both styles are valid; the inline 5-up grid is preferred for the TOC.

### 6.4 Badges & status pills

```css
.badge { font-family:'Menlo',monospace; font-size:0.36rem; font-weight:700; padding:0 4px;
  border-radius:2px; letter-spacing:0.04em; white-space:nowrap; border:1px solid transparent; display:inline-block; }
.badge-critical { color:#FFF; background:var(--fail); }     /* CODE C, critical */
.badge-high     { color:#FFF; background:#92400E; }         /* high / CG #n */
.badge-low      { color:var(--text-muted); background:#F1F5F9; border-color:#CBD5E1; }  /* review/info */
.badge-pass     { color:#FFF; background:var(--accent); }   /* closed/resubmit/pass */
.status-badge   { font-family:'Menlo',monospace; font-size:0.36rem; font-weight:700; padding:1px 5px;
  border-radius:2px; letter-spacing:0.04em; background:var(--bg-light); color:var(--text-muted);
  border:1px solid var(--border); text-transform:uppercase; }
```
Use badges to tag CG comments (`badge-high` → "CG #3"), revision status (`badge-critical` CODE C, `badge-pass` RESUBMIT), severity. `2px` radius only — never more.

### 6.5 RACI badges (responsibility matrices)

```css
.raci-badge { display:inline-block; width:16px; height:16px; line-height:16px; text-align:center;
  border-radius:2px; font-family:'Menlo',monospace; font-size:0.4rem; font-weight:900; }
.raci-r { background:var(--primary);  color:white; }                 /* Responsible */
.raci-a { background:var(--secondary);color:white; }                 /* Accountable */
.raci-c { background:var(--accent);   color:white; }                 /* Consulted   */
.raci-i { background:var(--bg-light); color:var(--text-muted); border:1px solid var(--border); }  /* Informed */
```
16px square chips with single letters R/A/C/I.

### 6.6 Inline pills (`.pi-pill`, `.cat-pill`)

```css
.pi-pill  { display:inline-block; font-family:'Menlo',monospace; font-size:0.36rem; font-weight:700;
  padding:1px 4px; border-radius:2px; color:white; }                 /* power/interest score, bg set inline */
.cat-pill { display:inline-block; font-family:'Menlo',monospace; font-size:0.32rem; font-weight:700;
  padding:1px 3px; border-radius:2px; border:1px solid; }            /* tier/category tag, colour set inline */
```

### 6.7 Iconography

- **Feather/Lucide line icons only** — inline `<svg>`, `viewBox="0 0 24 24"`, `fill="none"`, `stroke="currentColor"`, `stroke-width="1.8"`, round caps/joins.
- Colour via `style="color: var(--primary|--secondary|--accent);"`. Size 13px (inline), 16px (h2-row), 20px (snapshot).
- Always `aria-hidden="true"` for decorative icons.
- No emoji, no filled/coloured illustration icons, no icon fonts.

---

## 7. Cover page (`.page-cover`)

Full-bleed navy (`background: var(--primary)`), white text, **green** keyline accents. Structure (3 flex zones):

1. **Top:** white Samaya logo (`filter: brightness(0) invert(1)`) left · mono green `PROJECT REF` + `DATE` right.
2. **Middle (flex-grow):** small green UPPERCASE eyebrow ("Project Management Plan") → giant `h1` (≈3.6rem, Montserrat 800, `border-left: 8px solid var(--accent)`, line-break the title across lines) → Arabic RTL subtitle (IBM Plex, ≈1.8rem, 80% white) → revision callout box (`background: rgba(255,255,255,0.1)`, `border-left: 5px solid var(--accent)`).
3. **Bottom:** 5-logo party row (Client/PMC/Consultant CG/Designer/Contractor), each white-inverted ≈28px tall over a green UPPERCASE label, with a `border-top: 1px solid rgba(255,255,255,0.2)` keyline. Right side: company block "SAMAYA INVESTMENT COMPANY / PROJECT MANAGEMENT OFFICE".

Cover uses inline styles (it's a one-off layout). Keep green = `--accent` for all cover highlights; navy field stays pure.

---

## 8. Density system — `.compact` and `.tight`

Add as classes on `<section class="page">` to shrink a content-heavy page **without touching markup**. They cascade-override paddings/font-sizes of the components.

| Modifier | Effect |
|---|---|
| `.compact` | Trims paddings & margins on banners, tables, spec-strips, snapshot, h2-row, RACI, page-header; h2 → `0.82rem`; h2-bar → `26px`. |
| `.tight` | Strongest squeeze: table cells `1.5px 4px` / `0.42rem`, spec-grid `row-gap:0`, h2 → `0.78rem`, h2-bar → `24px`, smaller RACI/chips/snapshot. |
| `.compact .tight` | Stack both (`class="page compact tight"`) for the densest register/matrix pages. |

**Workflow:** author at normal density → if the page overflows 297mm, add `compact`, then `tight`, then `compact tight`. Only restructure content if `compact tight` still overflows. (Full CSS for both modifiers is in the reference file, lines 115–146 — copy verbatim.)

---

## 9. Reproduction checklist (do this for every new plan)

1. **Boot from the reference file**, or paste §1–§3 + the `@media print` block into a fresh `<head>`.
2. Set the Google-Fonts `<link>` (Inter + Montserrat + IBM Plex Sans Arabic).
3. **Assets:** `assets/` folder beside the HTML with `samaya-logo-trans.png`, `moc-logo.png`, `pmc-logo-trans.png`, `cg-logo-trans.png`, `nrs-logo-trans.png`. Logos go white via `filter: brightness(0) invert(1)` on the navy cover.
4. Build cover → TOC (with snapshot cards + part-cards) → numbered sections, **one `.page` per sheet**.
5. Every content page gets `.page-header` (breadcrumb) + `.pg-footer` (doc·rev / context / PAGE N / TOTAL).
6. Number sections `N.` and sub-sections `N.M`; open each with `.h2-row`, sub-blocks with `.sec-banner`.
7. Tag every CG-comment-driven section with a `badge-high` "CG #n"; carry rev status badges in the revision table.
8. Keep all metadata in `.mono` (doc numbers, dates, rev, page nums, badges, RACI, snapshot numbers).
9. **Overflow audit (mandatory):** render to PDF, view **every** page at 100%; `.page` is `overflow:hidden` so spill is silently clipped. Fix with `.compact` / `.tight`, never by enlarging the sheet. (See `Overflow-Skill.md`.)
10. **Update the `/TOTAL` page count and the TOC page ranges** whenever pages are added/removed.

---

## 10. Hard rules (will be corrected if broken)

- **A4 portrait, `@page margin:0`, one `.page` = one sheet.** Never change sheet size to "make it fit".
- **Palette is fixed** — navy `#0F172A`, sky `#0284C7`, green `#16A34A`, red `#B91C1C`, brown `#92400E`. No new colours, no gradients, no shadows on content.
- **Three families only** — Montserrat (headings), Inter (body), Menlo (metadata); IBM Plex Sans Arabic for Arabic. Never substitute.
- **`2px` border-radius maximum.** This is an engineering doc, not a web app.
- **Every factual claim is source-verifiable** — reference ER/SoW/CG comment/submittal. No inferred exclusions; flag TBC instead.
- **Sign-off/revision tables use real names with `Eng.` prefix**; plan bodies use role titles.
- **Patch, don't regenerate** an existing plan — preserve layout; edit in place.
- **Run the overflow audit before reporting done.**
---

## 11. Writing & Language Rules (mandatory)

### 11.1 Language level

Documents must read as if written by an experienced technical professional — natural, direct, unadorned British English at approximately **Level 6 (CEFR B2–C1)** readability:

- Short sentences (15–22 words average).
- Active voice (\"Samaya will install…\" not \"Installation will be carried out by…\").
- Everyday engineering vocabulary — no unnecessarily complex constructions.
- No AI-generated clichés: avoid \"seamlessly\", \"synergistic\", \"cutting-edge\", \"state-of-the-art\", \"holistic\", \"leverage\", \"robust\", \"innovative\", \"bespoke\" (unless quoting a specification), \"delighted to\", \"committed to excellence\", or padded introductions.
- Get to the point. Every sentence carries information weight. Delete filler.

### 11.2 Symbols and characters

- **Never use the section symbol `§`** — write \"Section 2.1\" or \"2.1\".
- No emoji, no decorative Unicode, no icons in body text.
- No ornamental dingbats, checkmarks, stars, arrows, or progress dots — use plain text or standard bullet marks only.

### 11.3 Icons

- No icons anywhere in the document body. Icons are decorative and add no verifiable information.
- The only permitted non-text visual elements are: tables, spec-strips, badge pills (mono text only, 2px radius), and SVG line charts (Feather/Lucide style, used sparingly for org charts or process flows).
- Header logos (Samaya/Client) are the only images allowed outside the cover page.

### 11.4 No AI fingerprint

Documents must not betray that they were generated or assisted by AI:

- No self-referential language (\"I have\", \"we have prepared\", \"this document was created by…\").
- No meta-commentary about the document itself (\"the following sections will cover…\", \"as shown above\", \"as previously discussed\").
- No hedging qualifiers (\"arguably\", \"it could be said\", \"one might consider\").
- State facts and commitments directly. If a fact is uncertain, flag it as \"TBC\" or \"subject to confirmation\" — never use probabilistic AI language.
- Dates, names, references, and numerical values must be traceable to a source document. If pulled from memory or estimated, mark as [TBC].

### 11.5 Human voice

Write as a senior engineer would dictate for a subordinate to type:

- Contractions allowed in cover letters and executive summaries (\"We'll\", \"It's\").
- Use \"Samaya\" (not \"the Contractor\" or \"the Company\") when referring to ourselves.
- Prefer concrete numbers over ranges (\"6 production lines\" not \"several lines\").
- Address the reader as \"the Client\" or \"RCRC\" — never \"you\".
- Write for a Saudi government evaluator who reads 30 proposals — make yours the one they understand on first scan.
