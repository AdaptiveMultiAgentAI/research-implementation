"""
reporter.py
-----------
Formatted terminal reports, colorized stage progress, and output file exporters (JSON, CSV, Markdown).
"""

import os
import json
from typing import Dict, Any, List
from tabulate import tabulate

try:
    from colorama import Fore, Style, init as colorama_init
    colorama_init(autoreset=True)
    GREEN = Fore.GREEN
    CYAN = Fore.CYAN
    YELLOW = Fore.YELLOW
    MAGENTA = Fore.MAGENTA
    RED = Fore.RED
    BOLD = Style.BRIGHT
    RESET = Style.RESET_ALL
except ImportError:
    GREEN = CYAN = YELLOW = MAGENTA = RED = BOLD = RESET = ""


def print_banner():
    print()
    print(BOLD + CYAN + "=" * 70)
    print("        CONSUMER PERSONA SIMULATION AGENT (AGENT 3)")
    print("          Multi-Agent AI System for Marketing Analysis")
    print("         Priyadarshini College of Engineering, Nagpur")
    print("=" * 70 + RESET)
    print()


def stage_header(stage_num: int, total_stages: int, title: str):
    print(f"  {BOLD}{CYAN}[{stage_num}/{total_stages}]{RESET} {BOLD}{title}{RESET}")


def ok(msg: str):
    print(f"         {GREEN}[OK]{RESET} {msg}")


def info(msg: str):
    print(f"              {msg}")


def warn(msg: str):
    print(f"         {YELLOW}[WARN]{RESET} {msg}")


def display_simulation_summary(evaluation: Dict[str, Any], synthesis: Dict[str, Any]):
    stats = evaluation.get("summary_stats", {})
    df = evaluation.get("comparison_dataframe")

    print()
    print(BOLD + MAGENTA + "  " + "─" * 66)
    print(f"  PANEL SIMULATION RESULTS ({stats.get('panel_size')} Personas Simulated)")
    print("  " + "─" * 66 + RESET)
    print(f"  · Average Resonance Score   : {BOLD}{stats.get('avg_resonance_score')} / 10{RESET}")
    print(f"  · Average Purchase Intent   : {BOLD}{stats.get('avg_purchase_intent_pct')}%{RESET}")
    print(f"  · Average Credibility Score : {stats.get('avg_credibility_score')} / 10")
    print(f"  · Most Receptive Demographic: {GREEN}{stats.get('most_receptive_demographic')} ({stats.get('highest_intent_pct')}%) {RESET}")
    print(f"  · Most Resistant Demographic: {RED}{stats.get('most_resistant_demographic')} ({stats.get('lowest_intent_pct')}%) {RESET}")
    print(f"  · Campaign Viability        : {BOLD}{synthesis.get('overall_campaign_viability', 'N/A')}{RESET}")
    print()

    # Pretty print tabular matrix
    if df is not None and not df.empty:
        print(BOLD + "  COMPARATIVE PERSONA MATRIX:" + RESET)
        table_str = tabulate(df[["Persona", "Archetype", "Gut Reaction", "Resonance (1-10)", "Purchase Intent (%)", "Price Friction"]], 
                             headers="keys", tablefmt="rounded_outline", showindex=False)
        for line in table_str.splitlines():
            print("  " + line)
        print()

    # Display Top Consensus & Rewrites
    print(BOLD + "  KEY STRATEGIC TAKEAWAYS:" + RESET)
    info(f"Consensus : {synthesis.get('cross_persona_consensus', 'N/A')}")
    info(f"Polarization: {synthesis.get('polarization_analysis', 'N/A')}")
    print()


def export_results(
    asset_analysis: Dict[str, Any],
    evaluation: Dict[str, Any],
    synthesis: Dict[str, Any],
    output_dir: str,
) -> Dict[str, str]:
    """
    Exports full JSON report, CSV matrix, and Executive Markdown Summary.
    """
    os.makedirs(output_dir, exist_ok=True)

    json_path = os.path.join(output_dir, "simulation_report.json")
    csv_path = os.path.join(output_dir, "persona_comparison_matrix.csv")
    md_path = os.path.join(output_dir, "executive_summary.md")

    # 1. JSON Report
    full_report = {
        "asset_analysis": asset_analysis,
        "evaluation_metrics": evaluation.get("summary_stats"),
        "persona_simulations": evaluation.get("raw_results"),
        "strategic_synthesis": synthesis,
    }
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(full_report, f, indent=2, ensure_ascii=False)

    # 2. CSV Matrix
    df = evaluation.get("comparison_dataframe")
    if df is not None:
        df.to_csv(csv_path, index=False, encoding="utf-8")

    # 3. Executive Markdown Summary
    _write_markdown_summary(md_path, asset_analysis, evaluation, synthesis)

    return {
        "json": json_path,
        "csv": csv_path,
        "markdown": md_path,
    }


