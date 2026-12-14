"""
evaluator.py
------------
Stage 4: Quantitative evaluation and comparative matrix calculation across the persona panel.
"""

from typing import Dict, Any, List
import pandas as pd


def evaluate_panel(simulation_results: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Computes summary metrics and builds a comparative DataFrame across simulated personas.
    """
    rows = []
    total_resonance = 0
    total_intent = 0
    total_credibility = 0
    total_clarity = 0

    best_persona = None
    highest_intent = -1
    toughest_persona = None
    lowest_intent = 101

    for res in simulation_results:
        scores = res.get("quantitative_scores", {})
        res_score = scores.get("resonance_score", 5)
        intent_pct = scores.get("purchase_intent_pct", 50)
        cred_score = scores.get("credibility_trust_score", 5)
        clarity_score = scores.get("clarity_score", 5)
        friction = scores.get("price_sensitivity_friction", "Moderate")

        total_resonance += res_score
        total_intent += intent_pct
        total_credibility += cred_score
        total_clarity += clarity_score

        if intent_pct > highest_intent:
            highest_intent = intent_pct
            best_persona = res.get("persona_name")

        if intent_pct < lowest_intent:
            lowest_intent = intent_pct
            toughest_persona = res.get("persona_name")

        # Top attraction & top friction
        attractions = res.get("attraction_points", ["N/A"])
        frictions = res.get("friction_points", ["N/A"])

        rows.append({
            "Persona": res.get("persona_name"),
            "Archetype": res.get("archetype", "Consumer"),
            "Gut Reaction": res.get("gut_reaction"),
            "Resonance (1-10)": res_score,
            "Purchase Intent (%)": f"{intent_pct}%",
            "Price Friction": friction,
            "Trust Score (1-10)": cred_score,
            "Primary Attraction": attractions[0] if attractions else "None",
            "Primary Blocker": frictions[0] if frictions else "None",
        })

    n = max(1, len(simulation_results))
    summary_stats = {
        "panel_size": n,
        "avg_resonance_score": round(total_resonance / n, 2),
        "avg_purchase_intent_pct": round(total_intent / n, 1),
        "avg_credibility_score": round(total_credibility / n, 2),
        "avg_clarity_score": round(total_clarity / n, 2),
        "most_receptive_demographic": best_persona,
        "highest_intent_pct": highest_intent,
        "most_resistant_demographic": toughest_persona,
        "lowest_intent_pct": lowest_intent,
    }

    df_matrix = pd.DataFrame(rows)

    return {
        "summary_stats": summary_stats,
        "comparison_dataframe": df_matrix,
        "raw_results": simulation_results,
    }
