---
name: linkedin-design
description: Design system skill for linkedin. Activate when building UI components, pages, or any visual elements. Provides exact color tokens, typography scale, spacing grid, component patterns, and craft rules. Read references/DESIGN.md before writing any CSS or JSX.
---

# linkedin Design System

You are building UI for **linkedin**. Dark-themed, warm palette, sans-serif typography (Google Sans), compact density on a 4px grid, expressive motion.

## Visual Reference

**IMPORTANT**: Study ALL screenshots below before writing any UI. Match colors, typography, spacing, layout, and motion exactly as shown.

### Homepage

![linkedin Homepage](screenshots/homepage.png)

> Read `references/DESIGN.md` for full token details.

## Design Philosophy

- **Layered depth** — use shadow tokens to create a sense of physical layering. Each elevation level has a specific shadow.
- **Gradient accents** — gradients are used thoughtfully for emphasis, not decoration.
- **Type pairing** — Google Sans for body/UI text, Roboto-Regular for headings/display. Never introduce a third typeface.
- **compact density** — 4px base grid. Every dimension is a multiple of 4.
- **warm palette** — the color temperature runs warm, matching the sans-serif typography.
- **Restrained accent** — `#cf0007` is the only pop of color. Used exclusively for CTAs, links, focus rings, and active states.
- **Expressive motion** — animations are an integral part of the experience. Use spring physics and layout animations.

## Color System

### Core Palette

| Role | Token | Hex | Use |
|------|-------|-----|-----|
| Background | `--background` | `#000000` | Page/app background |
| Surface | `--surface` | `#004b7c` | Cards, panels, modals |
| Text Primary | `--text-primary` | `#ffffff` | Headings, body text |
| Text Muted | `--text-muted` | `#5c6f7c` | Captions, placeholders |
| Accent | `--accent` | `#cf0007` | CTAs, links, focus rings |
| Border | `--border` | `#3c4043` | Dividers, card borders |

### Status Colors

| Status | Hex | Use |
|--------|-----|-----|
| Success | `#004d2a` | Confirmations, positive trends |
| Danger | `#b74700` | Errors, destructive actions |

### Extended Palette

- **artdeco-reset-link-color-blue7:** `#0073b1`
- **color-input-handle-disabled:** `#cfcfcf`
- **artdeco-reset-link-color-blue8:** `#006097`
- `#98d8f4`
- **color-button-container-primary:** `#0a66c2`
- **color-data-sequential-a-2:** `#edf3f8` — Light surface or highlight color
- **color-container-help-hover:** `#592099`
- **color-container-checked:** `#057642`

### CSS Variable Tokens

```css
--artdeco-reset-base-border-zero: 0;
--artdeco-reset-base-background-transparent: transparent;
--artdeco-reset-base-border-collapse-collapse: collapse;
--artdeco-reset-base-background-color-ff9: #ff9;
--artdeco-reset-base-border-spacing-zero: 0;
--artdeco-reset-base-border-thickness-1-px: 1px;
--artdeco-reset-base-border-style-dotted: dotted;
--artdeco-reset-link-background-color-transparent: transparent;
--artdeco-reset-link-border-zero: 0;
--color-button-container-primary: #0a66c2;
--color-button-container-primary-border: rgba(0,0,0,0);
--color-button-container-primary-hover: #004182;
--color-button-container-primary-border-hover: #004182;
--color-button-container-secondary: rgba(0,0,0,0);
--color-button-container-secondary-hover: rgba(0,0,0,0.04);
--color-button-container-primary-border-active: rgba(0,0,0,0);
--color-button-container-secondary-border-hover: rgba(0,0,0,0.9);
--color-button-container-secondary-border-active: rgba(0,0,0,0.9);
--color-button-container-primary-active: #004182;
--color-button-container-secondary-active: rgba(0,0,0,0.08);
```

## Typography

### Font Stack

- **Google Sans** — Heading 1, Heading 2, Heading 3
- **Roboto-Regular** — Body, Caption
- **Consolas** — Code

