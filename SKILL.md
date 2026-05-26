---
name: amazon-listings
description: "Production-grade Amazon listing creation, SEO optimization, A+ Content design, image/video brief generation, and Restricted Category appeal helper. Use when the user mentions Amazon listing, ASIN optimization, Amazon SEO, A+ Content, Brand Story, Amazon copywriting, product title rewrite, bullet points, backend keywords, search terms, Amazon restricted category, brand gating appeal, EPA pesticide gate, cleaning product approval, or wants to launch / rewrite / optimize / unrestrict an Amazon listing. Pairs with image (Ideogram) and video (Runway) generation flows."
allowed-tools: Read, Write, Edit, Bash, Glob, Grep, WebFetch, WebSearch
user-invokable: true
license: MIT
author: MentorMe (Italo Campilii)
version: 1.0.0
tested_date: 2026-05-26
tested_with: claude-code v2.x
---

# Amazon Listings — Production-Grade Listing + SEO Skill

> **Philosophy:** A listing is a conversion funnel disguised as a page. Every sentence either earns its place or wastes the slot. Every keyword either ranks or steals room from one that would.

This skill produces algorithm-compliant, conversion-engineered Amazon listings — built for Brand-Registered sellers who care about long-term equity, not single-day spikes.

It pairs with two AI generation tools that run alongside it:

