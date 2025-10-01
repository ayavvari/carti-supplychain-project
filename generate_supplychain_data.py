"""
generate_supplychain_data.py
---------------------------------

This script generates synthetic data to simulate a healthcare provider's
operational environment for supply chain optimization.  It creates three
CSV files that represent:

1. SG2‑style patient flow data (`sg2_patient_flow_supply.csv`), which
   includes patient encounters with service line, provider, length of stay,
   satisfaction scores and estimated cost per patient.  A payer is also
   assigned to each encounter to enable payer mix analysis.
2. Salesforce CRM data (`salesforce_crm_supply.csv`), which stores
   provider‑level business development metrics such as contact counts,
   pipeline stage and deals value.
3. Inventory usage data (`inventory_usage_supply.csv`), which records
   consumption of supplies (e.g. drugs, disposables) by providers and
   service lines along with cost per unit.

These synthetic datasets are intended for demonstration purposes only.

Usage:
    python generate_supplychain_data.py

Outputs:
    sg2_patient_flow_supply.csv
    salesforce_crm_supply.csv
    inventory_usage_supply.csv

The files are saved in the current working directory.
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random


def generate_patient_flow(num_records=1000, providers=None, service_lines=None, payers=None):
    """Generate synthetic patient flow data.

    Args:
        num_records (int): Number of patient encounters to simulate.
        providers (list): Optional list of provider names.  Defaults to 10 random names.
        service_lines (list): Optional list of service lines.  Defaults to a predefined set.
        payers (list): Optional list of payer categories.  Defaults to private, Medicare, Medicaid, self‑pay.

    Returns:
        DataFrame: Simulated patient flow data.
    """
    if providers is None:
        providers = [f"Dr. Provider {i+1}" for i in range(10)]
    if service_lines is None:
        service_lines = [
            "Medical Oncology",
            "Radiation Therapy",
            "Surgical Oncology",
            "Imaging",
            "Infusion"
        ]
    if payers is None:
        payers = ["Private", "Medicare", "Medicaid", "Self‑Pay"]

    # Generate encounter dates over the past year
    start_date = datetime.now() - timedelta(days=365)
    admission_dates = [start_date + timedelta(days=random.randint(0, 365)) for _ in range(num_records)]
    length_of_stays = np.random.randint(1, 7, size=num_records)  # 1‑6 days

    data = {
        "patient_id": range(1, num_records + 1),
        "referral_provider": np.random.choice(providers, num_records),
        "service_line": np.random.choice(service_lines, num_records),
        "payer": np.random.choice(payers, num_records, p=[0.4, 0.3, 0.2, 0.1]),
        "admission_date": admission_dates,
        "length_of_stay": length_of_stays,
    }
    df = pd.DataFrame(data)
    df["discharge_date"] = df["admission_date"] + pd.to_timedelta(df["length_of_stay"], unit="D")
    # Generate satisfaction score between 60 and 100 (clip to 100)
    df["satisfaction_score"] = np.random.normal(loc=80, scale=8, size=num_records).clip(0, 100)
    # Estimated cost per patient (e.g. cost of treatment) – vary by service line
    base_costs = {
        "Medical Oncology": 8000,
        "Radiation Therapy": 6000,
        "Surgical Oncology": 10000,
        "Imaging": 2000,
        "Infusion": 5000,
    }
    df["estimated_cost"] = df["service_line"].map(base_costs) * np.random.uniform(0.8, 1.2, size=num_records)
    return df


def generate_salesforce_data(providers=None):
    """Generate synthetic Salesforce CRM data for providers.

    Args:
        providers (list): Optional list of provider names.  Defaults to matching patient flow providers.

    Returns:
        DataFrame: Simulated CRM data.
    """
    if providers is None:
        providers = [f"Dr. Provider {i+1}" for i in range(10)]
    pipeline_stages = ["Prospecting", "Qualified", "Proposal", "Closed Won", "Closed Lost"]
    data = {
        "provider_name": providers,
        "pipeline_stage": np.random.choice(pipeline_stages, len(providers)),
        "contact_count": np.random.randint(5, 40, size=len(providers)),
        "deals_value": np.random.randint(50000, 500000, size=len(providers)),
    }
    df = pd.DataFrame(data)
    return df


def generate_inventory_usage(providers=None, service_lines=None, num_records=2000, item_categories=None):
    """Generate synthetic inventory usage data.

    Each record represents a supply item used by a provider during a procedure.

    Args:
        providers (list): List of providers.
        service_lines (list): List of service lines.
        num_records (int): Number of usage records to generate.
        item_categories (list): Optional list of item categories.

    Returns:
        DataFrame: Inventory usage data.
    """
    if providers is None:
        providers = [f"Dr. Provider {i+1}" for i in range(10)]
    if service_lines is None:
        service_lines = ["Medical Oncology", "Radiation Therapy", "Surgical Oncology", "Imaging", "Infusion"]
    if item_categories is None:
        item_categories = ["Chemotherapy Drug", "Radiation Supplies", "Surgical Kit", "Imaging Contrast", "Infusion Consumables"]

    usage_dates = [datetime.now() - timedelta(days=random.randint(0, 30)) for _ in range(num_records)]
    data = {
        "usage_id": range(1, num_records + 1),
        "provider_name": np.random.choice(providers, num_records),
        "service_line": np.random.choice(service_lines, num_records),
        "item_category": np.random.choice(item_categories, num_records),
        "usage_date": usage_dates,
        "quantity_used": np.random.poisson(lam=3, size=num_records) + 1,  # at least one unit
    }
    df = pd.DataFrame(data)
    # Assign cost per unit based on category
    unit_costs = {
        "Chemotherapy Drug": 500,
        "Radiation Supplies": 300,
        "Surgical Kit": 1000,
        "Imaging Contrast": 250,
        "Infusion Consumables": 100,
    }
    df["unit_cost"] = df["item_category"].map(unit_costs)
    df["total_cost"] = df["quantity_used"] * df["unit_cost"]
    return df


def main():
    # Define providers and service lines used across datasets
    providers = [f"Dr. Provider {i+1}" for i in range(12)]
    service_lines = [
        "Medical Oncology", "Radiation Therapy", "Surgical Oncology", "Imaging", "Infusion"
    ]
    payers = ["Private", "Medicare", "Medicaid", "Self‑Pay"]

    # Generate datasets
    patient_flow = generate_patient_flow(num_records=1500, providers=providers, service_lines=service_lines, payers=payers)
    crm_data = generate_salesforce_data(providers=providers)
    inventory_usage = generate_inventory_usage(providers=providers, service_lines=service_lines, num_records=3000)

    # Save to CSV
    patient_flow.to_csv("sg2_patient_flow_supply.csv", index=False)
    crm_data.to_csv("salesforce_crm_supply.csv", index=False)
    inventory_usage.to_csv("inventory_usage_supply.csv", index=False)

    print("Synthetic datasets generated and saved to CSV files.")


if __name__ == "__main__":
    main()