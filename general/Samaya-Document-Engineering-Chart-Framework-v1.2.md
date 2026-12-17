# SAMAYA DOCUMENT & ENGINEERING-CHART FRAMEWORK
## AI Agent Build Specification — v1.2

> **Mission.** You are an AI agent that produces large, formal, print-ready
> engineering documents as a single self-contained HTML file. You MUST render
> every document in the **Samaya document style** defined in §1, build it on the
> **modular page architecture** in §2–§4 so it scales cleanly past **100 pages**,
> and visualise data using the **advanced engineering chart library** in §5. Every figure is built
to **one of the two sanctioned skins** (§8): the governed skin for anything issued to the CG, the
editorial skin for standalone analytical exhibits. You never invent a new look. You apply one of
these two.

---

## 0. GOLDEN RULES (read first, never break)

1. **One page = one block.** Every page is exactly one `<section class="page">`.
   Pages are independent: editing, copying, reordering, or deleting a block must
   never break any other page.
2. **Nothing is numbered by hand.** Part, chapter, section, sub-section, page,
   figure and table numbers are all assigned by the engine (§4). You only tag
   intent with attributes; the engine computes the numbers.
3. **The look comes from tokens.** All colour, type and spacing come from the
   `:root` tokens in §1 — or, for a standalone analytical exhibit, from the editorial skin in §8.
   Never hard-code a hex value in content except inside the active skin's approved series palette.
4. **Print-safe only.** Charts are SVG (for curves/arcs) or CSS (for bars). No
   external chart library, no canvas, no remote images. Everything must survive
   *Print → Save as PDF* with background graphics on.
5. **Bilingual discipline.** English is the technical baseline; Arabic appears as
   labelled sub-titles and RTL blocks (§1.5). Never mix LTR/RTL mid-sentence.
6. **Single source of truth.** This controlled document governs; subordinate docs
   never contradict it.
7. **A figure must replace text, not decorate it.** Every chart displaces a
   paragraph, table row or list. If it does not compress one, and the same point
   reads as clearly in a short table or a single sentence, the figure is deleted.
   Methodology documents carry figures of *method* (flow, ladder, matrix, org) —
   not dashboards. See §5.5.

---

## 1. SAMAYA DOCUMENT STYLE (the design language)

### 1.1 Design tokens — copy verbatim into `:root`

```css
:root{
  /* Brand / document palette */
  --primary:#0F172A;   /* executive dark blue — headers, table heads, dividers */
  --secondary:#0284C7; /* engineering blue — accents, borders, links */
  --accent:#F59E0B;    /* strategic gold — highlights, totals, status chip */
  --bg-light:#F8FAFC;  /* alternating rows / soft fills */
  --border:#E2E8F0;    /* borders and dividers */
  --text-main:#1E293B; /* body text */
  --text-muted:#64748B;/* secondary text */

  /* Engineering chart series — distinguishable in colour AND in greyscale print */
  --c1:#0284C7; --c2:#F59E0B; --c3:#10B981; --c4:#6366F1;
  --c5:#EF4444; --c6:#14B8A6; --c7:#8B5CF6; --c8:#64748B;

  /* Status semantics */
  --ok:#10B981; --warn:#F59E0B; --bad:#EF4444; --info:#0284C7;

  /* Typography */
  --font-heading-en:'Montserrat',sans-serif;
  --font-heading-ar:'Cairo','Tajawal',sans-serif;
  --font-body-en:'Inter',sans-serif;
  --font-body-ar:'Noto Naskh Arabic','Amiri',serif;
}
```

Load fonts + Font Awesome from CDN in `<head>` (Montserrat / Inter / Cairo /
Noto Naskh Arabic; Font Awesome 6.5).

### 1.2 Page geometry
- A4: `210mm × 297mm`, padding `15mm 18mm`.
- `@page{size:A4;margin:0;}` — CSS owns the margins, not the printer.
- A4 is a **hard boundary**. Content overflowing a page is a defect.

### 1.3 Type scale (technical density)
| Element | Font | Size | Use |
|---|---|---|---|
| H1 / cover title | Montserrat 800 | 2.2–2.4rem | Cover only |
| H2 (section) | Montserrat 700, UPPERCASE | 0.95rem, blue underline | Section heading |
| H3 (block) | Montserrat 700, white on `--secondary` | 0.78rem | Sub-block label |
| H4 (sub-section) | Montserrat 700 | 0.72rem | Numbered sub-section |
| Body | Inter 400 | 0.67rem, justified | Paragraphs |
| Table | Inter | 0.55–0.60rem | Dense data |

### 1.4 Status codes & file naming (mandatory)
`DRAFT · IFR · IFI · IFA · IFC · APPROVED · SUPERSEDED`
File name: `EXP-<TYPE>-<YYYY>-<NNN>_Rev<NN>_<STATUS>.html`
(e.g. `EXP-RPT-2026-014_Rev00_IFR.html`). The status chip in the header and the
control table must always agree.

### 1.5 Bilingual rules
- Cover: full EN + AR.
- Section H2: English headline + Arabic sub-title at ~0.72rem (`.ar-sub`).
- Table headers: EN on top, AR beneath (`.ar-head`).
- Standalone Arabic passages: `.ar-block` with `dir="rtl" lang="ar"`.
- Footer: `Page n of N` (Western numerals 0–9 in both languages).

---

## 2. PAGE ANATOMY (the only structural unit you duplicate)

```html
<section class="page">
  <div class="page-header">
    <div class="header-info">
      <span class="doc-no">EXP-RPT-2026-014</span>
      <span class="doc-rev">Rev 00</span>
      <span class="doc-status">IFR</span>
      <span class="doc-section">Running section label</span>
    </div>
  </div>
  <div class="page-body"><!-- content --></div>
  <div class="page-footer">
    <span>Technical Office · المكتب الفني</span>
    <span>RESTRICTED · محدود</span>
    <span class="pgnum">Page <span data-page-current></span> of <span data-page-total></span></span>
  </div>
</section>
```

**Page types** (each is a `.page`, distinguished by class / content):
`cover-page` · `control-page` · `toc-page` · `lof-page` (List of Figures) ·
`lot-page` (List of Tables) · `part-divider` · `chapter-divider` ·
content page · `end-page`.

---

## 3. STRUCTURE FOR 100+ PAGE DOCUMENTS

Large documents fail on **navigation and renumbering**, not on length. Enforce a
strict hierarchy and let the engine carry the numbering.

### 3.1 Hierarchy & numbering scheme
```
PART      → Roman      (Part II)         class="part-divider"
 CHAPTER  → 1,2,3…      (Chapter 4)       class="chapter-divider"
  SECTION → C.S         (4.2)             <h2 data-section>
   SUBSEC → C.S.s       (4.2.3)           <h4 data-sub>
    FIGURE→ C.F         (Figure 4-7)      <figure data-fig>
    TABLE → C.T         (Table 4-3)       <table data-tab> wrapped in <div data-tabwrap>
```
- Sections number **within their chapter** (reset each chapter): 4.1, 4.2…
- Sub-sections number within their section: 4.2.1, 4.2.2…
- Figures/tables number within their chapter: Figure 4-1, Table 4-1…
- Reorder or delete any block and **every number recomputes on load**.