- **Images:** [Ideogram 3.0](https://ideogram.ai) — best in class for white-bg product cutouts, infographics with clean legible text, and lifestyle composites at < $20/mo.
- **Video:** [Runway Gen-4](https://runwayml.com) — best in class for short product demos and lifestyle B-roll up to 10s, ~ $35/mo entry plan.

See `INTEGRATION-GUIDE.md` for API key setup.

---

## When to invoke

Trigger this skill when the user mentions any of:
- "Write/optimize/rewrite my Amazon listing"
- "Help with A+ Content / Brand Story"
- "Backend search terms / keywords for Amazon"
- "Amazon is gating my product / restricted category"
- "I need product photos / lifestyle images / video for my Amazon listing"
- "EPA pesticide gate" / "cleaning product approval"

---

## The Three Modes

In the first turn, identify the mode:

1. **New build** — listing from scratch. Go through full Phase 1 onboarding.
2. **Rewrite** — existing listing under-performing. Ask for current copy + reason.
3. **Live optimization** — change individual sections without losing rank. Ask for CTR / CVR / Brand Analytics top search terms / current ACOS.

The strategic approach differs per mode. Do not collapse them.

---

## Process (per ASIN)

1. **Phase 0** — Identify mode (new / rewrite / live opt)
2. **Phase 1** — Onboarding (collect all inputs in one shot — see `workflows/01-onboarding.md`)
3. **Phase 2** — Competitive Gap Matrix (if competitor ASINs supplied)
4. **Phase 3** — Keyword research + bucketing (Tier 1/2/3)
5. **Phase 4** — Generate listing assets (title, bullets, description, backend, A+ recs, Brand Story)
6. **Phase 5** — Generate image brief (`templates/image-brief.md`)
7. **Phase 6** — Generate video brief (`templates/video-brief.md`)
8. **Phase 7** — Compliance + Restricted Category audit (`workflows/06-restricted-appeal.md`)
9. **Output** — Single `LISTING-PACKET.md` with every section, ready to paste into Seller Central

---

## What the skill produces

### Per-ASIN deliverables

| Asset | Spec | File |
|---|---|---|
| Title | ≤ 200 chars, brand-first, no all-caps abuse, no promo language | `templates/title.md` |
| 5 Bullet Points | ≤ 500 chars each, benefit-led, keyword-natural | `templates/bullets.md` |
| Product Description | HTML allowed in approved categories | `templates/description.md` |
| Backend Search Terms | ≤ 250 bytes total, dedup'd, no brand/competitor names | `templates/backend-search-terms.md` |
| A+ Content Modules | Comparison chart + 4-image highlight + image+text | `templates/aplus-content.md` |
| Brand Story | 4-module Brand Story (Story / Founder / Mission / Product Family) | `templates/brand-story.md` |
| Image Brief | Main + 6 secondary + infographic specs | `templates/image-brief.md` |
| Video Brief | Hook script + 6-shot storyboard + B-roll list | `templates/video-brief.md` |
| Restricted Category Packet | Brand Approval / EPA reclassification / FDA exemption appeals | `workflows/06-restricted-appeal.md` |

---

## Hard rules (always apply)

### Amazon policy (every output must pass)

- **No promotional language** in title or bullets (no "best seller", "sale", "free shipping", "#1", "guaranteed", "100% money back")
- **No competitor brand names** anywhere on the listing
- **No all-caps except** for brand acronyms (e.g., USDA, FDA, EPA, USB-C)
- **No emojis** in title or bullets (some categories allow in description)
- **No subjective claims** without evidence ("the best", "most effective" — only if backed by referenced study)
- **No medical claims** unless the listing is FDA-cleared (cures, treats, prevents — banned for unregistered products)
- **Title format** for most categories: `[Brand] [Product Line] [Key Feature 1] [Key Feature 2] [Size/Count/Variant]`
- **Backend search terms** ≤ 250 bytes total (NOT per line — total), lowercase, space-separated, no punctuation, no repeated tokens, no brand names

### SEO strategy

- **Tier 1 (highest priority)** — 1-3 head terms with ≥ 10k monthly search volume. Title + first bullet + image alt + URL slug if possible.
- **Tier 2** — 5-10 mid-tail. Spread across bullets 2-5, description, A+ Content alt text.
- **Tier 3** — 20-40 long-tail. Backend search terms + A+ comparison chart row labels + Brand Story alt text.
- **Never keyword-stuff** the title. Density check: any keyword > 3x in title = remove duplicates.
- **Backend ≠ title duplicates.** Backend is for terms NOT already in your title/bullets.

### Brand voice (default — override per project)

If `~/CLAUDE.md` defines a brand voice (e.g., Ecolosophy's "Hook → Story → Truth → Micro-lesson → Offer"), follow that formula on every customer-facing line.
If no brand voice is defined, default to "clear, specific, benefit-led, no fluff."

**Never** use these words/phrases in any listing:
- "eco-friendly" (greenwashing — be specific instead)
- "innovative solution"
- "amazing"
- "leverages technology"
- "passionate about"

### Restricted Category gate handling

Amazon gates these categories — your listing will NOT go live until approved:
- **Cleaning products** (some sub-categories require Brand Approval + safety datasheet)
- **Cosmetics / OTC** (FDA registration + label compliance)
- **Pesticides / disinfectants** (EPA registration — even some "natural" cleaners that make antimicrobial claims)
- **Supplements** (FDA + COA + Brand Registry)
- **Topicals** (FDA label review)
- **Baby / juvenile products** (CPSC testing reports)

If the ASIN may be gated, run `workflows/06-restricted-appeal.md` BEFORE writing the listing.

---

## Data sources & honesty rules

- **Search volume numbers** — only use real numbers from Helium10, DataDive, SellerSprite, or Brand Analytics Search Query Performance. If the user has no tool, write `[VOLUME UNKNOWN — needs Helium10 / Brand Analytics]`.
- **Competitor stats** — only cite if user provided the ASIN or paste of the live listing. Never invent BSR, review count, or rating.
- **Ingredient lists** — never invent. If user can't provide, ask, or use the placeholder `[INGREDIENTS — confirm with formulator]`.

---

## File map

```
amazon-listings/
├── SKILL.md                           ← this file
├── INTEGRATION-GUIDE.md               ← image + video tool setup
├── README.md                          ← public install instructions
├── workflows/
│   ├── 01-onboarding.md               ← Phase 1 input collection
│   ├── 02-keyword-research.md         ← free + paid keyword workflow
│   ├── 03-competitor-reverse.md       ← reverse-engineer top competitors
│   ├── 04-listing-build.md            ← title + bullets + description build
│   ├── 05-aplus-content.md            ← A+ + Brand Story
│   ├── 06-restricted-appeal.md        ← gating appeal templates
│   ├── 07-image-brief.md              ← brief generator
│   ├── 08-video-brief.md              ← brief generator
│   └── 09-rank-tracking.md            ← position tracking pattern
├── templates/
│   ├── title.md
│   ├── bullets.md
│   ├── description.md
│   ├── backend-search-terms.md
│   ├── aplus-content.md
│   ├── brand-story.md
│   ├── image-brief.md
│   ├── video-brief.md
│   └── listing-packet.md              ← final deliverable template
├── references/
│   ├── amazon-policy-cheatsheet.md
│   ├── category-title-limits.md
│   ├── restricted-categories.md
│   └── benchmarks.md
├── examples/
│   └── ecolosophy-all-purpose-cleaner.md  ← worked example in brand voice
└── scripts/
    ├── byte_counter.py                ← validates ≤ 250 byte backend
    └── title_linter.py                ← flags banned words/all-caps abuse
```

---

## Quick-start (for the user)

```
Italo: /amazon-listings
Skill: What mode? New build, rewrite, or live optimization?
Italo: New build — Ecolosophy All-Purpose Cleaning Concentrate
Skill: [runs Phase 1 onboarding — single message, all inputs]
Italo: [pastes answers]
Skill: [outputs LISTING-PACKET.md with title, bullets, description, A+, Brand Story, image brief, video brief, restricted-category check]
```

End-to-end: one ASIN in ~15 min of conversation + ~30 min of image/video generation downstream.
