import time

import ccxt
import pandas as pd
from pathlib import Path

REPO_DIR = Path(__file__).resolve().parent.parent
EXCHANGE = ccxt.coinbase({"enableRateLimit": True,})

TIMEFRAME = "15m"
SYMBOLS = ["ETH/USDC", "BTC/USDC", "SOL/USDC"]

def fetch_prices(start_date, end_date, symbol):
    since = EXCHANGE.parse8601(start_date)
    end_timestamp = EXCHANGE.parse8601(end_date)

    print(f"Fetching {symbol} from {start_date}...")

    data = []
    limit = 300

    while since < end_timestamp:
        try:
            ohlcv = EXCHANGE.fetch_ohlcv(symbol, TIMEFRAME, since=since, limit=limit)
            
            if not ohlcv:
                break

            data.extend(ohlcv)

            last_timestamp = ohlcv[-1][0]
            since = last_timestamp + 1

            if last_timestamp >= end_timestamp:
                break
        except Exception as e:
            print(f"Error: {e}")
            break

    df = pd.DataFrame(data, columns=["Timestamp", "Open", "High", "Low", "Close", "Volume"])

    df["Timestamp"] = pd.to_datetime(df["Timestamp"], unit="ms", utc=True)
    df = df.drop_duplicates(subset=["Timestamp"]).set_index("Timestamp").sort_index()
    df = df[df.index <= pd.Timestamp(end_date, tz="UTC")]

    return df
if __name__ == "__main__":
    dfs = {}
    for symbol in SYMBOLS:
        base_name = symbol.split("/")[0].lower()
        path = Path(REPO_DIR / "data" / f"{base_name}_{TIMEFRAME}.csv")

        if path.exists():
            print(f"Loading cached data for {symbol}...")
            dfs[symbol] = pd.read_csv(path, index_col="Timestamp", parse_dates=True)
        else:
            print(f"Fetching data for {symbol}...")
            df = fetch_prices("2023-01-01T00:00:00Z", "2025-12-31T23:59:59Z", symbol)
            path.parent.mkdir(parents=True, exist_ok=True)
            df.to_csv(path)
            dfs[symbol] = df
