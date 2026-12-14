# Adaptive Multi-Agent AI System

Research implementation and supplementary materials for ICIP 2027.

## Research Paper

**Title:** Adaptive Multi-Agent AI System for Synthetic Data Generation and Consumer Persona Simulation: Architecture, Implementation, and Empirical Evaluation

**Paper ID:** 186

**Conference:** International Conference on Information Processing (ICIP 2027)

**Institution:** Priyadarshini College of Engineering, Nagpur, India

## Authors

- Prof. U.A.S. Gani
- Saurabh Sharma
- Sarthak Bankar
- Shree Larokar
- Aditya Tiwari

## Project Overview

This research presents a two-agent AI framework for synthetic tabular data generation and consumer persona simulation.

### Agent 1: Synthetic Data Generation

- Natural language-driven schema generation
- Statistical distribution-based sampling
- Inter-column relationship modeling
- Automated structural validation
- Cloud and local LLM support
- Synthetic dataset evaluation

### Agent 2: Consumer Persona Simulation

- Marketing asset analysis
- Demographic and psychographic persona conditioning
- Purchase intent and resonance scoring
- Population-level consumer simulation
- Generic versus persona-conditioned evaluation

## Technologies

- Python
- Google Gemini API
- NumPy
- Pandas
- SciPy
- Faker
- Scikit-learn
- llama-cpp-python

## Repository Structure

- [Agent 1 – Synthetic Data Generation](Agent1_gemini/)
- [Agent 2 – Consumer Persona Simulation](Persona%20simulation/)

## Installation and Usage

Each agent contains its own README.md, SETUP.md,
requirements.txt, and environment configuration template.

1. Clone this repository.
2. Navigate to the respective agent folder.
3. Install dependencies using:
   pip install -r requirements.txt
4. Copy .env.example to .env.
5. Configure your own Gemini API key.
6. Follow the respective SETUP.md instructions.

## Reproducibility and Supplementary Materials

The repository includes:

- Python implementation of both agents
- Statistical sampling and relationship modeling code
- Persona configurations and prompt templates
- Dependency specifications
- Synthetic datasets
- Analysis notebooks
- Representative experimental outputs
- Technical reports

The original X Education dataset is not redistributed
in this repository. It can be obtained from its
original source:

https://github.com/sahidul-shaikh/lead-scoring-for-education-company

LLM-generated outputs may vary across repeated
executions due to model stochasticity and API updates.
## Limitations

Simulated consumer responses and conversion rates are model-generated estimates and should not be interpreted as validated predictions of actual consumer purchasing behaviour.

## Publication Status

Accepted for oral presentation at ICIP 2027, scheduled for 25–27 February 2027 at Vishwakarma Institute of Technology, Pune, India.
