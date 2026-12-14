# Setup Guide — Consumer Persona Simulation Agent (Agent 3)

Agent 3 evaluates marketing assets by simulating realistic consumer demographic reactions using Google's **Gemini API** (free tier — no credit card needed).

---

## 1. Quick One-Time Setup

### Step 1: Get a Free Gemini API Key
1. Go to Google AI Studio: [https://aistudio.google.com/apikey](https://aistudio.google.com/apikey)
2. Sign in with any standard Google account.
3. Click **"Create API Key"** and copy the generated key.

---

### Step 2: Configure the `.env` File
In the `agent3/` directory (the same directory containing `main.py`), there is a file named `.env`.  
Open it and paste your key:

```ini
GEMINI_API_KEY=your-gemini-api-key-here
GEMINI_MODEL=gemini-3.1-flash-lite
```

> **Note:**
> - Keep no spaces around the `=` sign.
> - The application automatically loads `.env` at startup using `python-dotenv`.
> - Recommended models: `gemini-3.1-flash-lite` or `gemini-3.6-flash` (fast, generous free tier quotas).

---

### Step 3: Install Dependencies
Open your terminal inside the `agent3` folder and run:

```bash
pip install -r requirements.txt
```

#### Included Packages:
| Library | Purpose |
| :--- | :--- |
| `google-genai` | Official Google GenAI SDK for calling Gemini models |
| `python-dotenv` | Loads environment variables securely from `.env` |
| `colorama` | Formats colorful terminal progress headers and status tags |
| `pandas` | Manages demographic comparison tables and statistical exports |
| `tabulate` | Pretty-prints comparative persona matrices in the terminal |
| `reportlab` | Generates downloadable, publication-style PDF reports |

---

## 2. Running Agent 3

### Mode A: Interactive Prompt
Simply run:
```bash
python main.py
```
You will be prompted to type any ad copy, product tagline, pitch, or email. Or press **Enter** to evaluate the default product asset.

---

### Mode B: Direct Command Line Evaluation
Pass your marketing copy directly via `--asset` or `-a`:

```bash
python main.py --asset "Smart AI-Powered Fitness Ring: Tracks sleep and recovery with 7-day battery life for ₹7,999"
```

---

### Mode C: Selecting Target Personas
By default, the agent runs a diverse 3-persona panel. You can test across specific personas or the full benchmark panel:

```bash
# Test all 5 benchmark personas
python main.py --personas all

# Test specific personas
python main.py --personas gen_z_student,tech_executive

# Add an on-the-fly custom persona
python main.py --custom-persona "A 32-year-old gym trainer in Pune who wants reliable protein supplements"
```

---

## 3. Offline / Fallback Mode

If:
- Your internet connection drops,
- Your API key quota is temporarily reached, or
- Google's servers experience a temporary high-demand spike (503),

Agent 3 **will never crash**. It features a built-in **Deterministic Cognitive Fallback Engine** that estimates demographic price resistance, purchase intent, and common objections based on the persona's disposable income and values.

---

## 4. Output Files

Every run saves results inside the `agent3/output/` directory:
- `simulation_report.json` — Raw simulation telemetry, inner monologues, scores, and questions.
- `persona_comparison_matrix.csv` — Tabular demographic matrix for Excel/data tools.
- `executive_summary.md` — Polished executive report with copy rewrites and campaign verdict.
