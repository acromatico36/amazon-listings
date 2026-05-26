# Workflow 07 — Image Brief Generator

Amazon requires 7-9 product images per listing. Image quality drives CTR more than any other single factor — a great main image can 2-3x a listing's CTR.

This workflow generates a brief that gets handed to Ideogram 3.0 (or any image AI / photographer) to produce all 9 images in one batch.

---

## The 9-image structure

| # | Type | Spec | Purpose |
|---|---|---|---|
| 1 | **Main** | Pure white bg (255,255,255), 1600×1600 minimum (zoom-enabled), product fills 85% of frame | The only one Amazon shows in search results — this is the click-bait image |
| 2 | **Lifestyle (hero use)** | 1600×1600, in-context, real human if possible | The "yes, this fits my life" moment |
| 3 | **Infographic (key benefits)** | 1600×1600, 3-4 callouts | "Why this product" at a glance |
| 4 | **Ingredient / detail close-up** | 1600×1600 macro | Build trust through transparency |
| 5 | **Scale comparison** | 1600×1600 with object for scale (hand, mug, etc.) | Prevents "smaller than I thought" returns |
| 6 | **Packaging detail** | 1600×1600 showing every side of packaging | Sets expectations on unboxing |
| 7 | **Lifestyle (secondary use)** | 1600×1600 alternate scenario | Expands the "fits my life" anchor |
| 8 | **Comparison chart image** | 1600×1600 — your product vs your other SKUs (NEVER competitor brands by name) | Anchors value |
| 9 | **Founder / story image** | 1600×1600 with founder + handwritten note overlay | The emotional hook |

Plus 1 optional: short 6-second product video (handled in `workflows/08-video-brief.md`).

---

## Brief template (paste into Ideogram or hand to photographer)

```
PRODUCT: [Brand + Product Name]
CATEGORY: [Amazon category]
BRAND VOICE: [from CLAUDE.md — e.g., "Retro-vintage homemaker meets modern minimalism, terracotta + cream palette, warm editorial"]

### IMAGE 1 — MAIN (Amazon hero)
Style: Pure white background, RGB(255,255,255), no shadow, no reflection, no
text, no logo overlay. Product fills 85% of frame. Top-down or 3/4 angle.
1600×1600 minimum, 2000×2000 ideal.

Product: [describe product — packaging, label, color, size]

PROHIBITED by Amazon: any text overlay, any badge ("organic"/"natural"/etc.),
any URL, any QR code, any human, any other product, any background object,
any colored gradient, any drop shadow.

---

### IMAGE 2 — LIFESTYLE HERO
Style: [from brand voice — e.g., warm editorial, golden-hour kitchen light,
real human hand or family scene]
Setting: [specific — e.g., "Mom wiping marble kitchen counter, toddler in
high chair in background, morning natural light from window-left"]
Mood: [emotional — e.g., calm competence, "this is the family that cracked it"]
Product placement: visible in foreground or being used, label readable
Lighting: Soft natural, no harsh shadows
Composition: Rule of thirds, product at intersection
1600×1600.

---

### IMAGE 3 — INFOGRAPHIC (Key Benefits)
Layout: Product centered, 3-4 callouts with leader lines pointing to specific
benefits
Callouts (each ≤ 6 words):
  - "100+ sprays per bottle"
  - "Plant-based, no synthetic fragrance"
  - "Saves 42 lbs CO2"
  - "Made in small batches"
Background: Soft cream (#F4EDE4) or terracotta tint (#C97B5F at 10%)
Typography: Serif headline + sans-serif callouts (matches brand)
1600×1600.

---

### IMAGE 4 — INGREDIENT CLOSE-UP
Macro shot of bottle label OR ingredient (e.g., citric acid crystals, plant
extract). Tight crop, soft focus, label readable.
Background: warm wood, marble, or pure white.
1600×1600.

---

### IMAGE 5 — SCALE COMPARISON
Product next to a coffee mug, human hand, or 12oz can. No text overlay needed —
the scale object does the work.
Background: white or kitchen counter context.
1600×1600.

---

### IMAGE 6 — PACKAGING DETAIL
4-panel grid: front / back / side / top of packaging.
Background: white.
Show ingredient list legibly on back panel.
1600×1600.

---

### IMAGE 7 — LIFESTYLE SECONDARY
Different use case from Image 2. E.g., if Image 2 is kitchen counter, Image 7
is bathroom tile, baby high chair, pet bowl wash.
Same brand-voice lighting.
1600×1600.

---

### IMAGE 8 — COMPARISON GRID
3-column visual comparison: [Your SKU 1] | [Your SKU 2] | [Generic standard]
Each column: small product image + 4-row spec checkmarks
Use ✓ and ✗ (or filled / hollow circles)
NEVER name a competitor brand.
1600×1600.

---

### IMAGE 9 — FOUNDER / STORY
Founder with product OR founder portrait + handwritten note overlay.
Handwritten note text: [1-2 sentence story — e.g., "I built this because 21
years of Crohn's taught me what's in our homes matters. — Italo"]
Background: home setting, warm light.
1600×1600.
```

---

## Hand-off

Paste this brief into:
- **Ideogram 3.0** (https://ideogram.ai) — best for infographics with legible text and white-bg cutouts
- OR **Banana MCP** (already wired) — fast iteration on lifestyle scenes
- OR a photographer / Acromatico Photography for the hero shots (if budget allows)

For Image 1 specifically, real photography beats AI almost always. Reserve AI for Images 2-9 where you need many shots fast and Amazon doesn't penalize generated visuals.

---

## Quality check (before upload)

- [ ] All images ≥ 1600×1600 (zoom-enabled = required for ≥ 1000×1000)
- [ ] Image 1 is on pure RGB(255,255,255) white
- [ ] No text in Image 1
- [ ] No competitor brand mentioned in any image
- [ ] No URL / QR / price / "sale" badge anywhere
- [ ] File format JPG or PNG, < 10MB each
- [ ] Sequential order matches the structure above (Amazon uses order = priority)
