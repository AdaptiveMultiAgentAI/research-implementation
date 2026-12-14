"""
simulator.py
------------
Stage 3: Executes cognitive simulation of consumer persona reactions using Gemini LLM.
"""

import json
import re
import time
from typing import Dict, Any, List, Optional
from config.prompts import PERSONA_SIMULATION_SYSTEM_PROMPT


def simulate_persona_reaction(
    persona: Dict[str, Any],
    asset_analysis: Dict[str, Any],
    client,
    model_name: str = "gemini-3.6-flash",
) -> Dict[str, Any]:
    """
    Role-plays as the given persona reacting to the marketing asset.
    Returns structured evaluation containing inner monologue, reactions, and scores.
    """
    persona_context = json.dumps(persona, indent=2)
    asset_context = json.dumps(asset_analysis, indent=2)

    user_prompt = f"""Target Consumer Persona Profile:
{persona_context}

Marketing Asset Being Evaluated:
Raw Content: "{asset_analysis.get('raw_asset', '')}"
Asset Analysis Details:
{asset_context}

Role-play as {persona.get('name', 'this persona')} encountering this ad. 
Produce your honest, authentic consumer reaction in the requested JSON format."""

    if not client:
        return _mock_simulation_fallback(persona, asset_analysis)

    candidate_models = [model_name]
    if "gemini-3.1-flash-lite" not in candidate_models:
        candidate_models.append("gemini-3.1-flash-lite")
    if "gemini-3.5-flash-lite" not in candidate_models:
        candidate_models.append("gemini-3.5-flash-lite")

    from google.genai import types
    for m in candidate_models:
        try:
            response = client.models.generate_content(
                model=m,
                contents=user_prompt,
                config=types.GenerateContentConfig(
                    system_instruction=PERSONA_SIMULATION_SYSTEM_PROMPT,
                    temperature=0.6,
                    max_output_tokens=1500,
                    response_mime_type="application/json",
                ),
            )
            data = _extract_json(response.text)
            if data and isinstance(data, dict):
                data["persona_id"] = persona.get("id", "PER-UNKNOWN")
                data["persona_name"] = persona.get("name", "Unknown")
                data["archetype"] = persona.get("archetype", "Consumer")
                return data
        except Exception as e:
            time.sleep(0.5)
            continue

    print(f"         [WARN] API error for persona {persona.get('name')}. Using fallback simulation.")
    return _mock_simulation_fallback(persona, asset_analysis)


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


def _mock_simulation_fallback(persona: Dict[str, Any], asset_analysis: Dict[str, Any]) -> Dict[str, Any]:
    """Provides a realistic fallback simulation if offline or quota reached."""
    name = persona.get("name", "Consumer")
    archetype = persona.get("archetype", "Target Market")
    disposable = persona.get("demographics", {}).get("disposable_income", "Moderate")

    is_low_budget = disposable in ["Very Low", "Low"]
    resonance = 4 if is_low_budget else 8
    intent = 25 if is_low_budget else 70
    friction = "High" if is_low_budget else "Low"

    return {
        "persona_id": persona.get("id", "PER-000"),
        "persona_name": name,
        "archetype": archetype,
        "inner_monologue": f"As {name}, I noticed this right away. It looks intriguing, but with my current budget, I have to be extremely disciplined before spending on this.",
        "gut_reaction": "Skeptical" if is_low_budget else "Excited",
        "quantitative_scores": {
            "resonance_score": resonance,
            "purchase_intent_pct": intent,
            "price_sensitivity_friction": friction,
            "credibility_trust_score": 6,
            "clarity_score": 8,
        },
        "attraction_points": [
            "Clear headline and modern product presentation."
        ],
        "friction_points": [
            "Need proof of long-term reliability and clearer return policy."
        ],
        "unanswered_questions": [
            "What happens if the product breaks or doesn't deliver on its promise?"
        ],
        "willingness_to_recommend": "Only if verified by real peers I trust.",
        "what_would_make_you_buy": "A limited trial period, discount, or clear warranty.",
    }
