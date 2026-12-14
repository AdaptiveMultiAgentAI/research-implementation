# Technical Build & Experimental Report: Agent 3 (Consumer Persona Simulation Agent)

**Project Title:** Adaptive Multi-Agent AI System for Synthetic Data Generation, Marketing Analysis, and Lead Generation  
**Department:** Department of Artificial Intelligence and Data Science  
**Institution:** Priyadarshini College of Engineering, Nagpur — 440019  
**University:** Rashtrasant Tukdoji Maharaj Nagpur University (RTMNU)  
**Academic Year:** 2025–2026  
**Authors:** Sarthak Bankar, Saurabh Sharma, Shree Larokar, Aditya Tiwari  

---

## 1. Introduction & Research Problem

In digital advertising and product marketing, understanding how distinct demographic and socioeconomic consumer segments will react to marketing assets (headlines, ad copy, value propositions, and pricing structures) is critical. Traditional evaluation relies on:
1. **Focus Groups**: Extremely costly, slow (weeks to recruit and run), and geographically constrained.
2. **Live A/B Testing**: Incurs live ad spend, risks brand reputation with poorly received copy, and requires significant traffic volume.

This report documents the implementation, theoretical design, and empirical validation of **Agent 3: Consumer Persona Simulation Agent**. Agent 3 acts as an automated synthetic focus group by conditioning Large Language Models (LLMs) on multidimensional demographic and psychographic consumer profiles.

---

## 2. Theoretical Framework & Persona Conditioning

To avoid superficial responses ("As an AI language model..."), Agent 3 enforces a **4-Layer Cognitive Conditioning Model**:

```
┌─────────────────────────────────────────────────────────────┐
│ 1. Demographic Foundation (Age, Gender, Location, Income)   │
├─────────────────────────────────────────────────────────────┤
│ 2. Psychographic Drivers (Values, Status, Risk Tolerance)   │
├─────────────────────────────────────────────────────────────┤
│ 3. Cognitive Skepticism Triggers (Price, Gimmicks, Privacy) │
├─────────────────────────────────────────────────────────────┤
│ 4. Communication & Cultural Register (Tone, Jargon, Vernac) │
└─────────────────────────────────────────────────────────────┘
```

When evaluated against a marketing asset, the agent simulates the **stream-of-consciousness internal monologue** of the persona before generating structured quantitative metrics.

---

## 3. Engineering & Pipeline Architecture

Agent 3 was constructed using a modular, decoupled architecture in `agent3/`:

### 3.1 Module Breakdown
1. **`pipeline/asset_analyzer.py`**: Deconstructs raw advertising copy into core product claims, value propositions, pricing anchors, and tone classifications.
2. **`pipeline/persona_loader.py`**: Loads benchmark consumer archetypes or builds custom personas dynamically via LLM prompting.
3. **`pipeline/simulator.py`**: Executes persona-conditioned roleplay using Google's Gemini LLM with structured JSON extraction and temperature calibration ($T = 0.6$).
4. **`pipeline/evaluator.py`**: Quantifies qualitative evaluations into standard metrics:
   - **Resonance Score** ($1 - 10$)
   - **Purchase Intent** ($0\% - 100\%$)
   - **Price Sensitivity Friction** (`Low`, `Moderate`, `High`, `Dealbreaker`)
   - **Credibility / Trust Score** ($1 - 10$)
   - **Clarity Score** ($1 - 10$)
5. **`pipeline/synthesizer.py`**: Synthesizes cross-panel consensus, polarization points, overall campaign viability, and generates tailored ad rewrites.
6. **`pipeline/reporter.py`**: Outputs interactive terminal visualizations, exports `simulation_report.json`, `persona_comparison_matrix.csv`, and `executive_summary.md`.

### 3.2 Resilience & High-Demand Multi-Model Architecture
To handle public cloud demand spikes and rate limits without crashing:
- Primary Engine: `gemini-3.1-flash-lite`
- Secondary Engine: `gemini-3.5-flash-lite`
- Tertiary Engine: `gemini-3.6-flash`
- Deterministic Cognitive Fallback: Generates statistically calibrated baseline reactions if external APIs are unreachable.

---

## 4. Empirical Evaluation & Case Study

