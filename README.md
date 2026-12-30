# Gold (XAUUSD) Live Chart and FVG Autotrader

A prototype with a live gold chart and a Fair Value Gap (FVG) practice trader.

## Files

| File | Where it goes | Purpose |
|---|---|---|
| `index.html` | GitHub / Vercel | Live TradingView chart |
| `gold-autotrader.html` | GitHub / Vercel and your PC | FVG chart, alerts, practice trades |
| `vercel.json` | GitHub / Vercel | Forwards `/candles` to your PC |
| `autotrader_server.py` | Your PC | Serves live MT5 candles |

## Run on your PC

Needs Windows, Python 3.12 and MetaTrader 5 open and logged in. Keep `autotrader_server.py` and `gold-autotrader.html` in the same folder, then in PowerShell:

```powershell
python -m pip install MetaTrader5
$env:DASH_PASSWORD="choose-a-long-password"   # 12+ characters
python autotrader_server.py
```

Open http://127.0.0.1:8001 and sign in as `gold`. If you get a symbol error, set `SYMBOL` in the script to the name shown in MT5 Market Watch.

## Connect the Vercel site

1. Keep the server running.
2. Run `cloudflared tunnel --url http://127.0.0.1:8001`
3. Put the tunnel address in `vercel.json` in place of `YOUR-TUNNEL`, and commit.

The quick tunnel address changes each time it restarts. This Vercel connection has not been tested. The tunnel address can also be opened directly.

## Strategy

- **Bullish FVG:** the third candle's low is above the first candle's high.
- **Bearish FVG:** the third candle's high is below the first candle's low.
- **Entry:** first return to the gap, on completed 5-minute candles.
- **Stop:** beyond the far side of the gap (default $1).
- **Target:** a multiple of the risk (default 2).
- **Timeframes:** 5, 15 and 30 minutes, 1 and 4 hours.

Partly filled gaps are shown but not traded. The 9-bar average filter is off by default.

## Limitations

- The autotrader makes **practice trades only** and sends no orders.
- Practice trades are lost when the page is refreshed. Drawn zones stay in the browser.
- Results ignore spread, fees and slippage.
- **LIVE** means data is coming from MT5. **NOT LIVE** means do not rely on the prices.
- The home chart does not show the bot's FVGs.

## Safety

- Never commit passwords or MT5 login details.
- Vantage appears on the Reserve Bank of India's Alert List of unauthorised forex platforms. Check your legal position before any real trading.
- This is not financial advice.
