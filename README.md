# ![Vipul Kumar · Backend engineer · Market data and trading systems](assets/profile-banner.png)

I’m a backend engineer. At **AlgoVerve**, I built the live options execution engine and two generations of the streaming gateway. My work spans **NSE, BSE, MCX, and Delta Exchange India**.

[Portfolio](https://vipul4765.github.io/) · [AlgoVerve](#algoverve) · [Engineering results](#engineering-results) · [Project gallery](#project-gallery) · [Public code](#explore-the-code) · [GitHub activity](#github-activity)

<a name="live-trading-systems"></a>

## AlgoVerve

[![AlgoVerve live execution and streaming across NSE, BSE, MCX, and Delta Exchange India](assets/projects/trading.png)](https://algoverve.com/)

**An order can fill before the broker’s reply arrives.** My engine schedules multi-leg strategies, selects contracts, and sends orders. When a reply goes missing, it checks the broker’s order book before deciding whether to retry. That decision matters when a second order would double a position.

**A browser can disconnect while that order fills.** I built the streaming gateway that replays missed updates on reconnect and filters duplicates. The trader can reopen the screen and see what happened to each leg. [Explore AlgoVerve](https://algoverve.com/)

<details>
<summary><strong>Exchange coverage, backtesting, and paper trading</strong></summary>

My exchange work covers NIFTY and BANKNIFTY on NSE, SENSEX on BSE, gold and crude oil on MCX, and BTC and ETH perpetuals on Delta Exchange India. The instrument determines the contract size, session timing, and margin calculation.

I built **HyperEdge** to replay historical Indian index-options sessions. Correcting a day of price data produces a new cache key and a fresh backtest. **Nova’s paper engine** lets me inspect simulated fills, risk checks, and profit-and-loss snapshots.

</details>

## Engineering results

**Live market data · ~1,800 instruments.** I contributed price processing and exchange-session timing to a team service that maintains a live broker feed for roughly 1,800 instruments. [My role on the platform](https://vipul4765.github.io/)

**Execution under load.** In two simulated options-strategy runs, the engine processed both entries and exits. At the higher load, it recorded **9,792 completions per second**, while the slowest 1% of entries took about **3.1 seconds or longer** to become visible to the core service.

| Shards | Offered legs/s | Completed legs/s | Entry latency (p99) |
| ---: | ---: | ---: | ---: |
| 16 | 5,220 | 4,943 | 506 ms |
| 24 | 10,442 | 9,792 | 3,092 ms |

Both runs used a 56-logical-CPU Xeon host, a 30-second warm-up, and a 90-second measurement window. The rate counts simulated entry and exit events observed by the core service. Later completions are excluded from the rate. After the queues drained, the checker found zero lost entries, lost exits, or duplicate core events in either run. PostgreSQL was disabled, and the larger run also used different Redis settings.

**Backtest correctness · 745 historical comparisons.** I checked HyperEdge indicator values against independent calculations on one sampled session for each of five Indian indices. The wider formula suite covered **156 indicator variants**, including **63** with TA-Lib reference values.

<a name="oiltrace-ai-and-chess-arena"></a>

## Project gallery

<p>
  <a href="https://github.com/Vipul4765/oiltrace-ai"><img src="assets/projects/oiltrace.png" width="380" alt="OilTrace AI. A map of vessel traffic off Louisiana, based on archived position reports. Open the public repository."></a>
  <a href="assets/projects/arena-replay.gif"><img src="assets/projects/arena.png" width="380" alt="AI Chess Arena. White delivers checkmate on move 32. Open the animated move sequence."></a>
</p>

**OilTrace AI · A day of vessel traffic.** The gold routes on the map trace the busiest stretches off Louisiana on December 31, 2024. To investigate a possible slick in a Sentinel-1 radar image, OilTrace estimates its earlier position and looks for vessel tracks nearby. [Explore the source](https://github.com/Vipul4765/oiltrace-ai)

**AI Chess Arena · The moves before mate.** White checks with a rook on b7. The black king retreats to e8. Three plies later, White’s queen captures on e7 and ends the game. I reconstructed the sequence from the board positions my arena saved during the match. [Watch the final seven plies](assets/projects/arena-replay.gif)

**Blender · A dive compass in motion.** I built a Python workflow that takes a Blender scene through frame rendering, audio sync, and export. This two-second shot follows the needle as it settles. The strip shows the first, middle, and last frames. [Play the original clip with sound](https://raw.githubusercontent.com/Vipul4765/Vipul4765/main/assets/projects/dive-compass.mp4)

[![Three frames from my Blender render showing a dive compass needle rotating into place. Play the two-second film.](assets/projects/dive-compass.jpg)](https://raw.githubusercontent.com/Vipul4765/Vipul4765/main/assets/projects/dive-compass.mp4)

<details>
<summary><strong>Browse 12 trading, backend, and video projects</strong></summary>

| Project | What it does |
| --- | --- |
| **Unified Market Data Gateway** | Gives applications one way to subscribe to quotes from Zerodha, FYERS, and Upstox. |
| **Market Ingest** | I contributed to price processing and session timing in the team’s service that turns broker ticks into one-minute candles. |
| **AI Trading Bridge** | Brings market candles and strategy rules into an AI-assisted trading session, then checks proposed actions before execution. |
| **Algoverve Nova** | Simulates options orders in paper trading and records fills, risk checks, and profit-and-loss snapshots for later review. |
| [**Trade Order Engine**](https://github.com/Vipul4765/trade_order_engine) | Handles placing, modifying, and cancelling orders. Each change appends a record so the order history can be reconstructed. |
| **Execution Fabric** | Routes strategy orders to execution workers. Its load tests check what happens to pending orders when a worker restarts. |
| **Trade Events Service** | Builds strategy views from trading events so a user can open a trading day and inspect the run. |
| **Algoverve Core** | I contributed strategy lifecycle, risk, payoff, and journal APIs to the trading platform. |
| **Admin Panel Backend** | Gives operators one API for looking up users, reviewing strategies and billing, and checking service health. |
| **Payments, invoices, and email** | Connects Razorpay payment events to PDF invoice generation in Typst and delivers invoices through a retryable email queue. |
| **Blender video pipeline** | Renders a scene as an image sequence, syncs it with a soundtrack, and exports a preview or an editing master. |
| **Cave-diving video generator** | Combines scripted narration, generated scenery, and timed audio into a vertical film about the Bushman’s Hole dive. |

</details>

## Explore the code

| If you’re interested in… | Start here |
| --- | --- |
| **Order handling** | [Trade Order Engine](https://github.com/Vipul4765/trade_order_engine) validates place, modify, and cancel requests and records each change in an append-only order book. |
| **Candlestick search** | [QuantCrush](https://github.com/Vipul4765/QuantCrush) exposes the latest NSE pattern matches through its API. [CandleSage](https://github.com/Vipul4765/CandleSage) shows how daily exchange files become searchable pattern flags. |
| **Company research** | [LensOfFinance AI](https://github.com/Vipul4765/LensOfFinance-AI) brings news sentiment, chart patterns, and fundamentals together for a company lookup. |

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

For a walkthrough of the execution engine or streaming gateway, [connect on LinkedIn](https://www.linkedin.com/in/vipul-kumar-5861221b9/).

[Portfolio](https://vipul4765.github.io/) · [Email me](mailto:vipuldhankar17170277@gmail.com) · [All repositories](https://github.com/Vipul4765?tab=repositories)