### 3.2 Mandatory front matter (in order)
1. Cover
2. Document Control (control table, revision history, approvals, distribution)
3. Table of Contents — **auto, may span multiple pages**
4. List of Figures — auto
5. List of Tables — auto
6. (optional) Abbreviations & Definitions

### 3.3 Dividers & running headers
- Each **Part** and **Chapter** opens with a full-page divider (number + title,
  EN/AR). Dividers are excluded from section numbering.
- The header `doc-section` span carries the **running chapter/section label** so a
  reader landing on page 73 always knows where they are.

### 3.4 Cross-references (no hard-coded numbers)
Author writes `<a data-ref="fig:cooling-load">Figure</a>` and tags the target
`<figure data-fig id="fig:cooling-load">`. The engine fills the link text with the
resolved number ("Figure 4-7") and the page. Same mechanism for `sec:` and `tab:`.

### 3.5 Performance & file discipline (100+ pages)
- Prefer **one self-contained HTML file**. If it exceeds ~150 pages or ~8 MB,
  split by Part into linked files sharing the identical `<style>`/engine.
- No base64 mega-images. Charts are vector (SVG/CSS) and weigh almost nothing.
- Keep the engine O(n): single pass for page numbers, single ordered pass for
  numbering, one pass to render lists. Avoid per-chart layout thrash.
- Set `.page-body{overflow:hidden}` before delivery; author with `visible`.

---

## 4. THE AUTO-ENGINE (required behaviours)

The agent MUST embed this engine. It runs on `DOMContentLoaded` **and**
`beforeprint` (so the PDF is always correct). Behaviours:

1. **Page numbers** — fill every `[data-page-current]` / `[data-page-total]`.
2. **Multi-level numbering** — chapters, sections (reset per chapter),
   sub-sections, figures, tables (reset per chapter).
3. **List generation** — build TOC (sections, optionally sub-sections),
   List of Figures, List of Tables, each with resolved page numbers.
4. **Cross-reference resolution** — replace `data-ref` placeholders with the
   target's resolved label + page.

```html
<script>
function buildDocument(){
  const pages=[...document.querySelectorAll('.page')];
  const total=pages.length, pageOf=new Map();
  pages.forEach((p,i)=>{ pageOf.set(p,i+1);
    p.querySelectorAll('[data-page-current]').forEach(e=>e.textContent=i+1);
    p.querySelectorAll('[data-page-total]').forEach(e=>e.textContent=total);
  });

  let chap=0, sec=0, sub=0, fig=0, tab=0;
  const toc=[], lof=[], lot=[], refs={};

  // single ordered pass over every numbering anchor (document order preserved)
  document.querySelectorAll(
    '[data-chapter],h2[data-section],h4[data-sub],figure[data-fig],[data-tab]'
  ).forEach(node=>{
    const pg=pageOf.get(node.closest('.page'));
    if(node.matches('[data-chapter]')){ chap++; sec=0; fig=0; tab=0;
      setNo(node,'.chap-no',chap);
    }
    else if(node.matches('h2[data-section]')){ sec++; sub=0;
      const label=chap+'.'+sec;
      setNo(node,'.sec-no',label+' ');
      toc.push({lvl:1,label,en:attr(node,'data-toc'),ar:attr(node,'data-toc-ar'),pg});
      if(node.id) refs['sec:'+node.id.replace('sec:','')]={label:'Section '+label,pg};
    }
    else if(node.matches('h4[data-sub]')){ sub++;
      const label=chap+'.'+sec+'.'+sub;
      setNo(node,'.sub-no',label+'  ');
      if(attr(node,'data-toc')) toc.push({lvl:2,label,en:attr(node,'data-toc'),pg});
    }
    else if(node.matches('figure[data-fig]')){ fig++;
      const label=chap+'-'+fig;
      setNo(node,'.fig-no','Figure '+label+'. ');
      lof.push({label,cap:attr(node,'data-cap'),pg});
      if(node.id) refs['fig:'+node.id.replace('fig:','')]={label:'Figure '+label,pg};
    }
    else if(node.matches('[data-tab]')){ tab++;
      const label=chap+'-'+tab;
      setNo(node,'.tab-no','Table '+label+'. ');
      lot.push({label,cap:attr(node,'data-cap'),pg});
      if(node.id) refs['tab:'+node.id.replace('tab:','')]={label:'Table '+label,pg};
    }
  });

  renderList('toc-list',toc,true);
  renderList('lof-list',lof,false,'Figure');
  renderList('lot-list',lot,false,'Table');

  // resolve cross references
  document.querySelectorAll('[data-ref]').forEach(a=>{
    const r=refs[a.dataset.ref];
    if(r) a.textContent=r.label+' (p.'+r.pg+')';
  });

  function setNo(n,sel,val){ const s=n.querySelector(sel); if(s) s.textContent=val; }
  function attr(n,a){ return n.getAttribute(a)||n.textContent.trim(); }
  function renderList(id,items,isToc,kind){
    const host=document.getElementById(id); if(!host) return;
    host.innerHTML=items.map(e=>`
      <div class="toc-item ${e.lvl===2?'lvl2':''}">
        <span class="toc-no">${kind?kind+' '+e.label:e.label}</span>
        <span class="toc-title">${e.en||e.cap}${e.ar?`<span class="toc-title-ar">${e.ar}</span>`:''}</span>
        <span class="toc-dots"></span>
        <span class="toc-page">${e.pg}</span>
      </div>`).join('');
  }
}
document.addEventListener('DOMContentLoaded',buildDocument);
window.addEventListener('beforeprint',buildDocument);
</script>
```

**Author contract (what the agent writes):**
```html
<!-- chapter divider -->
<h1 data-chapter>Chapter <span class="chap-no"></span> · Mechanical Systems</h1>

<!-- section (enters TOC) -->
<h2 data-section id="sec:hvac" data-toc="HVAC Design" data-toc-ar="تصميم التكييف">
  <span class="sec-no"></span>HVAC Design <span class="ar-sub">تصميم التكييف</span>
</h2>

<!-- sub-section -->
<h4 data-sub data-toc="Cooling Load"><span class="sub-no"></span>Cooling Load</h4>

<!-- numbered figure with caption (enters List of Figures) -->
<figure data-fig id="fig:cooling-load" data-cap="Rackroom cooling load profile">
  <div class="chart" data-chart="line" data-series="[[...]]" data-labels="[...]"></div>
  <figcaption><span class="fig-no"></span>Rackroom cooling load profile</figcaption>
</figure>

<!-- cross reference, resolved automatically -->
<p>See <a data-ref="fig:cooling-load">Figure</a> for the design margin.</p>
```

