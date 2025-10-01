# CARTI Supply Chain Optimisation Prototype

This repository contains a self‑contained prototype for optimising the
supply chain of a healthcare provider.  The project demonstrates how
to integrate patient‑flow data with CRM metrics and inventory usage
records, apply predictive analytics to forecast demand, compute
return‑on‑investment (ROI) by provider and service line, and expose
results via a REST API and Power BI.

## Project Structure

```
carti_supplychain_project/
├── generate_supplychain_data.py      # Generates synthetic SG2, CRM and inventory datasets
├── etl_supplychain_analysis.py       # Performs ETL, aggregates metrics, trains model and creates visualisations
├── api_supplychain.py               # Minimal Flask API exposing provider summary and predictions
├── sg2_patient_flow_supply.csv       # Synthetic patient flow data (created by running the generation script)
├── salesforce_crm_supply.csv         # Synthetic CRM data (generated)
├── inventory_usage_supply.csv        # Synthetic inventory usage data (generated)
├── provider_summary_supply.csv       # Aggregated provider metrics (created by running the ETL script)
├── supplychain_powerbi_dataset.xlsx  # Excel workbook for Power BI containing raw data and summary
├── roi_by_provider.png               # Chart showing ROI by provider
├── predicted_vs_actual_revenue.png   # Chart comparing predicted vs actual deals value
├── revenue_model.pkl                 # Trained regression model for predicting revenue
├── RESEARCH_INFO.md                  # Summary of research informing this prototype
└── README.md                         # This file
```

## Setup & Dependencies

The project requires Python 3.8 or later and the following packages:

* pandas
* numpy
* scikit‑learn
* matplotlib
* Flask (optional, for running the API)
* xlsxwriter (comes with pandas for Excel output)

Install dependencies (if not already available):

```bash
pip install pandas numpy scikit‑learn matplotlib flask xlsxwriter
```

## 1. Generate Synthetic Data

Run the data generation script to create synthetic datasets representing
patient encounters, Salesforce CRM metrics and inventory usage:

```bash
python generate_supplychain_data.py
```

This will create three CSV files in the project directory:

* `sg2_patient_flow_supply.csv`
* `salesforce_crm_supply.csv`
* `inventory_usage_supply.csv`

## 2. Perform ETL & Analysis

Run the ETL script to integrate the datasets, compute provider‑level
metrics, train a regression model to predict revenue and generate
output files:

```bash
python etl_supplychain_analysis.py
```

The script will:

* Aggregate patient volume, length of stay, satisfaction and cost per provider.
* Aggregate inventory usage and cost per provider.
* Merge with CRM data and calculate total cost, net value and ROI.
* Train a linear regression model to predict revenue (`deals_value`) from clinical and supply features.
* Save a provider summary table (`provider_summary_supply.csv`).
* Save an Excel workbook (`supplychain_powerbi_dataset.xlsx`) with raw and aggregated data for Power BI.
* Save two charts: `roi_by_provider.png` and `predicted_vs_actual_revenue.png`.
* Persist the trained model to `revenue_model.pkl` for use by the API.

The script prints the mean absolute error (MAE) and R² of the model.

## 3. Launch the REST API (Optional)

To expose the analytics results via a REST service, run the Flask API:

```bash
python api_supplychain.py
```

Available endpoints:

* `GET /providers` – returns the full provider summary as JSON.
* `GET /providers/<provider_name>` – returns metrics for a single provider.
* `GET /predict?patients=<int>&avg_stay=<float>&avg_satisfaction=<float>&cost=<float>&inventory=<float>` – returns a predicted revenue based on input features.

Ensure that `provider_summary_supply.csv` and `revenue_model.pkl` exist in the same directory before running the API.

## 4. Visualise in Power BI

The Excel workbook `supplychain_powerbi_dataset.xlsx` contains four
sheets:

1. `SG2_Patient_Flow`: Raw patient flow data.
2. `Salesforce_CRM`: CRM provider metrics.
3. `Inventory_Usage`: Inventory usage records.
4. `Provider_Summary`: Aggregated metrics and ROI.

Import this workbook into Power BI to build interactive dashboards.  For
example, create bar charts for ROI by provider or service line, scatter
plots comparing predicted vs actual revenue, and slicers for payer
categories.  Additional DAX measures can compute ROI by payer or
service line and trend analyses.

## 5. Research & Motivation

For an overview of the literature and industry practices informing this
prototype—such as linking supply data to cost reduction, using
predictive modelling to avoid stockouts and excess inventory, and
evaluating ROI by payer and service line—see `RESEARCH_INFO.md`.  The
design reflects guidance from healthcare supply chain studies and
modern cloud reference architectures.

## Notes

* **Synthetic data**: The datasets generated are entirely fictitious and
  should not be used for real clinical or financial decisions.
* **Extensibility**: This prototype can be extended by integrating
  additional data sources (e.g. actual EHR exports, claims data),
  adding time‑series forecasting models, or deploying on Azure using
  Azure Data Factory, Azure SQL Database, Azure Machine Learning and
  Power BI Service.

## License

This project is provided for educational purposes and does not include
any proprietary or patient data.  You are free to use and modify it
under the terms of the MIT License.