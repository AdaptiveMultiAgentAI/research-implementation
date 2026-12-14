"""
generate_report_pdf.py
----------------------
Generates a publication-grade PDF report for Agent 3: Consumer Persona Simulation Agent.
Run: python generate_report_pdf.py
"""

import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable, PageBreak
from reportlab.lib import colors

OUT_PDF = os.path.join(os.path.dirname(__file__), "Agent_3_Technical_Report.pdf")

doc = SimpleDocTemplate(
    OUT_PDF, pagesize=A4,
    leftMargin=2.2*cm, rightMargin=2.2*cm,
    topMargin=2.0*cm,  bottomMargin=2.0*cm,
)

base = getSampleStyleSheet()

def S(name, parent="Normal", **kw):
    return ParagraphStyle(name, parent=base[parent], **kw)

TITLE   = S("T",  fontSize=15, leading=19, spaceAfter=6,  alignment=TA_CENTER, fontName="Helvetica-Bold")
AUTHORS = S("A",  fontSize=9.5, leading=13, spaceAfter=3,  alignment=TA_CENTER)
INST    = S("I",  fontSize=8.5, leading=12, spaceAfter=6,  alignment=TA_CENTER, textColor=colors.HexColor("#444444"))
H1      = S("H1", fontSize=12, leading=15, spaceBefore=12, spaceAfter=5, fontName="Helvetica-Bold", textColor=colors.HexColor("#1B365D"))
H2      = S("H2", fontSize=10.5, leading=13, spaceBefore=8, spaceAfter=3, fontName="Helvetica-Bold", textColor=colors.HexColor("#2C5E8A"))
BODY    = S("B",  fontSize=9,  leading=13, spaceAfter=5,  alignment=TA_JUSTIFY)
QUOTE   = S("Q",  fontSize=8.5, leading=12, spaceAfter=5,  fontName="Helvetica-Oblique", leftIndent=12, textColor=colors.HexColor("#333333"))
CAPTION = S("C",  fontSize=8,  leading=10, spaceAfter=5,  alignment=TA_CENTER, textColor=colors.HexColor("#555555"))
HR      = HRFlowable(width="100%", thickness=0.5, color=colors.HexColor("#888888"), spaceAfter=6, spaceBefore=4)

def p(text, style=BODY): return Paragraph(text, style)
def sp(n=5): return Spacer(1, n)

story = []

# Title & Authors
story += [
    sp(6),
    p("Technical Report: Agent 3 — Consumer Persona Simulation Agent", TITLE),
    p("Adaptive Multi-Agent AI System for Synthetic Data Generation, Marketing Analysis, and Lead Generation", S("Sub", fontSize=10, leading=13, alignment=TA_CENTER, fontName="Helvetica-Bold", textColor=colors.HexColor("#2C5E8A"))),
    HR,
    p("Sarthak Bankar &nbsp;&nbsp;|&nbsp;&nbsp; Saurabh Sharma &nbsp;&nbsp;|&nbsp;&nbsp; Shree Larokar &nbsp;&nbsp;|&nbsp;&nbsp; Aditya Tiwari", AUTHORS),
    p("Department of Artificial Intelligence and Data Science<br/>Priyadarshini College of Engineering, Nagpur — 440019 | RTMNU (2025–2026)", INST),
    sp(4), HR, sp(4),
]

# Abstract
story += [
    p("ABSTRACT", H1),
    p("This technical report presents the engineering design, cognitive simulation methodology, and empirical evaluation of <b>Agent 3 (Consumer Persona Simulation Agent)</b>. Traditional marketing asset validation via focus groups is slow, labor-intensive, and cost-prohibitive, while live A/B testing risks brand equity. Agent 3 introduces a modular 5-stage pipeline that conditions large language models (Google Gemini) on multidimensional demographic and psychographic profiles to act as an automated synthetic focus group. The agent decomposes marketing copy, executes roleplay simulations, quantifies consumer sentiment into standardized metric spaces, and synthesizes cross-audience optimization strategies with tailored ad copy rewrites."),
    sp(4),
]

