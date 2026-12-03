# ![Vipul Kumar · Backend engineer · Market data and trading systems](assets/profile-banner.png)

I build Python systems for the Indian stock market. My work starts with exchange data and follows it through candlestick detection, options backtesting, and order execution. One question I like working on is whether I can replay a trading day and explain exactly why a result changed.

## Selected projects

**HyperEdge · Options backtesting**

I built a simulator for intraday strategies on Indian index options. It replays historical sessions from memory-mapped price data. Each cached result carries the data, model, and engine versions, so I can trace a change in a backtest to the inputs that produced it.

**OilTrace AI · Satellite imagery and vessel tracking**

A dark patch in a radar image can be a clue to an oil slick. I built a tool that flags candidates in Sentinel-1 imagery, estimates where each patch may have drifted from, and ranks nearby vessel tracks for someone to investigate.

**AI Chess Arena · Model evaluation through play**

I wanted to watch two models face the same clock and see why each chose a move. The arena pairs opponents, records their moves and commentary, and lets spectators replay a match from the opening position.

### More systems I’ve built

| Project | What it does |
| --- | --- |
| **Unified Market Data Gateway** | Gives applications one way to subscribe to quotes from Zerodha, FYERS, and Upstox. |
| **Market Ingest** | Turns incoming price ticks into one-minute open, high, low, and close candles and publishes them for downstream services. |
| **AI Trading Bridge** | Brings market candles and strategy rules into an AI-assisted trading session, then checks proposed actions before execution. |
| **Algoverve Nova** | Simulates options orders in paper trading and records fills, risk checks, and profit-and-loss snapshots for later review. |
| **Trade Order Engine** | Handles placing, modifying, and cancelling orders. Each change appends a record so the order history can be reconstructed. |
| **Execution Fabric** | Routes strategy orders to execution workers. Its load tests check what happens to pending orders when a worker restarts. |
| **Trade Events Service** | Builds strategy views from trading events so a user can open a trading day and inspect the run. |
| **Algoverve Core** | Connects strategy creation, payoff analysis, trading journals, and marketplace subscriptions through backend APIs. |
| **Admin Panel Backend** | Gives operators one API for looking up users, reviewing strategies and billing, and checking service health. |
| **Payments, invoices, and email** | Connects Razorpay payment events to PDF invoice generation in Typst and delivers invoices through a retryable email queue. |
| **Blender video pipeline** | Renders a scene as an image sequence, syncs it with a soundtrack, and exports a preview or an editing master. |
| **Cave-diving video generator** | Combines scripted narration, generated scenery, and timed audio into a vertical film about the Bushman’s Hole dive. |

I’m happy to walk through any of these projects, from a backtest replay to the way a chess match is scored. [Message me on LinkedIn](https://www.linkedin.com/in/vipul-kumar-5861221b9/)

## Explore the code

| Project | What you can do with it |
| --- | --- |
| [QuantCrush](https://github.com/Vipul4765/QuantCrush) | Query the latest candlestick patterns across NSE stocks or look up earlier matches by symbol. |
| [CandleSage](https://github.com/Vipul4765/CandleSage) | Follow a daily NSE price file from raw equity records to pattern flags you can search in PostgreSQL. |
| [LensOfFinance AI](https://github.com/Vipul4765/LensOfFinance-AI) | Look up a company’s fundamentals alongside its chart patterns and sentiment from recent news. |

## GitHub activity

![Monthly contributions across the past twelve calendar months](assets/stats/monthly.svg)

<p>
  <img src="assets/stats/overview.svg" width="390" alt="Original public repositories, stars, pull requests, and issues">
  <img src="assets/stats/streaks.svg" width="390" alt="Current and longest contribution streaks, active days, and lifetime contributions">
</p>

![Contribution totals by weekday over the last year](assets/stats/weekdays.svg)

### Languages and commit activity

<p>
  <img src="assets/stats/languages.svg" width="390" alt="Top languages by share of code in public repositories">
  <img src="assets/stats/repositories.svg" width="390" alt="Public repositories grouped by their primary language">
</p>
<p>
  <img src="assets/stats/commits.svg" width="390" alt="Commits grouped by each repository’s primary language">
  <img src="assets/stats/hours.svg" width="390" alt="Commit counts by time of day in India">
</p>

The commit cards count my default-branch commits in my original public repositories.

[LinkedIn](https://www.linkedin.com/in/vipul-kumar-5861221b9/) · [Email me](mailto:vipuldhankar17170277@gmail.com) · [All repositories](https://github.com/Vipul4765?tab=repositories)
