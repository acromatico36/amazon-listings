# Amazon Listing Policy Cheatsheet

Last reviewed: 2026-05-26. Amazon updates these — re-check quarterly.

## Title rules (Style Guide)
- ≤ 200 chars (most categories)
- No promotional text: best, sale, free shipping, guaranteed, top-rated, #1, 100%
- No subjective claims unproven: amazing, perfect, miraculous
- No ALL CAPS except acronyms (USDA, FDA, USB-C, BPA, LED, HDMI)
- No symbols: ™, ®, ©, ★, ♥, $, %, !, ?, +
- No emojis (most categories)
- No HTML tags
- No price information
- No URLs
- No your-shop-only info

## Bullet rules
- ≤ 500 chars each
- No promotional text (same as title)
- No drug claims (treat / cure / prevent / diagnose / heal)
- No "lifetime guarantee" or warranty terms
- No external URLs
- No price
- Can use ALL CAPS for first ~5 words as a label header

## Image rules
- Image 1 (main): pure white RGB(255,255,255), no shadow/reflection, product fills 85%, no text/badge/URL/QR
- Images 2-9: lifestyle / infographic / detail allowed; still no URL/QR/price
- Min 500×500; ≥ 1000×1000 enables zoom (zoom is REQUIRED for real performance — go 1600×1600+)
- JPG or PNG, < 10MB
- No competitor brand mentions
- No reviewer quotes formatted to look like Amazon reviews

## Backend search terms
- ≤ 250 BYTES total across all fields
- Lowercase, single space separated
- No commas, no punctuation
- No brand names (yours or competitors')
- No misspellings (auto-handled)
- No words already in title/bullets/description (de-duplicated)
- No words: amazon, amzn, prime, free, sale, best

## A+ Content rules
- 5-7 modules max recommended
- Images: no URL, no QR, no price, no badges, no reviewer quotes
- Comparison chart: cannot name competitor brands
- Brand Story: same content propagates to all your ASINs

## Categories that REQUIRE approval to sell
- Automotive parts
- Beauty (some sub-categories)
- Collectibles
- Fine Art
- Fine Jewelry
- Grocery & Gourmet Food (many sub-categories)
- Health & Personal Care (some sub-categories)
- Industrial & Scientific (some sub-categories)
- Jewelry (some sub-categories)
- Luggage
- Major Appliances
- Music
- Postage Stamps
- Services
- Sexual Wellness
- Sports Collectibles
- Streaming Media Players
- Tools (some sub-categories)
- Toys & Games (during Q4 holiday)
- Video (DVD / Blu-ray)
- Video Game Consoles
- Watches

## Categories with regulator gates (federal — separate from Amazon approval)
- Cleaning with antimicrobial claim → EPA reg required
- Cosmetic with drug claim → FDA reg required
- Supplement → FDA / FTC oversight + COA
- Children's products → CPSC testing reports
- Food → FDA Food Facility Registration

## Banned words list (always lint against)
- amazon, amzn, prime
- best, sale, free shipping, guaranteed, top-rated, #1, 100%
- cure, treat, prevent, diagnose, heal, alleviate
- antibacterial, antimicrobial, kills 99%, disinfects, sanitizes (without EPA reg)
- competitor brand names (maintain a list per project)
