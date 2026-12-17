# Overflow Skill — A4 Print-Ready HTML Page Overflow Fix

> Systematic method for diagnosing and fixing page overflow in A4 landscape/portrait HTML documents that use `width: 210mm; height: 297mm; overflow: hidden;` sections with fixed page footers.

---

## 1. Diagnosis Phase

### 1.1 Identify Overflow Severity

Open the HTML in a browser. Enable DevTools → Print Preview (or use `window.print()`). For each `<section class="page">`:

- **Green** — content ends well inside the page footer line. No action.
- **Amber** — content touches or overlaps the footer line by ~5-10mm. Compact class.
- **Red** — content extends 15mm+ past footer. Split or tight class.

### 1.2 Measure Overflow

In DevTools, select each `.page` section and check `scrollHeight` vs `clientHeight`:

```js
document.querySelectorAll('section.page').forEach((p, i) => {
  const over = p.scrollHeight - p.clientHeight;
  if (over > 0) console.log(`Page ${i+1}: ${over}px overflow (~${(over/3.78).toFixed(0)}mm)`);
});
```

> 1mm ≈ 3.78px at 96dpi screen. A4 height = 297mm; typical usable content area ≈ 270mm (after 12mm top/bottom padding + footer space).

### 1.3 Prioritise

| Priority | Condition | Strategy |
|----------|-----------|----------|
| Critical | > 30mm overflow (scrollHeight ≫ 297mm) | Split page or `.tight` class |
| High | 15-30mm overflow | `.compact` class + inline style tweaks |
| Medium | 5-15mm overflow | `.compact` class alone |
| Low | < 5mm overflow | May resolve with `.compact`; optional |

---

## 2. CSS Utility Classes

Add these to the document `<style>` block, **before** the `@media print` rule:

### 2.1 `.compact` — Moderate Compression (~15% space savings)

```css
.compact .sec-banner { margin: 4px 0 2px 0; padding-bottom: 1px; }
.compact .eng-table { margin-bottom: 3px; }
.compact .eng-table td { padding: 2px 5px; }
.compact .eng-table th { padding: 2px 5px; }
.compact .spec-strip { padding: 3px 7px; margin: 0 0 4px 0; }
.compact .spec-grid { row-gap: 1px; }
.compact .h2-row { margin-bottom: 3px; margin-top: 0; }
.compact .snapshot-grid { margin: 0 0 4px 0; }
.compact .page-header { margin-bottom: 6px; padding-bottom: 3px; }
.compact .raci-badge { width: 14px; height: 14px; line-height: 14px; font-size: 0.36rem; }
.compact h2 { font-size: 0.82rem; margin-bottom: 0; }
.compact .h2-bar { height: 26px; }
```

### 2.2 `.tight` — Aggressive Compression (~25% space savings)

```css
.tight .sec-banner { margin: 3px 0 1px 0; padding-bottom: 1px; }
.tight .sec-banner b { font-size: 0.54rem; }
.tight .eng-table { margin-bottom: 2px; }
.tight .eng-table td { padding: 1.5px 4px; font-size: 0.42rem; line-height: 1.25; }
.tight .eng-table th { padding: 1.5px 4px; font-size: 0.42rem; }
.tight .spec-strip { padding: 2px 6px; margin: 0 0 3px 0; border-left-width: 3px; }
.tight .spec-grid { row-gap: 0; font-size: 0.44rem; line-height: 1.35; }
.tight .spec-tag { font-size: 0.38rem; }
.tight .spec-hdr { font-size: 0.38rem; margin-bottom: 2px; }
.tight .h2-row { margin-bottom: 2px; margin-top: 0; }
.tight .h2-bar { height: 24px; }
.tight h2 { font-size: 0.78rem; }
.tight .page-header { margin-bottom: 4px; padding-bottom: 2px; }
.tight .raci-badge { width: 13px; height: 13px; line-height: 13px; font-size: 0.34rem; }
.tight .disposition-chip { font-size: 0.36rem; padding: 1px 4px; }
.tight .snapshot-card { padding: 3px 5px; }
.tight .snapshot-val { font-size: 0.62rem; }
.tight .snapshot-lbl { font-size: 0.32rem; margin-bottom: 0; }
.tight .snapshot-cap { font-size: 0.32rem; margin-top: 0; }
```

### 2.3 Applying Classes

Change the section tag:

```html
<!-- Before -->
<section class="page">

<!-- After (moderate overflow) -->
<section class="page compact">

<!-- After (severe overflow) -->
<section class="page compact tight">
```

Both classes can stack — `.compact` handles global spacings while `.tight` overrides specific values more aggressively.

