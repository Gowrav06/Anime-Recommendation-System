# Figma Mobile Blueprint - Neobrutalist Anime Recommender

Matches `figma_neobrutalism_tokens.json` and the desktop blueprint. Use for iPhone 14 / 15 Pro class devices.

## 1) Frame setup

- Create frame: `Mobile / App`
- Size: **`390 x 844`**
- Fill: `#FFE66D` (`bg.canvas`)
- Safe area (optional overlay guide):
  - Top inset: `59` (status bar + notch area typical)
  - Bottom inset: `34` (home indicator)
- Layout grid (mobile):
  - Columns: `4`
  - Margin: `16`
  - Gutter: `12`
  - Type: `Stretch`

## 2) Typography scale (mobile)

Same fonts as desktop; adjust sizes for readability on small screens.

| Role | Font | Size | Weight |
|------|------|------|--------|
| Hero title | Space Grotesk | 24 | Bold |
| Section title | Space Grotesk | 16 | Bold |
| Card title | Space Grotesk | 15 | Bold |
| Body | IBM Plex Mono | 13 | Regular |
| Meta / caption | IBM Plex Mono | 11–12 | Regular |
| Chip | IBM Plex Mono | 10–11 | SemiBold |

## 3) Root layout

- Name: `Root Stack`
- Auto Layout: **Vertical**
- Width: **Fill** (`390` minus horizontal padding)
- Horizontal padding: **`16`**
- Vertical padding: **`16`** top, **`24`** bottom (clear home indicator)
- Gap between sections: **`16`**

## 4) Section order (single column)

Stack top to bottom:

1. `Hero Panel` (full width)
2. `Mission Control` (select + sliders)
3. `Recommended Anime` (vertical list of cards)
4. `KPI Tiles` (3-up: use **vertical stack** of 3 tiles, or 2+1 if you prefer)
5. `Threshold Experiment` (chart + optional table in expander)
6. `Trending Now` (vertical list of trending cards)
7. `Footer Caption`

**Note:** On mobile there is no side-by-side body row; trending moves **below** recommendations so the primary task stays first.

## 5) Component sizing (mobile)

### Hero Panel

- Padding: `16`
- Stroke: `4px #0B0B0B`
- Fill: `#2EC4B6`
- Shadow: `8, 8, 0, #0B0B0B` (slightly smaller than desktop `10,10` for scale)

### Cards (`Card / Recommendation`, `Card / Trending`)

- Padding: `12`
- Stroke: `3px #0B0B0B`
- Fill: `#F7F7FF`
- Shadow: **`6, 6, 0, #0B0B0B`** (tighter than desktop `7,7`)

### Inputs & sliders

- Min touch target height: **`44`**
- Select / dropdown: same neobrutal style as desktop (`3px` stroke, `5,5` shadow)

### KPI tiles

- Full width each, or 3 in a **vertical** column with gap `8`
- Tile shadow: `4, 4, 0, #0B0B0B` (readability on small screens)

## 6) Layer hierarchy (Figma)

- `Mobile / App`
  - `Root Stack`
    - `Hero Panel`
    - `Section / Mission Control`
    - `Section / Recommended Anime`
      - `Card / Recommendation` × N
    - `Section / KPI Tiles`
      - `Metric Tile` × 3
    - `Section / Threshold Experiment`
    - `Section / Trending Now`
      - `Card / Trending` × N
    - `Footer Caption`

## 7) Prototype scroll

- Wrap `Root Stack` in a **vertical scroll** frame if content exceeds `844`, or set frame to **auto height** and use device preview with scroll.

## 8) Responsive handoff (optional)

- Duplicate `Mobile / App` → `Tablet / App` at `768 x 1024`
- Use two-column body (Mission + Recs left, Trending right) from `768` breakpoint, same tokens.
