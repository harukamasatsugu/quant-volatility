import yfinance as yf
import numpy as np
import matplotlib
matplotlib.use("Agg")  # ← 画面に出さずに画像保存するモード
import matplotlib.pyplot as plt
from pathlib import Path

ticker = "7203.T"
df = yf.download(ticker, start="2020-01-01", end="2024-12-31")

# データが空なら別ティッカーで再試行（保険）
if df.empty:
    print("⚠️ 7203.T の取得が空でした。AAPLで再試行します。")
    ticker = "AAPL"
    df = yf.download(ticker, start="2020-01-01", end="2024-12-31")

df["Return"] = np.log(df["Close"] / df["Close"].shift(1))
df["Volatility(30d)"] = df["Return"].rolling(30).std()

# 簡易チェック出力
print(df.tail(3)[["Close","Return","Volatility(30d)"]])

plt.figure(figsize=(10,5))
plt.plot(df.index, df["Volatility(30d)"], label="30-day Volatility")
plt.title(f"{ticker} Rolling Volatility")
plt.legend()
plt.tight_layout()

out = Path("rolling_volatility.png")
plt.savefig(out, dpi=200)
print("✅ Saved:", out.resolve())