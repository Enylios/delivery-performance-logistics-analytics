# Delivery Performance, Delay Risk & Logistics Efficiency Analysis

A Python and Streamlit project for exploring delivery timeliness and logistics performance in a supply-chain dataset.

## What it includes
- Interactive Streamlit dashboard for delivery outcomes, delay distributions, shipping modes, regions, markets, and customer segments.
- Batch analysis script that writes KPI summary CSVs to `outputs/`.
- Research paper draft in Markdown and PDF.
- Dataset download and placement guide.

## Dataset setup
Download the **DataCo Supply Chain Dataset** from the source provided in the project brief:

https://drive.google.com/file/d/1RyHvfQcwuT-mIA_UVRJtNnPIpN07oKZ-/view

Save the CSV as `DataCoSupplyChainDataset.csv` inside `data/`. The expected path is:

`data/DataCoSupplyChainDataset.csv`

The raw dataset is intentionally excluded from Git by `.gitignore`. Check the source's terms before redistributing it. You can also upload the CSV through the dashboard sidebar. See [Dataset Guide](docs/DATASET_GUIDE.md).

## Run locally
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

Run the batch analysis after placing the dataset:
```bash
python analysis.py
```

## Core metric
`delay_gap = actual shipping days - scheduled shipping days`
- Positive: delayed
- Zero: on schedule
- Negative: early

The observed delay rate is the share of records where `delay_gap > 0`. The dataset's `Late_delivery_risk` field is analysed separately rather than assumed to equal observed delay.

## Project structure
```
app.py
analysis.py
requirements.txt
README.md
RESEARCH_PAPER.md
RESEARCH_PAPER.pdf
data/
  README.txt
docs/
  DATASET_GUIDE.md
outputs/
```

## Research integrity
The paper is a structured draft. Numerical findings are not fabricated; populate the results section by running the analysis on the source dataset. Do not publish direct identifiers or redistribute source data without permission.

## License
Add a license only after deciding which terms apply to your original code and documentation. Dataset rights remain governed by the dataset source.
