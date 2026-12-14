"""
generator.py
------------
Stage 5 of the pipeline.
Generates the raw synthetic records according to the DistributionPlan.

Each field is generated independently in this stage.
Inter-field relationships are applied AFTER by the relationship_engine.

Uses:
  - numpy for numerical generation
  - Faker (with Indian locale) for names, cities, etc.
  - Predefined city / state lists for Indian geographic data
"""

import numpy as np
import pandas as pd
from faker import Faker

from pipeline.distribution_planner import DistributionPlan, FieldDistribution
from pipeline import relationship_engine

# ── Indian geographic data ───────────────────────────────────────────────────
INDIAN_CITIES = [
    "Mumbai", "Delhi", "Bangalore", "Hyderabad", "Chennai", "Kolkata",
    "Pune", "Ahmedabad", "Jaipur", "Lucknow", "Nagpur", "Indore",
    "Bhopal", "Visakhapatnam", "Patna", "Vadodara", "Ludhiana",
    "Agra", "Nashik", "Faridabad", "Meerut", "Rajkot", "Varanasi",
    "Srinagar", "Aurangabad", "Dhanbad", "Amritsar", "Allahabad",
    "Ranchi", "Coimbatore", "Vijayawada", "Jodhpur", "Madurai",
    "Raipur", "Kota", "Chandigarh", "Guwahati", "Solapur", "Hubli",
]
CITY_WEIGHTS = [
    0.09, 0.08, 0.08, 0.06, 0.06, 0.05, 0.05, 0.04, 0.03, 0.03,
    0.03, 0.02, 0.02, 0.02, 0.02, 0.02, 0.01, 0.01, 0.01, 0.01,
    0.01, 0.01, 0.01, 0.01, 0.01, 0.01, 0.01, 0.01, 0.01, 0.01,
    0.01, 0.01, 0.01, 0.01, 0.01, 0.01, 0.01, 0.01, 0.01, 0.01,
]

CITY_TO_STATE = {
    "Mumbai": "Maharashtra",    "Pune": "Maharashtra",
    "Nashik": "Maharashtra",    "Aurangabad": "Maharashtra",
    "Nagpur": "Maharashtra",    "Solapur": "Maharashtra",
    "Delhi": "Delhi",           "Faridabad": "Haryana",
    "Ludhiana": "Punjab",       "Amritsar": "Punjab",
    "Chandigarh": "Chandigarh", "Agra": "Uttar Pradesh",
    "Lucknow": "Uttar Pradesh", "Meerut": "Uttar Pradesh",
    "Allahabad": "Uttar Pradesh","Varanasi": "Uttar Pradesh",
    "Bangalore": "Karnataka",   "Hubli": "Karnataka",
    "Hyderabad": "Telangana",   "Visakhapatnam": "Andhra Pradesh",
    "Vijayawada": "Andhra Pradesh",
    "Chennai": "Tamil Nadu",    "Coimbatore": "Tamil Nadu",
    "Madurai": "Tamil Nadu",
    "Kolkata": "West Bengal",
    "Ahmedabad": "Gujarat",     "Vadodara": "Gujarat", "Rajkot": "Gujarat",
    "Jaipur": "Rajasthan",      "Jodhpur": "Rajasthan", "Kota": "Rajasthan",
    "Bhopal": "Madhya Pradesh", "Indore": "Madhya Pradesh",
    "Patna": "Bihar",
    "Ranchi": "Jharkhand",      "Dhanbad": "Jharkhand",
    "Raipur": "Chhattisgarh",
    "Guwahati": "Assam",
    "Srinagar": "Jammu & Kashmir",
}


def generate(dist_plan: DistributionPlan, seed: int = 42) -> pd.DataFrame:
    """
    Generate records according to the DistributionPlan.
    Returns a DataFrame before relationship post-processing.
    """
    rng  = np.random.default_rng(seed)
    fake = Faker("en_IN")
    Faker.seed(seed)

    n = dist_plan.schema.record_count
    id_prefix = dist_plan.schema.id_prefix

    columns = {}
    city_col_name  = None
    state_col_name = None

    # ── Track which fields are cities so we can derive state ────────────────
    for fd in dist_plan.field_distributions:
        if fd.field_type == "city_india":
            city_col_name = fd.name
        if fd.field_type == "state_india":
            state_col_name = fd.name

    # ── Generate each field ──────────────────────────────────────────────────
    cities_generated = None

    for fd in dist_plan.field_distributions:
        col = _generate_field(fd, n, rng, fake, id_prefix)

        # Capture city array to derive states
        if fd.field_type == "city_india":
            cities_generated = col
            columns[fd.name] = col
        elif fd.field_type == "state_india" and cities_generated is not None:
            # Derive state from city for geographic consistency
            columns[fd.name] = [CITY_TO_STATE.get(c, "Unknown") for c in cities_generated]
        else:
            columns[fd.name] = col

    df = pd.DataFrame(columns)

    # ── Apply inter-field relationships ──────────────────────────────────────
    df = relationship_engine.apply(
        df,
        dist_plan.schema.relationships,
        dist_plan.schema.fields,
        rng,
    )

    return df


