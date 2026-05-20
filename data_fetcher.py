import yfinance as yf

def get_stock_data(ticker, period="1y"):
    stock = yf.download(ticker, period=period)

    # Ambil kolom harga penutupan
    stock["Close"] = stock["Close"]

    # Tambah moving average 7 hari
    stock["MA7"] = stock["Close"].rolling(window=7).mean()

    # Tambah moving average 30 hari
    stock["MA30"] = stock["Close"].rolling(window=30).mean()

    return stock

# Test dengan 3 ticker berbeda
if __name__ == "__main__":
    tickers = ["AAPL", "TSLA", "MSFT"]

    for ticker in tickers:
        print(f"\n--- Data untuk {ticker} ---")
        data = get_stock_data(ticker)

        # Cek apakah data berhasil diambil
        if data.empty:
            print(f"GAGAL: Data {ticker} tidak ditemukan!")
        else:
            print(data[["Close", "MA7", "MA30"]].tail(5))
            print(f"Total baris data: {len(data)}")