# Delivery Performance, Delay Risk & Logistics Efficiency Analysis

A Python and Streamlit project for exploring delivery timeliness and logistics performance in a supply-chain dataset.

## Included
- Interactive Streamlit dashboard (`app.py`)
- Reproducible batch analysis (`analysis.py`)
- Small illustrative CSV sample at `data/sample_delivery_data.csv`
- Dataset download guide at `docs/DATASET_GUIDE.md`
- Research paper in Markdown

## Dataset options
The repository includes a **10,000-row synthetic sample dataset** so the dashboard can be tested immediately. These rows are synthetic demonstration data, not observations from the original DataCo dataset, and must not be used as empirical research findings.

For actual analysis, download the full DataCo Supply Chain Dataset from the source supplied in the project brief:
https://drive.google.com/file/d/1RyHvfQcwuT-mIA_UVRJtNnPIpN07oKZ-/view

Save it as `data/DataCoSupplyChainDataset.csv`. The full raw dataset is excluded from Git because of its size and dataset redistribution/licensing considerations. You can also upload a CSV through the dashboard.

## Run locally
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

Run batch analysis on the full dataset:
```bash
python analysis.py
```

## Core metric
`delay_gap = actual shipping days - scheduled shipping days`
- Positive: delayed
- Zero: on schedule
- Negative: early

The observed delay rate is the share of records where `delay_gap > 0`. The dataset's `Late_delivery_risk` field is analysed separately.

## Project structure
```
app.py
analysis.py
requirements.txt
README.md
RESEARCH_PAPER.md
data/
  sample_delivery_data.csv
  README.txt
docs/
  DATASET_GUIDE.md
outputs/
```

## Research integrity
The sample CSV is synthetic and intended only for testing the application. Use the original dataset for research findings. Do not invent results or redistribute source data without permission.