def _write_markdown_summary(
    md_path: str,
    asset_analysis: Dict[str, Any],
    evaluation: Dict[str, Any],
    synthesis: Dict[str, Any],
):
    stats = evaluation.get("summary_stats", {})
    sims = evaluation.get("raw_results", [])
    df = evaluation.get("comparison_dataframe")

    md = []
    md.append("# Executive Report: Consumer Persona Simulation (Agent 3)")
    md.append("")
    md.append(f"**Evaluated Asset:** `{asset_analysis.get('raw_asset', '')}`  ")
    md.append(f"**Identified Asset Type:** {asset_analysis.get('asset_type', 'N/A')}  ")
    md.append(f"**Price Identified:** {asset_analysis.get('price_point_identified', 'N/A')}  ")
    md.append(f"**Overall Viability Verdict:** **{synthesis.get('overall_campaign_viability', 'N/A')}**  ")
    md.append("")
    md.append("---")
    md.append("")
    md.append("## 1. Executive Performance Metrics")
    md.append("")
    md.append(f"- **Simulated Panel Size**: {stats.get('panel_size')} personas")
    md.append(f"- **Average Resonance Score**: {stats.get('avg_resonance_score')} / 10")
    md.append(f"- **Average Purchase Intent**: {stats.get('avg_purchase_intent_pct')}%")
    md.append(f"- **Highest Intent Demographic**: **{stats.get('most_receptive_demographic')}** ({stats.get('highest_intent_pct')}%)")
    md.append(f"- **Highest Resistance Demographic**: **{stats.get('most_resistant_demographic')}** ({stats.get('lowest_intent_pct')}%)")
    md.append("")
    md.append("---")
    md.append("")
    md.append("## 2. Comparative Persona Matrix")
    md.append("")
    if df is not None:
        md.append(df.to_markdown(index=False))
    md.append("")
    md.append("---")
    md.append("")
    md.append("## 3. Individual Persona Reactions & Inner Monologues")
    md.append("")

    for s in sims:
        scores = s.get("quantitative_scores", {})
        md.append(f"### 👤 {s.get('persona_name')} — *{s.get('archetype')}*")
        md.append(f"> **Inner Monologue:** *\"{s.get('inner_monologue')}\"*")
        md.append("")
        md.append(f"- **Gut Reaction:** {s.get('gut_reaction')}")
        md.append(f"- **Resonance Score:** {scores.get('resonance_score')}/10 | **Purchase Intent:** {scores.get('purchase_intent_pct')}% | **Price Friction:** {scores.get('price_sensitivity_friction')}")
        md.append(f"- **Key Attractions:** {', '.join(s.get('attraction_points', []))}")
        md.append(f"- **Key Frictions / Objections:** {', '.join(s.get('friction_points', []))}")
        md.append(f"- **What would convert them:** {s.get('what_would_make_you_buy')}")
        md.append("")

    md.append("---")
    md.append("")
    md.append("## 4. Tailored Ad Copy Optimization")
    md.append("")
    md.append("The agent synthesized the following customized ad variations to maximize conversion across target demographics:")
    md.append("")

    for rewrite in synthesis.get("tailored_ad_copy_rewrites", []):
        md.append(f"#### For: {rewrite.get('persona_name')}")
        md.append(f"- **Headline:** \"{rewrite.get('tailored_headline')}\"")
        md.append(f"- **Value Proposition:** {rewrite.get('tailored_value_prop')}")
        md.append(f"- **Psychological Rationale:** {rewrite.get('rationale')}")
        md.append("")

    md.append("---")
    md.append("")
    md.append("## 5. Strategic Campaign Recommendations")
    md.append("")
    for rec in synthesis.get("strategic_recommendations", []):
        md.append(f"1. {rec}")
    md.append("")

    with open(md_path, "w", encoding="utf-8") as f:
        f.write("\n".join(md))