### 4.1 Test Asset
To evaluate the agent's discrimination capability, a real-world promotional asset was tested:
> **Marketing Asset:** *"AI Smart Lunchbox: Keeps your meal warm all day with app temperature control for only ₹4,999!"*

### 4.2 Tested Consumer Panel
- **Persona 1 (Rohan Sharma)**: 21, Final year student/intern, Bangalore. Monthly income: ₹15,000 (Very Low Disposable Income).
- **Persona 2 (Sunita Patel)**: 39, Working mother and teacher, Nagpur. Household income: ₹130,000 (Moderate Disposable Income).
- **Persona 3 (Vikram Malhotra)**: 44, Senior Tech Director, Pune/Mumbai. Monthly income: ₹350,000 (High Disposable Income).

### 4.3 Empirical Findings & Comparative Matrix

| Metric | Rohan Sharma (Student) | Sunita Patel (Working Mom) | Vikram Malhotra (Tech Director) | Panel Average |
| :--- | :---: | :---: | :---: | :---: |
| **Resonance Score** | 2 / 10 | 2 / 10 | 3 / 10 | **2.33 / 10** |
| **Purchase Intent** | 0% | 0% | 10% | **3.33%** |
| **Price Friction** | Dealbreaker | Dealbreaker | Low | **High** |
| **Trust Score** | 3 / 10 | 3 / 10 | 2 / 10 | **2.67 / 10** |
| **Gut Reaction** | Skeptical | Skeptical | Skeptical | **Universal Skepticism** |

### 4.4 Authentic Qualitative Insights
- **Rohan Sharma (Student)**:
  > *"Five thousand rupees for a lunchbox? Is this a joke? I'm an intern living on 15k a month, I could eat at the canteen for three months for that price. Plus, an app for my dal-chawal? Who has the battery life or the patience to pair their lunch with Bluetooth every single day?"*
- **Sunita Patel (Working Mom)**:
  > *"Five thousand rupees for a lunchbox? That is nearly a week's worth of groceries for my family. Why on earth would I need an app to control the temperature of my dal-chawal when a good quality stainless steel insulated dabba does the job perfectly for a fraction of the cost?"*
- **Vikram Malhotra (Tech Exec)**:
  > *"An 'AI' lunchbox? That sounds like a gimmick. I don't need an app to manage my lunch temperature; I need a high-quality, leak-proof container that doesn't require a software update just to keep my dal warm. At 5,000 rupees, if this isn't made of medical-grade stainless steel with a battery that lasts 10 hours without a fire risk, it's just e-waste waiting to happen."*

---

## 5. Tailored Ad Copy Optimization (Generated Solutions)

Rather than merely critiquing the ad, Agent 3's synthesizer automatically produced tailored rewrites addressing each persona's specific psychology:

1. **For Student Demographic (Rohan)**:
   - *Headline:* "Hot, Homemade Lunch in Minutes—No App Required."
   - *Value Prop:* Ditch cold office leftovers with an affordable, plug-and-play heater that keeps your meal at the perfect temperature without tech hassle.
2. **For Family/Value Demographic (Sunita)**:
   - *Headline:* "The Leak-Proof, Dishwasher-Safe Lunchbox Your Family Needs."
   - *Value Prop:* Ensure healthy, hot meals every day with rugged, easy-to-clean food-grade stainless steel built for daily safety.
3. **For Executive Demographic (Vikram)**:
   - *Headline:* "Precision-Engineered Thermal Control for the Modern Professional."
   - *Value Prop:* Experience premium meal management with BPA-free, medical-grade materials and certified all-day battery reliability.

---

## 6. Conclusion & Integration with Multi-Agent Pipeline

Agent 3 successfully demonstrates that LLMs, when conditioned on realistic sociodemographic profiles, can serve as reliable, high-fidelity evaluators of commercial advertising. 

In the complete multi-agent workflow:
1. **Agent 1 (Synthetic Data Generator)** creates demographic profiles and datasets.
2. **Agent 3 (Persona Simulation)** tests marketing campaigns across those profiles, surfacing high-converting audience segments and friction points.
3. **Agent 2 (Lead Qualification)** uses high-intent features discovered by Agent 3 to train and calibrate supervised ML lead scoring models.
