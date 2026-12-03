# ![Vipul Kumar · Backend engineer · Market data and trading systems](assets/profile-banner.png)

I build and run **Algoverve’s live options execution engine** and the streaming gateways that carry trading updates to the browser. My trading systems work spans **NSE, BSE, MCX, and Delta Exchange India**.

[Live execution](#live-trading-systems) · [OilTrace & Chess Arena](#oiltrace-ai-and-chess-arena) · [Public code](#explore-the-code) · [GitHub activity](#github-activity)

## Live trading systems

![Markets I work with include NSE index options, BSE SENSEX, MCX commodities, and Delta crypto perpetuals. The live order lifecycle runs from contract selection through broker orders and fills to position updates.](assets/projects/trading.png)

**From strategy to broker order.** I built the engine that schedules multi-leg options strategies, selects contracts, sends orders to the broker, and watches open positions against their exit rules. An order acknowledgement and a fill are different events. If a broker response is ambiguous, my reconciliation work checks the broker’s order book before deciding what the engine can safely do next.

**When the connection drops.** A trader’s browser can go offline while an order is filling. I built two generations of the streaming gateway. On reconnect, it replays missed updates and filters duplicates so the trader can see what happened while the screen was disconnected.

**Across exchanges.** My work covers NIFTY and BANKNIFTY on NSE, SENSEX on BSE, commodity contracts such as gold and crude oil on MCX, and BTC and ETH perpetuals on Delta Exchange India. A lot, a price tick, and a trading session mean different things across these markets. My backend work includes contract selection, exchange calendars, and instrument-specific margin calculations. [Explore Algoverve](https://algoverve.com/)

**Research and paper trading.** I built **HyperEdge** to replay historical Indian index-options sessions. If I correct a day of price data, its versioned cache forces a fresh backtest. **Nova’s paper engine** lets me inspect simulated fills, risk checks, and profit-and-loss snapshots.

## OilTrace AI and Chess Arena

<p>
  <img src="assets/projects/oiltrace.png" width="390" alt="Vessel-position reports off Louisiana on December 31, 2024. Dense tracks follow the coast and converge at ports.">
  <img src="assets/projects/arena.png" width="390" alt="A saved Chess Arena game after White played 32. Qxe7 checkmate.">
</p>

**OilTrace AI.** This map plots a day of archived ship-position reports off Louisiana. Gold marks the areas with the most reports. When a Sentinel-1 radar scene shows a possible slick, OilTrace estimates where it drifted from and ranks vessel tracks for investigation. The image shows the traffic data used for that comparison.

**AI Chess Arena.** In one saved game, White’s queen traveled from g7 to e7 and delivered mate on move 32. The arena stores the board position and the model’s commentary at each move, so I can rewind to the position before the capture and see what each side played.

<details>
<summary><strong>Browse 12 trading, backend, and video projects</strong></summary>

| Project | What it does |
| --- | --- |
| **Unified Market Data Gateway** | Gives applications one way to subscribe to quotes from Zerodha, FYERS, and Upstox. |
| **Market Ingest** | I contributed to price processing and session timing in the team’s service that turns broker ticks into one-minute candles. |
| **AI Trading Bridge** | Brings market candles and strategy rules into an AI-assisted trading session, then checks proposed actions before execution. |
| **Algoverve Nova** | Simulates options orders in paper trading and records fills, risk checks, and profit-and-loss snapshots for later review. |
| **Trade Order Engine** | Handles placing, modifying, and cancelling orders. Each change appends a record so the order history can be reconstructed. |
| **Execution Fabric** | Routes strategy orders to execution workers. Its load tests check what happens to pending orders when a worker restarts. |
| **Trade Events Service** | Builds strategy views from trading events so a user can open a trading day and inspect the run. |
| **Algoverve Core** | I contributed strategy lifecycle, risk, payoff, and journal APIs to the trading platform. |
| **Admin Panel Backend** | Gives operators one API for looking up users, reviewing strategies and billing, and checking service health. |
| **Payments, invoices, and email** | Connects Razorpay payment events to PDF invoice generation in Typst and delivers invoices through a retryable email queue. |
| **Blender video pipeline** | Renders a scene as an image sequence, syncs it with a soundtrack, and exports a preview or an editing master. |
| **Cave-diving video generator** | Combines scripted narration, generated scenery, and timed audio into a vertical film about the Bushman’s Hole dive. |

</details>

If you’d like a walkthrough of a local project, [message me on LinkedIn](https://www.linkedin.com/in/vipul-kumar-5861221b9/).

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
