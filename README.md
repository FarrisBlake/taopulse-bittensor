# TaoPulse — Bittensor Subnet Health Monitor

Real-time monitoring and analytics for every Bittensor subnet, in one static page.
Built for the **2026 Bittensor Global Hackathon — Track 2: Tools & Infrastructure**
("Monitoring and analytics: Provide real-time visibility into subnet health, emissions,
rankings, and consensus anomalies").

**Live demo:** https://farrisblake.github.io/taopulse-bittensor/
**Demo video:** https://farrisblake.github.io/taopulse-bittensor/demo.mp4

## What it does

- **All 138 subnets live** — alpha price (τ and USD), 24h/7d moves, emission share,
  market cap, pool reserves, 24h volume, active miners, top-10 holder concentration,
  deregistration risk.
- **Transparent health score (0–100)** per subnet from five auditable components:
  emission share, ±2% liquidity depth, trading activity, decentralisation
  (inverse top-10 share), deregistration safety. Formula is documented on the page.
- **Anomaly panels** — biggest 24h price moves, emission-share gainers,
  concentration / deregistration / miner-burn risk flags.
- **Subnet detail view** — 7-day alpha price sparkline, emission split
  (owner/validator/miner), pool depth, Nakamoto coefficient, tempo, registration
  cost, owner hotkey, identity links (website/GitHub/Discord/X).
- **Compare up to 3 subnets** side by side; search, filter by dereg risk,
  sort by any column; **export CSV/JSON**; optional 60-second auto-refresh.
- **Read-only and zero-cost**: no wallet connection, no signature, no API key,
  no staking. Anyone can open it and check subnet health in seconds — useful for
  subnet owners, miners choosing where to register, validators, and newcomers
  trying to understand where emissions actually flow.

## Data sources (public, no key)

- Subnet state: `GET https://api.taoswap.org/v2/subnets/` (Taoswap public API,
  CORS-enabled) — prices, emissions, pools, concentration, dereg risk.
- TAO/USD: CoinGecko public API (`simple/price?ids=bittensor`).
- If the live API is unreachable, the page falls back to the bundled
  `snapshot.json` and labels itself as snapshot data in the status line —
  it never silently presents stale data as live.

## Run it

Static site, no build step, no dependencies:

```bash
python3 -m http.server 8000   # then open http://localhost:8000
```

Or deploy `index.html` + `snapshot.json` to any static host (GitHub Pages, etc.).

## Author

Farris Blake (solo) — Guangzhou Software College, class of 2028.
Contact: farrisblake521@gmail.com · X: https://x.com/4ork_

New project built during the hackathon; no pre-existing code.
Not investment advice — a monitoring tool.
