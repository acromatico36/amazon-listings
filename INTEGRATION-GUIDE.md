# Integration Guide — Image + Video Generation

The `amazon-listings` skill outputs briefs. You generate the actual pixels with these tools.

After evaluating Banana, Midjourney v7, Ideogram 3.0, Imagen 4, DALL-E 4, Recraft, Photoroom, Runway Gen-4, Luma, Kling 2.0, Pika, Veed, and Sora 2 — here's the one-image + one-video stack that wins on quality, cost, and API access for a solo founder under $50/mo.

---

## IMAGE — Ideogram 3.0 (recommended)

**Why Ideogram over the alternatives:**
- **Best in class for legible text in images** — critical for Amazon infographics (Images 3, 6, 8). Midjourney v7 still butchers small text. Ideogram nails it.
- **Strong white-background product cutouts** — Amazon's #1 image rule
- **Lifestyle composites that look like product photography**, not "AI art"
- **API access** at $20/mo (Plus plan) — 12,000 generations/mo, commercial use allowed
- **Photoroom alternative path** — Ideogram + free Photoroom remove-bg API gets perfect white bg if needed

**Why not the others:**
- Midjourney v7 — no real API yet (only unofficial wrappers, ToS-risky)
- Imagen 4 — Google Cloud bill is unpredictable, harder to cap
- DALL-E 4 — high cost per image vs Ideogram, text legibility still weak
- Recraft — great for vector / brand assets, weaker for photo-realistic product
- Banana (you already have) — great for fast iteration, weaker for high-resolution product hero

**Cost:** $20/mo Plus plan, 12,000 generations.

### Setup (5 min)

1. Sign up: https://ideogram.ai/manage-api
2. Choose API plan: $20/mo Plus (12k credits)
3. Generate API key in dashboard
4. Add to env:
   ```bash
   echo 'export IDEOGRAM_API_KEY="<your_key>"' >> ~/.zshrc
   source ~/.zshrc
   ```
5. Test:
   ```bash
   curl -X POST https://api.ideogram.ai/generate \
     -H "Api-Key: $IDEOGRAM_API_KEY" \
     -H "Content-Type: application/json" \
     -d '{"image_request": {"prompt": "Ecolosophy cleaner bottle on pure white", "aspect_ratio": "ASPECT_1_1", "model": "V_3"}}'
   ```

### Use with the skill

After Claude generates the image brief, paste the per-image prompt into Ideogram's UI or call the API. For Image 1 (hero main), real photography from Acromatico Photography still beats AI — reserve Ideogram for Images 2-9 and infographics.

---

## VIDEO — Runway Gen-4 (recommended)

**Why Runway Gen-4 over the alternatives:**
- **Best motion realism for product demos** in the 5-10s clip range
- **Reference-image-to-video** — feed a real product shot, generate motion around it. Critical for keeping the actual product label readable.
- **Mature API** — REST endpoint, webhook callbacks, no waitlist
- **$35/mo Standard plan** — 625 credits = ~50 short clips per month
- **Cleaner final output** than Luma / Pika for commerce use cases

**Why not the others:**
- Luma Dream Machine — great motion, weaker product fidelity (label gets warped)
- Kling 2.0 — Chinese provider, payment + ToS risk for US commerce
- Pika 2.0 — fun for social, weak for product
- Sora 2 — best motion, but $200/mo Pro tier, overkill for solo founder volume
- Veed / Pictory — template editors, not generative — different category
- HeyGen — best ONLY if you want avatar talking-head explainer (worth adding for $29/mo as 2nd tool)

**Cost:** $35/mo Standard plan.

### Setup (5 min)

1. Sign up: https://runwayml.com
2. Choose Standard plan: $35/mo
3. Get API key: Account > API Keys
4. Add to env:
   ```bash
   echo 'export RUNWAY_API_KEY="<your_key>"' >> ~/.zshrc
   source ~/.zshrc
   ```
5. Test (image-to-video):
   ```bash
   curl -X POST https://api.dev.runwayml.com/v1/image_to_video \
     -H "Authorization: Bearer $RUNWAY_API_KEY" \
     -H "Content-Type: application/json" \
     -d '{"promptImage": "<URL_to_product_shot>", "promptText": "slow push-in, golden hour kitchen", "model": "gen4_turbo", "duration": 5}'
   ```

### Use with the skill

After Claude generates the 6-shot video brief, you can:
- **All-AI path:** Generate 4 Runway clips (5s each = 20s total), stitch in Adobe MCP or CapCut
- **Mixed path:** Shoot Shots 2-3 (demo + product reveal) live with iPhone, generate Shots 1, 4, 5, 6 in Runway, finish in Adobe MCP

---

## Optional 2nd image tool — Photoroom API (free tier)

For perfect white-bg cutouts of REAL product photos (Image 1):
- Free tier: 100 removals/mo
- Signup: https://www.photoroom.com/api
- Env: `PHOTOROOM_API_KEY`

Useful when you've shot product on a colored backdrop and need RGB(255,255,255) for Amazon compliance.

---

## Optional 2nd video tool — HeyGen (avatar)

If you want a recurring spokesperson video (e.g., Italo himself explaining a SKU):
- $29/mo Creator plan, 15 min of avatar video/mo
- Signup: https://heygen.com
- Trains a custom avatar from 5 min of your real footage
- Env: `HEYGEN_API_KEY`

Total stack cost: **$55/mo** (Ideogram $20 + Runway $35), or **$84/mo** with HeyGen avatar.

---

## Total recommended monthly stack

| Tool | Plan | $/mo | Purpose |
|---|---|---|---|
| Ideogram 3.0 | Plus | $20 | All listing images except Image 1 |
| Runway Gen-4 | Standard | $35 | Listing video (4 stitched clips) |
| Photoroom API | Free | $0 | Real-photo white-bg cleanup |
| HeyGen (optional) | Creator | $29 | Spokesperson explainer if needed |
| **Total core** | | **$55/mo** | |
| **Total with avatar** | | **$84/mo** | |

For one ASIN end-to-end (9 images + 1 video): ~$2-3 in credit consumption. The monthly fee covers ~20-30 ASINs/mo at full quality.

---

## One concrete next action

Sign up for Ideogram at https://ideogram.ai/manage-api, pick the $20/mo Plus plan, copy the API key, and run:
```bash
echo 'export IDEOGRAM_API_KEY="<paste_key_here>"' >> ~/.zshrc
source ~/.zshrc
```
Then run any Amazon listing through the skill — the image brief drops out ready to paste into Ideogram.
