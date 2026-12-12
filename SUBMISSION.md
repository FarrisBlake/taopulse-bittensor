# Bittensor Global Hackathon — 提交字段清单（父代理派 cloud 浏览器执行）

官方页：https://www.hackquest.io/hackathons/2026-Bittensor-Global-Hackathon
截止：2027-01-12 23:59 (UTC+8)。赛道选 **Track 2: Tools and Infrastructure**（奖池 $3,000：1st $1,500 / 2nd $1,000 / 5×$100 社区奖；总池 $17,000）。
Track 2 不要求部署 subnet、不要求质押/买币；Testnet NetUID 仅 Track 1 需要。

## 前置（卡点，按序做）
1. **GitHub 推送**：VM 上 `gh auth status` = 未登录，子代理推不了。父代理二选一：
   a. cloud 浏览器登录 GitHub（FarrisBlake）新建公开 repo `taopulse-bittensor`，再把本地
      `~/workspace/hackathon-1212-scratch/bittensor-tool/`（已 git init+commit）push 上去
      （需给 VM 一个推送通道，如用户在 VM 跑 `gh auth login`，或浏览器上传文件）；或
   b. 浏览器在 GitHub 网页端逐个上传 index.html / snapshot.json / README.md / demo.mp4 / screenshot.png。
   然后 repo Settings → Pages → Deploy from branch `main` / root，得到
   https://farrisblake.github.io/taopulse-bittensor/ ，打开核实 138 行数据加载、状态行显示 Live。
2. **HackQuest 注册/报名**：cloud 浏览器打开官方页 → Register/Join。邮箱用 farrisblake521@gmail.com。
   若要求连钱包签名/付费/填住址手机号 → 停，回报父代理（领奖 KYC 是中奖后、USDC 链上发放前 30 天内，报名阶段不应要）。
3. 在 HackQuest 建项目/提交表单，字段如下逐字填。

## 表单字段
- Project name: TaoPulse — Bittensor Subnet Health Monitor
- Track: Track 2 — Tools and Infrastructure（Monitoring and analytics）
- One-liner / description:
  TaoPulse gives real-time visibility into every Bittensor subnet — alpha price (TAO and USD), emission share, pool liquidity, holder concentration, deregistration risk and anomaly flags — with a transparent 0–100 health score whose formula is documented on the page. Click any subnet for its 7-day price sparkline, emission split, pool depth and Nakamoto coefficient; compare up to 3 subnets side by side; export CSV/JSON. It is read-only and zero-cost: no wallet, no signature, no API key, no staking, so subnet owners, miners choosing where to register, validators and newcomers can check subnet health in seconds.
- GitHub repository: https://github.com/FarrisBlake/taopulse-bittensor
- Live demo / prototype URL: https://farrisblake.github.io/taopulse-bittensor/
- Demo video: https://farrisblake.github.io/taopulse-bittensor/demo.mp4 （约 40 秒带字幕；表单若只要 YouTube/外链视频平台，回报父代理决定，不擅自注册新平台账号）
- Screenshot: https://farrisblake.github.io/taopulse-bittensor/screenshot.png
- Short pitch / go-to-market: 见 PITCH.md 全文粘贴（表单若要 deck 文件，回报父代理用 PITCH.md 生成）。
- Team: Farris Blake (solo), Guangzhou Software College, graduating 2028
- Contact email: farrisblake521@gmail.com
- X (optional): https://x.com/4ork_
- Pre-existing project disclosure: No — new project built during the hackathon (started 2026-12-12). No prior hackathon awards for this project.
- Testnet NetUID: N/A (Track 2)

## 硬约束
零付费、不质押不买币、不连主网钱包不签名、不填住址/手机号；资料如实，不夸大粉丝/用户数。
提交后回报页面原文/截图证据，用完关标签（cloud 浏览器，Environment 2）。
