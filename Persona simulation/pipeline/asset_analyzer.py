"""
asset_analyzer.py
-----------------
Stage 1: Deconstructs the raw marketing asset into structured components.
"""

import json
import re
from typing import Dict, Any
from config.prompts import ASSET_ANALYZER_SYSTEM_PROMPT


def analyze_asset(asset_text: str, client, model_name: str) -> Dict[str, Any]:
    """
    Parses and deconstructs a marketing asset using Gemini.
    Falls back to regex heuristics if API call fails.
    """
    if not client:
        return _fallback_analysis(asset_text)

    prompt = f'Marketing Asset to analyze:\n"""\n{asset_text.strip()}\n"""\n\nProvide the structured analysis in JSON.'
    
    try:
        from google.genai import types
        response = client.models.generate_content(
            model=model_name,
            contents=prompt,
            config=types.GenerateContentConfig(
                system_instruction=ASSET_ANALYZER_SYSTEM_PROMPT,
                temperature=0.3,
                max_output_tokens=1000,
                response_mime_type="application/json",
            ),
        )
        data = _extract_json(response.text)
        if data and isinstance(data, dict) and "core_product" in data:
            data["raw_asset"] = asset_text
            return data
    except Exception as e:
        print(f"         [WARN] Asset analysis API warning: {e}. Using deterministic parser.")

    return _fallback_analysis(asset_text)


def _extract_json(text: str) -> Any:
    if not text:
        return None
    text = text.strip()
    text = re.sub(r"^```(?:json)?", "", text).strip()
    text = re.sub(r"```$", "", text).strip()
    start = text.find("{")
    end = text.rfind("}")
    if start != -1 and end != -1 and end > start:
        try:
            return json.loads(text[start:end + 1])
        except Exception:
            return None
    return None


def _fallback_analysis(asset_text: str) -> Dict[str, Any]:
    """Deterministic heuristic extraction if offline or API unavailable."""
    text_lower = asset_text.lower()
    
    # Extract price
    price_match = re.search(r'(?:₹|rs\.?|inr|\$)\s*([\d,]+(?:\.\d+)?)', text_lower)
    price_found = price_match.group(0).upper() if price_match else "None explicitly stated"

    # Detect asset type
    if len(asset_text) < 120 and ("!" in asset_text or "?" in asset_text):
        asset_type = "Product Tagline / Slogan"
    elif "subject:" in text_lower or "dear" in text_lower:
        asset_type = "Email Campaign"
    elif any(cta in text_lower for cta in ["sign up", "download", "buy now", "click here", "book", "order"]):
        asset_type = "Direct-Response Ad Copy"
    else:
        asset_type = "Product Value Proposition"

    return {
        "raw_asset": asset_text,
        "asset_type": asset_type,
        "core_product": "Identified from context: " + asset_text[:60] + "...",
        "stated_value_proposition": asset_text.split(".")[0] if "." in asset_text else asset_text,
        "price_point_identified": price_found,
        "target_market_intent": "General Indian Consumer Market",
        "tone_and_style": "Persuasive / Commercial",
        "primary_call_to_action": "Inquire / Learn More",
        "key_claims_made": [asset_text[:80]],
    }
