# PoliScope — UI/UX Design System Documentation

## 1. Design Philosophy & Aesthetic Vision

PoliScope is crafted with a high-density, information-rich visual aesthetic tailored for analytical clarity, institutional gravitas, and high operational efficiency. 

### Core Design Tenets:
1. **Neutral Surfaces with Targeted Accents**: Avoid generic blues and neon colors. Use muted editorial palettes (Plum, Slate, Pine, Clay, Ochre) inspired by financial terminals and geographic monographs.
2. **Tabular Numerics & Typographic Discipline**: Pair technical sans-serif fonts for data reading with geometric display fonts for headings and key metrics. All numbers use `tabular-nums` for rock-solid tabular alignment.
3. **Layered Micro-interactions**: Smooth state transitions, shimmer skeletons, count-up animations, custom SVG crosshairs, and pulse indicators deliver high perceived responsiveness.
4. **Adaptive Form Factors**: Seamless transitions across 4K displays, ultrawide desktops, laptops, tablets (rail sidebar), and mobile devices (translucent glass dock bar).

---

## 2. Typography System

| Role | Font Family | Weights | Optical Sizing | Use Case |
| :--- | :--- | :--- | :--- | :--- |
| **Display & Numbers** | `'Jura', system-ui, sans-serif` | 300, 600, 700 | Auto | Top headers, Big metric KPIs, Stability Gauge numbers, Brand logo mark |
| **Body & UI Elements** | `'Exo', system-ui, sans-serif` | 400, 500, 600, 700 | Auto | General copy, sidebar links, table data, buttons, inputs, tooltips |
| **Monospace / Code** | `ui-monospace, SFMono-Regular, Menlo, monospace` | 400 | N/A | Terminal log outputs, inline code tags, data format previews |

```css
/* Typography Scale */
--font-display-hero: 60px / 1.05 'Jura';   /* Main prediction score */
--font-title-lg:     clamp(25px, 3.3vw, 36px) 'Jura'; /* Global overview title */
--font-card-title:   16px / 1.3 'Jura';    /* Section and Card headings */
--font-kpi-value:    28px / 1.15 'Jura';   /* Primary card big numbers */
--font-body:         14px / 1.5 'Exo';     /* Default UI text */
--font-label:        12.5px / 1.2 'Exo';   /* Table headers & metadata labels */
--font-micro:        11px / 1.0 'Exo';     /* Keyboard badges, spark labels */
```

---

## 3. Color Palette & Theming Tokens

### 3.1 Base Semantic Tokens (Default Theme: Plum & Dark Ink)

```css
:root {
  /* Surface Tokens */
  --bg:    #eef0ee;  /* Canvas background */
  --card:  #ffffff;  /* Elevated container surface */
  --sb:    #1a2320;  /* Sidebar dark ink surface */
  --soft:  #e7ebe8;  /* Sub-surface / chip background */
  --bd:    #dadfdb;  /* Hairline border divider */

  /* Text & Foreground */
  --tx:    #1d2420;  /* High-contrast primary ink */
  --mu:    #657068;  /* Secondary muted label color */
  --onac:  #ffffff;  /* Text on active accent */

  /* Default Accent (Plum) */
  --ac:    #7a3b69;  /* Primary brand accent */
  --ac2:   #7a3b69;
  --acs:   #f5eaf2;  /* Soft accent tint */
  --grad:  #7a3b69;  /* Brand gradient */

  /* Geopolitical Risk Status Colors */
  --ok:    #2f7d57;  /* Low Risk (Green) */
  --wa:    #c98a1b;  /* Moderate Risk / Watch (Amber) */
  --bad:   #b83a3a;  /* High Risk / Critical (Crimson) */
}
```

### 3.2 Dark Mode Tokens (`:root[data-theme="dark"]`)
```css
:root[data-theme="dark"] {
  --bg:    #0f1412;
  --card:  #171d1a;
  --sb:    #0b100e;
  --soft:  #1e2622;
  --bd:    #27302b;
  --tx:    #e6ebe7;
  --mu:    #8f9a93;
  --onac:  #1d1019;
  --ac:    #d391c3;
  --ac2:   #d391c3;
  --acs:   #2b1f28;
  --ok:    #4bb582;
  --wa:    #e0a43a;
  --bad:   #e06a6a;
}
```

