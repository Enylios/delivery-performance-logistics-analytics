# Delivery Performance, Delay Risk, and Logistics Efficiency Analysis in Global Supply Chain Operations

**Research paper draft**

## Abstract
Reliable delivery performance is a central component of supply-chain service quality. This project examines shipment timeliness using actual and scheduled shipping durations, then explores how delivery outcomes vary across shipping modes, regions, markets, and customer segments. It also compares an available late-delivery risk label with observed delay outcomes. The analysis is implemented in Python and presented through an interactive Streamlit dashboard. Quantitative conclusions are intentionally left to be completed after the source dataset is downloaded and processed; no results are fabricated.

**Keywords:** supply chain analytics, delivery performance, late delivery, logistics, exploratory data analysis, data visualization.

## 1. Introduction
Delivery delays can affect customer satisfaction, inventory planning, operating costs, and the reliability of downstream activities. Organisations therefore need measurable indicators that distinguish late shipments from shipments delivered on schedule or early. Historical shipment data can help describe where delays occur and identify operational segments that merit closer investigation.

This project develops a reproducible analytical workflow for assessing delivery performance in a global supply-chain dataset. It focuses on observed delivery timing and descriptive comparisons rather than asserting causal relationships.

## 2. Objectives
1. Quantify shipment delivery outcomes using actual and scheduled shipping durations.
2. Measure overall delayed and on-time-or-early shipment rates.
3. Compare observed delay patterns across shipping modes.
4. Examine variation across available geographic and customer dimensions.
5. Assess how the supplied late-delivery-risk field relates to observed delay.
6. Provide an interactive dashboard and reproducible batch outputs.

## 3. Dataset
The project brief identifies the DataCo Supply Chain Dataset as the input source. Download instructions and the expected local filename are provided in `docs/DATASET_GUIDE.md`. The expected file is `data/DataCoSupplyChainDataset.csv`.

The analysis requires:
- `Days for shipping (real)`
- `Days for shipment (scheduled)`

Optional dimensions include `Late_delivery_risk`, `Shipping Mode`, `Delivery Status`, `Order Region`, `Order Country`, `Market`, and `Customer Segment`. Availability and completeness must be checked in the downloaded file before analysis. Direct identifiers should not be included in public outputs.

## 4. Methodology
### 4.1 Data preparation
The workflow reads the CSV using a Latin-1 encoding fallback appropriate to common exports, converts actual and scheduled shipping durations to numeric values, and excludes records missing either required duration. The number of excluded rows should be reported when presenting final results.

### 4.2 Delivery outcome metric
For shipment (i), define:

[
G_i = A_i - S_i
]

where (A_i) is actual shipping duration and (S_i) is scheduled shipping duration, both measured in days.

- (G_i > 0): delayed shipment
- (G_i = 0): shipped in accordance with schedule
- (G_i < 0): early shipment

The observed delay rate is:

[
	ext{Delay Rate} = rac{sum_{i=1}^{N} I(G_i>0)}{N}
]

The on-time-or-early rate is:

[
	ext{On-time-or-early Rate} = rac{sum_{i=1}^{N} I(G_ileq0)}{N}
]

Mean and median delay gaps are also calculated to describe the distribution.

### 4.3 Group comparisons
For each available grouping dimension, calculate shipment count, observed delay rate, and mean delay gap. Comparisons are descriptive and should account for differences in group sizes.

### 4.4 Risk-label assessment
When `Late_delivery_risk` exists, compare the observed delay rate across its values. The label must not be treated as equivalent to the measured outcome without validation. A future predictive study could evaluate classification performance using a time-aware train/test split and metrics such as precision, recall, F1-score, and ROC-AUC.

## 5. Implementation
The project uses:
- Python for data processing
- pandas and NumPy for data manipulation
- Plotly for interactive charts
- Streamlit for the dashboard

`analysis.py` generates overall and grouped summary CSV files in `outputs/`. `app.py` provides interactive filtering and visualization.

## 6. Results
**Complete this section after running the project on the downloaded dataset.** Record:
- Number of source records and number retained after required-field validation
- Overall delay rate and on-time-or-early rate
- Mean and median delay gap
- Highest and lowest observed delay-rate shipping modes, with shipment counts
- Regional/market/customer-segment differences, with sample sizes
- Relationship between risk labels and observed outcomes

Do not insert estimated or invented results. Attach the generated summary tables or cite their values with a clear explanation of the sample.

## 7. Discussion
Interpret the measured results in the context of shipment volume and operational differences. A higher observed delay rate in a group does not by itself establish that the group's shipping method or location caused delays. Differences may reflect route length, order mix, service selection, seasonality, data quality, or other unobserved factors.

Risk-label performance should be assessed separately from descriptive delay rates. If the label is intended as a prediction, classification metrics and validation on unseen data are needed before describing it as an effective predictive model.

## 8. Recommendations
1. Prioritise investigation of groups with both substantial shipment volume and elevated observed delay rates.
2. Review scheduling assumptions and service-level expectations for consistently late segments.
3. Monitor actual-versus-scheduled shipping gaps over time when valid timestamp fields are available.
4. Validate risk labels against observed outcomes before using them for operational decisions.
5. Establish repeatable data-quality checks for missing and implausible shipping durations.

## 9. Limitations
- Conclusions depend on the completeness and representativeness of the provided dataset.
- The core metric measures shipping-duration variance; it may not capture all definitions of end-customer delivery punctuality.
- Descriptive comparisons do not establish causation.
- Temporal trend analysis is not included unless usable date/time fields are present and validated.
- Missing values and category inconsistencies may affect group comparisons.
- The risk field's definition and provenance should be confirmed from the dataset documentation.

## 10. Conclusion
This project provides a reproducible framework for measuring delivery performance and exploring delay patterns across logistics dimensions. It includes an interactive dashboard and batch summary workflow. Final empirical conclusions should be added only after the original dataset is processed and its data quality reviewed.

## References and data source
- DataCo Supply Chain Dataset, source link supplied in the project brief: https://drive.google.com/file/d/1RyHvfQcwuT-mIA_UVRJtNnPIpN07oKZ-/view
- pandas documentation: https://pandas.pydata.org/docs/
- Streamlit documentation: https://docs.streamlit.io/
- Plotly Python documentation: https://plotly.com/python/