# ─────────────────────────────────────────────────────────────────────────────
def _generate_field(fd: FieldDistribution, n: int,
                    rng: np.random.Generator, fake: Faker,
                    id_prefix: str):
    """Generate n values for a single field."""

    # ── Sequential ID ────────────────────────────────────────────────────────
    if fd.dist_type == "sequential":
        return [f"{id_prefix}-{i+1:05d}" for i in range(n)]

    # ── Bernoulli boolean ────────────────────────────────────────────────────
    if fd.dist_type == "bernoulli":
        p = fd.params.get("p", 0.5)
        return rng.random(n) < p

    # ── Categorical ──────────────────────────────────────────────────────────
    if fd.dist_type == "categorical":
        cats = fd.params["categories"]
        wts  = fd.params.get("weights")
        if wts:
            wts = np.array(wts, dtype=float)
            wts = wts / wts.sum()   # normalise
        idx = rng.choice(len(cats), size=n, p=wts)
        return [cats[i] for i in idx]

    # ── String / Faker types ─────────────────────────────────────────────────
    if fd.field_type in ("business_name", "person_name", "email",
                          "phone", "url", "city_india", "state_india"):
        return _faker_field(fd, n, rng, fake)

    # ── Numerical: uniform int ───────────────────────────────────────────────
    if fd.field_type == "int" and fd.dist_type == "uniform":
        lo = int(fd.params.get("min", 0))
        hi = int(fd.params.get("max", 100))
        return rng.integers(lo, hi + 1, size=n).tolist()

    # ── Numerical: normal int ────────────────────────────────────────────────
    if fd.field_type == "int" and fd.dist_type == "normal":
        lo  = fd.params.get("min", 0)
        hi  = fd.params.get("max", 100)
        mu  = fd.params.get("mean", (lo + hi) / 2)
        sig = fd.params.get("std",  (hi - lo) / 4)
        arr = rng.normal(mu, sig, size=n)
        return np.clip(arr, lo, hi).round(0).astype(int).tolist()

    # ── Numerical: lognormal int ─────────────────────────────────────────────
    if fd.field_type == "int" and fd.dist_type == "lognormal":
        lo  = fd.params.get("min", 1)
        hi  = fd.params.get("max", 10000)
        mu  = fd.params.get("mean", (lo + hi) / 4)
        sig = fd.params.get("std", mu * 0.8)
        arr = _lognormal_bounded(rng, mu, sig, lo, hi, n)
        return arr.round(0).astype(int).tolist()

    # ── Numerical: normal float ───────────────────────────────────────────────
    if fd.field_type == "float" and fd.dist_type in ("normal", ""):
        lo  = fd.params.get("min", 0.0)
        hi  = fd.params.get("max", 1.0)
        mu  = fd.params.get("mean", (lo + hi) / 2)
        sig = fd.params.get("std",  (hi - lo) / 4)
        dec = int(fd.params.get("decimals", 2))
        arr = rng.normal(mu, sig, size=n)
        return np.clip(arr, lo, hi).round(dec).tolist()

    # ── Numerical: lognormal float ────────────────────────────────────────────
    if fd.field_type == "float" and fd.dist_type == "lognormal":
        lo  = fd.params.get("min", 0.1)
        hi  = fd.params.get("max", 10000.0)
        mu  = fd.params.get("mean", (lo + hi) / 4)
        sig = fd.params.get("std", mu * 0.8)
        dec = int(fd.params.get("decimals", 2))
        arr = _lognormal_bounded(rng, mu, sig, lo, hi, n)
        return arr.round(dec).tolist()

    # ── Fallback ──────────────────────────────────────────────────────────────
    return [None] * n


def _lognormal_bounded(rng, mu, sig, lo, hi, n):
    """Generate lognormal samples bounded to [lo, hi]."""
    # Convert to lognormal params
    sig2 = np.log1p((sig / (mu + 1e-9)) ** 2)
    mu2  = np.log(mu + 1e-9) - sig2 / 2
    arr  = rng.lognormal(mu2, np.sqrt(sig2), size=n)
    return np.clip(arr, lo, hi)


def _faker_field(fd: FieldDistribution, n: int,
                 rng: np.random.Generator, fake: Faker):
    ft = fd.field_type

    if ft == "business_name":
        suffixes = [" Restaurant", " Foods", " Kitchen", " Eatery", " Bistro",
                    " Cafe", " Diner", " Grill", " House", " Point",
                    " Technologies", " Solutions", " Systems", " Labs",
                    " Innovations", " Ventures", " Enterprises", " Services",
                    " Pvt Ltd", " Ltd"]
        names = []
        for _ in range(n):
            base = fake.last_name() + " " + rng.choice(
                ["Family", "Royal", "Classic", "Modern", "Premium", "Star",
                 "Elite", "Grand", "New", "Urban", ""]
            )
            suf  = rng.choice(suffixes)
            names.append((base + suf).strip())
        return names

    if ft == "person_name":
        return [fake.name() for _ in range(n)]

    if ft == "email":
        return [fake.email() for _ in range(n)]

    if ft == "phone":
        return [fake.phone_number() for _ in range(n)]

    if ft == "url":
        return [fake.url() for _ in range(n)]

    if ft == "city_india":
        w = np.array(CITY_WEIGHTS[:len(INDIAN_CITIES)], dtype=float)
        w = w / w.sum()
        idx = rng.choice(len(INDIAN_CITIES), size=n, p=w)
        return [INDIAN_CITIES[i] for i in idx]

    if ft == "state_india":
        # This branch is only hit when there's no city field to derive from
        states = list(CITY_TO_STATE.values())
        idx = rng.choice(len(states), size=n)
        return [states[i] for i in idx]

    return [fake.word() for _ in range(n)]