---

## 5. ADVANCED ENGINEERING CHART LIBRARY

This is the reference kit (the uploaded cards) re-expressed as **print-safe,
Samaya-styled components**. Curves and arcs are SVG drawn by the chart engine
from `data-*` attributes; bars and tiles are pure CSS. Every chart sits inside a
`.chart-card` and, when it is a numbered exhibit, inside a `<figure data-fig>`.

### 5.1 Chart catalogue & engineering mapping

| ID | Kit card | Component | Engineering use |
|---|---|---|---|
| `line` | Visitors / Daily Cases | SVG multi-series line, markers, legend | S-curve plan vs actual, trend logs |
| `spline` | Total Cases / Activity | SVG smoothed line + highlight band + tooltip | Progress %, sensor trend |
| `area` | Activity (green) / Buy-Sell | SVG gradient-filled line | Cumulative cost, cashflow |
| `spark` | mini Activity | tiny inline SVG, no axes | In-table KPIs, register cells |
| `radial` | 367K / 65% Today | single-value ring + centre label | % complete, utilisation |
| `ring` | 32 Total project / Portfolio | multi-segment donut + legend | Scope/cost breakdown, status mix |
| `gauge-ring` | 85% used space | thick ring, centre value, sub-caption | Capacity, storage, conformance |
| `gauge-arc` | 26°C dual-marker | semi/quarter arc, min–max markers | Tolerance band, set-point vs actual |
| `hbar` | Cource (Running/Pilates) | CSS horizontal % bars | Discipline progress, weighting |
| `hbar-label` | Documents/Photos/Videos | CSS bar + icon + value | Quantity register, BoQ split |
| `vbar` | Weekly Income/Expense | CSS vertical ± bars | Resource histogram, daily output |
| `kpi` | $1,456.89 / +12% tiles | stat tile: value + delta + trend arrow | Earned value, headline metrics |
| `range` | Weather 18°C→26°C | CSS gradient pill min→max | Range/limit, float, min–max |
| `tabs` | 1D 1W 1M 1Y / Buy-Sell | segmented selector (visual state only) | Period switch label on exhibits |

### 5.2 Card shell + chart CSS (add to `<style>`)

```css
.chart-card{background:#fff;border:1px solid var(--border);border-radius:10px;
  padding:12px 14px;margin:8px 0;box-shadow:0 1px 3px rgba(15,23,42,.06);}
.chart-card .cc-head{display:flex;justify-content:space-between;align-items:center;
  margin-bottom:8px;}
.chart-card .cc-title{font-family:var(--font-heading-en);font-weight:700;
  font-size:.7rem;color:var(--primary);}
.chart-card .cc-sub{font-size:.55rem;color:var(--text-muted);}
.chart .svg{width:100%;height:auto;display:block;}
.chart-legend{display:flex;flex-wrap:wrap;gap:6px 16px;margin-top:8px;font-size:.55rem;}
.chart-legend .lg{display:inline-flex;align-items:center;gap:5px;font-weight:600;}
.chart-legend .sw{width:11px;height:11px;border-radius:2px;display:inline-block;}

/* horizontal bars */
.hbar{display:flex;align-items:center;gap:8px;margin:5px 0;font-size:.56rem;}
.hbar .lbl{width:90px;text-align:right;color:var(--text-muted);font-weight:600;}
.hbar .track{flex:1;height:14px;background:var(--bg-light);border:1px solid var(--border);
  border-radius:7px;overflow:hidden;}
.hbar .fill{height:100%;border-radius:7px;}
/* labelled storage bars: add icon + value above .track */

/* vertical ± bars */
.vbar-wrap{display:flex;align-items:flex-end;gap:8px;height:90px;margin:8px 0;}
.vbar{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;height:100%;}
.vbar .col{width:60%;border-radius:3px 3px 0 0;}

/* KPI tile */
.kpi-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;}
.kpi{border:1px solid var(--border);border-top:3px solid var(--secondary);
  border-radius:8px;padding:8px 10px;background:var(--bg-light);}
.kpi .v{font-family:var(--font-heading-en);font-size:1.05rem;font-weight:800;color:var(--primary);}
.kpi .l{font-size:.5rem;color:var(--text-muted);text-transform:uppercase;letter-spacing:.04em;}
.kpi .d{font-size:.55rem;font-weight:700;}
.kpi .d.up{color:var(--ok);} .kpi .d.down{color:var(--bad);}

/* range pill */
.range{display:flex;align-items:center;gap:8px;font-size:.56rem;margin:4px 0;}
.range .pill{flex:1;height:10px;border-radius:6px;
  background:linear-gradient(90deg,var(--c4),var(--c5));}

/* segmented tabs (state only, non-interactive in print) */
.seg{display:inline-flex;background:var(--bg-light);border:1px solid var(--border);
  border-radius:8px;padding:2px;font-size:.55rem;}
.seg span{padding:3px 10px;border-radius:6px;color:var(--text-muted);font-weight:600;}
.seg span.on{background:#fff;color:var(--primary);box-shadow:0 1px 2px rgba(0,0,0,.08);}
```

### 5.3 Data contract (what the agent puts on each chart)

```html
<!-- line / spline / area -->
<div class="chart" data-chart="spline"
     data-series='[[12,40,38,62,55,70,66],[20,28,30,44,40,48,52]]'
     data-labels='["Mon","Tue","Wed","Thu","Fri","Sat","Sun"]'
     data-colors='--c1,--c3' data-fill="false" data-markers="true"
     data-band="2"></div>

<!-- single-value radial -->
<div class="chart" data-chart="radial" data-value="85" data-color="--c3"
     data-center="85%" data-caption="Conformance"></div>

<!-- multi-segment ring -->
<div class="chart" data-chart="ring" data-center="32" data-caption="Packages"
     data-segments='[{"l":"Done","v":65,"c":"--c3"},
                     {"l":"Pending","v":25,"c":"--c2"},
                     {"l":"To Do","v":45,"c":"--c1"}]'></div>

<!-- capacity gauge -->
<div class="chart" data-chart="gauge-ring" data-value="85"
     data-center="85%" data-caption="156GB / 512GB" data-color="--c1"></div>

<!-- tolerance arc (min–max + actual) -->
<div class="chart" data-chart="gauge-arc" data-min="0" data-max="50"
     data-value="26" data-lo="6" data-hi="48" data-center="26°"></div>
```

CSS-only components (no JS) are authored directly:

```html
<!-- horizontal progress bar -->
<div class="hbar"><span class="lbl">Joinery</span>
  <div class="track"><div class="fill" style="width:82%;background:var(--c1)"></div></div>
  <span>82%</span></div>

<!-- vertical ± histogram -->
<div class="vbar-wrap">
  <div class="vbar"><div class="col" style="height:60%;background:var(--c3)"></div></div>
  <div class="vbar"><div class="col" style="height:35%;background:var(--c5)"></div></div>
</div>

<!-- KPI tile -->
<div class="kpi"><div class="v">94,678</div><div class="l">Total Cases</div>
  <div class="d up">▲ +12%</div></div>
```

