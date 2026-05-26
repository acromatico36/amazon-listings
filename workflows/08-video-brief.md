# Workflow 08 — Video Brief Generator

Amazon allows ONE main listing video (auto-plays muted in image carousel) and unlimited Sponsored Brands Video (SBV) ads.

For listing video, the only metric that matters is: does it make people stop scrolling and add to cart?

---

## Spec

- Length: 15-30 seconds (sweet spot 18-22s)
- Resolution: 1920×1080 minimum, MP4 H.264
- Captions: Burned-in (90% of Amazon video plays muted)
- Hook: First 2 seconds is everything
- No price callouts, no "sale", no competitor brand names, no URLs

---

## The 6-shot structure (use this every time)

| Shot | Time | What | Caption |
|---|---|---|---|
| 1 | 0:00-0:02 | The pain — visual or text hook | "Your floor cleaner has 14 ingredients you can't pronounce." |
| 2 | 0:02-0:05 | Product reveal in lifestyle context | "Ours has 4." |
| 3 | 0:05-0:10 | Demo — product being used | "Plant-based. Zero synthetic fragrance." |
| 4 | 0:10-0:14 | Benefit / proof | "One concentrate = 100+ spray bottles." |
| 5 | 0:14-0:18 | Emotional anchor / mission | "Detoxify your home. For real this time." |
| 6 | 0:18-0:22 | Brand + CTA | "Ecolosophy — Clean With Love" |

---

## Brief template (paste into Runway Gen-4 or a video editor)

```
PROJECT: [Product] listing video
DURATION: 22s
TONE: [from brand voice — e.g., warm, confident, grounded, anti-corporate]
RESOLUTION: 1920×1080, MP4
CAPTIONS: Burned-in, sans-serif, white on dark transparent box

### SHOT 1 — HOOK (0:00-0:02)
Visual: Close-up of a generic spray bottle ingredient label, fast scroll
Caption: "Your floor cleaner has 14 ingredients you can't pronounce."
Audio: subtle ambient room tone, no music yet

### SHOT 2 — PRODUCT REVEAL (0:02-0:05)
Visual: Slow push-in on Ecolosophy bottle on kitchen counter, morning light
Caption: "Ours has 4."
Audio: Soft acoustic kick-in

### SHOT 3 — DEMO (0:05-0:10)
Visual: Real hand mixing concentrate into spray bottle with water, then
spraying on marble counter, wiping with cloth
Caption: "Plant-based surfactants. Food-grade citric acid. Purified water.
That's it."
Audio: Music continues, subtle ASMR of spray + wipe

### SHOT 4 — BENEFIT (0:10-0:14)
Visual: One 16oz bottle next to a row of ~100 empty spray bottles fading in
behind it
Caption: "One concentrate = 100+ refills."

### SHOT 5 — EMOTIONAL ANCHOR (0:14-0:18)
Visual: Mom with toddler crawling on freshly-cleaned floor
Caption: "Detoxify your home. For your kids. For real this time."

### SHOT 6 — BRAND + CTA (0:18-0:22)
Visual: Bottle centered on white with Ecolosophy logo + tagline
Caption: "Ecolosophy — Clean With Love"
Audio: Music tail-out
```

---

## B-roll list (have these clips ready)

Even if generating with AI, capture/source these for fallback:
- Ingredient close-ups (citric acid, plant surfactant)
- Hand pouring concentrate
- Spraying on different surfaces (marble, glass, tile, wood)
- Pets on cleaned floor
- Kids crawling on cleaned floor
- Founder in workshop mixing batch
- Bottle group shot (the product family)
- Plastic-bottle-pile shot (the problem)

---

## Hand-off

For full AI-generated: **Runway Gen-4** (https://runwayml.com)
- Best for 5-10 second realistic product motion
- Stitch 4-5 short Runway clips together to hit 20-22s
- Adobe MCP for finishing edit + captions (already wired)

For mixed (real footage + AI):
- Shoot live demo with iPhone or Acromatico Photography (Shots 2, 3, 5)
- Use Runway for stylized lifestyle / hero shots (Shots 1, 6)
- Adobe MCP for color grade + captions

For real-human spokesperson video: **HeyGen** (https://heygen.com) — avatar-driven explainer, $29/mo plan covers monthly listing refresh

---

## Quality check before upload

- [ ] First 2 seconds work with sound off
- [ ] Captions on every shot
- [ ] Product visible / readable label by Shot 2
- [ ] No price / sale / URL / competitor name
- [ ] Mission line by Shot 5
- [ ] Brand lockup in last 2 seconds
- [ ] Total duration 18-22 seconds
- [ ] MP4 H.264, < 500MB
