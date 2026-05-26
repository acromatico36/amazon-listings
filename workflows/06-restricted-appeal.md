# Workflow 06 — Restricted Category Appeal Helper

Amazon gates dozens of categories. This workflow handles the three most common gates Ecolosophy (and similar brands) hit:

1. **Brand Approval gate** — cleaning products, baby products, supplements
2. **EPA Pesticide / Antimicrobial gate** — any cleaner making a "kills 99.9%" claim
3. **FDA OTC gate** — anything claiming to cure / treat / prevent (skincare, supplements, topicals)

---

## How to know you're gated BEFORE you build

In Seller Central → Catalog → Add Products → search the category. If you see "Apply to sell" or "Product requires approval to sell," you're gated.

Pre-gate categories you should check for cleaners (Ecolosophy's case):
- Health & Household > Household Supplies > Cleaning Supplies (sometimes gated)
- Health & Household > Household Supplies > Cleaning > Disinfectants (EPA gated)
- Baby > Health & Baby Care (often gated)
- Beauty & Personal Care (FDA gated for OTC claims)

---

## Gate 1 — Brand Approval

### What Amazon wants

1. Proof you own / control the brand (Brand Registry helps but isn't enough alone)
2. Real product images on a white background (≥ 1000×1000)
3. UPC / EAN / GTIN for every SKU
4. Supplier invoices showing at least 10 units purchased from a manufacturer (NOT Alibaba bulk reseller — they want a real distributor relationship)
5. Safety datasheet (SDS / MSDS) for chemical products
6. Brand authorization letter (if you're not the brand owner — N/A for Ecolosophy)

### Submission template

```
Subject: Brand Approval Request — [Brand Name] — [ASIN if exists, else "New listing"]

To Amazon Seller Performance:

Hello,

I am requesting approval to sell [Brand Name] products on Amazon. Please find
the supporting documentation attached:

1. Brand ownership proof
   - USPTO trademark registration #[number]
   - Brand Registry application ID #[ID]
   - Domain ownership: [brand.com] registered to [legal entity name]

2. Manufacturer proof
   - Manufacturing facility: [address]
   - Three (3) recent commercial invoices from our manufacturer, totaling [N]
     units purchased over the past 90 days
   - Bill of lading + customs declaration if imported

3. Product compliance
   - Safety Data Sheet (SDS) for [product name]
   - Ingredient list with CAS numbers
   - California Prop 65 statement
   - [If applicable: EPA registration #, FDA registration #, CPSC test report]

4. Product images
   - Front, back, side, top of packaging on pure white background, 1500×1500

We have full chain-of-custody documentation for every batch and operate under
small-batch in-house production controls (not contract manufactured). We are
committed to Amazon's policies around safety, accurate listings, and authentic
brand representation.

Thank you for reviewing,
[Name], [Title]
[Brand legal entity name]
```

---

## Gate 2 — EPA Pesticide / Antimicrobial

### The trap

If your listing says "kills germs," "antibacterial," "antimicrobial," "kills 99.9%," "sanitizes," or "disinfects" — Amazon's bot will flag it within ~7 days of launch and suppress the listing. To unsuppress, you need an **EPA registration number** for the product.

For most natural cleaners, the answer is NOT to fight for EPA registration (a $200k+ process) — it's to **REMOVE the claim** and reposition.

### Safe alternative language

| Banned phrase | Safe alternative |
|---|---|
| "Kills 99.9% of germs" | "Cleans surfaces" |
| "Disinfectant" | "All-purpose cleaner" |
| "Antibacterial" | "Plant-based cleaning" |
| "Sanitizes" | "Cleans and freshens" |
| "Kills viruses" | (do not claim — full stop) |
| "Hospital-grade" | (do not claim) |
| "Antimicrobial" | "Naturally-formulated" |

### If you DO have EPA registration

Add the EPA reg # to every bullet and the title:
```
[Product Name] – EPA Reg. No. [XXXXX-XX] – Disinfectant Cleaner
```

### Appeal template (if listing suppressed for pesticide claim)

```
Subject: Listing Reinstatement — [ASIN] — Pesticide Claim Issue

Hello Seller Performance,

Listing [ASIN] was suppressed for an antimicrobial / pesticide claim. We have
revised the listing to remove all claims subject to FIFRA regulation:

Removed phrases:
- "Kills 99.9% of germs"
- "Antibacterial"
- "Disinfectant"

Updated language now reflects only general cleaning function. The product is
intended as a non-EPA-registered general-purpose cleaner. We have:
- Reviewed the listing title, bullets, description, A+ Content, and Brand Story
- Confirmed no remaining FIFRA-regulated claims appear in customer-facing copy
- Updated the product packaging artwork to match (revision attached)

Please reinstate listing [ASIN].

Thank you,
[Name]
```

---

## Gate 3 — FDA OTC

Any cosmetic, skincare, supplement, or topical that claims to "treat," "cure," "prevent," "diagnose," or "alleviate" a medical condition is regulated as a drug by the FDA and needs an FDA NDC number to make those claims on Amazon.

### Banned in cosmetics/supplements/cleaners

- "Treats eczema" / "cures acne" / "prevents inflammation"
- "Reduces symptoms of [any disease]"
- "Anti-inflammatory" (drug claim)
- "Antifungal" (drug claim)
- "Boosts immunity" (drug claim for supplements)

### Safe alternative language

| Banned (drug claim) | Safe (cosmetic claim) |
|---|---|
| "Treats dry skin" | "For dry skin" |
| "Cures dandruff" | "For flaky scalp" |
| "Prevents wrinkles" | "For visible signs of aging" |
| "Boosts immunity" | "Supports overall wellness" |
| "Anti-inflammatory" | "Calming" / "Soothing" |

---

## Final pre-launch compliance audit

Before publishing ANY listing, run this 10-point check:

- [ ] No banned promotional words (best, sale, free shipping, guaranteed, #1)
- [ ] No competitor brand names anywhere
- [ ] No drug claims (treat / cure / prevent / diagnose)
- [ ] No pesticide claims (kill / disinfect / antibacterial / antimicrobial) without EPA reg #
- [ ] No FDA-regulated claims without FDA registration / NDC #
- [ ] All images compliant (no URL, no price, no QR, no "sale")
- [ ] Backend ≤ 250 bytes, no brand names
- [ ] Title in category char limit
- [ ] No Prop 65 chemicals without warning label (CA only)
- [ ] CPSC test report on file if product is for children < 12