### 5.4 Chart rendering engine (SVG charts)

Embed alongside `buildDocument()`. It draws line/spline/area/radial/ring/gauges
from the `data-*` contract above. Re-run on `beforeprint`.

```html
<script>
const cssv=n=>getComputedStyle(document.documentElement).getPropertyValue(n).trim()||n;
function smooth(pts){ // Catmull-Rom → cubic bezier for splines
  if(pts.length<3) return 'M'+pts.map(p=>p.join(' ')).join(' L ');
  let d='M'+pts[0][0]+' '+pts[0][1];
  for(let i=0;i<pts.length-1;i++){
    const p0=pts[i-1]||pts[i],p1=pts[i],p2=pts[i+1],p3=pts[i+2]||p2;
    const c1x=p1[0]+(p2[0]-p0[0])/6, c1y=p1[1]+(p2[1]-p0[1])/6;
    const c2x=p2[0]-(p3[0]-p1[0])/6, c2y=p2[1]-(p3[1]-p1[1])/6;
    d+=` C ${c1x} ${c1y} ${c2x} ${c2y} ${p2[0]} ${p2[1]}`;
  } return d;
}
function renderCharts(){
  document.querySelectorAll('.chart').forEach(el=>{
    const t=el.dataset.chart; el.innerHTML=''; 
    if(['line','spline','area'].includes(t))   drawLine(el,t);
    else if(t==='radial')      drawRadial(el,12,false);
    else if(t==='gauge-ring')  drawRadial(el,16,true);
    else if(t==='ring')        drawRing(el);
    else if(t==='gauge-arc')   drawArc(el);
    else if(t==='spark')       drawLine(el,'spline',true);
  });
}
function svg(w,h){const s=document.createElementNS('http://www.w3.org/2000/svg','svg');
  s.setAttribute('viewBox',`0 0 ${w} ${h}`);s.setAttribute('class','svg');return s;}
function path(d,stroke,fill){const p=document.createElementNS('http://www.w3.org/2000/svg','path');
  p.setAttribute('d',d);p.setAttribute('fill',fill||'none');
  if(stroke){p.setAttribute('stroke',stroke);p.setAttribute('stroke-width','2');
  p.setAttribute('stroke-linecap','round');p.setAttribute('stroke-linejoin','round');}return p;}

function drawLine(el,mode,spark){
  const series=JSON.parse(el.dataset.series||'[]');
  const colors=(el.dataset.colors||'--c1').split(',');
  const W=320,H=spark?40:130,P=spark?2:10;
  const flat=series.flat(),max=Math.max(...flat),min=Math.min(...flat);
  const n=series[0].length;
  const X=i=>P+i*(W-2*P)/(n-1), Y=v=>H-P-(v-min)/((max-min)||1)*(H-2*P);
  const s=svg(W,H);
  series.forEach((row,si)=>{
    const col=cssv(colors[si%colors.length]||'--c1');
    const pts=row.map((v,i)=>[X(i),Y(v)]);
    const d=mode==='line'?('M'+pts.map(p=>p.join(' ')).join(' L ')):smooth(pts);
    if(mode==='area'){ // gradient fill under curve
      const id='g'+Math.random().toString(36).slice(2,7);
      s.insertAdjacentHTML('beforeend',
        `<defs><linearGradient id="${id}" x1="0" y1="0" x2="0" y2="1">
         <stop offset="0" stop-color="${col}" stop-opacity=".28"/>
         <stop offset="1" stop-color="${col}" stop-opacity="0"/></linearGradient></defs>`);
      s.appendChild(path(d+` L ${X(n-1)} ${H-P} L ${X(0)} ${H-P} Z`,null,`url(#${id})`));
    }
    s.appendChild(path(d,col));
    if(el.dataset.markers==='true' && !spark)
      pts.forEach(p=>s.insertAdjacentHTML('beforeend',
        `<circle cx="${p[0]}" cy="${p[1]}" r="2.6" fill="#fff" stroke="${col}" stroke-width="1.6"/>`));
  });
  el.appendChild(s);
}
function drawRadial(el,tw,thick){
  const v=+el.dataset.value, col=cssv(el.dataset.color||'--c1');
  const R=46,C=2*Math.PI*R,W=120,s=svg(W,W);
  s.insertAdjacentHTML('beforeend',
    `<circle cx="60" cy="60" r="${R}" fill="none" stroke="${cssv('--border')}" stroke-width="${tw}"/>
     <circle cx="60" cy="60" r="${R}" fill="none" stroke="${col}" stroke-width="${tw}"
       stroke-linecap="round" stroke-dasharray="${C}" stroke-dashoffset="${C*(1-v/100)}"
       transform="rotate(-90 60 60)"/>
     <text x="60" y="58" text-anchor="middle" font-family="Montserrat" font-weight="800"
       font-size="20" fill="${cssv('--primary')}">${el.dataset.center||v+'%'}</text>
     <text x="60" y="76" text-anchor="middle" font-size="8" fill="${cssv('--text-muted')}">
       ${el.dataset.caption||''}</text>`);
  el.appendChild(s);
}
function drawRing(el){
  const segs=JSON.parse(el.dataset.segments||'[]');
  const R=46,C=2*Math.PI*R,W=120,s=svg(W,W);
  const tot=segs.reduce((a,b)=>a+b.v,0)||1; let off=0;
  s.insertAdjacentHTML('beforeend',
    `<circle cx="60" cy="60" r="${R}" fill="none" stroke="${cssv('--bg-light')}" stroke-width="14"/>`);
  segs.forEach(g=>{ const len=C*g.v/tot;
    s.insertAdjacentHTML('beforeend',
      `<circle cx="60" cy="60" r="${R}" fill="none" stroke="${cssv(g.c)}" stroke-width="14"
        stroke-dasharray="${len} ${C-len}" stroke-dashoffset="${-off}"
        transform="rotate(-90 60 60)"/>`); off+=len; });
  s.insertAdjacentHTML('beforeend',
    `<text x="60" y="58" text-anchor="middle" font-family="Montserrat" font-weight="800"
      font-size="18" fill="${cssv('--primary')}">${el.dataset.center||''}</text>
     <text x="60" y="74" text-anchor="middle" font-size="7.5" fill="${cssv('--text-muted')}">
      ${el.dataset.caption||''}</text>`);
  el.appendChild(s);
}
function drawArc(el){
  const min=+el.dataset.min,max=+el.dataset.max,v=+el.dataset.value;
  const R=46,W=120,start=135,sweep=270; // open-bottom arc
  const ang=a=>(a-90)*Math.PI/180, pt=a=>[60+R*Math.cos(ang(a)),60+R*Math.sin(ang(a))];
  const arc=(a0,a1,col,w)=>{const[a,b]=[pt(a0),pt(a1)];const large=(a1-a0)>180?1:0;
    return `<path d="M${a[0]} ${a[1]} A ${R} ${R} 0 ${large} 1 ${b[0]} ${b[1]}"
      fill="none" stroke="${col}" stroke-width="${w}" stroke-linecap="round"/>`;}
  const frac=(v-min)/(max-min), s=svg(W,W);
  s.insertAdjacentHTML('beforeend', arc(start,start+sweep,cssv('--bg-light'),10));
  s.insertAdjacentHTML('beforeend', arc(start,start+sweep*frac,cssv('--c4'),10));
  s.insertAdjacentHTML('beforeend',
    `<text x="60" y="66" text-anchor="middle" font-family="Montserrat" font-weight="800"
      font-size="20" fill="${cssv('--accent')}">${el.dataset.center||v}</text>`);
  el.appendChild(s);
}
document.addEventListener('DOMContentLoaded',renderCharts);
window.addEventListener('beforeprint',renderCharts);
</script>
```

> The agent feeds **data, not geometry**. For quantitative charts it never
> hand-draws SVG paths — it sets `data-series` / `data-segments` / `data-value`
> and the engine renders. Structural diagrams (flow / org / timeline) are the one
> sanctioned exception, authored to the fixed skeleton in §5.6. This is what
> keeps 100+ pages of charts consistent and editable.

### 5.5 Chart selection discipline (when a figure earns its page)

A chart is a **compression device, not a decoration**. Apply this test before
authoring any figure:

> **The replace test.** Name the paragraph, table row or list that the figure
> replaces. If you cannot name one — or if the same information reads just as
> clearly as a short table, a compact list, or a single sentence — **do not
> build it.**

**Figure selection by intent (never invent a new form):**

| The intent | The approved figure | Do not use |
|---|---|---|
| A procedure with an order and a gate | Flow diagram (§5.6) | a numbered prose list alone |
| Who reports to whom, and the escalation line | Org & reporting flow (§5.6) | a bare RACI table with no path |
| Risk-control priority | Controls ladder — 5 stacked bands, top-down | a bulleted list of the 5 controls |
| Likelihood × severity exposure | 5×5 matrix, both axes labelled | a table of risk codes only |
| Target vs actual over time | `line` / `spline` (§5.1) | a table of period values |
| Progress against a stated target | `gauge-ring` / `gauge-arc` / `hbar` | a sentence stating the percentage |
| A few headline numbers | `kpi` tiles (§5.1) | a paragraph quoting figures |
| Share of a whole, ≤ 4 segments | `ring` | a pie chart, or a 5+ segment donut |
| A range with a stated limit | `range` pill / `gauge-arc` min–max | prose describing the band |

**Density caps (hard):**

- One idea per figure. Two ideas = two figures, or none.
- ≤ 4 series per curve; ≤ 4 segments per `ring`; ≤ 6 `kpi` tiles per row.
- A curve needs ≥ 4 data points; below that use bars or a tile.
- Every curve carries an axis label and a stated **unit**. A curve without units
  is a picture, not evidence.
- Max 1 figure per page in a methodology, 2 in a plan section. A figure never
  straddles a page boundary (§1.2) — resize or move it, never split it.

**Figures of method vs figures of data — match the document class:**

- **Methodology** (our approach: brief, key points, project-specific but
  non-exhaustive): figures of *method* only — flow, ladder, matrix, org. They
  restate the approach; they do not report performance. No project trend curves,
  no status tiles, no dashboard walls. **A methodology with a dashboard has
  become a report.**
- **Plan**: method figures + the program (S-curve, resource histogram) and
  register cells (`spark` permitted in-table).
- **Report**: the full library, because measured data *is* the subject.

**Do not chart, ever:**

- Tables, registers, contents pages, document control, approval/sign-off.
- Anything already stated once as a sentence — repetition is not emphasis.
- A figure whose only justification is filling white space, balancing a page,
  or looking technical.

> A methodology that is over-charted reads as padding. Prefer four figures that
> each replace a paragraph to twelve that each restate one.

### 5.6 Flow, org & timeline diagrams (hand-authored SVG)

§5.4 draws *quantitative* charts from `data-*`. Flows, org charts and timelines
are *structural* — the agent authors their SVG directly inside the approved
`.chart-wrap` shell. **This is the only sanctioned hand-authored SVG**, and it
must use the skeleton below verbatim.

**CSS (add to `<style>`):**

```css
.chart-wrap{width:100%;max-height:300px;display:flex;justify-content:center;overflow:hidden}
.chart-wrap svg{width:100%;max-width:840px;height:auto}
```

**Skeleton — copy whole, then change text and node count only:**

```html
<figure data-fig id="fig:ptw-flow" data-cap="Permit-to-Work cycle">
  <div class="chart-wrap" style="margin:4px 0">
    <svg viewBox="0 0 840 220" xmlns="http://www.w3.org/2000/svg"
         style="width:100%;max-width:840px;font-family:'Inter','Cairo',sans-serif;background:#fff">
      <defs>
        <filter id="dsh" x="-2" y="-2" width="8" height="8">
          <feDropShadow dx="0.5" dy="0.5" stdDeviation="0.6" flood-color="var(--primary)" flood-opacity="0.25"/>
        </filter>
        <marker id="arw" viewBox="0 0 6 6" refX="5" refY="3" markerWidth="5" markerHeight="5" orient="auto">
          <path d="M0,0 L6,3 L0,6 Z" fill="var(--primary)"/>
        </marker>
      </defs>

      <!-- bilingual title pair, then hairline rule -->
      <text x="420" y="14" text-anchor="middle" font-size="9" font-weight="700" fill="var(--primary)">AR title</text>
      <text x="420" y="25" text-anchor="middle" font-size="7" font-weight="500" fill="var(--text-muted)">EN title</text>
      <line x1="25" y1="30" x2="815" y2="30" stroke="var(--primary)" stroke-width="0.5" stroke-opacity="0.1"/>

      <!-- spine: one arrow left→right, carries the sequence -->
      <line x1="70" y1="95" x2="770" y2="95" stroke="var(--primary)" stroke-width="1.2" marker-end="url(#arw)"/>

      <!-- node card — repeat, stepping x by 180 -->
      <rect x="80" y="72" width="150" height="46" rx="4" fill="#fff" stroke="var(--primary)" stroke-width="0.7" filter="url(#dsh)"/>
      <circle cx="92" cy="72" r="7" fill="var(--primary)"/>
      <text x="92" y="75" text-anchor="middle" font-size="7" font-weight="700" fill="#fff">1</text>
      <text x="155" y="89" text-anchor="middle" font-size="8" font-weight="700" fill="var(--primary)">AR</text>
      <text x="155" y="101" text-anchor="middle" font-size="6" font-weight="600" fill="var(--text-muted)">EN</text>
      <text x="155" y="112" text-anchor="middle" font-size="5.5" fill="var(--text-muted)">detail</text>
    </svg>
  </div>
  <figcaption><span class="fig-no"></span>Permit-to-Work cycle</figcaption>