### Font Sources

```css
@font-face {
  font-family: "Google Sans";
  src: url("fonts/GoogleSans-Bold.ttf") format("truetype");
  font-weight: 700;
}
@font-face {
  font-family: "Google Sans";
  src: url("fonts/GoogleSans-Regular.ttf") format("truetype");
  font-weight: 400;
}
```

### Type Scale

| Role | Family | Size | Weight |
|------|--------|------|--------|
| Heading 1 | Google Sans | 100px | 700 |
| Heading 2 | Google Sans | 76px | 700 |
| Heading 3 | Google Sans | 64px | 700 |
| Body | Roboto-Regular | 14px | 400 |
| Caption | Roboto-Regular | 16px | 400 |
| Code | Consolas | 14px | 400 |

### Typography Rules

- Body/UI: **Google Sans**, Headings: **Roboto-Regular** — these are the only display fonts
- Max 3-4 font sizes per screen
- Headings: weight 600-700, body: weight 400
- Use color and opacity for text hierarchy, not additional font sizes
- Line height: 1.5 for body, 1.2 for headings

## Spacing & Layout

### Base Grid: 4px

Every dimension (margin, padding, gap, width, height) must be a multiple of **4px**.

### Spacing Scale

`2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24` px

### Spacing as Meaning

| Spacing | Use |
|---------|-----|
| 4-8px | Tight: related items (icon + label, avatar + name) |
| 12-16px | Medium: between groups within a section |
| 24-32px | Wide: between distinct sections |
| 48px+ | Vast: major page section breaks |

### Border Radius

Scale: `.3em, 0.4rem, .8rem, 1px, 2px, 3px, 4px, 5px, 6px, 8px, 10px, 12px, 13px, 14px, 15px, 16px, 18px, 20px, 24px, 25px, 28px, 32px, 34px, 40px, 48px, 49.5%, 49.9%, inherit, 100%`
Default: `15px`

### Container

Max-width: `991px`, centered with auto margins.

### Breakpoints

| Name | Value |
|------|-------|
| sm | 30.06em |
| xs | 245px |
| xs | 330px |
| xs | 360px |
| xs | 479px |
| xs | 480px |
| sm | 512px |
| sm | 560px |
| sm | 576px |
| sm | 616px |
| md | 720px |
| md | 767px |
| md | 768px |
| lg | 769px |
| lg | 770px |
| lg | 799px |
| lg | 809px |
| lg | 976px |
| lg | 991px |
| lg | 992px |
| lg | 1024px |
| xl | 1128px |
| xl | 1161px |
| xl | 1163px |
| xl | 1192px |
| xl | 1200px |
| xl | 1208px |
| 2xl | 1440px |
| 2xl | 1680px |
| 2xl | 1920px |

Mobile-first: design for small screens, layer on responsive overrides.

## Component Patterns

### Card

```css
.card {
  background: #004b7c;
  border: 1px solid #3c4043;
  border-radius: 15px;
  padding: 16px;
  box-shadow: inset 0-4px var(--color-indicator-current);
}
```

```html
<div class="card">
  <h3>Card Title</h3>
  <p>Card content goes here.</p>
</div>
```

### Button

```css
/* Primary */
.btn-primary {
  background: #cf0007;
  color: #ffffff;
  border-radius: 15px;
  padding: 8px 16px;
  font-weight: 500;
  transition: opacity 150ms ease;
}
.btn-primary:hover { opacity: 0.9; }

/* Ghost */
.btn-ghost {
  background: transparent;
  border: 1px solid #3c4043;
  color: #ffffff;
  border-radius: 15px;
  padding: 8px 16px;
}
```

```html
<button class="btn-primary">Get Started</button>
<button class="btn-ghost">Learn More</button>
```

### Input

```css
.input {
  background: #000000;
  border: 1px solid #3c4043;
  border-radius: 15px;
  padding: 8px 12px;
  color: #ffffff;
  font-size: 14px;
}
.input:focus { border-color: #cf0007; outline: none; }
```

