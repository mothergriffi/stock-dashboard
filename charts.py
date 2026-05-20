import plotly.graph_objects as go
from plotly.subplots import make_subplots

def create_price_chart(data, ticker, prediction_df=None, score=None):
    fig = make_subplots(
        rows=2, cols=1,
        shared_xaxes=True,
        vertical_spacing=0.05,
        row_heights=[0.7, 0.3]
    )

    fig.add_trace(go.Scatter(
        x=data.index,
        y=data["Close"].squeeze(),
        name="Harga Penutupan",
        line=dict(color="royalblue", width=2)
    ), row=1, col=1)

    fig.add_trace(go.Scatter(
        x=data.index,
        y=data["MA7"].squeeze(),
        name="MA 7 Hari",
        line=dict(color="orange", width=1.5, dash="dash")
    ), row=1, col=1)

    fig.add_trace(go.Scatter(
        x=data.index,
        y=data["MA30"].squeeze(),
        name="MA 30 Hari",
        line=dict(color="green", width=1.5, dash="dot")
    ), row=1, col=1)

    if prediction_df is not None:
        fig.add_trace(go.Scatter(
            x=prediction_df["Tanggal"],
            y=prediction_df["Prediksi Harga"],
            name="7-day forecast",
            line=dict(color="red", width=2, dash="dot"),
            mode="lines+markers",
            marker=dict(size=6, color="red")
        ), row=1, col=1)

    fig.add_trace(go.Bar(
        x=data.index,
        y=data["Volume"].squeeze(),
        name="Volume",
        marker_color="lightblue"
    ), row=2, col=1)

    title_text = f"Harga Saham {ticker} - 1 Tahun Terakhir"
    if score is not None:
        title_text += f" | Akurasi Model: {score}%"

    fig.update_layout(
        title=title_text,
        xaxis_title="Tanggal",
        yaxis_title="Harga (USD)",
        yaxis2_title="Volume",
        hovermode="x unified",
        legend=dict(orientation="h", yanchor="bottom", y=1.02)
    )

    return fig

if __name__ == "__main__":
    from data_fetcher import get_stock_data
    from predictor import predict_next_7_days

    data = get_stock_data("AAPL")
    prediction_df, score = predict_next_7_days(data)

    print(f"Akurasi Model: {score}%")
    print("\nPrediksi 7 Hari ke Depan:")
    print(prediction_df.to_string(index=False))

    fig = create_price_chart(data, "AAPL", prediction_df, score)
    fig.show()