### 3.3 Dynamic User Accent Themes
Users can dynamically switch accents from the display settings popover:
- **Plum**: `#7a3b69` (Deep sophisticated editorial plum)
- **Slate**: `#3d5a80` (Cool geopolitical intelligence navy)
- **Pine**: `#2f6f4f` (Diplomatic botanical green)
- **Clay**: `#b4532a` (Warm earth terracotta)
- **Ochre**: `#8f6f12` (Historical parchment amber)

---

## 4. Component Design Specifications

### 4.1 Stability Scale ("Every Country on One Scale")
- **Concept**: Continuous visual strip mapping all tracked nations along the $[-2.5, +2.5]$ stability continuum.
- **Visual Encoding**:
  - 3 background status bands (`High risk`, `Moderate`, `Low risk`).
  - Circular country pills displaying emoji flags with collision-avoidance stacking (`gPlace()` algorithm).
  - Hover tooltip with 5-year trend delta and categorical tag.
  - Smooth animation on initial landing (`land` keyframe).

### 4.2 Interactive Needle Gauge & Risk Badges
- **Gauge**: Dual-gradient linear bar transitioning from crimson $\to$ amber $\to$ green.
- **Needle**: Monochromatic sliding indicator calibrated to $[-2.5, +2.5]$ score scale.
- **Risk Badge**: Pill badge with pulsing dot pseudo-element:
  - `High Risk`: Crimson background tint with high-contrast crimson text.
  - `Moderate Risk`: Amber background tint.
  - `Low Risk`: Emerald background tint.

### 4.3 KPI Metric Cards
- Clickable surface triggering the main chart to refocus on the selected metric.
- Dynamic count-up transitions on value updates.
- Integrated micro-sparklines rendering the country's full 28-year trajectory.

### 4.4 Settings Bottom-Sheet / Popover (`#stp`)
- Desktop: Floating anchored modal with blur backdrop.
- Mobile: Bottom drawer sheet (`border-radius: 22px 22px 0 0`) with touch-friendly targets.
- Controls: Light/Dark/System theme switch, 5-swatch accent selector, Cozy vs. Compact density toggle, Tips visibility toggle.

---

## 5. Responsive Layout Architecture

```
Breakpoints:
  >= 2000px : Ultra-wide desktop (Max width 1760px, font-size 15px, 380px charts)
  >= 1500px : Large desktop (Max width 1480px, 340px charts, 20px card gap)
  1180px - 901px : Tablet Landscape (Icon rail sidebar 68px width)
  <= 900px  : Tablet Portrait & Mobile (Fixed glass bottom dock, header auto-hide)
  <= 700px  : Mobile screens (1-column cards, stacked tables, 48px flags)
  <= 380px  : Ultra-compact phones (Single column KPIs, optimized tap targets)
```

### Mobile Bottom Glass Dock
On screens $\le 900\text{px}$, the desktop sidebar morphs into a floating bottom dock:
```css
aside {
  position: fixed;
  left: 10px;
  right: 10px;
  bottom: calc(10px + env(safe-area-inset-bottom, 0px));
  backdrop-filter: blur(24px) saturate(1.7);
  background: color-mix(in srgb, var(--sb) 62%, transparent) !important;
  border-radius: 22px;
  border: 1px solid rgba(255, 255, 255, 0.08);
}
```

---

## 6. Accessibility & Motion Standards

1. **Focus Ring**: Custom 2px solid offset focus indicator (`:focus-visible`).
2. **Keyboard Traversal**:
   - `Ctrl+K` or `/`: Search country.
   - `1` through `8`: Instant page switching.
   - `T`: Theme toggle.
   - `,`: Display settings drawer.
   - `Esc`: Close open dialogs, fullscreens, or dropdowns.
3. **Motion Sensitivity**: Complete animation suppression via `@media (prefers-reduced-motion: reduce)`.
4. **Touch Ergonomics**: All interactive elements scale to $\ge 44\text{px}$ touch targets under `(pointer: coarse)`.