```html
<input class="input" type="text" placeholder="Search..." />
```

### Badge / Chip

```css
.badge {
  display: inline-flex;
  align-items: center;
  padding: 4px 8px;
  border-radius: 9999px;
  font-size: 12px;
  font-weight: 500;
  background: #004b7c;
  color: #5c6f7c;
}
```

```html
<span class="badge">New</span>
<span class="badge">Beta</span>
```

### Modal / Dialog

```css
.modal-backdrop { background: rgba(0, 0, 0, 0.6); }
.modal {
  background: #004b7c;
  border: 1px solid #3c4043;
  border-radius: 100%;
  padding: 24px;
  max-width: 480px;
  width: 90vw;
  box-shadow: 0px 4px 12px var(--color-shadow);
}
```

```html
<div class="modal-backdrop">
  <div class="modal">
    <h2>Dialog Title</h2>
    <p>Dialog content.</p>
    <button class="btn-primary">Confirm</button>
    <button class="btn-ghost">Cancel</button>
  </div>
</div>
```

### Table

```css
.table { width: 100%; border-collapse: collapse; }
.table th {
  text-align: left;
  padding: 8px 12px;
  font-weight: 500;
  font-size: 12px;
  color: #5c6f7c;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  border-bottom: 1px solid #3c4043;
}
.table td {
  padding: 12px;
  border-bottom: 1px solid #3c4043;
}
```

```html
<table class="table">
  <thead><tr><th>Name</th><th>Status</th><th>Date</th></tr></thead>
  <tbody>
    <tr><td>Item One</td><td>Active</td><td>Jan 1</td></tr>
    <tr><td>Item Two</td><td>Pending</td><td>Jan 2</td></tr>
  </tbody>
</table>
```

### Navigation

```css
.nav {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 12px 16px;
  border-bottom: 1px solid #3c4043;
}
.nav-link {
  color: #5c6f7c;
  padding: 8px 12px;
  border-radius: 15px;
  transition: color 150ms;
}
.nav-link:hover { color: #ffffff; }
.nav-link.active { color: #cf0007; }
```

```html
<nav class="nav">
  <a href="/" class="nav-link active">Home</a>
  <a href="/about" class="nav-link">About</a>
  <a href="/pricing" class="nav-link">Pricing</a>
  <button class="btn-primary" style="margin-left: auto">Get Started</button>
</nav>
```

### Extracted Components

These components were found in the codebase:

**Button** (`html`)
- Variants: `overlay`, `md`, `tertiary`

**Navigation** (`html`)

**List** (`html`)

## Page Structure

The following page sections were detected:

- **Navigation** — Top navigation bar (8 items)
- **Hero** — Hero/banner section with headline and CTAs
- **Footer** — Page footer with links and info (9 items)
- **Cta** — Call-to-action section

When building pages, follow this section order and structure.

## Animation & Motion

This project uses **expressive motion**. Animations are part of the design language.

### CSS Animations

- `nodeInserted`
- `fadein`
- `fadeout`
- `dash`
- `pebbleDraw`

### Motion Tokens

- **Duration scale:** `0ms`, `0.001s`, `0.1s`, `0.167s`, `0.17s`, `0.2s`, `0.3s`, `0.33s`, `0.334s`, `25ms`, `50ms`, `83ms`, `84ms`, `132ms`, `167ms`, `200ms`, `216ms`, `218ms`, `220ms`, `250ms`, `300ms`, `330ms`, `334ms`, `336ms`, `350ms`, `400ms`, `500ms`, `560ms`, `667ms`, `916ms`, `1000ms`
- **Easing functions:** `ease`, `cubic-bezier(0.4,0,0.2,1)`, `ease-out`, `cubic-bezier(0,0,0.2,1)`, `cubic-bezier(0.4,0,1,1)`, `ease-in-out`, `ease-in`, `cubic-bezier(0.34,0,0.21,1)`, `cubic-bezier(0,0,0.21,1)`, `cubic-bezier(0.55,0,1,1)`, `linear`, `cubic-bezier(0.13,0,0.08,1)`, `cubic-bezier(1,0,1,0)`, `cubic-bezier(0.25,0.1,0.25,1.0)`
- **Animated properties:** `padding-top`, `top`

