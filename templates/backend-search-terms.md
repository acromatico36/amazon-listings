# Backend Search Terms Template

One long lowercase space-separated string. ≤ 250 BYTES total (not chars — bytes; some accented chars are 2 bytes).

## Rules

- Lowercase only
- Single spaces, no commas, no other punctuation
- No words already in title / bullets / description / A+ Content (Amazon de-duplicates against the listing — wasted bytes)
- No brand names (yours or competitors)
- No misspellings — Amazon handles those automatically
- No filler words (the, and, for, with — Amazon strips these)
- Include translations only if your category sees significant non-English search

## Template

```
[long-tail use case phrases] [persona phrases] [problem phrases] [adjacent solution words] [material / ingredient terms not used elsewhere]
```

## Example (Ecolosophy All-Purpose)

```
plant household cleaner natural family safe baby crawling toddler pet dog cat
concentrate refill no waste single use plastic kitchen marble granite quartz
bathroom tile floor wood sealed glass mirror stainless steel chrome
biodegradable surfactants citric acid fragrance free unscented quat parabens
sls phthalates voc free small batch scientist made usa
```

## Validate

```bash
python ~/.claude/skills/amazon-listings/scripts/byte_counter.py "your backend string"
```

Output:
```
243 / 250 bytes  ✓
```

Or if over:
```
267 / 250 bytes  ✗ (cut 17 bytes)
```

## Common mistakes

- Repeating tokens already in title (wasted bytes)
- Including your own brand (banned)
- Using commas to separate (don't — single space only)
- Adding misspellings (Amazon handles those)
- Including "amazon", "amzn", "prime" (banned)
