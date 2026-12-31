# Gold (XAUUSD) FVG Trading

A live gold chart and a Fair Value Gap (FVG) practice trader that runs in your browser. It sends no real orders.

**Live site:** https://fvgtrading.vercel.app

| Page | Address | Price source |
|---|---|---|
| Live chart | https://fvgtrading.vercel.app | TradingView (Vantage or OANDA) |
| FVG autotrader | https://fvgtrading.vercel.app/gold-autotrader.html | Deriv |

The two pages use different feeds, so their prices will not match exactly.

## Live chart

- Timeframes: 1, 5, 10, 15 and 30 minutes, 1 and 4 hours.
- Feed: `VANTAGE:XAUUSD` or `OANDA:XAUUSD`.
- TradingView drawing tools and indicators, in India time.
- It does not show the bot's gaps.

## FVG autotrader

### Quick start

1. Open the autotrader page and wait for **LIVE: XAUUSD from Deriv**.
2. Pick a timeframe and check the trading rules.
3. Press **Start bot**. Allow notifications if you want pop-up alerts.
4. Keep the tab open. **Pause bot** stops new entries.

If the page shows **NOT LIVE**, do not rely on the prices. The market may be closed or the connection may have dropped.

### What a Fair Value Gap is

It is a price gap across three candles.

- **Bullish (buy) gap:** the third candle's low is above the first candle's high.
- **Bearish (sell) gap:** the third candle's high is below the first candle's low.

### Reading the chart

- Green boxes are buy gaps and red boxes are sell gaps. Details are written in dark pink.
- `*` means the gap is partly filled.
- **↑ Above** and **↓ Below** list gaps outside the visible price range.
- Dashed lines show the entry, stop and target (planned or open).
- The gold line is the 9-bar average.
- Very thin gaps are drawn slightly taller so the text fits.

### Controls

| Control | Action |
|---|---|
| Timeframe | 5, 15 or 30 minutes, 1 or 4 hours |
| Candles shown, Zoom in, Zoom out, mouse wheel | Change how many candles you see |
| Drag the chart | Scroll through time and price |
| Drag the price scale | Stretch or squeeze prices |
| Double-click | Reset the price scale |
| Pinch (touch) | Zoom |
| Latest | Return to the newest candle |
| Go to date | Jump to a loaded date |
| Full screen | Enlarge the chart |
| Draw zone, Delete selected zone | Add or remove your own zones |
| Test alert | Check sound and notifications |
| Reset | Stop the bot and clear practice trades |

Your drawn zones are saved in this browser only. The bot does not trade them.

### Trading rules

| Setting | Default | Meaning |
|---|---|---|
| Smallest gap ($) | 0.1 | Smaller gaps are ignored |
| Stop beyond gap ($) | 1 | Stop distance past the far side |
| Target (times risk) | 2 | Profit target as a multiple of risk |
| Lot size | 0.01 | Used to calculate practice profit |
| Stop after total loss ($) | 30 | Stops the bot at this loss |
| Follow 9-bar average | No | If Yes, trade only in the average's direction |

- Entry is made on live prices when price enters a gap, once per gap.
- Only one trade is open at a time.
- Partly filled gaps are traded unless **Trade partly filled gaps** is No.
- Alerts repeat for the same gap at most once every 5 minutes.
- Gaps expire after 200 candles of the selected timeframe.
- Profit = price move in your favour × lot size × 100.

Changing the timeframe, smallest gap or average setting clears the practice trades.

## Files

| File | Purpose |
|---|---|
| `index.html` | Live chart |
| `gold-autotrader.html` | FVG chart, alerts and practice trades |
| `vercel.json` | Older `/candles` forwarding to a PC server. The current autotrader does not use it |

## Deploy

1. Commit your changes to the GitHub repository.
2. Vercel redeploys if the repository is connected to it.
3. Press Ctrl+F5 to load the new version.

No build step, server or password is needed for the current pages. An internet connection is required.

## Run locally

Download the repository and open `index.html` in a browser.

## Limitations

- Practice trades are lost when the page is refreshed.
- Results ignore spread, fees and slippage.
- Alerts work only while the page is open.
- Past practice results do not predict future results.

## Safety

- Never commit passwords or broker login details.
- Vantage appears on the Reserve Bank of India's Alert List of unauthorised forex platforms. Check your legal position before any real trading.
- This is not financial advice.