### Motion Guidelines

- **Duration:** Use values from the duration scale above. Short (0ms) for micro-interactions, long (1000ms) for page transitions
- **Easing:** Use `ease` as the default easing curve
- **Direction:** Elements enter from bottom/right, exit to top/left
- **Reduced motion:** Always respect `prefers-reduced-motion` — disable animations when set

## Depth & Elevation

### Shadow Tokens

- Subtle: `inset 0 0 0 1px #0073b1`
- Subtle: `inset 0 0 0 2px #006097`
- Subtle: `inset 0 0 0 2px #004b7c`
- Subtle: `inset 0 0 0 1px rgba(0,115,177,0.35)`
- Subtle: `inset 0 0 0 1px #7a6b3b`
- Subtle: `inset 0 0 0 2px #645831`

### Z-Index Scale

`0, 1, 2, 3, 4, 10, 40, 100, 101, 111, 115, 120, 200, 300, 400, 500, 700, 799, 800, 900, 999, 1000, 1100, 9999, 10000`

Use these exact values — never invent z-index values.

## Anti-Patterns (Never Do)

- **No blur effects** — no backdrop-blur, no filter: blur()
- **No zebra striping** — tables and lists use borders for separation
- **No invented colors** — every hex value must come from the palette above
- **No arbitrary spacing** — every dimension is a multiple of 4px
- **No extra fonts** — only Google Sans and Roboto-Regular and Consolas are allowed
- **No arbitrary border-radius** — use the scale: .3em, 0.4rem, .8rem, 1px, 2px, 3px, 4px, 5px, 6px, 8px
- **No opacity for disabled states** — use muted colors instead

## Workflow

1. **Read** `references/DESIGN.md` before writing any UI code
2. **Pick colors** from the Color System section — never invent new ones
3. **Set typography** — Google Sans, Roboto-Regular, Consolas only, using the type scale
4. **Build layout** on the 4px grid — check every margin, padding, gap
5. **Match components** to patterns above before creating new ones
6. **Apply elevation** — use shadow tokens
7. **Validate** — every value traces back to a design token. No magic numbers.

## Brand Spec

- **Favicon:** `https://static.licdn.com/aero-v1/sc/h/al2o9zrvru7aqj8e1x2rzsrca`
- **Site URL:** `https://www.linkedin.com`
- **Brand color:** `#cf0007`
- **Brand typeface:** Google Sans

## Quick Reference

```
Background:     #000000
Surface:        #004b7c
Text:           #ffffff / #5c6f7c
Accent:         #cf0007
Border:         #3c4043
Font:           Google Sans
Spacing:        4px grid
Radius:         15px
Components:     6 detected
```

## When to Trigger

Activate this skill when:
- Creating new components, pages, or visual elements for linkedin
- Writing CSS, Tailwind classes, styled-components, or inline styles
- Building page layouts, templates, or responsive designs
- Reviewing UI code for design consistency
- The user mentions "linkedin" design, style, UI, or theme
- Generating mockups, wireframes, or visual prototypes

---

# Full Reference Files

> Every output file is embedded below. Claude has full design system context from /skills alone.

## Design System Tokens (DESIGN.md)

# linkedin DESIGN.md

> Auto-generated design system — reverse-engineered via static analysis by skillui.
> Frameworks: None detected
> Colors: 20 · Fonts: 3 · Components: 6
> Icon library: not detected · State: not detected
> Primary theme: dark · Dark mode toggle: no · Motion: expressive

## Visual Reference

**Match this design exactly** — study colors, fonts, spacing, and component shapes before writing any UI code.

