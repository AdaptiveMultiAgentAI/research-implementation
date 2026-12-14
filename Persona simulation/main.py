"""
main.py
=======
AGENT 3 — Consumer Persona Simulation Agent
-------------------------------------------
Part of: Multi-Agent AI System for Marketing Analysis,
         Synthetic Data Generation, and Lead Generation

Institution : Priyadarshini College of Engineering, Nagpur
Department  : Artificial Intelligence and Data Science
Project Year: 2025–2026

Usage:
  python main.py
  python main.py --asset "Smart AI-Powered Fitness Ring: Tracks sleep, HRV and recovery for ₹7,999"
  python main.py --personas all
  python main.py --personas gen_z_student,tech_executive
  python main.py --custom-persona "A 30-year-old gym trainer in Pune who wants reliable protein supplements"
  python main.py --output ./my_reports
"""

import sys
import os
import time
import argparse
import io

# Force UTF-8 encoding on Windows to prevent console crashes with special characters
if sys.stdout.encoding and sys.stdout.encoding.lower() != 'utf-8':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
if sys.stderr.encoding and sys.stderr.encoding.lower() != 'utf-8':
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')

# Pipeline imports
from pipeline import asset_analyzer
from pipeline import persona_loader
from pipeline import simulator
from pipeline import evaluator
from pipeline import synthesizer
from pipeline import reporter
from config.personas import BENCHMARK_PERSONAS

DEFAULT_MARKETING_ASSET = (
    "AI Smart Lunchbox: Keeps your home-cooked meal warm and fresh all day with "
    "smart app temperature control, stainless-steel food-grade container, and 8-hour battery life. "
    "Special launch price: ₹4,999 with 1-year warranty! Order now on SmartEats.in"
)


def get_gemini_client():
    """Initializes Google GenAI client from .env or system environment."""
    try:
        from dotenv import load_dotenv
        load_dotenv()
    except ImportError:
        pass

    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        reporter.warn("GEMINI_API_KEY not found in environment or .env file.")
        reporter.info("Running in fallback simulation mode (offline mock).")
        return None, "fallback"

    try:
        from google import genai
        client = genai.Client(api_key=api_key)
        model_name = os.environ.get("GEMINI_MODEL", "gemini-3.6-flash")
        return client, model_name
    except Exception as e:
        reporter.warn(f"Could not initialize Gemini client: {e}")
        return None, "fallback"