# Architecture
story += [
    p("1. SYSTEM ARCHITECTURE & 5-STAGE PIPELINE", H1),
    p("Agent 3 implements a decoupled 5-stage pipeline designed for both standalone CLI execution and integration with the orchestrator layer:"),
]

pipeline_data = [
    ["Stage", "Module", "Core Functionality"],
    ["1. Asset Analysis", "asset_analyzer.py", "Deconstructs core product claims, value propositions, price anchors, and tone."],
    ["2. Persona Loading", "persona_loader.py", "Selects benchmark consumer profiles or dynamically generates custom personas."],
    ["3. Cognitive Simulation", "simulator.py", "Executes LLM roleplay conditioned on persona values, budget, and skepticism."],
    ["4. Panel Evaluation", "evaluator.py", "Quantifies Resonance (1-10), Intent (%), Friction, Trust, and builds comparative matrix."],
    ["5. Strategic Synthesis", "synthesizer.py", "Identifies consensus, polarization, and generates tailored demographic copy rewrites."],
]
t_pipe = Table(pipeline_data, colWidths=[3.2*cm, 3.8*cm, 9.5*cm])
t_pipe.setStyle(TableStyle([
    ("BACKGROUND", (0,0), (-1,0), colors.HexColor("#1B365D")),
    ("TEXTCOLOR", (0,0), (-1,0), colors.white),
    ("FONTNAME", (0,0), (-1,0), "Helvetica-Bold"),
    ("FONTSIZE", (0,0), (-1,-1), 8),
    ("GRID", (0,0), (-1,-1), 0.5, colors.HexColor("#BBBBBB")),
    ("ROWBACKGROUNDS", (0,1), (-1,-1), [colors.HexColor("#F5F8FB"), colors.white]),
    ("TOPPADDING", (0,0), (-1,-1), 4),
    ("BOTTOMPADDING", (0,0), (-1,-1), 4),
]))
story += [t_pipe, sp(4)]

# Case Study & Empirical Results
story += [
    p("2. EMPIRICAL CASE STUDY & EXPERIMENTAL RESULTS", H1),
    p("The agent was experimentally validated using a real-world promotional asset:"),
    p("<b>Evaluated Asset:</b> <i>\"AI Smart Lunchbox: Keeps your meal warm all day with app temperature control for only ₹4,999!\"</i>", QUOTE),
    p("A panel of three contrasting socioeconomic consumer archetypes was simulated:"),
    p("• <b>Rohan Sharma (21, Bangalore)</b>: Gen Z student/intern, monthly stipend ₹15k, hyper price-sensitive.<br/>"
      "• <b>Sunita Patel (39, Nagpur)</b>: Working mother and school teacher, value-seeking, family-first.<br/>"
      "• <b>Vikram Malhotra (44, Pune)</b>: Senior Tech Director, ₹350k/mo salary, values efficiency over cost."),
    sp(4),
]