![linkedin Homepage](../screenshots/homepage.png)

---

## 1. Visual Theme & Atmosphere

This is a **dark-themed** interface with a warm tone. Depth is expressed through layered shadows and subtle surface color variation. Typography pairs **Roboto-Regular** for display/headings with **Google Sans** for body text, creating clear visual hierarchy through type contrast. Spacing follows a **4px base grid** (compact density), with scale: 2, 4, 6, 8, 10, 12, 14, 16px. The accent color **#cf0007** anchors interactive elements (buttons, links, focus rings). Motion is expressive — spring physics, layout animations, and staggered reveals are part of the visual language.

---

## 2. Color Palette & Roles

| Token | Hex | Role | Use |
|---|---|---|---|
| artdeco-reset-base-get-color-black | `#000000` | background | Page background, darkest surface |
| artdeco-reset-link-color-blue9 | `#004b7c` | surface | Card and panel backgrounds |
| color-button-label-primary | `#ffffff` | text-primary | Headings and body text |
| color-container-neutral | `#5c6f7c` | text-muted | Captions, placeholders, secondary info |
| color-button-container-secondary-emphasis-hover | `#70b5f9` | text-muted | Captions, placeholders, secondary info |
| color-container-neutral-hover | `#3c4043` | border | Dividers, card borders, outlines |
| color-container-alert | `#cf0007` | accent | CTAs, links, focus rings, active states |
| color-container-accent-3-hover | `#42391e` | accent | CTAs, links, focus rings, active states |
| color-container-caution | `#b74700` | danger | Error states, destructive actions |
| color-container-checked-hover | `#004d2a` | success | Success states, positive indicators |
| artdeco-reset-link-color-blue7 | `#0073b1` | info | Informational highlights |
| color-input-handle-disabled | `#cfcfcf` | unknown | Palette color |
| artdeco-reset-link-color-blue8 | `#006097` | unknown | Palette color |
| unknown | `#98d8f4` | unknown | Palette color |
| color-button-container-primary | `#0a66c2` | unknown | Palette color |
| color-data-sequential-a-2 | `#edf3f8` | unknown | Palette color |
| color-container-help-hover | `#592099` | unknown | Palette color |
| color-container-checked | `#057642` | unknown | Palette color |
| color-button-overlay-container-loading | `#e8eaed` | unknown | Palette color |
| color-container-help | `#8344cc` | unknown | Palette color |

### CSS Variable Tokens

```css
--artdeco-reset-base-border-zero: 0;
--artdeco-reset-base-background-transparent: transparent;
--artdeco-reset-base-border-collapse-collapse: collapse;
--artdeco-reset-base-background-color-ff9: #ff9;
--artdeco-reset-base-border-spacing-zero: 0;
--artdeco-reset-base-border-thickness-1-px: 1px;
--artdeco-reset-base-border-style-dotted: dotted;
--artdeco-reset-link-background-color-transparent: transparent;
--artdeco-reset-link-border-zero: 0;
--color-button-container-primary: #0a66c2;
--color-button-container-primary-border: rgba(0,0,0,0);
--color-button-container-primary-hover: #004182;
--color-button-container-primary-border-hover: #004182;
--color-button-container-secondary: rgba(0,0,0,0);
--color-button-container-secondary-hover: rgba(0,0,0,0.04);
--color-button-container-primary-border-active: rgba(0,0,0,0);
--color-button-container-secondary-border-hover: rgba(0,0,0,0.9);
--color-button-container-secondary-border-active: rgba(0,0,0,0.9);
--color-button-container-primary-active: #004182;
--color-button-container-secondary-active: rgba(0,0,0,0.08);
```


---

## 3. Typography Rules

**Font Stack:**
- **Google Sans** — Heading 1, Heading 2, Heading 3
- **Roboto-Regular** — Body, Caption
- **Consolas** — Code

**Font Sources:**

