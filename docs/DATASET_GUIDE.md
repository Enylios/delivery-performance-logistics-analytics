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

The raw CSV is excluded from version control because dataset licensing and redistribution permissions must be checked independently. The Streamlit app also allows uploading the file directly.
