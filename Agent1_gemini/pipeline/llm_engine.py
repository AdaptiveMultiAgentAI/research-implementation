# sourcery skip: use-contextlib-suppress
"""
llm_engine.py
-------------
Gemini-backed LLM engine — replaces the old static domain templates.

Given a raw natural-language requirement, this module asks Google's
Gemini API (free tier — https://aistudio.google.com, no credit card)
to design a complete dataset schema: entity name, domain label,
ID prefix, field list, and inter-field relationships.

Setup (one-time):
    1. Get a free API key at https://aistudio.google.com/apikey
    2. Put it in a file named ".env" in the project root (next to main.py):
           GEMINI_API_KEY=your-key-here
    3. pip install -r requirements.txt

See SETUP.md for the full walkthrough.

The JSON contract below intentionally mirrors the exact field/relationship
vocabulary that pipeline/distribution_planner.py, pipeline/generator.py and
pipeline/relationship_engine.py already understand, so nothing downstream
of schema_planner.py needs to change.
"""

import os
import re
import json

try:
    from dotenv import load_dotenv
    # Looks for a ".env" file starting in the current working directory and
    # walking upward — so this works whether main.py is run from the
    # project root or from inside a subfolder.
    load_dotenv()
except ImportError:
    # python-dotenv not installed — fall back to whatever's already in the
    # real environment (e.g. if the user set GEMINI_API_KEY the old way).
    pass

API_KEY = os.environ.get("GEMINI_API_KEY")

# Free-tier model. Swap to "gemini-2.5-flash" if you want a stronger model
# and don't mind a lower free-tier request quota.
MODEL_NAME = os.environ.get("GEMINI_MODEL", "gemini-3.6-flash")

_client = None  # lazily-created singleton — one client per run


def _get_client():
    """Create the Gemini client on first use (via google-genai)."""
    global _client
    if _client is not None:
        return _client

    try:
        from google import genai
    except ImportError as exc:
        raise ImportError(
            "google-genai is not installed. Run:\n"
            "    pip install google-genai\n"
        ) from exc

    if not API_KEY:
        raise EnvironmentError(
            "GEMINI_API_KEY is not set.\n"
            "1. Get a free key at https://aistudio.google.com/apikey\n"
            "2. Create a file named \".env\" in the project root (next to "
            "main.py) containing:\n"
            "       GEMINI_API_KEY=your-key-here\n"
            "3. Make sure python-dotenv is installed: "
            "pip install -r requirements.txt\n"
            "See SETUP.md for details."
        )

    _client = genai.Client(api_key=API_KEY)
    return _client


# ── The exact type vocabulary the rest of the pipeline understands ──────────
ALLOWED_TYPES = [
    "id", "int", "float", "boolean", "categorical",
    "business_name", "person_name", "email", "phone", "url",
    "city_india", "state_india",
]

ALLOWED_RELATIONSHIP_TYPES = [
    "positive_scale", "inverse_year_scale", "category_multiplier", "threshold_flag",
]

SYSTEM_PROMPT = f"""You are a dataset schema designer.
Given a plain-English description of a dataset, output ONLY a single valid
JSON object (no prose, no markdown code fences, nothing before or after it)
describing a realistic schema for that dataset.

JSON shape required:
{{
  "entity": "<singular readable name for one row, e.g. 'Laptop Listing'>",
  "domain_key": "<short_snake_case_slug, e.g. 'laptop_listing'>",
  "id_prefix": "<3-5 uppercase letters, e.g. 'LAP'>",
  "fields": [ {{ "name": "...", "type": "...", ... }}, ... ],
  "relationships": [ {{ "field": "...", "depends_on": "...", "type": "...", ... }}, ... ]
}}

Rules for "fields":
- The FIRST field must have type "id" and be named "<something>_id".
- Only use these types: {", ".join(ALLOWED_TYPES)}.
- type "int" or "float": include "min" and "max". Optionally include
  "distribution" ("normal", "lognormal", or "uniform") with matching
  "mean" and "std". Use "lognormal" for naturally skewed values
  (money, counts, quantities). Use "normal" for bounded human-scale
  values (ages, ratings, scores). For "float" also include "decimals" (0-2).
- type "boolean": include "true_prob" (a number between 0 and 1).
- type "categorical": include "categories" (a list of realistic string
  options) and "weights" (a list of positive numbers, same length as
  categories, roughly summing to 1).
- type "business_name", "person_name", "email", "phone", "url": use these
  ONLY when the entity is literally a business or a person; no extra keys.
- type "city_india" / "state_india": use only when the dataset is
  explicitly about India; do not use for other locations.
- Design 8 to 14 relevant fields total for the requested entity.

Rules for "relationships" (add 1 to 4 where real-world correlation exists):
- "positive_scale": target increases with depends_on. Needs "factor" (small
  positive number, e.g. 0.5-30 depending on scale).
- "inverse_year_scale": target grows the older depends_on (a founding/year
  field) is. Needs "base_year" (int, e.g. 2024) and "factor" (small number).
- "category_multiplier": target is multiplied based on a categorical
  depends_on field. Needs "mapping" (a dict from each category value to a
  multiplier number).
- "threshold_flag": a boolean/target field's probability changes based on
  depends_on crossing a threshold. Needs "threshold" (number) and
  "flip" (true/false).
- Every "field" and "depends_on" in relationships MUST exactly match a
  field "name" already defined in "fields".

Output ONLY the JSON object. No explanation, no markdown fences.
"""


