# Figma Component Variant Matrix - Neobrutalism

Naming convention: **`Category / Name / Property=Value`**

Use with `figma_neobrutalism_tokens.json`. All shadows: **blur 0**, color `#0B0B0B`.

---

## 1) Card / Base

**Component set:** `Card / Base`

| Variant | Fill | Stroke | Shadow (x, y) | Notes |
|---------|------|--------|----------------|-------|
| **Default** | `bg.card` `#F7F7FF` | 3px black | 7, 7 | Rest state |
| **Hover** | `bg.card` | 3px black | **10, 10** | “Lift” — no blur |
| **Pressed** | `bg.card` | 3px black | **3, 3** | Nudge frame +2px right/down vs default |

**Figma property:** `State` = `Default | Hover | Pressed`

**Layer naming inside instance:**

- `Stroke / Border`
- `Content` (auto layout vertical, gap 8)
- `Shadow` (as separate rectangle behind, or effect on frame)

---

## 2) Card / Recommendation

**Extends:** `Card / Base`

**Extra properties:** none required; content slots:

- `Title`
- `Meta`
- `Chips` (horizontal auto layout)
- `Progress` (bar)

**Chip** nested component: `Chip / Default` (see below).

---

## 3) Card / Trending

**Extends:** `Card / Base`

Same variants as base. Content: title + meta + single `Chip / Trending`.

---

## 4) Chip / Neobrutal

**Component set:** `Chip`

| Variant | Fill | Stroke | Shadow |
|---------|------|--------|--------|
| **Default** | `accent.pink` `#FF5D8F` | 2px black | none |
| **Hover** | `#FF7BA8` (slightly lighter) | 2px black | none |
| **Pressed** | `accent.pink` | 2px black | **2, 2** hard shadow |

**Figma property:** `State` = `Default | Hover | Pressed`

**Figma property:** `Type` = `Neutral | Trending | Match` (optional text swap only)

---

## 5) Metric / Tile

**Component set:** `Metric`

| Variant | Fill | Stroke | Shadow |
|---------|------|--------|--------|
| **Default** | `bg.metric` `#CBF3F0` | 3px black | 5, 5 |
| **Hover** | `#D7F7F4` | 3px black | 7, 7 |
| **Pressed** | `bg.metric` | 3px black | 3, 3 |

**Slots:** `Label` (caption), `Value` (bold number)

---

## 6) Input / Select

**Component set:** `Input / Select`

| Variant | Fill | Stroke | Shadow |
|---------|------|--------|--------|
| **Default** | white | 3px black | 5, 5 |
| **Hover** | `#FAFAFA` | 3px black | 6, 6 |
| **Focused** | white | **4px** black | 4, 4 |
| **Disabled** | `#E8E8E8` | 2px `#666` | none |

**Figma property:** `State` = `Default | Hover | Focused | Disabled`

---

## 7) Hero / Panel

**Component set:** `Hero / Panel`

| Variant | Shadow |
|---------|--------|
| **Default** | 10, 10 |
| **Hover** (optional marketing) | 12, 12 |
| **Pressed** | 6, 6 |

---

## 8) Prototype connections (quick)

- **Card / Base**: `Default` → `Hover` (While hovering)
- **Card / Base**: `Hover` → `Pressed` (While pressing)
- **Card / Base**: `Pressed` → `Default` (After delay 0ms on release)

Repeat pattern for Chip, Metric, Input.

---

## 9) File organization in Figma

```
📁 Design system
  📁 Primitives (Colors, Type, Effects)
  📁 Components
    📁 Card
    📁 Chip
    📁 Metric
    📁 Input
    📁 Hero
📁 Screens
  📄 Desktop / App
  📄 Mobile / App
```

This keeps variants searchable and matches dev handoff.
