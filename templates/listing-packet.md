# LISTING PACKET — [Product Name]

Generated: [date]
Mode: [new build / rewrite / live optimization]
Brand: [brand]
Category: [Amazon category path]
Title char limit (this category): [from references/category-title-limits.md]
Restricted category? [yes / no — if yes, see workflows/06]

---

## TITLE
```
[≤ 200 chars, brand-first, no banned words]
```
Char count: XXX / 200
Linter status: ✓ pass / ✗ fail (issues: ...)

---

## BULLET 1 — [Headline]
```
[CAPS HEADLINE]: [body, ≤ 500 chars, 1-2 Tier 2 keywords]
```
Char count: XXX / 500

## BULLET 2 — [Headline]
```
[CAPS HEADLINE]: [body]
```
Char count: XXX / 500

## BULLET 3 — [Headline]
```
[CAPS HEADLINE]: [body]
```
Char count: XXX / 500

## BULLET 4 — [Headline]
```
[CAPS HEADLINE]: [body]
```
Char count: XXX / 500

## BULLET 5 — [Headline]
```
[CAPS HEADLINE]: [body]
```
Char count: XXX / 500

---

## PRODUCT DESCRIPTION
```
[5 paragraphs — founder hook / problem / solution / what you get / mission]
```
Word count: XXX (target 300-500)
HTML allowed? [yes / no for this category]

---

## BACKEND SEARCH TERMS
```
[lowercase space-separated overflow keywords, ≤ 250 bytes]
```
Byte count: XXX / 250

---

## A+ CONTENT MODULES (recommended 5-7)

1. Header w/ text — [hero image + 1-line value prop]
2. Four-image quadrant — [4 use cases]
3. Comparison chart — [your SKUs vs category standard]
4. Single image + sidebar — [founder + paragraph]
5. Four-image grid — [ingredient close-ups]
6. Image header w/ text — [mission statement]

(See `workflows/05-aplus-content.md` for module specs.)

---

## BRAND STORY (4 modules — same across all brand ASINs)

1. Logo + tagline + 50-word description
2. Background — hero image + founder story
3. Q&A — 4 questions about differentiation
4. ASIN carousel — 4-8 SKUs

(Brand Story copy: see `templates/brand-story.md`)

---

## IMAGE BRIEF (hand to Ideogram / photographer)

[Full 9-image brief from `workflows/07-image-brief.md`]

---

## VIDEO BRIEF (hand to Runway / editor)

[Full 6-shot brief from `workflows/08-video-brief.md`]

---

## COMPLIANCE AUDIT — 10-point check

- [ ] No banned promotional words
- [ ] No competitor brand names
- [ ] No drug claims (treat / cure / prevent)
- [ ] No pesticide claims without EPA reg #
- [ ] No FDA-regulated claims without NDC #
- [ ] Images compliant
- [ ] Backend ≤ 250 bytes
- [ ] Title in category char limit
- [ ] Prop 65 disclosed if applicable
- [ ] CPSC report on file if for kids < 12

---

## RESTRICTED CATEGORY STATUS

Gated? [yes / no]
If yes — appeal type: [Brand Approval / EPA / FDA]
Appeal packet drafted: [yes / no — see `workflows/06-restricted-appeal.md`]

---

## NEXT ACTIONS

1. [ ] Generate Image 1 (main) — pure white bg, real photography if possible
2. [ ] Generate Images 2-9 via Ideogram (paste brief)
3. [ ] Generate listing video via Runway (paste brief)
4. [ ] Validate backend bytes: `python ~/.claude/skills/amazon-listings/scripts/byte_counter.py "<string>"`
5. [ ] Run title linter: `python ~/.claude/skills/amazon-listings/scripts/title_linter.py "<title>"`
6. [ ] Submit to Seller Central
7. [ ] If gated — submit appeal packet
8. [ ] Set up rank tracking per `workflows/09-rank-tracking.md`
