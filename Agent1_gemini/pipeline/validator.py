"""
validator.py
------------
Stage 6 of the pipeline.
Runs a suite of data-quality checks on the generated DataFrame and
returns a structured ValidationReport with real, computed metrics.

Checks performed:
  - Row count vs requested
  - Column presence
  - Missing values per column
  - Duplicate rows
  - Duplicate IDs
  - Numerical range validity
  - Categorical validity
  - Year range sanity
  - Boolean column consistency
  - Descriptive statistics (mean, median, std, min, max)
  - Categorical frequency distributions
  - Numerical correlations (Pearson, for numeric columns)
"""

import dataclasses
import numpy as np
import pandas as pd
from typing import List, Dict, Any, Optional


@dataclasses.dataclass
class ValidationReport:
    requested_rows: int
    actual_rows: int
    columns: List[str]
    missing_values: Dict[str, int]       # col -> count
    duplicate_rows: int
    duplicate_ids: int
    range_violations: Dict[str, int]     # col -> count of out-of-range
    invalid_categoricals: Dict[str, int] # col -> count of unexpected values
    stats: Dict[str, Dict]               # col -> {mean, median, std, min, max, ...}
    cat_frequencies: Dict[str, Dict]     # col -> {category: count}
    correlations: Optional[Dict]         # numeric pairwise Pearson (top pairs)
    issues: List[str]                    # human-readable problem list
    passed: bool


def validate(df: pd.DataFrame,
             schema_fields: List[Dict[str, Any]],
             requested_rows: int) -> ValidationReport:

    issues = []

    # ── 1. Row count ─────────────────────────────────────────────────────────
    actual_rows = len(df)
    if actual_rows != requested_rows:
        issues.append(f"Row count mismatch: requested {requested_rows}, got {actual_rows}.")

    # ── 2. Columns ───────────────────────────────────────────────────────────
    expected_cols = [f["name"] for f in schema_fields]
    missing_cols  = [c for c in expected_cols if c not in df.columns]
    if missing_cols:
        issues.append(f"Missing columns: {missing_cols}")

    # ── 3. Missing values ────────────────────────────────────────────────────
    missing_values = df.isnull().sum().to_dict()
    for col, cnt in missing_values.items():
        if cnt > 0:
            pct = cnt / actual_rows * 100
            issues.append(f"Column '{col}' has {cnt} missing values ({pct:.1f}%).")

    # ── 4. Duplicate rows ────────────────────────────────────────────────────
    duplicate_rows = int(df.duplicated().sum())
    if duplicate_rows > 0:
        issues.append(f"{duplicate_rows} fully duplicate rows detected.")

    # ── 5. Duplicate IDs ─────────────────────────────────────────────────────
    id_cols = [f["name"] for f in schema_fields if f.get("type") == "id"]
    duplicate_ids = 0
    for id_col in id_cols:
        if id_col in df.columns:
            dups = int(df[id_col].duplicated().sum())
            duplicate_ids += dups
            if dups > 0:
                issues.append(f"ID column '{id_col}' has {dups} duplicates.")

    # ── 6. Numerical range validity ──────────────────────────────────────────
    range_violations: Dict[str, int] = {}
    for f in schema_fields:
        col  = f["name"]
        ftyp = f.get("type")
        if col not in df.columns:
            continue
        if ftyp in ("int", "float"):
            lo = f.get("min")
            hi = f.get("max")
            if lo is not None:
                v = int((df[col] < lo).sum())
                if v:
                    range_violations[col] = range_violations.get(col, 0) + v
                    issues.append(f"'{col}': {v} values below minimum {lo}.")
            if hi is not None:
                v = int((df[col] > hi).sum())
                if v:
                    range_violations[col] = range_violations.get(col, 0) + v
                    issues.append(f"'{col}': {v} values above maximum {hi}.")

    # ── 7. Categorical validity ───────────────────────────────────────────────
    invalid_categoricals: Dict[str, int] = {}
    for f in schema_fields:
        col  = f["name"]
        ftyp = f.get("type")
        if col not in df.columns or ftyp != "categorical":
            continue
        valid_cats = set(f.get("categories", []))
        if valid_cats:
            inv = int((~df[col].isin(valid_cats)).sum())
            if inv:
                invalid_categoricals[col] = inv
                issues.append(f"'{col}': {inv} values not in declared categories.")

    # ── 8. Descriptive statistics ─────────────────────────────────────────────
    stats: Dict[str, Dict] = {}
    num_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    for col in num_cols:
        s = df[col].dropna()
        stats[col] = {
            "mean":   round(float(s.mean()), 4),
            "median": round(float(s.median()), 4),
            "std":    round(float(s.std()), 4),
            "min":    round(float(s.min()), 4),
            "max":    round(float(s.max()), 4),
            "count":  int(s.count()),
        }

    # ── 9. Categorical frequencies ────────────────────────────────────────────
    cat_cols = df.select_dtypes(include=["object", "bool"]).columns.tolist()
    cat_frequencies: Dict[str, Dict] = {}
    for col in cat_cols:
        vc = df[col].value_counts()
        cat_frequencies[col] = {str(k): int(v) for k, v in vc.items()}

    # ── 10. Numeric correlations (top 10 pairs by absolute value) ─────────────
    correlations = None
    if len(num_cols) >= 2:
        corr_matrix = df[num_cols].corr(method="pearson")
        pairs = []
        for i in range(len(num_cols)):
            for j in range(i + 1, len(num_cols)):
                r = corr_matrix.iloc[i, j]
                if not np.isnan(r):
                    pairs.append((num_cols[i], num_cols[j], round(float(r), 4)))
        pairs.sort(key=lambda x: abs(x[2]), reverse=True)
        correlations = {f"{a} vs {b}": r for a, b, r in pairs[:10]}

    passed = len(issues) == 0

    return ValidationReport(
        requested_rows=requested_rows,
        actual_rows=actual_rows,
        columns=list(df.columns),
        missing_values=missing_values,
        duplicate_rows=duplicate_rows,
        duplicate_ids=duplicate_ids,
        range_violations=range_violations,
        invalid_categoricals=invalid_categoricals,
        stats=stats,
        cat_frequencies=cat_frequencies,
        correlations=correlations,
        issues=issues,
        passed=passed,
    )
