# Agent 3 — Consumer Persona Simulation Agent

Part of: **Multi-Agent AI System for Marketing Analysis, Synthetic Data Generation, and Lead Generation**  
Institution: Priyadarshini College of Engineering, Nagpur | 2025–2026  
Department: Artificial Intelligence and Data Science

---

## Overview

The **Consumer Persona Simulation Agent** functions as an **instant, AI-powered synthetic focus group**. It simulates how diverse consumer demographics react to marketing assets (ad copy, product taglines, value propositions, email campaigns, pricing announcements) without requiring expensive real-world focus groups or risky live A/B tests.

### Key Capabilities
- **Demographic & Psychographic Conditioning**: Simulates distinct consumer profiles (age, income tier, location, trust triggers, skepticism factors).
- **Authentic Cognitive Roleplay**: Powered by Google Gemini (Gemini 2.5 Flash / 2.0 Flash) to capture genuine stream-of-consciousness reactions, gut feelings, and price resistance.
- **Quantitative Evaluation**: Converts subjective reactions into objective metrics (Resonance 1–10, Purchase Intent %, Price Sensitivity Friction, Credibility Score).
- **Comparative Demographic Matrix**: Side-by-side benchmarking of reception across varied audience segments.
- **Tailored Ad Copy Optimization**: Generates rewritten ad variations optimized specifically for each persona's psychological drivers.

---

## Quickstart

```bash
# 1. Navigate to agent3
cd agent3

# 2. Install dependencies
pip install -r requirements.txt

# 3. Add your Gemini API key in .env (or run in offline fallback mode)
# GEMINI_API_KEY=your-api-key-here

# 4. Run the simulation
python main.py
```

---

## Custom CLI Commands

```bash
# Evaluate custom ad copy
python main.py --asset "Smart AI-Powered Fitness Ring: Tracks sleep, recovery and stress for ₹7,999"

# Simulate across all 5 benchmark personas
python main.py --personas all

# Simulate across specific target personas
python main.py --personas gen_z_student,tech_executive

# Add a dynamically generated custom persona
python main.py --custom-persona "A 32-year-old gym trainer in Pune who wants reliable protein supplements"

# Custom output directory
python main.py --output ./client_reports
```

---

## Pipeline Architecture

| Stage | Module | Description |
| :--- | :--- | :--- |
| **1. Asset Deconstruction** | `pipeline/asset_analyzer.py` | Extracts asset type, value prop, price anchors, tone, and key claims. |
| **2. Persona Loading** | `pipeline/persona_loader.py` | Manages benchmark panels and generates custom demographic personas. |
| **3. Cognitive Simulation** | `pipeline/simulator.py` | LLM roleplay conditioned on persona constraints and inner monologue. |
| **4. Panel Evaluation** | `pipeline/evaluator.py` | Computes statistical metrics and cross-demographic comparative matrix. |
| **5. Strategic Synthesis** | `pipeline/synthesizer.py` | Cross-audience consensus, blockers, and tailored ad-copy rewrites. |
| **Export & Reporting** | `pipeline/reporter.py` | Outputs terminal table, JSON report, CSV matrix, and Executive Markdown. |

---

## Output Files

Every run generates the following files in the `output/` directory:
- `simulation_report.json`: Full nested simulation data with raw inner monologues, scores, and questions.
- `persona_comparison_matrix.csv`: Clean CSV table comparing Resonance, Intent, and Objections across demographics.
- `executive_summary.md`: Presentation-ready executive report with side-by-side reactions and customized ad rewrites.

---

## Benchmark Personas Included

- **Rohan Sharma** (`gen_z_student`): 21, Final year student/intern, Bangalore. Hyper price-sensitive, digital native, FOMO-driven.
- **Sunita Patel** (`working_mother_tier2`): 39, Working mother & teacher, Nagpur. Value-seeking, family-first, skeptical of gimmicks.
- **Vikram Malhotra** (`tech_executive`): 44, Senior Tech Director, Pune/Mumbai. High disposable income, values efficiency and reliability over price.
- **Anil Agrawal** (`small_business_owner`): 52, Hardware store owner, Jaipur. Cash-flow focused, cautious of recurring SaaS subscriptions.
- **Pooja Iyer** (`creative_marketer`): 28, Brand consultant, Mumbai. Conscious buyer, sustainability-focused, quick to spot greenwashing.
