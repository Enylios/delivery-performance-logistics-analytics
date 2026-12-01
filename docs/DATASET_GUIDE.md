# Dataset download and setup

1. Open the dataset link supplied in the project brief: https://drive.google.com/file/d/1RyHvfQcwuT-mIA_UVRJtNnPIpN07oKZ-/view
2. Download the CSV file.
3. Rename it to `DataCoSupplyChainDataset.csv`.
4. Place it at `data/DataCoSupplyChainDataset.csv`.
5. Install dependencies with `pip install -r requirements.txt`.
6. Run `python analysis.py` or `streamlit run app.py`.

Required columns:
- `Days for shipping (real)`
- `Days for shipment (scheduled)`

Optional analysis fields:
- `Late_delivery_risk`
- `Shipping Mode`
- `Delivery Status`
- `Order Region`
- `Order Country`
- `Market`
- `Customer Segment`

A 10,000-row synthetic sample is included at `data/sample_delivery_data.csv` for testing the dashboard. It is under GitHub's 25 MB file limit, but it is not real DataCo data and must not be used as evidence in the research paper. The original raw CSV is excluded from version control because of its size and dataset licensing/redistribution terms. The Streamlit app also allows uploading the original file directly.
