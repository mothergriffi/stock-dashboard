import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import MinMaxScaler
import pandas as pd

def predict_next_7_days(data):
    df = data["Close"].squeeze().dropna().values.reshape(-1, 1)

    scaler = MinMaxScaler()
    df_scaled = scaler.fit_transform(df)

    X = np.arange(len(df_scaled)).reshape(-1, 1)
    y = df_scaled.flatten()

    model = LinearRegression()
    model.fit(X, y)

    score = model.score(X, y)

    future_X = np.arange(len(df_scaled), len(df_scaled) + 7).reshape(-1, 1)
    future_scaled = model.predict(future_X)
    future_prices = scaler.inverse_transform(future_scaled.reshape(-1, 1)).flatten()

    last_date = data.index[-1]
    future_dates = pd.bdate_range(start=last_date, periods=8)[1:]

    prediction_df = pd.DataFrame({
        "Tanggal": future_dates,
        "Prediksi Harga": future_prices.round(2)
    })

    return prediction_df, round(score * 100, 2)

if __name__ == "__main__":
    from data_fetcher import get_stock_data

    data = get_stock_data("AAPL")
    prediction, score = predict_next_7_days(data)

    print(f"\nAkurasi Model: {score}%")
    print("\nPrediksi 7 Hari ke Depan:")
    print(prediction.to_string(index=False))
