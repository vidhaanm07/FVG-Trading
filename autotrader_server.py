"""Serves gold-autotrader.html with live Vantage candles from MT5. Places no orders.
Keep both files in one folder. MT5 open and logged in.
  pip install MetaTrader5
  PowerShell:  $env:DASH_PASSWORD="12+ characters" ; python autotrader_server.py
Open http://127.0.0.1:8001   (username: gold). Add --sample to try it without MT5."""
import base64, json, os, random, sys, time
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

SYMBOL = "XAUUSD"   # copy the exact name from MT5 Market Watch
SAMPLE = "--sample" in sys.argv
PASSWORD = os.environ.get("DASH_PASSWORD", "")
if len(PASSWORD) < 12:
    raise SystemExit("Set DASH_PASSWORD (12 or more characters) first.")
LOGIN = "Basic " + base64.b64encode(("gold:" + PASSWORD).encode()).decode()
PAGE = Path(__file__).with_name("gold-autotrader.html")
seen = [0, time.time()]     # last tick time, when it last changed

if not SAMPLE:
    import MetaTrader5 as mt5
    if not mt5.initialize() or not mt5.symbol_select(SYMBOL, True):
        raise SystemExit(f"MT5 problem: {mt5.last_error()}")

def data(n):
    if SAMPLE:
        end, p, out = int(time.time()) // 300 * 300, 3556.0, []
        rng = random.Random(1)
        for i in range(n, 0, -1):
            o, p = p, p + rng.uniform(-2, 2)
            out.append({"t": end - i * 300 - 7200, "o": o, "c": p, "h": max(o, p) + .5, "l": min(o, p) - .5})
        return {"sample": True, "price": p, "age": 0, "candles": out}
    rates = mt5.copy_rates_from_pos(SYMBOL, mt5.TIMEFRAME_M5, 1, n)   # closed candles
    tick = mt5.symbol_info_tick(SYMBOL)
    if rates is None or len(rates) == 0 or tick is None:
        return None
    if tick.time_msc != seen[0]:
        seen[:] = [tick.time_msc, time.time()]
    # the page adds 7200 s when grouping, so take it off to keep MT5 server time
    out = [{"t": int(r["time"]) - 7200, "o": float(r["open"]), "h": float(r["high"]),
            "l": float(r["low"]), "c": float(r["close"])} for r in rates]
    return {"sample": False, "price": tick.bid, "age": time.time() - seen[1], "candles": out}

class Handler(BaseHTTPRequestHandler):
    def reply(self, code, body=b"", kind="text/plain"):
        self.send_response(code)
        if code == 401:
            self.send_header("WWW-Authenticate", 'Basic realm="Gold autotrader"')
        self.send_header("Content-Type", kind)
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.headers.get("Authorization") != LOGIN:
            time.sleep(1)
            return self.reply(401)
        url = urlparse(self.path)
        if url.path == "/":
            return self.reply(200, PAGE.read_bytes(), "text/html; charset=utf-8")
        if url.path == "/candles":
            n = parse_qs(url.query).get("n", ["50"])[0]
            d = data(min(int(n), 5000) if n.isdigit() and int(n) else 50)
            if d:
                return self.reply(200, json.dumps(d).encode(), "application/json")
            return self.reply(503)
        self.reply(404)

    def log_message(self, *args):
        pass

print("Open http://127.0.0.1:8001")
HTTPServer(("127.0.0.1", 8001), Handler).serve_forever()