</figure>
```

**Rules for this idiom:**

- `viewBox="0 0 840 H"` always. Scale via `.chart-wrap` — never by editing the
  viewBox or the geometry numbers to fit a page.
- Node card = `150 × 46`, `rx=4`, 1px `--primary` stroke, `filter="url(#dsh)"`.
- Step left→right by **180**; hold `y` constant so the spine reads as one line.
- Number chip = filled `--primary` circle `r=7` at the card's top-left corner.
- Card text centres on the card: AR 8px/700 `--primary`, EN 6px/600 muted,
  detail 5.5px muted.
- Every figure opens with the bilingual title pair (AR 9px/700 + EN 7px/500),
  then the 0.1-alpha rule.
- Branches and gates: a second `path` with `marker-end="url(#arw)"`; label the
  gate on the line itself, never in a legend.
- **Arabic-first flow runs right→left** — mirror every `x` and place the spine
  arrow at the right edge. Numerals stay Western (§1.5). This applies to
  **timelines** as well as flows — see §5.6.1.
- Total height ≤ 220 for one row of nodes. A second row starts a new figure; it
  does not shrink the first.
- Declare `#dsh` and `#arw` **once per figure**. A duplicate `id` anywhere in the
  document is a defect.
- **Tokens, not hex.** Every `fill` / `stroke` is a `var(--…)` from §1.1 — the
  only literal permitted is `#fff` for the card face and the chip numeral. A
  hard-coded brand hex is a defect.

