import pandas as pd
import os
import json
from pathlib import Path


# ── Configuration ─────────────────────────────────────────────────────────────
DATA_DIR = Path(__file__).resolve().parent.parent / "data"


# ── Data Loaders ──────────────────────────────────────────────────────────────
def _load_transactions() -> pd.DataFrame:
    df = pd.read_csv(f"{DATA_DIR}/transactions.csv", parse_dates=["date"])
    return df

def _load_budget() -> dict:
    with open(f"{DATA_DIR}/budget.json") as f:
        return json.load(f)

def _load_portfolio() -> pd.DataFrame:
    return pd.read_csv(f"{DATA_DIR}/portfolio.csv")

def _load_user_profile() -> dict:
    with open(f"{DATA_DIR}/user_profile.json") as f:
        return json.load(f)

def _load_savings() -> pd.DataFrame:
    return pd.read_csv(f"{DATA_DIR}/savings_history.csv")
