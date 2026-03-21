import pathlib
import pandas as pd

TICKERS = ["jnj.us", "nvda.us", "xom.us", "khc.us", "dal.us", "^spx"]

FIRST_DATE = '2016-03-21'
LAST_DATE = '2026-03-20'

def get_raw_data(ticker: str):
    filename = f"{ticker}.csv"

    if pathlib.Path(filename).exists():
        df = pd.read_csv(filename)
    else:
        link = f"https://stooq.com/q/d/l/?s={ticker}&i=d"
        df = pd.read_csv(link)

        df.to_csv(filename)

    return df

def get_df():
    df = pd.DataFrame()

    for ticker in TICKERS:
        raw_df = get_raw_data(ticker)
        time_adjusted = raw_df[(raw_df["Date"] >= FIRST_DATE) & (raw_df["Date"] <= LAST_DATE)]
        reindexed = time_adjusted.reset_index(drop=True)
        print(f"Ticker {ticker} has {reindexed.size} entries")
        df[ticker] = reindexed["Close"]
    
    df.insert(0, "Date", reindexed["Date"])
    df.to_csv("fused.csv", index=False)

get_df()
