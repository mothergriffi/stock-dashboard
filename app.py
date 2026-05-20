import streamlit as st
from data_fetcher import get_stock_data
from predictor import predict_next_7_days
from charts import create_price_chart

st.set_page_config(
    page_title="Stock Dashboard",
    page_icon="📈",
    layout="wide"
)

st.title("📈 Stock Price Dashboard")
st.markdown("Analisis harga saham dan prediksi 7 hari ke depan")

st.sidebar.header("Pengaturan")

ticker = st.sidebar.text_input(
    "Masukkan Ticker Saham",
    value="AAPL",
    placeholder="contoh: AAPL, TSLA, MSFT"
).upper()

period = st.sidebar.selectbox(
    "Periode Data",
    options=["3mo", "6mo", "1y", "2y"],
    index=2,
    format_func=lambda x: {
        "3mo": "3 Bulan",
        "6mo": "6 Bulan",
        "1y": "1 Tahun",
        "2y": "2 Tahun"
    }[x]
)

if st.sidebar.button("Analisis Saham"):
    with st.spinner(f"Mengambil data {ticker}..."):
        data = get_stock_data(ticker, period)

    if data.empty:
        st.error(f"Ticker {ticker} tidak ditemukan. Coba ticker lain.")
    else:
        st.success(f"Data {ticker} berhasil dimuat!")

        close = data["Close"].squeeze()
        current_price = close.iloc[-1]
        prev_price = close.iloc[-2]
        change = current_price - prev_price
        change_pct = (change / prev_price) * 100
        high_52w = close.max()
        low_52w = close.min()

        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Harga Sekarang", f"${current_price:.2f}")
        col2.metric("Perubahan Hari Ini", f"${change:.2f}", f"{change_pct:.2f}%")
        col3.metric("52-Week High", f"${high_52w:.2f}")
        col4.metric("52-Week Low", f"${low_52w:.2f}")

        st.subheader(f"Grafik {ticker}")

        with st.spinner("Membuat prediksi..."):
            prediction_df, score = predict_next_7_days(data)

        fig = create_price_chart(data, ticker, prediction_df, score)
        st.plotly_chart(fig, use_container_width=True)

        st.subheader("Prediksi 7 Hari ke Depan")
        st.dataframe(prediction_df, use_container_width=True, hide_index=True)

        st.caption("Model prediksi menggunakan Linear Regression. Hasil bukan rekomendasi investasi.")