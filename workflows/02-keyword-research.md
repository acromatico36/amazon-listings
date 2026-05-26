# Workflow 02 — Keyword Research + Tier Bucketing

## Free workflow (no paid tools)

If the user has no Helium10 / DataDive / SellerSprite, you can still build a credible keyword list using free signals. Tag every keyword `[INFERRED]` and tell the user to validate with Brand Analytics Search Query Performance (free for Brand-Registered sellers) before launch.

### Free signal sources

1. **Amazon autosuggest** — type the seed keyword into Amazon.com search bar and capture the dropdown. Repeat with "a-z" letter appended to surface more (e.g., "all purpose cleaner a", "all purpose cleaner b").
2. **Amazon search results** — bottom of category page shows "Related searches".
3. **Google "People also ask"** + autosuggest — type the seed keyword into Google.
4. **Top 5 competitor listings** — extract title + bullet keywords manually.
5. **Reddit + niche forums** — `site:reddit.com [product category]` reveals how buyers actually describe the problem.

### Pull procedure

For each seed keyword the user gives you:
1. Run Amazon autosuggest (manually or via WebFetch on `https://completion.amazon.com/api/2017/suggestions?prefix=<seed>&mid=ATVPDKIKX0DER`).
2. Run a-z expansion (26 calls).
3. Deduplicate + flag obvious junk.

This produces 50-150 candidate keywords with no paid tools.

---

## Paid workflow (Helium10 / DataDive / SellerSprite)

If user has a tool:
1. Ask for export: target ASIN reverse + 2-3 competitor ASINs reverse.
2. Pull top 100 keywords by Search Volume.
3. Pull "Cerebro IQ" or equivalent — keywords where 3+ competitors rank in top 10 = high-value pool.

---

## Brand Analytics Search Query Performance (free for Brand Registry)

The most important free signal Amazon gives you. Available at:
`https://brandanalytics.amazon.com/dashboard/search-catalog-performance`

Per-keyword you see:
- Search volume (Amazon's own number — most accurate)
- Impressions / Clicks / Add-to-carts / Purchases for YOUR brand
- Top 3 ASINs ranked + their share of clicks/purchases

**This is the single best free keyword signal on Amazon.** If user is Brand-Registered, tell them to log in and paste the report.

---

## Tier bucketing (always do this)

Once you have a deduped keyword list, bucket every term into Tier 1 / 2 / 3:

### Tier 1 — Head terms (1-3 keywords)
- Volume: ≥ 10k/mo (if data) OR clearly category-defining (if inferred)
- Examples: "all purpose cleaner", "non toxic cleaner", "cleaning concentrate"
- Placement: Title (front-loaded) + Bullet 1 + Image alt + Brand Story headline

### Tier 2 — Mid-tail (5-10 keywords)
- Volume: 1k-10k/mo OR clearly buyer-intent terms
- Examples: "plant based all purpose cleaner", "concentrate cleaner for floors", "baby safe cleaner spray"
- Placement: Bullets 2-5 + Description + A+ comparison chart row labels

### Tier 3 — Long-tail (20-40 keywords)
- Volume: < 1k/mo OR specific use-case / persona terms
- Examples: "non toxic kitchen cleaner for marble", "concentrate cleaner refills no waste", "all purpose cleaner for crawling baby"
- Placement: Backend search terms + A+ alt text + Brand Story alt text + secondary image infographic copy

---

## Density rules

- No Tier 1 keyword > 3x in title
- No Tier 2 keyword > 2x across bullets
- Backend ≠ what's already in title/bullets. Backend is overflow only.
- Total backend ≤ 250 BYTES (not chars — bytes; some accented chars are 2 bytes). Use `scripts/byte_counter.py`.

---

## Output of this phase

Hand the next workflow (`04-listing-build.md`) a structured table like:

```
TIER 1 (head, placement: title + bullet 1 + image alt)
- all purpose cleaner [12,400/mo, Helium10]
- non toxic cleaner [8,100/mo, Helium10]

TIER 2 (mid-tail, placement: bullets 2-5 + description + A+ chart)
- plant based all purpose cleaner [3,200/mo]
- baby safe cleaner [2,800/mo]
- ...

TIER 3 (long-tail, placement: backend search terms + A+ alt text)
- non toxic kitchen cleaner for marble [420/mo]
- ...

TOTAL BACKEND BUDGET: X / 250 bytes
```