```css
@font-face {
  font-family: "Google Sans";
  src: url("fonts/GoogleSans-Bold.ttf") format("truetype");
  font-weight: 700;
}
@font-face {
  font-family: "Google Sans";
  src: url("fonts/GoogleSans-Regular.ttf") format("truetype");
  font-weight: 400;
}
```

| Role | Font | Size | Weight |
|---|---|---|---|
| Heading 1 | Google Sans | 100px | 700 |
| Heading 2 | Google Sans | 76px | 700 |
| Heading 3 | Google Sans | 64px | 700 |
| Body | Roboto-Regular | 14px | 400 |
| Caption | Roboto-Regular | 16px | 400 |
| Code | Consolas | 14px | 400 |

**Typographic Rules:**
- Limit to 3 font families max per screen
- Use **Google Sans** for body/UI text, **Roboto-Regular** for display/headings
- Maintain consistent hierarchy: no more than 3-4 font sizes per screen
- Headings use bold (600-700), body uses regular (400)
- Line height: 1.5 for body text, 1.2 for headings
- Use color and opacity for secondary hierarchy, not additional font sizes


---

## 4. Component Stylings

### Layout (1)

**Footer** — `html`

### Navigation (1)

**Navigation** — `html`

### Data Display (1)

**List** — `html`

### Data Input (1)

**Button** — `html`
- Variants: `overlay`, `md`, `tertiary`
- Animation: 

### Overlay (1)

**Modal** — `html`

### Media (1)

**Image** — `html`



---

## 5. Layout Principles

- **Base spacing unit:** 4px
- **Spacing scale:** 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24
- **Border radius:** .3em, 0.4rem, .8rem, 1px, 2px, 3px, 4px, 5px, 6px, 8px, 10px, 12px, 13px, 14px, 15px, 16px, 18px, 20px, 24px, 25px, 28px, 32px, 34px, 40px, 48px, 49.5%, 49.9%, inherit, 100%
- **Max content width:** 991px

**Spacing as Meaning:**
| Spacing | Use |
|---|---|
| 4-8px | Tight: related items within a group |
| 12-16px | Medium: between groups |
| 24-32px | Wide: between sections |
| 48px+ | Vast: major section breaks |


---

## 6. Depth & Elevation

### Flat — subtle depth hints

- `inset 0 0 0 1px #0073b1`
- `inset 0 0 0 2px #006097`
- `inset 0 0 0 2px #004b7c`

### Raised — cards, buttons, interactive elements

- `inset 0-4px var(--color-indicator-current)`
- `var(--artdeco-reset-forms-input-box-shadow)`
- `var(--artdeco-reset-forms-input-focus-box-shadow)`

### Floating — dropdowns, popovers, modals

- `0px 4px 12px var(--color-shadow)`
- `0 0 0 6px var(--color-checked) inset,0 0 0 10px var(--color-element-shift-on-dark-flip) inset`
- `0 0 0 1px rgba(0,0,0,0.15),0 12px 18px 1px rgba(0,0,0,0.2)`

### Overlay — full-screen overlays, top-level dialogs

- `0 25px 50px -12px rgba(0,0,0,0.25)`

### Z-Index Scale

`0, 1, 2, 3, 4, 10, 40, 100, 101, 111, 115, 120, 200, 300, 400, 500, 700, 799, 800, 900, 999, 1000, 1100, 9999, 10000`



---

## 7. Animation & Motion

This project uses **expressive motion**. Animations are an integral part of the experience.

### CSS Animations

- `@keyframes nodeInserted`
- `@keyframes fadein`
- `@keyframes fadeout`
- `@keyframes dash`
- `@keyframes pebbleDraw`
- `@keyframes pebbleGrow`
- `@keyframes loaderfade`
- `@keyframes artdecoBadgeAnimationIn1`

### Animated Components

- **Button**: 

### Motion Guidelines

- Duration: 150-300ms for micro-interactions, 300-500ms for page transitions
- Easing: `ease-out` for enters, `ease-in` for exits
- Always respect `prefers-reduced-motion`


---

## 8. Do's and Don'ts

