# ![Vipul Kumar · Backend engineer · Market data and trading systems](assets/profile-banner.png)

I build Python systems for the Indian stock market. My work starts with exchange data and follows it through candlestick detection, options backtesting, and order execution. One question I like working on is whether I can replay a trading day and explain exactly why a result changed.

## What I’m building

- **Intraday options backtesting.** I turn historical index options data into memory-mapped arrays so the simulator can replay a session without querying a database. Each cached result records which data, model, and engine versions produced it.
- **Order execution.** I’m building a FastAPI service for placing, modifying, and cancelling options orders. An append-only order book keeps the history of each change.
- **AI chess and video.** I built a chess arena where models play each other and explain their moves. You can replay a match with the commentary alongside the board. I’m also building a Python workflow for rendering Blender scenes with synchronized audio.

## Explore the code

| Project | What you can do with it |
| --- | --- |
| [QuantCrush](https://github.com/Vipul4765/QuantCrush) | Query the latest candlestick patterns across NSE stocks or look up earlier matches by symbol. |
| [CandleSage](https://github.com/Vipul4765/CandleSage) | Follow a daily NSE price file from raw equity records to pattern flags you can search in PostgreSQL. |
| [LensOfFinance AI](https://github.com/Vipul4765/LensOfFinance-AI) | Look up a company’s fundamentals alongside its chart patterns and sentiment from recent news. |

[LinkedIn](https://www.linkedin.com/in/vipul-kumar-5861221b9/) · [Email me](mailto:vipuldhankar17170277@gmail.com) · [All repositories](https://github.com/Vipul4765?tab=repositories)
