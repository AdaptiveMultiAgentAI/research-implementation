"""
persona_loader.py
-----------------
Stage 2: Manages the persona panel (benchmark personas, custom definitions, or synthetic CSV profiles).
"""

import json
from typing import Dict, Any, List, Optional
from config.personas import BENCHMARK_PERSONAS


def load_personas(
    selected_keys: Optional[List[str]] = None,
    custom_persona_prompt: Optional[str] = None,
    client=None,
    model_name: str = "gemini-3.6-flash",
) -> List[Dict[str, Any]]:
    """
    Returns an ordered list of persona specifications to simulate against.
    """
    personas: List[Dict[str, Any]] = []

    if selected_keys:
        for key in selected_keys:
            key_clean = key.strip().lower()
            if key_clean in BENCHMARK_PERSONAS:
                personas.append(BENCHMARK_PERSONAS[key_clean])
            elif key_clean == "all":
                return list(BENCHMARK_PERSONAS.values())
            else:
                print(f"         [WARN] Unknown persona key '{key_clean}'. Available: {list(BENCHMARK_PERSONAS.keys())}")
    else:
        # Default panel: 3 diverse archetypes
        default_keys = ["gen_z_student", "working_mother_tier2", "tech_executive"]
        personas = [BENCHMARK_PERSONAS[k] for k in default_keys]

    # Generate custom persona on the fly if requested
    if custom_persona_prompt and client:
        custom_p = _generate_custom_persona(custom_persona_prompt, client, model_name)
        if custom_p:
            personas.append(custom_p)

    return personas


def _generate_custom_persona(description: str, client, model_name: str) -> Optional[Dict[str, Any]]:
    """Generates a structured persona from a free-text description using Gemini."""
    prompt = f"""Create a detailed consumer persona profile based on this description:
"{description}"

Output ONLY a JSON object matching this schema:
{{
  "id": "PER-CUSTOM",
  "name": "<Realistic Name>",
  "archetype": "<Short Archetype Title>",
  "demographics": {{
    "age": <int>,
    "gender": "<Gender>",
    "location": "<City & Tier>",
    "occupation": "<Job>",
    "monthly_income_inr": <int>,
    "disposable_income": "<Very Low | Low | Moderate | High>",
    "education": "<Level>"
  }},
  "psychographics": {{
    "core_values": ["<Val 1>", "<Val 2>", "<Val 3>"],
    "spending_mindset": "<Mindset summary>",
    "tech_savviness": "<Low | Moderate | High | Expert>",
    "communication_preference": "<Tone and language preference>",
    "skepticism_triggers": ["<Trigger 1>", "<Trigger 2>"],
    "trust_triggers": ["<Trigger 1>", "<Trigger 2>"]
  }}
}}
"""
    try:
        from google.genai import types
        response = client.models.generate_content(
            model=model_name,
            contents=prompt,
            config=types.GenerateContentConfig(
                temperature=0.4,
                response_mime_type="application/json",
            ),
        )
        import re
        text = response.text.strip()
        text = re.sub(r"^```(?:json)?", "", text).strip()
        text = re.sub(r"```$", "", text).strip()
        return json.loads(text)
    except Exception as e:
        print(f"         [WARN] Custom persona generation failed: {e}")
        return None