### 5.6.1 Timeline geometry (amendment, v1.1 — ADR-0007)

A **timeline** is a structural figure like flow and org (§5.6), and it obeys every §5.6 rule
above. It adds five of its own. **Marks are placed on a continuous time axis, not in a stepped
row of cards** — so the card skeleton (`150 × 46`, step `x` by 180) does not apply; the frame
size and the token rule do.

**T1 — The frame stays `viewBox="0 0 840 H"`.** §5.6's "never edit the viewBox" is binding for
timelines too. Author into 840 and read at 840. Height `H` is ≤ 220 for a single spine; a second
ladder row may take it to ≤ 280. Longer than that is a second figure, not a taller one.

**T2 — Marks are placed at date-proportional `x`.** Never space events evenly for looks. If the
intervals are unequal, the gaps are unequal; that irregularity *is* the information on a schedule
document. A timeline that fakes even spacing is a defect, not a style choice.

```python
# day 0 at the RIGHT edge (Arabic-first, §5.6), last milestone at the LEFT
def x_of(day, total_days, x_left=60, x_right=790):
    return x_right - (day / total_days) * (x_right - x_left)
```

**T3 — The time axis is a spine, and ticks sit on the OPPOSITE side from the event ladder.**
Event stems run perpendicular to the spine and will otherwise cut straight through horizontally
centred tick labels. Put ticks + date labels on one side, the event labels on the other.

**T3 in practice (measured, 2026-09-26).** T3 as first written is *unsatisfiable* once the ladder
alternates sides (T4): an alternating ladder occupies **both** sides, so there is no "opposite side"
left for the ticks. Two further failures follow from trying to satisfy it literally, both observed
in a real build:

- a tick label placed below an axis whose lower rung is also below **collides with that rung**;
- the today marker's line, drawn downward to look like a "now" line, **cuts the tick label** it
  passes.

The layout that resolves all three, and the one to use:

> **Events occupy the space ABOVE the spine** (rungs stacked upward, T4's separation rules still
> apply). **The spine's ticks, their date labels, and any period band live BELOW it.** The two sets
> occupy disjoint halves of the figure and can no longer meet — T3's intent is satisfied by
> construction rather than by a side choice.

The **today marker** is then a **short** dashed segment **above** the spine, stopping well clear of
the lowest rung, with its label beside the spine — not a full-height line down through the ticks.
Its label follows the measured RTL rule: `text-anchor` is mirrored by bidi direction, so a label to
the **left** of a marker takes `anchor="start"` and one to the **right** takes `anchor="end"`.
**Place every label inside the frame** — a label positioned above the figure's own height is
clipped off entirely and no geometry gate will report it (it is outside the box, not overflowing
it).

**T4 — Event labels use a rung ladder.** Alternate above/below the spine and stack the rows, so a
dense cluster (three milestones inside six weeks is normal) cannot collide. Each event carries a
two-line pair — Arabic name then Latin/mono detail. Keep **≥ 20 units** of baseline separation
inside the pair and **≥ 48 units** between event centres in the same rung; when a cluster breaks
that, push the later events down a rung. Do not shrink the type to buy space.

