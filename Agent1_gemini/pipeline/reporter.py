"""
reporter.py
-----------
Stage 7 of the pipeline.
Prints the professional terminal summary and returns the dictionary that will
be saved as validation_report.json.

All numbers come from the actual ValidationReport — nothing is fabricated.
"""

import json
from pipeline.validator import ValidationReport


def print_summary(report: ValidationReport,
                  pipeline_stage_label: str = "7/8") -> None:
    """Print a clean human-readable statistical summary to the terminal."""

    header = "STATISTICAL SUMMARY"
    print(f"\n  [{pipeline_stage_label}] {header}")
    print(f"      {'─' * 52}")

    # ── Numerical stats ───────────────────────────────────────────────────────
    if report.stats:
        print(f"      {'Column':<30} {'Mean':>10} {'Std':>10} {'Min':>10} {'Max':>10}")
        print(f"      {'─' * 74}")
        for col, s in report.stats.items():
            print(f"      {col:<30} {s['mean']:>10.2f} {s['std']:>10.2f} "
                  f"{s['min']:>10.2f} {s['max']:>10.2f}")

    # ── Top categorical frequencies ───────────────────────────────────────────
    if report.cat_frequencies:
        print()
        print(f"      Categorical Field Distributions (top values):")
        for col, freq in list(report.cat_frequencies.items())[:6]:
            top5 = dict(list(freq.items())[:5])
            summary = "  ".join(f"{k}:{v}" for k, v in top5.items())
            print(f"      {col:<28}: {summary}")

    # ── Top correlations ──────────────────────────────────────────────────────
    if report.correlations:
        print()
        print(f"      Top Numeric Correlations (Pearson r):")
        for pair, r in list(report.correlations.items())[:5]:
            bar  = "#" * int(abs(r) * 10) + "-" * (10 - int(abs(r) * 10))
            sign = "+" if r >= 0 else "-"
            print(f"      {pair:<40} {sign}{abs(r):.3f}  [{bar}]")


def build_json_report(report: ValidationReport,
                      req_spec, schema_spec,
                      dist_plan) -> dict:
    """Build the full JSON report dict."""
    return {
        "agent": "Agent 1 — Synthetic Data Generation Agent",
        "project": "Multi-Agent AI System for Marketing Analysis, "
                   "Synthetic Data Generation, and Lead Generation",
        "pipeline_stage": "validation_and_statistics",

        "request": {
            "raw_text":     req_spec.raw_text,
            "entity":       req_spec.entity,
            "domain":       req_spec.domain_key,
            "location":     req_spec.location,
            "record_count": req_spec.record_count,
        },

        "schema": {
            "template_used": schema_spec.template_used,
            "field_count":   len(schema_spec.fields),
            "fields":        [f["name"] for f in schema_spec.fields],
            "relationships": len(schema_spec.relationships),
        },

        "distribution_assumptions": [
            {"field": fd.name, "type": fd.dist_type, "assumption": fd.assumption}
            for fd in dist_plan.field_distributions
        ],

        "validation": {
            "passed":                report.passed,
            "requested_rows":        report.requested_rows,
            "actual_rows":           report.actual_rows,
            "columns":               report.columns,
            "missing_values":        report.missing_values,
            "duplicate_rows":        report.duplicate_rows,
            "duplicate_id_count":    report.duplicate_ids,
            "range_violations":      report.range_violations,
            "invalid_categoricals":  report.invalid_categoricals,
            "issues":                report.issues,
        },

        "statistics": {
            "numerical":     report.stats,
            "categorical":   report.cat_frequencies,
            "correlations":  report.correlations,
        },
    }


def save_json(report_dict: dict, path: str) -> None:
    with open(path, "w", encoding="utf-8") as f:
        json.dump(report_dict, f, indent=2, ensure_ascii=False, default=str)
