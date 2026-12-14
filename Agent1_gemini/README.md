# Agent 1 — Adaptive Synthetic Data Generation Agent

Part of: **Multi-Agent AI System for Marketing Analysis, Synthetic Data Generation, and Lead Generation**  
Institution: Priyadarshini College of Engineering, Nagpur | 2025–2026

---

## What this does

Accepts a **natural-language dataset requirement** and generates a statistically realistic CSV/Excel dataset with:
- Schema design for **any** entity/domain — powered by a local Llama model (no templates, no internet, no login)
- Realistic distributions (lognormal for skewed counts, normal for ratings/ages, categorical with weights)
- Inter-field relationship modeling (e.g. review count correlates with restaurant age)
- Full data quality validation
- Clean Excel output + validation JSON report

---

## Quickstart

```bash
pip install -r requirements.txt
```

Then place a local GGUF instruct model at `models/model.gguf` — see
`models/README.md` for one-time setup instructions (download link,
recommended models, no login required).

```bash
python main.py
```

You will be prompted to type your requirement — any dataset, any domain.

## Custom requests

```bash
python main.py "Generate 500 vintage guitars with brand, year and resale price"
python main.py "Generate 800 students with GPA, major and attendance rate"
python main.py "Generate 300 delivery drivers with vehicle type and rating"
python main.py "Generate 1000 hospitals in India with bed count and specialization"
python main.py --seed 123 --output ./my_folder
```

Any entity, any domain — the schema is designed on the fly by the local
model, not looked up from a fixed list.

---

## Pipeline stages

| Stage | Module | Responsibility |
|-------|--------|---------------|
| 1 | `requirement_analyzer.py` | Parse the request (record count, location) + call the local LLM to design the schema |
| 2 | `schema_planner.py` | Finalise the LLM-designed schema into the pipeline's field format |
| 3 | `distribution_planner.py` | Assign distributions to each field |
| 4 | `relationship_engine.py` | Plan inter-field relationships |
| 5 | `generator.py` | Generate base records + apply relationships |
| 6 | `validator.py` | Data quality checks + statistics |
| 7 | `reporter.py` | Terminal summary + JSON report builder |
| 8 | `exporter.py` | CSV + formatted Excel export |

---

## Output files

```
output/
  synthetic_dataset.csv       — UTF-8 CSV, Excel-compatible
  synthetic_dataset.xlsx      — Formatted, header-styled, freeze-paned
  validation_report.json      — Full validation + statistics + assumptions
```

---

## Schema design

Schema design (entity name, fields, types, ranges, categories, and
relationships) is generated on demand by a local Llama model — see
`pipeline/llm_engine.py` and `models/README.md`. There is no fixed domain
list anymore; any dataset described in plain English is supported.

---

## Project structure

```
Agent1/
├── main.py                     ← Entry point
├── requirements.txt
├── README.md
├── pipeline/
│   ├── requirement_analyzer.py
│   ├── schema_planner.py
│   ├── llm_engine.py           ← Local Llama schema design
│   ├── distribution_planner.py
│   ├── relationship_engine.py
│   ├── generator.py
│   ├── validator.py
│   ├── reporter.py
│   └── exporter.py
├── config/
│   └── domain_templates.py     ← No longer used by the pipeline (kept for reference)
├── models/
│   ├── README.md               ← Local model download/setup instructions
│   └── model.gguf              ← You place your GGUF model file here
└── output/                     ← Generated files appear here
```

---

## Notes
- No API key required, no login, no account, no internet needed at runtime.
  Works fully offline once the model file is downloaded (one-time step).
- Reproducible: use `--seed N` for the same dataset every time (numeric
  generation is deterministic; the schema itself comes from the model, so
  keep the generated `validation_report.json` if you need to reproduce an
  exact past schema).
- Output files (`synthetic_dataset.csv`, `synthetic_dataset.xlsx`,
  `validation_report.json`) are written to `output/` exactly as before.
