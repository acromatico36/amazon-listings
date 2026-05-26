# Workflow 03 — Competitor Reverse Engineering

## Manual workflow (no paid tools)

For each competitor ASIN the user provides:

1. **Fetch the live listing**
   `WebFetch https://www.amazon.com/dp/<ASIN>` → extract title, bullets, description, A+ Content, image set, BSR, review count, rating.
2. **Pull the "Compare with similar items" table** Amazon auto-generates — these are the 4-5 ASINs Amazon considers direct comparisons.
3. **Pull reviews** — sort by Most Helpful + Critical. Capture top 5 of each.

## Paid workflow (Helium10 Cerebro)

1. Reverse the competitor ASIN → top 100 ranked keywords with positions.
2. Pull "Opportunity Score" — keywords competitor ranks for that you don't.
3. Pull review breakdown — what % of stars per rating, top 3 complaint themes.

---

## Positioning Gap Matrix (always output this)

| Dimension | Competitor A | Competitor B | Competitor C | Your product | Gap opportunity |
|---|---|---|---|---|---|
| Primary claim | | | | | |
| Hero use case | | | | | |
| Tone | | | | | |
| Trust signals | | | | | |
| Format / format-of-sale | | | | | |
| Top 3 keywords in title | | | | | |
| Top complaint in reviews | | | | | |
| **Missing claim (not said by anyone)** | | | | | |

**The "Missing claim" row is the highest-value output of this workflow.** Find what no competitor is saying — that becomes the listing's wedge.

---

## Example output for Ecolosophy All-Purpose Cleaner

| Dimension | Branch Basics | Blueland | Grove Co | Ecolosophy | Gap |
|---|---|---|---|---|---|
| Primary claim | "Plant + mineral" | "Refillable tablets" | "Plastic-free" | "100+ uses, in-house small batch" | Founder health story unclaimed |
| Hero use case | "Whole home" | "Spray bottle refills" | "Subscription" | "Detoxify the home for crawling babies" | Specific use case unclaimed |
| Tone | Clinical | Cute / playful | Lifestyle | Personal (Crohn's recovery) | Personal-story tone unclaimed |
| Trust signals | EWG | B-corp | 1% for the Planet | Founder Crohn's recovery + PhD scientist co-founder | Personal credibility unclaimed |
| **Missing claim** | — | — | — | "Made in-house in small batches by a family that had to figure this out" | This is the wedge |

This matrix flows into Phase 4 — the wedge becomes the Bullet 1 hook and the Brand Story headline.