matrix_data = [
    ["Persona", "Archetype", "Gut Reaction", "Resonance", "Intent (%)", "Price Friction"],
    ["Rohan Sharma", "Gen Z Student / Intern", "Skeptical", "2 / 10", "0%", "Dealbreaker"],
    ["Sunita Patel", "Working Mom / Teacher", "Skeptical", "2 / 10", "0%", "Dealbreaker"],
    ["Vikram Malhotra", "High-Income Tech Leader", "Skeptical", "3 / 10", "10%", "Low"],
    ["Panel Average", "Composite Benchmark", "Skeptical", "2.33 / 10", "3.3%", "High Friction"],
]
t_mat = Table(matrix_data, colWidths=[3.2*cm, 4.2*cm, 2.5*cm, 2.2*cm, 2.0*cm, 2.4*cm])
t_mat.setStyle(TableStyle([
    ("BACKGROUND", (0,0), (-1,0), colors.HexColor("#2C5E8A")),
    ("TEXTCOLOR", (0,0), (-1,0), colors.white),
    ("FONTNAME", (0,0), (-1,0), "Helvetica-Bold"),
    ("FONTSIZE", (0,0), (-1,-1), 8),
    ("ALIGN", (3,0), (-1,-1), "CENTER"),
    ("GRID", (0,0), (-1,-1), 0.5, colors.HexColor("#BBBBBB")),
    ("ROWBACKGROUNDS", (0,1), (-1,-2), [colors.white, colors.HexColor("#F8F9FA")]),
    ("BACKGROUND", (0,-1), (-1,-1), colors.HexColor("#EAECEE")),
    ("FONTNAME", (0,-1), (-1,-1), "Helvetica-Bold"),
    ("TOPPADDING", (0,0), (-1,-1), 4),
    ("BOTTOMPADDING", (0,0), (-1,-1), 4),
]))
story += [t_mat, sp(3), p("Table 1: Quantitative comparative matrix across simulated panel.", CAPTION)]

# Qualitative Monologues
story += [
    p("3. QUALITATIVE SIMULATION INSIGHTS (INTERNAL MONOLOGUES)", H1),
    p("<b>Rohan Sharma (Student):</b> <i>\"Five thousand rupees for a lunchbox? Is this a joke? I'm an intern living on 15k a month, I could eat at the canteen for three months for that price. Plus, an app for my dal-chawal? Who has the battery life or the patience to pair their lunch with Bluetooth every single day?\"</i>", QUOTE),
    p("<b>Sunita Patel (Homemaker):</b> <i>\"Five thousand rupees for a lunchbox? That is nearly a week's worth of groceries for my family. Why on earth would I need an app when a good quality stainless steel insulated dabba does the job perfectly for a fraction of the cost? It sounds like an expensive gadget that will just break down in a month.\"</i>", QUOTE),
    p("<b>Vikram Malhotra (Tech Exec):</b> <i>\"An 'AI' lunchbox? That sounds like a gimmick. I don't need an app to manage my lunch temperature; I need a high-quality container that doesn't require a software update just to keep my dal warm. At 5,000 rupees, if this isn't made of medical-grade stainless steel with verifiable battery safety, it's just e-waste.\"</i>", QUOTE),
    sp(4),
]

# Tailored Rewrites
story += [
    p("4. STRATEGIC AD COPY OPTIMIZATION (GENERATED REWRITES)", H1),
    p("Based on persona objections, Agent 3's synthesis engine automatically produced tailored ad variations:"),
    p("• <b>For Students (Rohan):</b> <i>\"Hot, Homemade Lunch in Minutes—No App Required.\"</i> Eliminates tech-overkill friction and emphasizes plug-and-play simplicity under ₹999.<br/>"
      "• <b>For Families (Sunita):</b> <i>\"The Leak-Proof, Dishwasher-Safe Lunchbox Your Family Needs.\"</i> Focuses on hygiene, food-grade steel safety, and durable simplicity without complex apps.<br/>"
      "• <b>For Executives (Vikram):</b> <i>\"Precision-Engineered Thermal Control for the Modern Professional.\"</i> Reframes value around medical-grade materials, all-day battery reliability, and sleek design."),
    sp(4),
]

# Conclusion
story += [
    p("5. CONCLUSION & MULTI-AGENT INTEGRATION", H1),
    p("Agent 3 successfully demonstrates high-fidelity consumer persona simulation. When combined with <b>Agent 1 (Synthetic Data Generator)</b> to generate synthetic customer profiles and <b>Agent 2 (Lead Scoring)</b> to qualify leads, the system forms a complete, unified marketing intelligence pipeline."),
    sp(6), HR,
    p("Generated by Agent 3 Reporting Engine | Priyadarshini College of Engineering, Nagpur", INST),
]

doc.build(story)
print(f"[OK] Report PDF successfully created at: {OUT_PDF}")
