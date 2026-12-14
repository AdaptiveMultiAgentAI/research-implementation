# System Architecture: Consumer Persona Simulation Agent (Agent 3)

**Project:** Multi-Agent AI System for Synthetic Data Generation, Marketing Analysis, and Lead Generation  
**Institution:** Priyadarshini College of Engineering, Nagpur — 440019  
**Department:** Artificial Intelligence and Data Science  
**Academic Year:** 2025–2026  

---

## 1. Executive Summary & Core Objective

The **Consumer Persona Simulation Agent (Agent 3)** operates as an **instant, automated synthetic focus group**. In conventional marketing workflows, evaluating consumer sentiment across demographic segments requires expensive focus groups or risky, capital-intensive live A/B tests. 

Agent 3 resolves this by conditioning Large Language Models (Gemini) with granular consumer profiles (demographics, psychographics, financial constraints, and skepticism triggers) to simulate authentic, uninhibited human consumer reactions to promotional material.

---

## 2. High-Level System Architecture

The agent executes a modular **5-stage sequential pipeline**:

```mermaid
flowchart TD
    Asset[Raw Marketing Asset\nTagline / Copy / Pitch] --> S1[Stage 1: Asset Analyzer\nDeconstructs claims, pricing, tone]
    S1 --> S2[Stage 2: Persona Loader\nSelects benchmark panel or custom profiles]
    S2 --> S3[Stage 3: Cognitive Simulator\nLLM roleplay with persona conditioning]
    S3 --> S4[Stage 4: Quantitative Evaluator\nComputes Resonance, Intent %, Friction]
    S4 --> S5[Stage 5: Strategic Synthesizer\nCross-panel consensus & tailored rewrites]
    S5 --> Exporters[Exporters\nJSON, CSV, Markdown, PDF]
```

---

## 3. Detailed Pipeline Stages

### Stage 1: Marketing Asset Analyzer (`pipeline/asset_analyzer.py`)
- **Objective**: Deconstructs raw input text into structured semantic elements.
- **Extracted Attributes**:
  - `asset_type`: (Product Tagline, Direct-Response Ad, Email Campaign, Value Prop).
  - `core_product`: Identified product/service.
  - `stated_value_proposition`: Primary promise.
  - `price_point_identified`: Extracted price anchor (e.g., ₹4,999, ₹99/mo).
  - `tone_and_style`: Tone classification (Urgent, Informative, Technical, Casual).
  - `target_market_intent`: Inferred target demographic.
  - `key_claims_made`: Core functional claims.

### Stage 2: Persona Loader & Dynamic Generator (`pipeline/persona_loader.py`)
- **Objective**: Configures the simulation panel.
- **Benchmark Panel (`config/personas.py`)**:
  1. `gen_z_student` (Rohan Sharma, 21, Bangalore) — Very Low Budget, FOMO-driven, informal, digital native.
  2. `working_mother_tier2` (Sunita Patel, 39, Nagpur) — Moderate Budget, practical value seeker, family health focus.
  3. `tech_executive` (Vikram Malhotra, 44, Pune/Mumbai) — High Disposable Income, values time and privacy over cost.
  4. `small_business_owner` (Anil Agrawal, 52, Jaipur) — Cash-flow focused, cautious of recurring SaaS, ROI-first.
  5. `creative_marketer` (Pooja Iyer, 28, Mumbai) — Brand-conscious, ethically driven, quick to spot greenwashing.
- **Dynamic Persona Generator**: Generates novel consumer personas from free-text descriptions.

### Stage 3: Cognitive Simulator (`pipeline/simulator.py`)
- **Objective**: Simulates genuine consumer behavior through constrained roleplay.
- **Conditioning Layers**:
  - Demographics (Age, Income, City Tier, Education).
  - Psychographics (Values, Spending Mindset, Communication Style).
  - Negative Triggers (Skepticism Triggers, Red Flags).
  - Positive Triggers (Trust Builders, Proof Points).
- **Simulated Outputs**:
  - `inner_monologue`: First-person stream-of-consciousness thought process.
  - `gut_reaction`: Initial emotional orientation (Excited, Skeptical, Confused, Indifferent, Delighted, Offended).
  - `attraction_points`: Specific features that appealed to the persona.
  - `friction_points`: Core blockers or doubts preventing conversion.
  - `unanswered_questions`: Missing details needed before committing funds.
  - `what_would_make_you_buy`: Specific adjustments required for conversion.

### Stage 4: Quantitative Evaluator (`pipeline/evaluator.py`)
- **Objective**: Translates qualitative sentiments into quantifiable evaluation metrics.
- **Metrics Calculated**:
  $$\text{Resonance Score} \in [1, 10]$$
  $$\text{Purchase Intent} \in [0\%, 100\%]$$
  $$\text{Credibility / Trust Score} \in [1, 10]$$
  $$\text{Price Sensitivity Friction} \in \{\text{Low}, \text{Moderate}, \text{High}, \text{Dealbreaker}\}$$
- **Comparative Matrix**: Formats cross-demographic benchmarks into structured Pandas DataFrames.

### Stage 5: Strategic Synthesizer & Reporter (`pipeline/synthesizer.py` & `reporter.py`)
- **Objective**: Derives campaign-level strategic intelligence from panel feedback.
- **Outputs**:
  - Cross-persona consensus (agreed strengths and universal flaws).
  - Polarization analysis (demographic disagreements).
  - Campaign Viability Verdict (`High`, `Moderate`, `High-Risk`).
  - **Tailored Ad Copy Rewrites**: Psychological rewrites targeting each persona's specific objections.
  - Exporters: JSON telemetry, CSV matrix, Executive Markdown, and Publication PDF.

---

## 4. Multi-Model Resilience & High-Demand Fallback

To ensure zero-downtime execution in production environments:
1. **Primary Model**: `gemini-3.1-flash-lite` (optimized for low latency and high concurrency).
2. **First Fallback**: `gemini-3.5-flash-lite` (handles primary quota exhaustion).
3. **Second Fallback**: `gemini-3.6-flash` (higher-capability reasoning fallback).
4. **Deterministic Heuristic Engine**: Offline statistical simulation if network or API limits are completely unreachable.

---

## 5. Multi-Agent System Integration

Agent 3 connects with the other components of the research project:
- **Input from Agent 1 (Synthetic Data Generator)**: Agent 1 generates structured synthetic consumer profiles (CSV) which feed directly into Agent 3's persona panel.
- **Output to Agent 2 (Lead Generation & Scoring)**: High-intent personas and their key buying triggers identified by Agent 3 inform feature engineering and scoring weights for Agent 2's lead scoring ML models.
