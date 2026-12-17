# Samaya Factory Profile — Style Guide Overrides

**Project:** Samaya Factory Profile (samaya-factory.com)  
**Base Guide:** `general/html-deck/` (Engineering Deck) + `general/html-plan/` (A4 Plan)  
**Status:** Active

---

## Two Visual Identities

المصنع عنده هويتين بصريتين مختلفتين — الموقع الرسمي مختلف عن البروفايل المطبوع.

---

## A. Website (samaya-factory.com)

> الموقع الرسمي للمصنع — React SPA، خلفية داكنة، RTL

### Brand Identity (from live site CSS)

| Token | Hex | Usage |
|-------|-----|-------|
| Black | `#000000` | Page background |
| Dark Navy | `#162456` | Primary brand colour (most used) |
| Blue Accent | `#1e5a9e` | Accent elements |
| Blue Dark | `#1c398e` | Darker accent |
| Blue Light | `#5ba3d9` | Lighter accent |
| White | `#ffffff` | Text on dark backgrounds |
| Cream/Beige | `#c8c0b0` | Secondary text / muted |
| Gold | `#a36100` | Gold accent |
| Red | `#fb2c36` | Alert / CTA |

### CSS Variables

| Variable | Value |
|----------|-------|
| `--black` | `#000000` |
| `--white` | `#ffffff` |
| `--blue-accent` | `#1e5a9e` |
| `--blue-accent-dark` | `#162456` |
| `--blue-accent-light` | `#5ba3d9` |
| `--sans` | `'Cairo', sans-serif` |

### Typography

| Role | Font | Notes |
|------|------|-------|
| Body (Arabic) | Cairo | Primary — loaded from Google Fonts |
| Body (English) | system-ui | Fallback |
| Mono | ui-monospace | Code/metadata |

### Page Model

- **Direction:** RTL (right-to-left)
- **Background:** Black (`#000000`)
- **Text:** White (`#ffffff`)
- **Layout:** React SPA, full-width sections
- **Not print-oriented** — this is a web experience, not a PDF

### Logos

| Logo | File | Location |
|------|------|----------|
| Samaya Logo | `samaya-logo-trans.png` | Navbar + footer |
| Samaya Logo (dark) | `samaya-logo.png` | For light sections |

---

## B. Profile Booklet (v1/v2/v3)

> كتيب A4 أفقي — هوية تحريرية فاخرة — من `DESIGN.md` في `samaya-profile` repo

### Brand Identity

| Token | Hex | Usage |
|-------|-----|-------|
| Navy | `#0B1F3F` | Primary text, headings, brand |
| Navy Deep | `#061225` | Cover backgrounds |
| Navy Soft | `#1A3A6B` | Secondary headings |
| Gold | `#C9A24A` | Rules, eyebrows, badges |
| Gold Light | `#E1C079` | Hover/active |
| Gold Soft | `#F1E2BD` | Gold backgrounds |
| Cream | `#F7F5F0` | Card backgrounds |
| Ink | `#141D2E` | Body text |
| Ink Soft | `#3C4868` | Secondary text |
| Muted | `#7A8295` | Captions |
| Line | `#D9DEE8` | Borders |

### Typography

| Role | Latin | Arabic |
|------|-------|--------|
| Display | Cormorant Garamond | Tajawal |
| Body | Inter | Tajawal |
| Sans | Inter | — |

### Page Model

- **Format:** A4 landscape (297×210mm)
- **Margins:** 16mm header, 12mm gutters
- **Direction:** RTL primary (Arabic), LTR for English
- **Page count:** 46 pages (v3)
- **Spacing:** `--space-N` tokens in mm (never px)

### 6 Official Departments

1. التأثيث والمشاريع السكنية الفاخرة · FF&E & Luxury Residential
2. أعمال التشطيبات والسينوغرافيا · Finishes & Scenography
3. أنظمة العرض والتجارب التفاعلية · Display Systems & Interactive Experiences
4. المستنسخات والمجسمات · Replicas & Models
5. الجرافيك والإرشاد والتكامل التقني · Graphics, Wayfinding & Tech Integration
6. الجي آر سي والجي آر بي · GRC & GRP

### Hard Rules

- Gold is accent only — never a fill or body text
- Never use `px` for layout spacing — use `--space-N` tokens
- `px` reserved for borders, shadows, radii
- No marketing fluff — editorial tone
- Bilingual with Arabic primacy

---

## Reference Files

| File | Location | Description |
|------|----------|-------------|
| `DESIGN.md` | `samaya-profile` (feature/page-4-redesign) | Full design philosophy (475 lines) |
| `v2/PHILOSOPHY.md` | `samaya-profile` (feature/page-4-redesign) | v2 prequalification edition spec |
| `index.html` | `samaya-profile` (main) | v1 — romantic editorial monograph |
| `v2/index.html` | `samaya-profile` (feature/page-4-redesign) | v2 — engineered prequalification dossier |
| `v3/index.html` | `samaya-profile` (feature/page-4-redesign) | v3 — canvas for next iteration |
