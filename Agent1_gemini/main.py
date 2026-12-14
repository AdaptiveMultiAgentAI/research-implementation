"""
main.py
=======
AGENT 1 — Adaptive Synthetic Data Generation Agent
---------------------------------------------------
Part of: Multi-Agent AI System for Marketing Analysis,
         Synthetic Data Generation, and Lead Generation

Institution : Priyadarshini College of Engineering, Nagpur
Department  : Artificial Intelligence and Data Science
Project Year: 2025–2026

Schema design now runs on Google's Gemini API (free tier, no credit card)
instead of static domain templates — Agent 1 can design a schema for any
requirement. See SETUP.md for the one-time API key setup, and
pipeline/llm_engine.py for the implementation.

Usage
-----
  python main.py
  python main.py "Generate 500 software companies in Bangalore with employee count, industry, revenue"
  python main.py "Generate 200 e-commerce customers with age, city, membership and churn"
  python main.py "Generate 300 vintage guitars with brand, year and resale price"
  python main.py --seed 123
  python main.py --output ./my_output
"""

import sys
import os
import time
import argparse
import io

# Force UTF-8 output on Windows to avoid cp1252 encoding errors
if sys.stdout.encoding and sys.stdout.encoding.lower() != 'utf-8':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
if sys.stderr.encoding and sys.stderr.encoding.lower() != 'utf-8':
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')

# ── Colorama for coloured terminal output ────────────────────────────────────
try:
    from colorama import init as colorama_init, Fore, Style
    colorama_init(autoreset=True)
    GREEN  = Fore.GREEN
    CYAN   = Fore.CYAN
    YELLOW = Fore.YELLOW
    RED    = Fore.RED
    BOLD   = Style.BRIGHT
    RESET  = Style.RESET_ALL
except ImportError:
    GREEN = CYAN = YELLOW = RED = BOLD = RESET = ""

# ── Pipeline imports ─────────────────────────────────────────────────────────
from pipeline import requirement_analyzer
from pipeline import schema_planner
from pipeline import distribution_planner
from pipeline import generator
from pipeline import validator
from pipeline import reporter
from pipeline import exporter

# ─────────────────────────────────────────────────────────────────────────────
DEFAULT_REQUEST = (
    "Generate 1000 pizza restaurant businesses in India with columns: "
    "name, city, cuisine_type, rating, review_count, price_category, "
    "delivery_available, seating_capacity, monthly_orders, avg_order_value."
)
OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "output")


# ─────────────────────────────────────────────────────────────────────────────
def banner():
    print()
    print(BOLD + CYAN + "=" * 65)
    print("      ADAPTIVE SYNTHETIC DATA GENERATION AGENT")
    print("      Agent 1 — Multi-Agent AI System")
    print("      Priyadarshini College of Engineering, Nagpur")
    print("=" * 65 + RESET)
    print()


def stage_header(num: str, total: int, title: str):
    print(f"  {BOLD}{CYAN}[{num}/{total}]{RESET} {BOLD}{title}{RESET}")


def ok(msg: str):
    print(f"         {GREEN}[OK]{RESET} {msg}")


def info(msg: str):
    print(f"              {msg}")


def warn(msg: str):
    print(f"         {YELLOW}[!!]{RESET}  {msg}")


def err(msg: str):
    print(f"         {RED}[ERR]{RESET}  {msg}")


def print_notes(notes):
    for note in notes:
        info(note)


