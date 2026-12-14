"""
app.py
======
Flask Web Server for Agent 3 — Consumer Persona Simulation Agent
----------------------------------------------------------------
Serves the web UI and exposes the pipeline as an API.

Run locally:
    python app.py

Then open: http://localhost:5000
"""

import os
import sys
import json
import time
import io

from flask import Flask, render_template, request, jsonify, send_from_directory

# ── Make sure the agent3 package root is on the import path ─────────────────
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)

from dotenv import load_dotenv
load_dotenv(os.path.join(ROOT, ".env"))

from pipeline import asset_analyzer, persona_loader, simulator, evaluator, synthesizer
from config.personas import BENCHMARK_PERSONAS

app = Flask(__name__, template_folder="templates", static_folder="static")


# ── Helpers ──────────────────────────────────────────────────────────────────

def _get_client():
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        return None, "gemini-3.1-flash-lite"
    try:
        from google import genai
        client = genai.Client(api_key=api_key)
        model_name = os.environ.get("GEMINI_MODEL", "gemini-3.1-flash-lite")
        return client, model_name
    except Exception:
        return None, "gemini-3.1-flash-lite"


# ── Routes ───────────────────────────────────────────────────────────────────

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/personas", methods=["GET"])
def get_personas():
    """Return available benchmark personas for display in the UI."""
    panel = []
    for key, p in BENCHMARK_PERSONAS.items():
        demo = p.get("demographics", {})
        panel.append({
            "key": key,
            "name": p.get("name"),
            "archetype": p.get("archetype"),
            "age": demo.get("age"),
            "location": demo.get("location"),
            "disposable_income": demo.get("disposable_income"),
        })
    return jsonify({"personas": panel})


@app.route("/api/simulate", methods=["POST"])
def simulate():
    """
    Run the full 5-stage persona simulation pipeline.
    Expected JSON body:
    {
        "asset": "Your ad copy here...",
        "persona_keys": ["gen_z_student", "tech_executive"],  // or ["all"]
        "custom_persona": ""   // optional free-text
    }
    """
    body = request.get_json(force=True, silent=True) or {}
    asset_text = (body.get("asset") or "").strip()
    persona_keys = body.get("persona_keys") or []
    custom_persona_prompt = (body.get("custom_persona") or "").strip() or None

    if not asset_text:
        return jsonify({"error": "No marketing asset provided."}), 400

    t_start = time.time()
    client, model_name = _get_client()

    try:
        # Stage 1: Analyze Asset
        asset_analysis = asset_analyzer.analyze_asset(asset_text, client, model_name)

        # Stage 2: Load Personas
        selected_keys = None
        if persona_keys:
            selected_keys = [k.strip() for k in persona_keys if k.strip()]

        personas = persona_loader.load_personas(
            selected_keys=selected_keys,
            custom_persona_prompt=custom_persona_prompt,
            client=client,
            model_name=model_name,
        )

        # Stage 3: Cognitive Simulation
        simulation_results = []
        for persona in personas:
            result = simulator.simulate_persona_reaction(
                persona, asset_analysis, client, model_name
            )
            simulation_results.append(result)

        # Stage 4: Evaluate Panel
        evaluation = evaluator.evaluate_panel(simulation_results)

        # Stage 5: Synthesize
        synthesis = synthesizer.synthesize_findings(
            asset_analysis, simulation_results, client, model_name
        )

        # Build the response payload
        stats = evaluation.get("summary_stats", {})
        df = evaluation.get("comparison_dataframe")
        matrix = df.to_dict(orient="records") if df is not None else []

        return jsonify({
            "ok": True,
            "elapsed_s": round(time.time() - t_start, 2),
            "asset_analysis": asset_analysis,
            "summary": stats,
            "persona_results": simulation_results,
            "matrix": matrix,
            "synthesis": synthesis,
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500


# ── Dev server ────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    print("\n  Agent 3 — Consumer Persona Simulation Web UI")
    print("  Open http://localhost:5000 in your browser\n")
    app.run(debug=True, port=5000, host="0.0.0.0")
