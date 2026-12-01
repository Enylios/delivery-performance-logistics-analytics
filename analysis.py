"""Batch analysis for the delivery performance project."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent
INPUT = ROOT / "data" / "DataCoSupplyChainDataset.csv"
OUT = ROOT / "outputs"
REQUIRED = ["Days for shipping (real)", "Days for shipment (scheduled)"]

def main():
    if not INPUT.exists():
        raise FileNotFoundError(f"Dataset not found: {INPUT}. Follow docs/DATASET_GUIDE.md.")
    df = pd.read_csv(INPUT, encoding="latin1")
    missing = [c for c in REQUIRED if c not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")
    for c in REQUIRED:
        df[c] = pd.to_numeric(df[c], errors="coerce")
    df = df.dropna(subset=REQUIRED).copy()
    df["delay_gap"] = df[REQUIRED[0]] - df[REQUIRED[1]]
    df["delayed"] = df["delay_gap"] > 0
    OUT.mkdir(exist_ok=True)
    overall = pd.DataFrame([{
        "shipments": len(df),
        "delayed_shipments": int(df.delayed.sum()),
        "delay_rate": float(df.delayed.mean()),
        "on_time_or_early_rate": float((~df.delayed).mean()),
        "mean_delay_gap_days": float(df.delay_gap.mean()),
        "median_delay_gap_days": float(df.delay_gap.median()),
    }])
    overall.to_csv(OUT / "overall_kpis.csv", index=False)
    for col, filename in [
        ("Shipping Mode", "shipping_mode_summary.csv"),
        ("Order Region", "regional_summary.csv"),
        ("Market", "market_summary.csv"),
        ("Customer Segment", "customer_segment_summary.csv"),
    ]:
        if col in df.columns:
            summary = df.groupby(col, dropna=False).agg(
                shipments=("delay_gap","size"),
                delay_rate=("delayed","mean"),
                mean_delay_gap_days=("delay_gap","mean"),
            ).reset_index().sort_values("delay_rate", ascending=False)
            summary.to_csv(OUT / filename, index=False)
    print(f"Analysis complete. Outputs saved to {OUT}")

if __name__ == "__main__":
    main()
