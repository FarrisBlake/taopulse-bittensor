# TaoPulse — Short Pitch (Track 2: Tools & Infrastructure)

**Problem.** Bittensor now has 130+ subnets, each with its own alpha token, emission
share, liquidity pool and risk profile. The data exists, but it is scattered across
explorers and raw APIs. A miner deciding where to register, a validator allocating
stake, a subnet owner watching competitors, or a newcomer asking "where do emissions
actually flow?" has no single page that answers "which subnets are healthy, which are
anomalous, and why?" in one glance.

**Product.** TaoPulse is a zero-cost, read-only monitoring dashboard for every subnet:
alpha price in TAO and USD, emission share, market cap, pool reserves and ±2% depth,
24h volume, active miners, top-10 holder concentration, deregistration risk — plus
anomaly panels (biggest movers, emission gainers, concentration/dereg/miner-burn
flags), a per-subnet detail view with 7-day sparkline and emission split, 3-way
comparison, and CSV/JSON export. Its 0–100 health score is fully transparent: five
auditable components, formula printed on the page, no black box.

**Why Bittensor, why now.** dTAO made every subnet a market. Markets need monitoring
infrastructure — the same role block explorers and analytics played for DeFi.
TaoPulse is deliberately the lightest possible version: a static page on public,
keyless APIs (Taoswap subnet state + CoinGecko TAO/USD), with a labelled snapshot
fallback so it never presents stale data as live. No wallet, no signature, no staking
— anyone can open it, fork it, and self-host it.

**Users & go-to-market.** (1) Miners/validators choosing subnets — share in subnet
Discords and X with weekly "emission movers" screenshots generated from the anomaly
panels. (2) Subnet owners benchmarking health vs peers. (3) Newcomers from hackathon
and hub communities who need a map of the ecosystem. Distribution is content-led and
free; the tool itself is the landing page.

**Roadmap.** Historical health-score charts per subnet; alert webhooks for emission
or dereg-risk changes; validator/miner drill-downs via metagraph data; an embeddable
widget subnet teams can put on their own sites; optional hosted API once usage
justifies it. Monetisation later via hosted alerts/API tiers — the core monitor stays
free and open source, which is how it earns trust in this ecosystem.

**Team.** Farris Blake, solo builder, Guangzhou Software College (class of 2028).
Built during the hackathon; no pre-existing code.