**T5 — Focal marks use `--accent`.** The handover/target date and a dashed vertical **today**
marker (a "now" line at the current day) take `--accent` — already a §1.1 token, already used for
the status chip. Everything else is `--primary` / `--text-muted`. Maximum two focal marks
(§5.6's accent discipline is unchanged: two foci per figure).

**Arabic-first direction.** §5.6's rule applies as written: mirror every `x`, and the spine's
terminal arrow resolves at the **right** edge (day 0). Numerals stay Western 0–9 (§1.5).

**Authoring checklist for a timeline:**

- [ ] `viewBox="0 0 840 H"`, `H ≤ 220` (one ladder) / `≤ 280` (two)
- [ ] day 0 at the right; x derived from the day offset, never hand-tuned per event
- [ ] ticks and event labels on opposite sides of the spine
- [ ] no two event labels collide; pairs ≥ 20 units apart internally
- [ ] ≤ 2 `--accent` focal marks; every other fill/stroke a `var(--…)`
- [ ] bilingual title pair (AR 9px/700 + EN 7px/500) then the 0.1-alpha rule
- [ ] Arabic labels fit inside 840 — an Arabic label at the frame edge is the failure mode
      (`text-anchor` is mirrored by bidi direction), so verify by rendering, not by reading

---

## 6. BIG-DOCUMENT QA CHECKLIST (definition of done)

- [ ] Loads as one self-contained HTML; fonts + icons resolve offline-safe via CDN.
- [ ] Every page fits A4; no clipped content, no orphaned chart.
- [ ] TOC, List of Figures, List of Tables auto-built, page numbers correct.
- [ ] Chapter / section / sub-section / figure / table numbering is continuous and
      survives deleting or reordering any block (re-open to verify).
- [ ] All cross-references resolve to a label + page; none show raw `data-ref`.
- [ ] Header status chip == control-table status; file name matches §1.4.
- [ ] Every chart uses only `--c1…--c8`; renders identically in *Print Preview*.
- [ ] Every figure passes the §5.5 replace test — each one displaces a named
      paragraph, table row or list; no dashboard appears in a methodology.
- [ ] Figures of method only in a methodology; curves/histograms confined to
      plans and reports (§5.5).
- [ ] Flows/org charts follow the §5.6 skeleton verbatim — 840-wide viewBox,
      card 150×46, 180 step, bilingual title pair, one `#dsh`/`#arw` per figure.
- [ ] Timelines follow §5.6.1 — date-proportional marks (never evenly spaced),
      840 frame, marks at date-derived `x`, ticks opposite the label ladder,
      ≤ 2 `--accent` focal marks.
- [ ] No SVG `fill`/`stroke` carries a literal brand hex (§5.6 token rule).
- [ ] Arabic blocks are RTL and never mixed mid-sentence.
- [ ] `.page-body{overflow:hidden}` set; *Print → A4 → margins None → background graphics on*.
- [ ] The skin matches the scope test (§8.1): governed for a submittal, editorial for a standalone
      exhibit — and governed wins whenever both could apply.
- [ ] No figure carries a background (§8.3): no tinted panel, no translucent band behind a label,
      no grey mat round the sheet.
- [ ] Figure and page type are on the point-based engineering scale (§8.4); no text below 6 pt.
- [ ] Every figure is a catalogue type (§8.5) and states when it is used and what to avoid.
- [ ] All four gates in §8.6 run and pass, **and** every affected page has been rendered and
      looked at — a gate that passes is not proof.

---

## 7. AGENT QUICK REFERENCE (cheat sheet)

| You want | You write |
|---|---|
| New page | `<section class="page">…</section>` |
| New chapter | `<h1 data-chapter>Chapter <span class="chap-no"></span> · Title</h1>` |
| Numbered section + TOC | `<h2 data-section data-toc="…" data-toc-ar="…"><span class="sec-no"></span>…</h2>` |
| Numbered sub-section | `<h4 data-sub data-toc="…"><span class="sub-no"></span>…</h4>` |
| Numbered figure + LoF | `<figure data-fig id="fig:x" data-cap="…">…<figcaption><span class="fig-no"></span>…</figcaption></figure>` |
| Numbered table + LoT | `<div data-tabwrap><table data-tab id="tab:x" data-cap="…">…</table></div>` |
| Cross-reference | `<a data-ref="fig:x">Figure</a>` |
| Any SVG chart | `<div class="chart" data-chart="…" data-…></div>` |
| Flow / org | hand-authored SVG in `.chart-wrap`, §5.6 skeleton verbatim |
| Timeline | hand-authored SVG in `.chart-wrap`, §5.6 + §5.6.1 (date-proportional marks) |
| Bars / KPI / range | CSS components from §5.2–§5.3 (no JS) |

## 8. CHART SKINS, THE CATALOGUE & BACKGROUND DISCIPLINE (v1.2)

### 8.1 Which skin applies

A figure's skin is decided by **one question: does this figure get issued to the CG / client?**

| The figure is… | Skin | Where it is specified |
|---|---|---|
| part of a submittal, plan or report issued to the CG | **Governed** | §1.1 tokens, §5.6 skeleton, and §16 of the Doc Style Guide |
| a standalone analytical exhibit, a working analysis, an internal review sheet, a chart catalogue | **Editorial** | §8.2 below |

**The governed skin always wins when both could apply.** The editorial skin is a scope decision,
never a licence to restyle a submitted figure. A figure that migrates from a working analysis into
a submittal **must be restyled**; that is intentional (ADR-0008).

### 8.2 The editorial skin (standalone exhibits only)

| Role | Value | Notes |
|---|---|---|
| `paper` | `#FFFFFF` | Document sheet — white. A page is a page. |
| `ink` | `#1E293B` | Primary text and stroke |
| `muted` | `#64748B` | Secondary text, default connectors |
| `soft` | `#94A3B8` | Least-prominent labels |
| `rule` | `rgba(30,41,59,0.12)` | Hairlines |
| `accent` | `#B01E2F` | **One per figure, two maximum** — the point of the figure |
| `series-1…5` | `#7C8F6F` `#5E7A9B` `#B8915A` `#9C6B50` `#6E6479` | Opt-in only, where the figure genuinely distinguishes overlapping entities |

**Arabic takes `Cairo`; Latin/mono takes `Cairo` / `Inconsolata`.** No panel or tint behind a
figure (the figure sits on the page). One accent. Hairlines, not heavy strips. No gradients, no
drop shadows, no emoji. The series palette is opt-in and is never backfilled elsewhere.

### 8.3 Background discipline — "a figure has no background"

The template paints the SVG with the paper token and **nothing else**. When a figure appears to
have a background, it was added by the build. The four known sources, each with its fix:

| What shows | Where it comes from | Fix |
|---|---|---|
| tinted panel round the whole chart | `background: var(--paper-2)` on the figure wrapper | the wrapper is plain; the page shows through |
| grey/navy slab behind a period label | a translucent band (`fill="{ink}" fill-opacity="0.13"`, height 8) drawn as a "duration band" | a hairline rule with two end ticks — same meaning, no fill |
| grey mat round the sheet on screen | a page-body colour other than the paper token | set the body to the paper token |
| washed-out long bars | `fill-opacity` ≈ `0.30` on ink | a real role colour at full opacity, or a lighter series tone |

The question is never "why is there a background" but **"which build line painted this"**: grep the
generator for `background`, `fill-opacity` and any wide `<rect>`, and compare against the template.
A figure that matches the template cannot have a panel.

### 8.4 Type on an engineering sheet — sizes are set in POINTS

**Printed size = (type units ÷ viewBox width) × content width.** Uniformly scaling a whole SVG
changes nothing on paper, so "make the type bigger" means the figure needs **more room**, not a
bigger multiplier.

**Minimum legible note height on an A4 drawing is 2.5 mm = 7.1 pt** (ISO 3098 character heights
2.5/3.5/5/7/10/14/20 mm; ISO 5457 sheet rules). Arabic needs the upper end of each band because of
its ascenders and descenders. At the standard 178 mm content width with a 1000-unit viewBox,
**1 unit = 0.178 mm = 0.5045 pt**:

```python
PT = {"tiny": 7.0, "label": 8.0, "sub": 8.5, "name": 10.5, "num": 11.0, "kpi": 22.0}
size = round(pt * 1.982, 1)     # points -> viewBox units
```

**Page furniture is not exempt.** Footer and header type must also sit above the printable
minimum — state them in `pt` so the value *is* the size.

**Container heights must not be stretched with the geometry.** Scaling every y-coordinate grows the
boxes too, which strands text at the top of a tall empty card. Author at **natural geometry**, size
the viewBox to the **measured content**, and keep type on the engineering scale.

### 8.5 The approved catalogue (24 types)

Numbered, so an agent can point at one type unambiguously. **1–12 are quantitative** (drawn from
data by the §5.4 engine); **13–24 are analytical** (composition, comparison, structure).

| # | Type | Intent | Do not use for |
|---|---|---|---|
| 1 | Line / trend | target vs actual over continuous time | fewer than 4 points — use bars |
| 2 | Column / bar | comparison across categories | > ~8 categories without a rank order |
| 3 | Stacked bar | composition within each category | comparing middle segments across bars |
| 4 | Donut / ring | share of a whole, ≤ 4 segments | 5+ segments, or a pie |
| 5 | Radial gauge | one value against a stated target | two values — use a bullet |
| 6 | KPI tiles | a few headline numbers | more than 6 tiles per row |
| 7 | Histogram | distribution of a measure | few observations |
| 8 | Scatter | relationship between two measures | implying causation |
| 9 | Area | cumulative quantity over time | more than 3 overlapping series |
| 10 | Range / limit bar | a value inside a stated band | a bare number where the limit matters |
| 11 | Sparkline | in-table trend, no axes | as a standalone figure — it has no axes |
| 12 | Bullet | actual vs target with qualitative bands | when the target is not a threshold |
| 13 | Swimlane | work across several actors × stages | one actor — use a flow |
| 14 | Hierarchy tree | scope broken down from a root | more than 3 labelled levels |
| 15 | Treemap | area carries the quantity | when the reader needs exact comparison |
| 16 | Waterfall | how a value moves from opening to closing | more than ~7 steps |
| 17 | Heatmap | intensity across two dimensions | when the cells are not comparable |
| 18 | Radar | several independent axes, target vs actual | summing the axes into one score |
| 19 | Fishbone | root causes, grouped | causes that are not mutually exclusive |
| 20 | Quadrant | two criteria, four decisions | a third criterion — the form breaks |
| 21 | Venn | overlap between sets | more than 3 sets |
| 22 | Pyramid | ordered proportional tiers | unordered categories |
| 23 | Sequence | who says what to whom, in order | more than ~6 messages per figure |
| 24 | Gantt | duration and overlap on a real date axis | evenly spaced bars — the date axis is the point |

**Structural (hand-authored, §5.6 skeleton):** flow diagram · org & reporting · timeline — the three
forms §5.5 names, governed by §5.6/§5.6.1 (24 Gantt and 23 sequence are their analytical cousins;
the three named forms keep §5.6's geometry).

Every entry carries: the figure, its intent, **when to use it**, **what to avoid**, and its data
contract. An entry with only a picture is not an entry. Selection discipline (§5.5 replace test)
still applies to all 24 — the catalogue says which form fits an intent; it does not say a figure is
warranted. Adding a type is an ADR-level change, not an ad-hoc decision inside a document.

### 8.6 Verification gates (run all four before delivery)

```bash
python3 scripts/check_chart_palette.py report.html      # skin compliance
python3 scripts/check_arabic_font.py   report.html --expect Cairo
python3 scripts/check_text_fit.py      report.html --min-pt 6
python3 scripts/audit_rtl_layout.py    report.html --min-gap 16 --min-label-gap 16
```

**A gate that passes is not proof.** Each gate has known blind spots, and each blind spot exists
because a real defect slipped through without it:

- **`check_text_fit.py` must make three passes.** An SVG card is a **sibling `<rect>`, not an
  ancestor** of its `<text>`, so an ancestor walk falls back to the whole viewBox and never sees a
  label running past its own box. Test (1) text against the **smallest sibling rect** enclosing it,
  (2) text against the **actual stroke geometry** sampled with `getPointAtLength` — **never the
  stroke's bounding box**, since most of a diagonal's bbox contains no ink and a label in the empty
  corner reads as "crossed", and (3) ignore sub-pixel noise (require **>1.5px** of real overhang).
- **The §5.6.1 Arabic-label warning is a measurement problem, not a reading problem.** `text-anchor`
  is mirrored by bidi direction: in RTL, `anchor="start"` **extends left** from `x` while
  `anchor="end"` extends right. A label pinned to a right-hand edge needs `anchor="start"`; a label
  to the right of a vertical rail needs `anchor="end"`. **Measure it once per session.**
- **Anchor direction must be consistent within a row.** A treemap cell whose Arabic label used
  `anchor="start"` + `direction="rtl"` (extends left, stays inside) but whose percentage used
  `anchor="start"` + `direction="ltr"` (extends **right**) cut the number at the cell edge.

**Gates catch geometry; they cannot catch meaning.** A decision drawn as an ordinary step, a
"rejection path" that returns to the wrong level, an org chart with no reporting direction, an
escalation line that goes sideways — all are invisible to every gate and obvious to a reader.
**Render the page and look at it before calling a figure done.**

---

**End of specification — v1.2. Apply, never redesign.**

> v1.0 → v1.1 (2026-09-26, ADR-0007 / DISC-005): §5.6.1 added — timeline geometry,
> date-proportional marks, rung-ladder labels, `--accent` focal marks. Additive only;
> no figure built to v1.0 becomes non-compliant.
>
> v1.1 → v1.2 (2026-09-26, ADR-0008 / DISC-006): §8 added — the two sanctioned skins and the
> scope test that selects between them, the editorial skin tokens, background discipline, the
> point-based type scale for engineering sheets, the approved 24-type catalogue, and the four
> verification gates with their known blind spots. Additive only; §16 of the Doc Style Guide
> and every figure already built to it are unchanged and remain binding for submittals.

#### 8.6.1 Numerals — one system, and it is Latin

**Latin numerals (0-9) are used in both English and Arabic chart text** (§11.1.4 of the document
style guide). Two ways a figure gets this wrong, both shipped in the 24-type catalogue and both now
gated:

1. **Arabic-Indic digits inside a Latin-context run.** A page header reading `CHART 22 · PYRAMID`
   with an Arabic-Indic `22` mixes two numbering systems inside one otherwise fully Latin line.
2. **Two conventions in one document.** `24 hours` in one cell and Arabic-Indic `24` in another
   leaves the reader unable to tell whether the difference is meaningful.

**Audit the rendered text, never the source.** A generator may legitimately hold Arabic-Indic digits
in internal dict *keys* that the reader never sees (type-number lookup keys, figure-height maps); a
source grep reports those as failures and sends you fixing something that is not broken.

`check_numerals.py` is the gate. It walks the rendered DOM, so it sees what the reader sees:

```
python3 technical-references/SKILLS/diagram-design/scripts/check_numerals.py doc.html                    # house rule: 0-9 everywhere
python3 technical-references/SKILLS/diagram-design/scripts/check_numerals.py doc.html --profile ar-indic  # Arabic-Indic in Arabic runs only
```

The `ar-indic` profile is the same consistency test in reverse (a Latin digit in an Arabic-only run
fails). Either convention is defensible for a given document; **mixing them is not**, and a document
that asserts one system while rendering another is the defect, not the choice of system.

