# Workflow 01 — Onboarding

**Goal:** Collect every input needed to write the listing in ONE message, not 10 back-and-forths.

---

## Ask all of these at once

```
Before I write, I need this from you. Paste the answers in one block:

### REQUIRED
1. Brand name + product name + model/SKU
2. Core function (what does it actually do, in one sentence)
3. Price point (and competitor price range if known)
4. Top 3 differentiators (materials, certifications, ingredients, format, COO)
5. Target buyer (persona — be specific: age, life stage, what triggered the search)
6. Top 3 use cases (these become your Rufus / Cosmo answer anchors)
7. Amazon category + subcategory (exact path — e.g., "Health & Household > Household Supplies > Cleaning > All-Purpose Cleaners")
8. Current BSR range or "new launch"

### OPTIONAL (highest ROI — provide if you have it)
9. Keyword data export (Helium10 / DataDive / SellerSprite / Brand Analytics Search Query Performance — paste CSV or top 50 terms)
10. Competitor ASINs (2-3 you want to displace)
11. Existing listing copy (if rewrite or live optimization)
12. Review intelligence — your top 3 positive themes + top 3 complaint themes (from your reviews OR competitor reviews)
13. Compliance flags — FDA, EPA, CPSC, Prop 65, hazmat, age gate
14. Seasonal context — Prime Day / Q4 / Mother's Day / Earth Day launch?
```

---

## After they answer

1. Confirm category. Look up the title char limit from `references/category-title-limits.md`.
2. Run `workflows/06-restricted-appeal.md` to check if the category is gated. If yes, surface that BEFORE building the listing.
3. If competitor ASINs provided → run `workflows/03-competitor-reverse.md` (Positioning Gap Matrix).
4. If keyword data provided → run `workflows/02-keyword-research.md` (Tier bucketing).
5. If no keyword data → tell user: "I'll infer keywords from category context, but every Tier 1 + Tier 2 keyword will be tagged `[INFERRED — validate before launch]`."

---

## Review intelligence — why it matters most

Input #12 (review themes) is the single highest-ROI input. Real buyer language beats AI inference every time.

If user has no reviews yet, ask:
- "Pick your top 2 competitor ASINs. Go to their reviews. Sort by Most Helpful. Paste the top 5 positive headlines and top 5 critical headlines."

That's 2 minutes of work that 10x's the listing.

---

## Stop and do not proceed if

- The product makes medical claims (cure / treat / prevent) AND is not FDA-cleared
- The product is a pesticide / antimicrobial AND is not EPA-registered
- The product is for children under 12 AND user has no CPSC testing report
- The product is a supplement AND user has no COA + manufacturer info

In any of those cases, run `workflows/06-restricted-appeal.md` and warn the user the listing will be suppressed / gated within 7 days of launch.
