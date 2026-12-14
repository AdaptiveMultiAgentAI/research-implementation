"""
requirement_analyzer.py
-----------------------
Stage 1 of the pipeline.
Parses a free-form natural-language dataset requirement into a structured
RequirementSpec dataclass that every downstream stage consumes.

Record count and location are still extracted with fast, deterministic
regex/keyword heuristics (no need for a model for these).

Domain/entity/field design is now handled by Gemini (see pipeline/llm_engine.py)
instead of the old static domain templates. This means Agent 1 is no longer
limited to a fixed set of domains — it can design a schema for literally any
requirement. Free tier, no credit card — see SETUP.md.
"""

import re
import dataclasses
from typing import Optional
from pipeline import llm_engine


@dataclasses.dataclass
class RequirementSpec:
    raw_text: str
    entity: str                # e.g. "Restaurant"
    domain_key: str            # short slug describing the domain (LLM-assigned)
    location: str              # e.g. "India"
    record_count: int          # how many rows to generate
    extra_fields: list         # any explicitly mentioned fields (kept for logging)
    notes: list                # human-readable assumptions logged
    llm_schema: dict           # full schema dict designed by Gemini


def analyze(raw_text: str) -> RequirementSpec:
    # sourcery skip: merge-list-appends-into-extend, use-getitem-for-re-match-groups
    """
    Parse raw_text and return a RequirementSpec.
    """
    text_lower = raw_text.lower()
    notes = []

    # ── 1. Extract record count ──────────────────────────────────────────────
    count_match = re.search(
        r'(\d[\d,]*)\s*(records?|rows?|entries|samples?|examples?|instances?|businesses?|'
        r'companies|restaurants?|customers?|leads?|employees?|hospitals?|items?)',
        text_lower
    )
    if count_match:
        record_count = int(count_match.group(1).replace(',', ''))
    else:
        # fallback: look for any bare number >= 10
        num_match = re.search(r'\b(\d{2,6})\b', text_lower)
        record_count = int(num_match.group(1)) if num_match else 500
        notes.append(f"Record count not explicitly found; defaulting to {record_count}.")

    record_count = max(10, min(record_count, 100_000))   # safety clamp

    # ── 2. Detect location ───────────────────────────────────────────────────
    location_candidates = [
        "India", "Bangalore", "Mumbai", "Delhi", "Chennai", "Hyderabad",
        "Pune", "Kolkata", "Nagpur", "Jaipur", "Ahmedabad", "USA", "UK",
    ]
    location = "India"   # default
    for loc in location_candidates:
        if loc.lower() in text_lower:
            location = loc
            break

    # ── 3. Detect any extra field mentions (kept for the report/log only) ────
    extra_field_hints = [
        "revenue", "salary", "age", "gender", "email", "phone",
        "website", "founded", "founding year", "employees", "rating",
        "review", "score", "delivery", "churn", "conversion",
    ]
    extra_fields = [hint for hint in extra_field_hints if hint in text_lower]

    # ── 4. Design the schema with Gemini (no templates) ──────────────────────
    notes.append("Designing schema with Gemini (no hardcoded templates).")
    llm_schema = llm_engine.design_schema(raw_text, record_count)

    entity = llm_schema.get("entity", "Record")
    domain_key = llm_schema.get("domain_key", "custom")

    # ── 5. Record key assumptions ────────────────────────────────────────────
    notes.append(f"Detected domain   : {domain_key}")
    notes.append(f"Detected entity   : {entity}")
    notes.append(f"Detected location : {location}")
    notes.append(f"Record count      : {record_count}")
    if extra_fields:
        notes.append(f"Extra field hints : {', '.join(extra_fields)}")

    return RequirementSpec(
        raw_text=raw_text,
        entity=entity,
        domain_key=domain_key,
        location=location,
        record_count=record_count,
        extra_fields=extra_fields,
        notes=notes,
        llm_schema=llm_schema,
    )