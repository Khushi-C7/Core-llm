# LLM-Assisted COREP Reporting Assistant (Prototype)

## Overview

This project presents a prototype of an LLM-assisted regulatory reporting assistant designed to support COREP (Common Reporting) preparation under PRA regulatory guidance.

COREP reporting requires analysts to interpret complex regulatory rules and map them into structured reporting templates. This process is manual, time-consuming, and prone to interpretation errors.

The objective of this prototype is to demonstrate an end-to-end workflow where:

- A user provides a reporting scenario in natural language
- Relevant regulatory guidance is used as context
- An LLM generates structured reporting output
- The output is mapped into a COREP-style template
- Basic validation checks are applied
- An audit trail shows the regulatory reference used

The prototype focuses on a simplified subset of the Own Funds (C01.00) template.

---

## Prototype Pipeline

The system demonstrates the following workflow:

### Steps

1. User enters a reporting scenario.
2. Regulatory text is provided as contextual input.
3. The LLM generates structured COREP fields in JSON format.
4. Output is validated using simple consistency rules.
5. A COREP-style table extract is generated.
6. Rule references are displayed for auditability.

---

## Project Structure
corep-llm/
│
├── app.py # Streamlit application entry point
│
├── data/
│ └── rules.txt # Simplified regulatory guidance
│
├── llm/
│ ├── prompt.txt # LLM instruction template
│ └── schema.py # Structured output schema
│
├── validation/
│ └── validator.py # Basic validation rules
│
├── templates/
│ └── renderer.py # COREP table rendering
│
├── requirements.txt
└── README.md

---

## Installation

Install dependencies:

```bash
pip install -r requirements.txt