# ─────────────────────────────────────────────────────────────────────────────
def run_pipeline(raw_request: str, output_dir: str, seed: int):
    # sourcery skip: extract-duplicate-method, use-fstring-for-concatenation
    TOTAL = 8
    t0    = time.time()

    # ════════════════════════════════════════════════════════════════════════
    # STAGE 1 — Requirement Analysis
    # ════════════════════════════════════════════════════════════════════════
    stage_header("1", TOTAL, "Requirement Analysis")
    req_spec = requirement_analyzer.analyze(raw_request)

    ok(f"Entity          : {req_spec.entity}")
    ok(f"Domain          : {req_spec.domain_key}")
    ok(f"Location        : {req_spec.location}")
    ok(f"Records         : {req_spec.record_count:,}")
    print_notes(req_spec.notes)
    print()

    # ════════════════════════════════════════════════════════════════════════
    # STAGE 2 — Schema Planning
    # ════════════════════════════════════════════════════════════════════════
    stage_header("2", TOTAL, "Schema Planning")
    schema_spec = schema_planner.plan(req_spec)

    ok(f"Template        : {schema_spec.template_used}")
    ok(f"Fields selected : {len(schema_spec.fields)}")
    for f in schema_spec.fields:
        info(f"  · {f['name']} ({f['type']})")
    print()

    # ════════════════════════════════════════════════════════════════════════
    # STAGE 3 — Attribute Distribution Planning
    # ════════════════════════════════════════════════════════════════════════
    stage_header("3", TOTAL, "Attribute Distribution Planning")
    dist_plan = distribution_planner.plan(schema_spec)

    ok(f"Distributions configured : {len(dist_plan.field_distributions)}")
    print_notes(dist_plan.notes)
    print()

    # ════════════════════════════════════════════════════════════════════════
    # STAGE 4 — Relationship & Constraint Planning
    # ════════════════════════════════════════════════════════════════════════
    stage_header("4", TOTAL, "Relationship & Constraint Planning")

    if schema_spec.relationships:
        ok(f"Relationships configured : {len(schema_spec.relationships)}")
        for rel in schema_spec.relationships:
            info(f"  . {rel['field']} <-- [{rel['type']}] <-- {rel['depends_on']}")
    else:
        info("No inter-field relationships configured for this schema.")
    print()

    # ════════════════════════════════════════════════════════════════════════
    # STAGE 5 — Synthetic Data Generation
    # ════════════════════════════════════════════════════════════════════════
    stage_header("5", TOTAL, "Synthetic Data Generation")
    info(f"Generating {req_spec.record_count:,} records (seed={seed}) ...")
    t_gen = time.time()
    df = generator.generate(dist_plan, seed=seed)
    elapsed_gen = time.time() - t_gen

    ok(f"Generated       : {len(df):,} rows × {len(df.columns)} columns")
    ok(f"Generation time : {elapsed_gen:.2f}s")
    print()

    # ════════════════════════════════════════════════════════════════════════
    # STAGE 6 — Data Quality Validation
    # ════════════════════════════════════════════════════════════════════════
    stage_header("6", TOTAL, "Data Quality Validation")
    val_report = validator.validate(df, schema_spec.fields, req_spec.record_count)

    ok(f"Row count       : {val_report.actual_rows:,} / {val_report.requested_rows:,}")
    ok(f"Columns         : {len(val_report.columns)}")
    missing_total = sum(val_report.missing_values.values())
    ok(f"Missing values  : {missing_total}")
    ok(f"Duplicate rows  : {val_report.duplicate_rows}")
    ok(f"Duplicate IDs   : {val_report.duplicate_ids}")
    ok(f"Range violations: {sum(val_report.range_violations.values())}")
    ok(f"Invalid cats    : {sum(val_report.invalid_categoricals.values())}")

    if val_report.issues:
        for issue in val_report.issues:
            warn(issue)
    else:
        ok("All quality checks passed.")

    status = (GREEN + "PASSED" + RESET) if val_report.passed else (YELLOW + "WARNINGS" + RESET)
    ok(f"Validation status: {status}")
    print()

    # ════════════════════════════════════════════════════════════════════════
    # STAGE 7 — Statistical Summary
    # ════════════════════════════════════════════════════════════════════════
    reporter.print_summary(val_report, pipeline_stage_label=f"7/{TOTAL}")
    print()

    # Build full JSON report
    report_dict = reporter.build_json_report(
        val_report, req_spec, schema_spec, dist_plan
    )

    # ════════════════════════════════════════════════════════════════════════
    # STAGE 8 — Export
    # ════════════════════════════════════════════════════════════════════════
    stage_header("8", TOTAL, "Export")
    csv_path, xlsx_path = exporter.export(df, output_dir)
    json_path = os.path.join(output_dir, "validation_report.json")
    reporter.save_json(report_dict, json_path)

    ok(f"CSV    -> {csv_path}")
    ok(f"Excel  -> {xlsx_path}")
    ok(f"Report -> {json_path}")
    print()

    # ════════════════════════════════════════════════════════════════════════
    # Final summary
    # ════════════════════════════════════════════════════════════════════════
    total_time = time.time() - t0
    print(BOLD + CYAN + "=" * 65)
    print("                  PIPELINE COMPLETED")
    print(f"  Records   : {len(df):,}    Fields : {len(df.columns)}")
    print(f"  Total time: {total_time:.2f}s")
    print(f"  Output dir: {output_dir}")
    print("=" * 65 + RESET)
    print()

    return df, val_report, report_dict


# ─────────────────────────────────────────────────────────────────────────────
# sourcery skip: remove-redundant-fstring
if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Agent 1 — Adaptive Synthetic Data Generation Agent"
    )
    parser.add_argument(
        "request", nargs="?", default=DEFAULT_REQUEST,
        help="Natural-language dataset requirement. If omitted, you will be "
             "prompted to type one."
    )
    parser.add_argument(
        "--seed", type=int, default=42,
        help="Random seed for reproducibility (default: 42)"
    )
    parser.add_argument(
        "--output", type=str, default=OUTPUT_DIR,
        help="Output directory (default: ./output)"
    )
    args = parser.parse_args()

    banner()

    # ── Interactive input when no request was passed on the command line ─────
    # The user must actually type a requirement — no silent fallback to a
    # preset example. Any domain works now (no longer limited to templates).
    user_request = args.request
    if user_request == DEFAULT_REQUEST:
        print(f"  {BOLD}What dataset do you want to generate?{RESET}")
        print(f"  Type any requirement — any entity, any domain, in plain English.")
        print()
        print(f"  {CYAN}Examples:{RESET}")
        print(f"    Generate 500 vintage guitars with brand, year and resale price")
        print(f"    Generate 800 students with GPA, major and attendance rate")
        print(f"    Generate 300 delivery drivers with vehicle type and rating")
        print()
        try:
            typed = ""
            while not typed:
                typed = input(f"  {BOLD}> {RESET}").strip()
                if not typed:
                    print(f"  {YELLOW}Please type a requirement to continue.{RESET}")
            user_request = typed
        except (EOFError, KeyboardInterrupt):
            print(f"\n  {YELLOW}No input received — using default: "
                  f"pizza restaurants in India.{RESET}")
            # user_request stays as DEFAULT_REQUEST (non-interactive terminal)

    print()
    print(f"  {BOLD}Request:{RESET} {user_request[:120]}{'...' if len(user_request) > 120 else ''}")
    print()

    try:
        run_pipeline(user_request, args.output, args.seed)
    except Exception as exc:
        print(f"\n{RED}ERROR: {exc}{RESET}")
        import traceback
        traceback.print_exc()
        sys.exit(1)