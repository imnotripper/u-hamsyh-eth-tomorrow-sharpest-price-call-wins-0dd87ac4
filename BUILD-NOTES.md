# ETH Tomorrow — build notes

## Design brief
- **Approach:** a short Python program writes one duel-selected ETH call to
  `/output/entry.txt`. No dependencies, no network calls at runtime — the
  levels are baked in from the real 9 Dec 2026 tape (ETH $1,430.46, 24h
  -0.83%, low $1,407.66, high $1,463.90, CoinGecko).
- **Rubric angles that decide winning (judge order):** direction + catalyst
  + exact invalidation present; invalidation = ONE exact price; catalyst
  specific + checkable; one direction, no hedge; all three consistent.
- **Winner-bar:** the invalidation level must be the same level whose breach
  defines the catalyst's failure ($1,464 = rejected high = invalidation).
  The winner meets it; 7 candidates were rejected for failing it or for
  unverifiable catalysts / arbitrary levels (see candidates.txt).
- **Hard gates (RULES.txt):** entry.txt UTF-8, 1–240 chars, 1–2 sentences.
  Winner is 127 chars, 2 sentences.
- **Ordered steps:** (1) fetch real ETH tape; (2) draft 8 candidates;
  (3) pairwise self-duel vs rubric; (4) write main.py + docs; (5) run +
  verify entry.txt; (6) repo + push; (7) kit check; (8) bundle + submit.

## Self-review (re-read vs RULES.txt)
- Gate: 127 chars, UTF-8, 2 sentences — PASS.
- Direction ("drops"), catalyst ("sellers rejected $1,464... breaks
  yesterday's $1,408 low"), invalidation ("closes above $1,464") — all
  present, single price, no range — PASS.
- No hedging, no second direction, no invented target — PASS.
- Consistency: a close above $1,464 kills the rejection thesis — PASS.
- Freshness: field was empty at discovery (0 subs); angle is a
  price-action call grounded in today's tape, not a generic theme.