def design_schema(raw_text: str, record_count: int) -> dict:
    """
    Ask Gemini to design a full schema for the given requirement.
    Returns a parsed + validated dict matching the JSON contract above.
    """
    client = _get_client()
    user_prompt = (
        f'Dataset requirement: "{raw_text}"\n'
        f"This dataset will contain {record_count} rows.\n\n"
        f"Return the JSON schema now."
    )
    return _ask_for_valid_json(client, user_prompt)


def _call_gemini(client, contents: str) -> str:
    """Single call to the Gemini API, returns raw text reply."""
    from google.genai import types

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=contents,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT,
            temperature=0.6,
            max_output_tokens=2000,
            response_mime_type="application/json",
        ),
    )
    return response.text


def _ask_for_valid_json(client, user_prompt: str, retries: int = 2) -> dict:
    # sourcery skip: for-index-underscore
    last_err = "unknown error"
    prompt = user_prompt

    for attempt in range(retries + 1):
        try:
            raw_reply = _call_gemini(client, prompt)
        except Exception as exc:
            # Hard API/auth/network error — surface it right away with a
            # clear diagnostic rather than silently retrying or falling back.
            raise RuntimeError(
                f"Gemini API call failed: {exc}\n"
                f"Check that GEMINI_API_KEY is valid and you still have "
                f"free-tier quota left today at https://aistudio.google.com"
            ) from exc

        parsed = _extract_json(raw_reply)
        if parsed is not None:
            ok, err = _validate_and_fill_defaults(parsed)
            if ok:
                return parsed
            last_err = err
        else:
            last_err = "response did not contain a parseable JSON object"

        # Feed the mistake back to the model and ask it to correct itself.
        prompt = (
            f"{user_prompt}\n\n"
            f"Your previous reply was invalid: {last_err}. "
            f"Return ONLY the corrected JSON object, nothing else."
        )

    raise ValueError(
        f"Gemini failed to produce a valid schema after "
        f"{retries + 1} attempts. Last error: {last_err}"
    )


def _extract_json(text: str):
    """Pull the first {...} JSON object out of the model's raw text reply."""
    if not text:
        return None
    text = text.strip()
    text = re.sub(r"^```(?:json)?", "", text).strip()
    text = re.sub(r"```$", "", text).strip()
    start = text.find("{")
    end = text.rfind("}")
    if start == -1 or end == -1 or end <= start:
        return None
    try:
        return json.loads(text[start:end + 1])
    except json.JSONDecodeError:
        return None


NUMERIC_TYPES = {"int", "float"}


def _validate_and_fill_defaults(schema: dict):
    """Check the schema is usable by the rest of the pipeline; fill safe defaults."""
    if "fields" not in schema or not isinstance(schema["fields"], list) or not schema["fields"]:
        return False, "missing or empty 'fields' list"

    field_types = {}
    for f in schema["fields"]:
        if not isinstance(f, dict) or "name" not in f or "type" not in f:
            return False, f"each field needs a 'name' and 'type': {f}"
        if f["type"] not in ALLOWED_TYPES:
            return False, f"field '{f.get('name')}' has invalid type '{f['type']}'"
        if f["type"] == "categorical":
            cats = f.get("categories")
            wts = f.get("weights")
            if not cats:
                return False, f"categorical field '{f['name']}' is missing 'categories'"
            if wts and len(wts) != len(cats):
                return False, f"field '{f['name']}': weights length must match categories length"
        field_types[f["name"]] = f["type"]

    # ── Filter out relationships that reference fields with incompatible
    #    types instead of failing the whole schema. relationship_engine.py
    #    does real arithmetic (e.g. df[col].astype(float)) on the target and
    #    depends_on fields for most relationship types, so pointing one of
    #    those at a text field (a name, an email, a business name...) would
    #    crash generation with something like:
    #        "could not convert string to float: 'John'"
    #    We drop any relationship that doesn't type-check rather than
    #    rejecting the whole schema — one bad relationship shouldn't sink an
    #    otherwise good dataset design.
    clean_relationships = []
    for rel in schema.get("relationships", []):
        rel_type   = rel.get("type")
        target     = rel.get("field")
        depends_on = rel.get("depends_on")

        if rel_type not in ALLOWED_RELATIONSHIP_TYPES:
            continue
        if target not in field_types or depends_on not in field_types:
            continue

        target_type = field_types[target]
        dep_type    = field_types[depends_on]

        if rel_type in ("positive_scale", "inverse_year_scale"):
            ok = target_type in NUMERIC_TYPES and dep_type in NUMERIC_TYPES
        elif rel_type == "category_multiplier":
            ok = target_type in NUMERIC_TYPES and dep_type == "categorical"
        elif rel_type == "threshold_flag":
            ok = dep_type in NUMERIC_TYPES or dep_type == "boolean"
        else:
            ok = False

        if ok:
            clean_relationships.append(rel)

    schema["relationships"] = clean_relationships

    schema.setdefault("entity", "Record")
    schema.setdefault("domain_key", "custom")
    schema.setdefault("id_prefix", "REC")

    if schema["fields"][0].get("type") != "id":
        schema["fields"].insert(0, {"name": "record_id", "type": "id"})

    return True, None