### Do's

- Use `#cf0007` for interactive elements (buttons, links, focus rings)
- Use `#000000` as the primary page background
- Pair **Google Sans** (body) with **Roboto-Regular** (display) — these are the only allowed fonts
- Follow the **4px** spacing grid for all margins, padding, and gaps
- Use the defined shadow tokens for elevation — see Section 6
- Use border-radius from the scale: .3em, 0.4rem, .8rem, 1px, 2px
- Reuse existing components from Section 4 before creating new ones

### Don'ts

- Don't introduce colors outside this palette — extend the design tokens first
- Don't introduce additional font families beyond Google Sans and Roboto-Regular and Consolas
- Don't use arbitrary spacing values — stick to multiples of 4px
- Don't create custom box-shadow values outside the system tokens
- Don't use arbitrary border-radius values — pick from the defined scale
- Don't duplicate component patterns — check Section 4 first
- Don't use backdrop-blur or blur effects

### Anti-Patterns (detected from codebase)

- No blur or backdrop-blur effects
- No zebra striping on tables/lists


---

## 9. Responsive Behavior

| Name | Value | Source |
|---|---|---|
| sm | 30.06em | css |
| xs | 245px | css |
| xs | 330px | css |
| xs | 360px | css |
| xs | 479px | css |
| xs | 480px | css |
| sm | 512px | css |
| sm | 560px | css |
| sm | 576px | css |
| sm | 616px | css |
| md | 720px | css |
| md | 767px | css |
| md | 768px | css |
| lg | 769px | css |
| lg | 770px | css |
| lg | 799px | css |
| lg | 809px | css |
| lg | 976px | css |
| lg | 991px | css |
| lg | 992px | css |
| lg | 1024px | css |
| xl | 1128px | css |
| xl | 1161px | css |
| xl | 1163px | css |
| xl | 1192px | css |
| xl | 1200px | css |
| xl | 1208px | css |
| 2xl | 1440px | css |
| 2xl | 1680px | css |
| 2xl | 1920px | css |

**Approach:** Use `@media (min-width: ...)` queries matching the breakpoints above.


---

## 10. Agent Prompt Guide

Use these as starting points when building new UI:

### Build a Card

```
Background: #004b7c
Border: 1px solid #3c4043
Radius: 15px
Padding: 16px
Font: Google Sans
Use shadow tokens from Section 6.
```

### Build a Button

```
Primary: bg #cf0007, text white
Ghost: bg transparent, border #3c4043
Padding: 8px 16px
Radius: 15px
Hover: opacity 0.9 or lighter shade
Focus: ring with #cf0007
```

### Build a Page Layout

```
Background: #000000
Max-width: 991px, centered
Grid: 4px base
Responsive: mobile-first, breakpoints from Section 9
```

### Build a Stats Card

```
Surface: #004b7c
Label: #5c6f7c (muted, 12px, uppercase)
Value: #ffffff (primary, 24-32px, bold)
Status: use success/warning/danger from Section 2
```

### Build a Form

```
Input bg: #000000
Input border: 1px solid #3c4043
Focus: border-color #cf0007
Label: #5c6f7c 12px
Spacing: 16px between fields
Radius: 15px
```

### General Component

```
1. Read DESIGN.md Sections 2-6 for tokens
2. Colors: only from palette
3. Font: Google Sans, type scale from Section 3
4. Spacing: 4px grid
5. Components: match patterns from Section 4
6. Elevation: shadow tokens
```

## Bundled Fonts (fonts/)

The following font files are bundled in the `fonts/` directory:

- `fonts/GoogleSans-Bold.ttf`
- `fonts/GoogleSans-Medium.ttf`
- `fonts/GoogleSans-Regular.ttf`
- `fonts/GoogleSans-SemiBold.ttf`

Use these local font files in `@font-face` declarations instead of fetching from Google Fonts.

## Homepage Screenshots (screenshots/)

![homepage.png](screenshots/homepage.png)

