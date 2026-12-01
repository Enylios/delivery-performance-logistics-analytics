import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

st.set_page_config(page_title="Supply Chain Delivery Analytics", page_icon="🚚", layout="wide")
st.title("Delivery Performance, Delay Risk & Logistics Efficiency")
st.caption("Explore delivery timeliness, shipping modes, regional performance, and delay risk.")

REQUIRED = ["Days for shipping (real)", "Days for shipment (scheduled)"]
OPTIONAL = ["Late_delivery_risk", "Shipping Mode", "Delivery Status", "Order Region", "Order Country", "Market", "Customer Segment"]

@st.cache_data
def load_data(uploaded):
    if uploaded is not None:
        return pd.read_csv(uploaded, encoding="latin1")
    return None

uploaded = st.sidebar.file_uploader("Upload the supply-chain CSV", type=["csv"])
df = load_data(uploaded)
if df is None:
    try:
        df = pd.read_csv("data/DataCoSupplyChainDataset.csv", encoding="latin1")
    except FileNotFoundError:
        df = pd.read_csv("data/sample_delivery_data.csv", encoding="utf-8")
        st.sidebar.info("Using the included 500-row synthetic demo dataset. Upload the original dataset for real research findings.")

missing = [c for c in REQUIRED if c not in df.columns]
if missing:
    st.error("Required columns missing: " + ", ".join(missing))
    st.stop()

for c in REQUIRED:
    df[c] = pd.to_numeric(df[c], errors="coerce")
df = df.dropna(subset=REQUIRED).copy()
df["delay_gap"] = df[REQUIRED[0]] - df[REQUIRED[1]]
df["delivery_result"] = np.select([df.delay_gap > 0, df.delay_gap == 0], ["Delayed", "On time"], default="Early")

n = len(df)
delayed = int((df.delay_gap > 0).sum())
on_early = int((df.delay_gap <= 0).sum())
c1,c2,c3,c4 = st.columns(4)
c1.metric("Shipments analysed", f"{n:,}")
c2.metric("On-time or early", f"{on_early/n:.1%}" if n else "—")
c3.metric("Delayed", f"{delayed/n:.1%}" if n else "—")
c4.metric("Mean delay gap", f"{df.delay_gap.mean():.2f} days")

tab1,tab2,tab3,tab4 = st.tabs(["Overview", "Delay risk", "Shipping modes", "Regions & markets"])
with tab1:
    a,b = st.columns(2)
    with a:
        counts = df.delivery_result.value_counts().rename_axis("Result").reset_index(name="Shipments")
        st.plotly_chart(px.pie(counts, names="Result", values="Shipments", title="Delivery outcome mix"), use_container_width=True)
    with b:
        st.plotly_chart(px.histogram(df, x="delay_gap", nbins=40, title="Actual minus scheduled shipping days"), use_container_width=True)
with tab2:
    if "Late_delivery_risk" in df.columns:
        risk = df.groupby("Late_delivery_risk", dropna=False).agg(shipments=("delay_gap","size"), observed_delay_rate=("delay_gap", lambda x: (x>0).mean()), mean_gap=("delay_gap","mean")).reset_index()
        st.dataframe(risk, use_container_width=True)
        st.plotly_chart(px.bar(risk, x="Late_delivery_risk", y="observed_delay_rate", title="Observed delay rate by risk label"), use_container_width=True)
        st.caption("The supplied risk label is compared with observed delay; it is not treated as the same thing.")
    else:
        st.warning("Late_delivery_risk is not present in this dataset.")
with tab3:
    if "Shipping Mode" in df.columns:
        mode = df.groupby("Shipping Mode").agg(shipments=("delay_gap","size"), delay_rate=("delay_gap",lambda x:(x>0).mean()), mean_gap=("delay_gap","mean")).reset_index().sort_values("delay_rate", ascending=False)
        st.dataframe(mode, use_container_width=True)
        st.plotly_chart(px.bar(mode, x="Shipping Mode", y="delay_rate", title="Observed delay rate by shipping mode"), use_container_width=True)
    else: st.warning("Shipping Mode column not found.")
with tab4:
    dims = [c for c in ["Order Region","Market","Customer Segment"] if c in df.columns]
    if dims:
        dim = st.selectbox("Group results by", dims)
        summary = df.groupby(dim, dropna=False).agg(shipments=("delay_gap","size"), delay_rate=("delay_gap",lambda x:(x>0).mean()), mean_gap=("delay_gap","mean")).reset_index().sort_values("delay_rate", ascending=False)
        st.dataframe(summary, use_container_width=True)
        st.plotly_chart(px.bar(summary.head(20), x=dim, y="delay_rate", title=f"Delay rate by {dim}"), use_container_width=True)
    else: st.warning("No supported region/market/segment columns were found.")
with st.expander("Data quality and definitions"):
    st.write({"Rows used": n, "Rows excluded for missing shipping-day values": int(len(pd.read_csv(uploaded, encoding="latin1"))-n) if uploaded is not None else "Not calculated"})
    st.markdown("**Delay gap** = actual shipping days − scheduled shipping days. Positive means delayed; zero means on schedule; negative means early.")
st.download_button("Download analysed rows", df.to_csv(index=False).encode("utf-8"), "delivery_analysis_rows.csv", "text/csv")