def run_agent3_pipeline(
    asset_text: str,
    selected_personas: list,
    custom_persona_prompt: str,
    output_dir: str,
):
    TOTAL_STAGES = 5
    t_start = time.time()
    reporter.print_banner()

    reporter.info(f"Target Marketing Asset:\n         \"{asset_text.strip()}\"\n")

    # Initialize client
    client, model_name = get_gemini_client()
    if client:
        reporter.ok(f"Gemini AI Engine active (Model: {model_name})")
    else:
        reporter.warn("Running in Offline Heuristic Simulation Mode")
    print()

    # ─────────────────────────────────────────────────────────────────────────
    # STAGE 1 — Marketing Asset Analysis
    # ─────────────────────────────────────────────────────────────────────────
    reporter.stage_header(1, TOTAL_STAGES, "Marketing Asset Deconstruction")
    t0 = time.time()
    asset_analysis = asset_analyzer.analyze_asset(asset_text, client, model_name)
    reporter.ok(f"Asset Type        : {asset_analysis.get('asset_type')}")
    reporter.ok(f"Identified Price  : {asset_analysis.get('price_point_identified')}")
    reporter.ok(f"Tone & Style      : {asset_analysis.get('tone_and_style')}")
    reporter.ok(f"Target Intent     : {asset_analysis.get('target_market_intent')}")
    reporter.info(f"Analysis completed in {time.time() - t0:.2f}s")
    print()

    # ─────────────────────────────────────────────────────────────────────────
    # STAGE 2 — Persona Panel Configuration
    # ─────────────────────────────────────────────────────────────────────────
    reporter.stage_header(2, TOTAL_STAGES, "Consumer Persona Panel Selection")
    personas = persona_loader.load_personas(
        selected_keys=selected_personas,
        custom_persona_prompt=custom_persona_prompt,
        client=client,
        model_name=model_name,
    )
    reporter.ok(f"Total Personas Loaded: {len(personas)}")
    for p in personas:
        demo = p.get("demographics", {})
        reporter.info(f"  · {p.get('name')} ({p.get('archetype')}) — Age: {demo.get('age')}, City: {demo.get('location')}, Budget: {demo.get('disposable_income')}")
    print()

    # ─────────────────────────────────────────────────────────────────────────
    # STAGE 3 — Cognitive Roleplay Simulation
    # ─────────────────────────────────────────────────────────────────────────
    reporter.stage_header(3, TOTAL_STAGES, "Cognitive Persona Simulation (LLM Roleplay)")
    reporter.info("Simulating authentic consumer reactions, inner monologues, and objections...")
    simulation_results = []
    
    for idx, p in enumerate(personas, 1):
        p_name = p.get("name")
        reporter.info(f"  [{idx}/{len(personas)}] Simulating persona: {p_name} ...")
        t_sim = time.time()
        result = simulator.simulate_persona_reaction(p, asset_analysis, client, model_name)
        simulation_results.append(result)
        gut = result.get("gut_reaction", "Neutral")
        score = result.get("quantitative_scores", {}).get("resonance_score", "-")
        intent = result.get("quantitative_scores", {}).get("purchase_intent_pct", "-")
        reporter.ok(f"        -> Gut: {gut} | Resonance: {score}/10 | Intent: {intent}% ({time.time() - t_sim:.2f}s)")
    print()

    # ─────────────────────────────────────────────────────────────────────────
    # STAGE 4 — Quantitative Panel Evaluation
    # ─────────────────────────────────────────────────────────────────────────
    reporter.stage_header(4, TOTAL_STAGES, "Quantitative Panel Evaluation & Scoring")
    evaluation = evaluator.evaluate_panel(simulation_results)
    stats = evaluation.get("summary_stats", {})
    reporter.ok(f"Average Resonance : {stats.get('avg_resonance_score')} / 10")
    reporter.ok(f"Avg Purchase Intent: {stats.get('avg_purchase_intent_pct')}%")
    reporter.ok(f"Most Receptive    : {stats.get('most_receptive_demographic')}")
    reporter.ok(f"Most Resistant    : {stats.get('most_resistant_demographic')}")
    print()

    # ─────────────────────────────────────────────────────────────────────────
    # STAGE 5 — Strategic Cross-Persona Synthesis & Optimization
    # ─────────────────────────────────────────────────────────────────────────
    reporter.stage_header(5, TOTAL_STAGES, "Strategic Synthesis & Copy Optimization")
    synthesis = synthesizer.synthesize_findings(asset_analysis, simulation_results, client, model_name)
    reporter.ok(f"Campaign Verdict  : {synthesis.get('overall_campaign_viability', 'Analyzed')}")
    reporter.ok(f"Tailored Rewrites : {len(synthesis.get('tailored_ad_copy_rewrites', []))} demographic variations created")
    
    # Export all files
    exported = reporter.export_results(asset_analysis, evaluation, synthesis, output_dir)
    reporter.ok(f"JSON Full Report  -> {exported['json']}")
    reporter.ok(f"Comparative CSV   -> {exported['csv']}")
    reporter.ok(f"Executive Markdown-> {exported['markdown']}")
    print()

    # Display clean formatted summary in console
    reporter.display_simulation_summary(evaluation, synthesis)

    total_time = time.time() - t_start
    print("=" * 70)
    print(f"  SIMULATION COMPLETED in {total_time:.2f}s | Output: {output_dir}")
    print("=" * 70)
    print()


def main():
    parser = argparse.ArgumentParser(
        description="Agent 3 — Consumer Persona Simulation Agent for Marketing Analysis"
    )
    parser.add_argument(
        "--asset", "-a",
        type=str,
        default=None,
        help="The marketing asset text (ad copy, product tagline, pitch) to evaluate"
    )
    parser.add_argument(
        "--personas", "-p",
        type=str,
        default=None,
        help="Comma-separated list of persona keys (e.g. 'gen_z_student,tech_executive') or 'all'"
    )
    parser.add_argument(
        "--custom-persona", "-c",
        type=str,
        default=None,
        help="Free-text description to generate a custom persona dynamically"
    )
    parser.add_argument(
        "--output", "-o",
        type=str,
        default=os.path.join(os.path.dirname(__file__), "output"),
        help="Directory to save output reports and matrices"
    )

    args = parser.parse_args()

    # Interactive input if no asset provided
    asset_text = args.asset
    if not asset_text:
        print()
        print("Enter marketing asset (ad copy / tagline / pitch), or press Enter for default:")
        try:
            user_input = input("> ").strip()
            asset_text = user_input if user_input else DEFAULT_MARKETING_ASSET
        except EOFError:
            asset_text = DEFAULT_MARKETING_ASSET

    personas_list = None
    if args.personas:
        personas_list = [k.strip() for k in args.personas.split(",")]

    run_agent3_pipeline(
        asset_text=asset_text,
        selected_personas=personas_list,
        custom_persona_prompt=args.custom_persona,
        output_dir=args.output,
    )


if __name__ == "__main__":
    main()
