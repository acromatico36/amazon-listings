# Workflow 04 — Listing Build

Build in this order: title → bullets → description → backend search terms.
Each step uses the Tier 1/2/3 keyword table from `workflows/02-keyword-research.md` and the Gap Matrix from `workflows/03-competitor-reverse.md`.

---

## Step 1 — Title

### Formula

```
[Brand] [Product Line / Hero Name] – [Tier 1 keyword phrase, naturally]
   [Tier 1 #2 if room] [Format / Size / Count / Variant]
```

### Rules

- ≤ 200 chars (most categories — some are 80, some 150; check `references/category-title-limits.md`)
- Brand FIRST (Amazon ranks brand presence in title heavily)
- Tier 1 head term in first 80 chars (mobile truncation)
- No promotional language, no all-caps abuse, no emoji
- Use " – " (en-dash) or " | " as separators, NOT commas (commas can break Amazon's title parser)
- Variant info (Size / Count / Color) at the END

### Quality check before output

- [ ] Brand at start
- [ ] Tier 1 head term in first 80 chars
- [ ] No banned word (`scripts/title_linter.py`)
- [ ] No keyword repeated > 3x
- [ ] Reads like a human wrote it, not a keyword string

### Example (Ecolosophy)

```
Ecolosophy All-Purpose Cleaning Concentrate — Plant-Based, Non-Toxic, 100+ Sprays per Bottle | Family-Safe & Pet-Safe Home Cleaner | 16 oz Refill (Makes 100+ Spray Bottles)
```

---

## Step 2 — Five Bullet Points

### The bullet formula (apply to every bullet)

```
[BENEFIT HEADLINE IN CAPS — emotional or specific]: [1-2 sentence explanation
that includes 1-2 keywords naturally] — [proof or specificity]
```

The all-caps headline is a hack — Amazon allows the first ~5 words in caps if structured as a label. This boosts scan-ability dramatically.

### Bullet-by-bullet strategy

- **Bullet 1 — The wedge** — the "missing claim" from the Gap Matrix. Lead with what no competitor is saying.
- **Bullet 2 — The hero benefit** — the #1 reason someone clicks Buy Now. Highest-converting Tier 2 keyword here.
- **Bullet 3 — Trust + safety** — certifications, ingredient transparency, founder credentials. This is where you handle the top complaint theme from competitor reviews.
- **Bullet 4 — Use cases** — top 3 use cases stitched into a sentence. Tier 2 + Tier 3 long-tail keywords here.
- **Bullet 5 — The risk-reversal / value** — economics, refill / concentrate math, guarantee.

### Rules

- ≤ 500 chars each
- One core idea per bullet — don't cram 3 things
- Emotional headline + specific proof in the body
- Keyword density: each bullet has 1-2 Tier 2 keywords naturally placed; don't stuff
- No competitor names, no medical claims, no superlatives without evidence

### Brand voice check (Ecolosophy example)

For Italo's brand, every bullet must follow Hook → Story → Truth → Micro-lesson → Offer where possible. For other brands, follow the brand voice in their CLAUDE.md.

### Example (Ecolosophy)

```
1. MADE IN A KITCHEN BY A FAMILY THAT HAD TO FIGURE THIS OUT: Our founder spent
21 years with Crohn's before tracing the link between home toxins and gut
inflammation. Every batch of Ecolosophy is mixed in-house, in small lots —
not outsourced to a contract factory.

2. ONE BOTTLE = 100+ SPRAY BOTTLES: This concentrate makes over 100 finished
spray bottles. No more cabinet full of single-use plastic. Just add water,
shake, and clean every surface in your home.

3. NOTHING YOU CAN'T PRONOUNCE: Plant-based surfactants, food-grade citric acid,
purified water. No artificial fragrance, no quats, no formaldehyde-releasers,
no SLS, no synthetic preservatives. Safe around crawling babies and pets.

4. WORKS EVERYWHERE A CONVENTIONAL CLEANER WORKS: Kitchen counters, sealed
stone, sealed wood floors, glass, stainless steel, bathroom tile, baby gear,
high chairs, pet bowls. One cleaner, every surface, no second-guessing.

5. SAVES 42 LBS OF CO2 PER BOTTLE — AND REAL MONEY: A 16 oz concentrate
replaces ~$120 of pre-mixed cleaners and prevents ~42 lbs of CO2 from
plastic, water, and shipping. You're not just cleaning safer — you're
opting out of a wasteful system.
```

---

## Step 3 — Product Description

In some categories Amazon allows HTML. In most consumables categories, it's plain text only.

### Structure (5 paragraphs, 300-500 words total)

1. **Founder hook** — 2-3 sentences, personal story or origin moment
2. **The problem** — what's broken about the standard category product
3. **What we do differently** — 3-4 sentences, our solution + ingredients/process
4. **What you actually get** — practical: format, size, how many uses, what surfaces
5. **The bigger picture** — mission + impact + invitation

If HTML allowed:
- `<b>` for emphasis
- `<br>` for line breaks (NOT `<p>`)
- Short paragraphs (3-4 lines max)

---

## Step 4 — Backend Search Terms

### Rules

- ≤ 250 BYTES total (use `scripts/byte_counter.py`)
- Lowercase, space-separated
- No punctuation
- No brand names (yours OR competitors)
- No words already in title or bullets (overflow only)
- No misspellings — Amazon de-duplicates and handles those automatically
- Include translations only if your category sees significant Spanish-language traffic

### Format

One long lowercased space-separated string:

```
plant based household cleaner natural non toxic family safe pet safe baby safe
concentrate refill no waste plastic free kitchen bathroom floor glass tile spray
bottle bulk gallon biodegradable surfactants citric acid no fragrance no quats
no parabens no sls scientist formulated small batch made in usa
```

### Validate

```bash
python ~/.claude/skills/amazon-listings/scripts/byte_counter.py "<your backend string>"
```

Should print `XXX / 250 bytes ✓` or fail with diff.
