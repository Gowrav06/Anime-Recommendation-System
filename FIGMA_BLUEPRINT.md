# Figma Blueprint - Neobrutalist Anime Recommender

Use this to rebuild the full UI in Figma quickly.

## 1) Frame setup

- Create frame: `Desktop / App`
- Size: `1440 x 1800` (or `1440 x 1200` if you prefer fold-first)
- Fill: `#FFE66D` (`bg.canvas`)
- Layout grid:
  - Columns: `12`
  - Margin: `56`
  - Gutter: `24`
  - Type: `Stretch`

## 2) Global styles and variables

Import values from `figma_neobrutalism_tokens.json`.

- **Fonts**
  - Headings: `Space Grotesk`
  - Body/UI: `IBM Plex Mono`
- **Core neobrutalism rules**
  - Border radius: `0`
  - Borders: `3-4 px`, black
  - Shadow: hard offset, blur `0`
  - High-contrast flat fills

## 3) Main layout structure (Auto Layout)

Create root container inside frame:

- Name: `Root Stack`
- Auto Layout: `Vertical`
- Width: `Fill container`
- Padding: `24`
- Gap: `20`

Then create these sections in order:

1. `Hero Panel`
2. `Body Row` (horizontal split)
3. `Footer Caption`

### Body Row

- Auto Layout: `Horizontal`
- Gap: `24`
- Left panel width: `~66%`
- Right panel width: `~34%`

## 4) Component blueprint

## A. Hero Panel

- Frame name: `Hero Panel`
- Auto Layout: `Vertical`
- Padding: `20`
- Gap: `8`
- Fill: `#2EC4B6`
- Stroke: `4px #0B0B0B`
- Shadow: `x:10, y:10, blur:0, color:#0B0B0B`

Children:
- `H1 Title`
  - Text: `NEOBRUTALIST ANIME RECOMMENDER`
  - Font: Space Grotesk 32 Bold
  - Uppercase
- `Subtitle`
  - IBM Plex Mono 14 Regular
- `Style Badge`
  - Fill: `#FFFFFF`
  - Stroke: `3px #0B0B0B`
  - Shadow: `5,5,0,#0B0B0B`
  - Text 12 Bold uppercase

## B. Left panel

Create vertical stack:

- Name: `Left Panel`
- Auto Layout: `Vertical`
- Gap: `14`

Add these blocks:

1. `Mission Control`
2. `Recommended Anime Cards`
3. `KPI Tiles`
4. `Threshold Experiment`

### Mission Control block

- Section label: Space Grotesk 18 Bold uppercase
- Input row with 2 controls:
  - `Select: Choose target anime`
  - `Slider: Similarity threshold`
  - `Slider: Recommendation list size`

Input style:
- Fill: `#FFFFFF`
- Stroke: `3px #0B0B0B`
- Shadow: `5,5,0,#0B0B0B`
- Height: `44`

### Recommendation card component

Create reusable component `Card / Recommendation`:

- Auto Layout: Vertical
- Padding: `14`
- Gap: `8`
- Fill: `#F7F7FF`
- Stroke: `3px #0B0B0B`
- Shadow: `7,7,0,#0B0B0B`

Child layers:
- Title (Space Grotesk 16 Bold)
- Meta line (IBM Plex Mono 13)
- Chips row:
  - Chip fill: `#FF5D8F`
  - Stroke: `2px #0B0B0B`
  - Radius: `0`
  - Text: IBM Plex Mono 11 SemiBold
- Progress bar:
  - Track: `#FFFFFF` with `2px #0B0B0B`
  - Fill: `#FF5D8F`

### KPI Tiles row

- Horizontal auto layout, 3 equal tiles
- Tile component:
  - Fill: `#CBF3F0`
  - Stroke: `3px #0B0B0B`
  - Shadow: `5,5,0,#0B0B0B`
  - Padding: `8`
  - Label: 12
  - Value: 20 Bold

### Threshold block

- Section title
- Chart placeholder card (same card style)
- Optional table card below

## C. Right panel (Trending rail)

- Name: `Right Panel`
- Auto Layout: `Vertical`
- Gap: `12`

Children:
- Section title: `TRENDING NOW`
- Repeat component `Card / Trending`

`Card / Trending` is same base as recommendation card with:
- Title
- Meta lines (score, members, popularity)
- One chip: `Trending`

## 5) Quick wireframe map

Use this hierarchy as your Figma Layers panel:

- `Desktop / App`
  - `Root Stack`
    - `Hero Panel`
      - `H1 Title`
      - `Subtitle`
      - `Style Badge`
    - `Body Row`
      - `Left Panel`
        - `Section / Mission Control`
        - `Section / Recommended Anime`
          - `Card / Recommendation` x N
        - `Section / KPI Tiles`
        - `Section / Threshold Experiment`
      - `Right Panel`
        - `Section / Trending Now`
        - `Card / Trending` x N
    - `Footer Caption`

## 6) Figma build checklist (10-minute run)

- Create color variables from token JSON.
- Create text styles (H1, section title, body, caption).
- Build `Card / Base` component first.
- Create `Card / Recommendation` and `Card / Trending` variants.
- Build `Chip` and `Metric Tile` as reusable components.
- Assemble page via Auto Layout (no manual pixel pushing).

## 7) Optional interaction prototype

- Add hover variant on cards:
  - Move shadow from `7,7` to `10,10`
  - Keep blur at `0`
- Add pressed variant:
  - Shadow to `3,3`
  - Nudge card `+2,+2`

This keeps the brutalist tactile feel in prototype mode.

## 8) Related Figma docs

- **Import tokens into Figma (plugins + JSON):** `figma_import/FIGMA_IMPORT.md`
- **Other import methods (CSS, CSV, manual):** `figma_import/ALTERNATIVE_IMPORT.md`
- **Figma-importable token files:** `figma_import/neobrutalist.tokens.json` and `figma_import/neobrutalist-simple.tokens.json`
- **Mobile frame (390×844):** `FIGMA_MOBILE_BLUEPRINT.md`
- **Component variants (default / hover / pressed):** `FIGMA_COMPONENT_VARIANTS.md`
- **Legacy reference (human-readable, not plugin-import):** `figma_neobrutalism_tokens.json`