---

## 3. Page Splitting (For 30mm+ Overflow)

When CSS compression alone cannot fix overflow, split the page.

### 3.1 Split Procedure

1. **Find the split point** — identify a `sec-banner` or natural content break roughly halfway through the overflowing page.
2. **Close the current page** — insert `</section>` after the last content element before the split point.
3. **Open a new page** — copy the header structure from the previous page:

```html
<!-- PAGE N+1 · SECTION X (2/2) -->
<section class="page">
  <header class="page-header">
    <div class="header-info">ASEER MUSEUM | SMP Rev 02 | SECTION X · TITLE (2/2)</div>
    <div class="header-logos"><img src="assets/samaya-logo-trans.png"></div>
  </header>

  <div class="h2-row">
    <div class="h2-bar" style="background: var(--accent);"></div>
    <svg><!-- section icon --></svg>
    <h2>X. Title (2/2)</h2>
    <span class="disposition-chip">SUBTITLE</span>
  </div>

  <div class="sec-banner"><b>X.N Sub-section Title</b><span>details</span></div>
  <!-- ... rest of content ... -->

  <footer class="pg-footer">
    <span class="dc">DOC-REF · Rev 02</span>
    <span class="ctx">Section X · Title (2/2)</span>
    <span class="pg-num">PAGE N+1 / TOTAL</span>
  </footer>
</section>
```

4. **Update the original page footer** — change context label to include "(1/2)":
   ```html
   <span class="ctx">Section X · Title (1/2)</span>
   <span class="pg-num">PAGE N / TOTAL</span>
   ```

### 3.2 Post-Split Renumbering

Every page footer `<span class="pg-num">PAGE X / Y</span>` must be updated:

```bash
# Example: renumbering from /20 to /21 total pages
sed -i '' 's|PAGE 02 / 20|PAGE 02 / 21|; s|PAGE 03 / 20|PAGE 03 / 21|; ...' FILE.html
```

Also update:
- **TOC page references** — find section→page number mappings in the Table of Contents
- **Document-level references** — e.g. "across 20 pages", "20-page comprehensive document"
- **Revision history** — e.g. "expanded to 20 pages"

---

## 4. Inline Style Tightening

For cards and flow elements that use inline `style=` attributes (which CSS classes cannot override), reduce directly:

| Property | Before | After | Savings |
|----------|--------|-------|---------|
| `padding` | `6px 8px` | `4px 6px` | ~25% |
| `font-size` | `0.5rem` | `0.46rem` | ~8% |
| `margin-top` | `4px` | `2px` | ~50% |
| `gap` | `5px` | `4px` | ~20% |
| Arrow `font-size` | `0.8rem` | `0.7rem` | ~12% |

Apply to approval-sequence cards, snapshot grids, and info panels within `.tight` pages.

---

## 5. Verification Checklist

After all fixes:

- [ ] All `<section class="page">` tags properly opened/closed (count opens = count closes)
- [ ] All `<span class="pg-num">PAGE X / Y</span>` have consistent Y total
- [ ] Page numbers are sequential (02, 03, 04... through final page)
- [ ] TOC section→page references match actual page assignments
- [ ] Document-level "N pages" references match total page count
- [ ] No duplicate section content (content not accidentally left on both pages after split)
- [ ] CSS `.compact` / `.tight` rules are syntactically valid (no missing `{` or `}`)
- [ ] Print Preview shows all content within page boundaries
- [ ] Footer line appears at consistent position across all pages

---

## 6. Decision Flowchart

```
Overflow > 30mm?
├── YES → Can content be split at a natural section break?
│   ├── YES → Split page (§3), then check remaining overflow
│   └── NO  → Apply .tight + inline style reductions (§4)
└── NO → Overflow > 15mm?
    ├── YES → Apply .compact (§2.1), re-check
    │   └── Still overflows? → Apply .tight (§2.2) + inline reductions (§4)
    └── NO → Overflow > 5mm?
        ├── YES → Apply .compact (§2.1)
        └── NO  → Acceptable, no action needed
```

---

## 7. Notes

- Never change the `@page { size: A4; }` or `.page { width: 210mm; height: 297mm; }` rules — these enforce print fidelity.
- The `.pg-footer` is absolutely positioned at `bottom: 10mm` — content must not extend past that line.
- `.compact` and `.tight` classes target descendant selectors — they cascade through all child elements on that page.
- When splitting a page mid-section, use "(1/2)" and "(2/2)" suffixes in headers and footers.
- Always verify in browser Print Preview (Cmd+P) before finalising.