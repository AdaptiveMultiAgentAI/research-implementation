"""
distribution_planner.py
-----------------------
Stage 3 of the pipeline.
Receives the SchemaSpec and produces a DistributionPlan: a concrete description
of which numpy/scipy distribution to draw each numerical field from and
which categorical weights to apply.

This stage makes the distributional assumptions explicit and transparent
so they can be inspected, modified, and documented in the review paper.
"""

import dataclasses
from typing import List, Dict, Any
from pipeline.schema_planner import SchemaSpec


@dataclasses.dataclass
class FieldDistribution:
    name: str
    field_type: str           # original type tag
    dist_type: str            # "lognormal" | "normal" | "uniform" | "categorical" | ...
    params: Dict[str, Any]    # distribution parameters
    assumption: str           # human-readable explanation


@dataclasses.dataclass
class DistributionPlan:
    field_distributions: List[FieldDistribution]
    schema: SchemaSpec        # pass through
    notes: list


def plan(schema: SchemaSpec) -> DistributionPlan:
    distributions = []
    notes = []

    for field in schema.fields:
        fd = _plan_field(field)
        distributions.append(fd)

    notes.append(f"Distributions planned for {len(distributions)} fields.")
    notes.append("Lognormal used for naturally skewed counts/values (review count, revenue).")
    notes.append("Normal distribution used for age, rating, performance scores.")
    notes.append("Uniform used for years and simple integer ranges.")

    return DistributionPlan(
        field_distributions=distributions,
        schema=schema,
        notes=notes,
    )


# ─────────────────────────────────────────────────────────────────────────────
def _plan_field(field: Dict[str, Any]) -> FieldDistribution:
    ftype = field.get("type", "str")
    name  = field["name"]

    # ID — sequential
    if ftype == "id":
        return FieldDistribution(name=name, field_type=ftype,
            dist_type="sequential", params={},
            assumption="Sequential integer IDs for uniqueness.")

    # Boolean
    if ftype == "boolean":
        p = field.get("true_prob", 0.5)
        return FieldDistribution(name=name, field_type=ftype,
            dist_type="bernoulli", params={"p": p},
            assumption=f"Bernoulli(p={p}): {int(p*100)}% True.")

    # Categorical
    if ftype == "categorical":
        cats = field.get("categories", [])
        wts  = field.get("weights", None)
        return FieldDistribution(name=name, field_type=ftype,
            dist_type="categorical", params={"categories": cats, "weights": wts},
            assumption=f"Categorical with {len(cats)} categories and custom weights.")

    # Integer
    if ftype == "int":
        dist = field.get("distribution", "uniform")
        return FieldDistribution(name=name, field_type=ftype,
            dist_type=dist,
            params={k: field[k] for k in ["min", "max", "mean", "std"]
                    if k in field},
            assumption=_int_assumption(name, dist, field))

    # Float
    if ftype == "float":
        dist = field.get("distribution", "normal")
        return FieldDistribution(name=name, field_type=ftype,
            dist_type=dist,
            params={k: field[k] for k in ["min", "max", "mean", "std", "decimals"]
                    if k in field},
            assumption=_float_assumption(name, dist, field))

    # String / special types — no numeric distribution needed
    return FieldDistribution(name=name, field_type=ftype,
        dist_type="sampled", params={},
        assumption=f"Values sampled from Faker / predefined lists for type '{ftype}'.")


def _int_assumption(name: str, dist: str, field: dict) -> str:
    lo, hi = field.get("min", 0), field.get("max", 100)
    if dist == "lognormal":
        return (f"{name}: lognormal-shaped, clamped [{lo}, {hi}]. "
                f"Reflects natural right-skew (most low, few very high).")
    if dist == "normal":
        mu, sig = field.get("mean", (lo+hi)//2), field.get("std", (hi-lo)//4)
        return f"{name}: normal(mu={mu}, sigma={sig}), clamped [{lo}, {hi}]."
    return f"{name}: uniform integer [{lo}, {hi}]."


def _float_assumption(name: str, dist: str, field: dict) -> str:
    lo, hi = field.get("min", 0.0), field.get("max", 1.0)
    dec = field.get("decimals", 2)
    if dist == "lognormal":
        return (f"{name}: lognormal-shaped, clamped [{lo}, {hi}], "
                f"rounded {dec} decimals. Right-skewed distribution.")
    mu  = field.get("mean", (lo+hi)/2)
    sig = field.get("std", (hi-lo)/4)
    return (f"{name}: normal(mu={mu}, sigma={sig}), "
            f"clamped [{lo}, {hi}], rounded {dec} decimals.")
