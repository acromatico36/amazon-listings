# amazon-listings

> A Claude Code skill for production-grade Amazon listing creation, SEO optimization, A+ Content design, image/video brief generation, and Restricted Category appeal helper. Built for Brand-Registered sellers who care about long-term equity, not single-day spikes.

**By [MentorMe](https://mentorme.com) — built by Italo Campilii.**
**MIT licensed. Free. PRs welcome.**

---

## What it does

When you invoke `/amazon-listings` in Claude Code:

1. Asks if you're building a new listing, rewriting an existing one, or doing live optimization
2. Collects every input it needs in ONE message (not 10 back-and-forths)
3. Runs a competitive Gap Matrix against the ASINs you provide
4. Buckets your keywords into Tier 1 / Tier 2 / Tier 3
5. Generates an algorithm-compliant title, 5 bullets, description, backend search terms (with byte validation)
6. Designs your A+ Content + Brand Story (4-7 modules)
7. Generates a per-listing image brief for 9 product images
8. Generates a 22-second listing video brief (6-shot structure)
9. Runs a 10-point compliance audit
10. If your category is gated (cleaning, supplements, baby, pesticides), generates the Brand Approval / EPA / FDA appeal packet

Plus two Python validators:
- `byte_counter.py` — confirms backend ≤ 250 bytes
- `title_linter.py` — flags banned promotional words, all-caps abuse, emoji, length overrun

---

## Install

```bash
git clone https://github.com/acromatico36/amazon-listings.git ~/.claude/skills/amazon-listings
```

Then in any Claude Code session, type:
```
/amazon-listings
```

---

## Pair with image + video AI

The skill outputs briefs. You generate pixels with:
- **Ideogram 3.0** ($20/mo) for listing images
- **Runway Gen-4** ($35/mo) for listing video
- Optional: Photoroom (free) for white-bg cleanup, HeyGen ($29/mo) for spokesperson avatar

See [`INTEGRATION-GUIDE.md`](./INTEGRATION-GUIDE.md) for one-page setup instructions.

---

## What's in the box

```
amazon-listings/
├── SKILL.md                  ← skill definition (what Claude reads first)
├── INTEGRATION-GUIDE.md      ← image + video tool setup
├── README.md                 ← this file
├── LICENSE                   ← MIT
├── workflows/                ← 9 step-by-step process docs
├── templates/                ← fill-in-the-blank templates for every asset
├── references/               ← Amazon policy + category limits + benchmarks
├── examples/                 ← worked example (Ecolosophy All-Purpose Cleaner)
└── scripts/                  ← byte_counter.py + title_linter.py
```

---

## Why this skill exists

Most Amazon listings die because:
- Title is keyword soup, not human-readable
- Bullets say "Premium Quality" instead of a specific benefit
- Backend search terms duplicate the title (wasted bytes)
- A+ Content is a generic template with no founder voice
- Image 1 has a faint shadow that disqualifies it from search results
- The product gets gated for an antimicrobial claim and the listing dies in week 2

This skill prevents all of those.

---

## Used by

- **Ecolosophy** (Clean With Love — non-toxic home essentials)
- More MentorMe customers — list your brand by opening a PR

---

## Credits + inspiration

This skill incorporates patterns from:
- [Anthropic's official skills repo](https://github.com/anthropics/skills) — skill structure conventions
- [boothzoo/amazon-listing-optimizer](https://github.com/boothzoo123/boothzoo-amazon-listing-optimizer) — Phase 0/1 onboarding pattern, "missing claim" framing
- Helium10, DataDive, SellerSprite — keyword tier bucketing approach
- Marketplace Pulse benchmarks
- Hundreds of hours of seller-account experience

If you build on this, give credit + open a PR with what you added.

---

## License

MIT. Take it. Sell with it. Improve it. Send a PR.
