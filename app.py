import streamlit as st
import json
import os
from openai import OpenAI

# -----------------------------
# CONFIG
# -----------------------------
RULES_PATH = "data/rules.txt"

api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=api_key) if api_key else None


# -----------------------------
# LOAD REGULATORY TEXT
# -----------------------------
def load_rules():
    try:
        with open(RULES_PATH, "r", encoding="utf-8") as f:
            return f.read()
    except:
        return "No regulatory text found."


# -----------------------------
# LLM OR DEMO OUTPUT
# -----------------------------
def generate_corep_output(scenario, rules_text):

    # -------- DEMO MODE --------
    if client is None:
        return """
{
  "CET1 Capital": 100,
  "AT1 Capital": 20,
  "Tier2 Capital": 10,
  "Total Own Funds": 130,
  "rule_reference": "PRA Rulebook – Own Funds Article OF1"
}
"""

    # -------- REAL LLM MODE --------
    prompt = f"""
You are a regulatory reporting assistant.

Using ONLY the regulatory text below,
populate the COREP reporting fields.

If information is missing, return null.
Return JSON ONLY.

Regulatory Text:
{rules_text}

Reporting Scenario:
{scenario}

Required Output Format:

{{
  "CET1 Capital": "",
  "AT1 Capital": "",
  "Tier2 Capital": "",
  "Total Own Funds": "",
  "rule_reference": ""
}}
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You produce structured regulatory outputs."},
            {"role": "user", "content": prompt}
        ],
        temperature=0
    )

    return response.choices[0].message.content


# -----------------------------
# VALIDATION
# -----------------------------
def validate_output(data):
    warnings = []

    try:
        cet1 = float(data.get("CET1 Capital", 0))
        at1 = float(data.get("AT1 Capital", 0))
        tier2 = float(data.get("Tier2 Capital", 0))
        total = float(data.get("Total Own Funds", 0))

        if total != (cet1 + at1 + tier2):
            warnings.append(
                "Total Own Funds does not equal CET1 + AT1 + Tier2"
            )

    except:
        warnings.append("Validation skipped (non-numeric values).")

    return warnings


# -----------------------------
# STREAMLIT UI
# -----------------------------
st.set_page_config(page_title="COREP LLM Assistant", layout="wide")

st.title("LLM-Assisted COREP Reporting Prototype")

if client is None:
    st.warning("Running in DEMO MODE (No API key detected)")

st.markdown(
"""
This prototype demonstrates:

Input → Regulation → LLM → Structured Output → Validation → Template → Audit
"""
)

scenario = st.text_area(
    "Describe reporting scenario",
    height=150,
    placeholder="Example: Bank has CET1 capital of 100, AT1 of 20 and Tier2 of 10..."
)

if st.button("Generate COREP Report"):

    if not scenario.strip():
        st.warning("Please enter a reporting scenario.")
        st.stop()

    rules_text = load_rules()

    with st.spinner("Generating report..."):
        raw_output = generate_corep_output(scenario, rules_text)

    st.subheader("Raw LLM Output")
    st.code(raw_output, language="json")

    # -------- PARSE JSON --------
    try:
        data = json.loads(raw_output)
    except:
        st.error("LLM output is not valid JSON.")
        st.stop()

    # -------- VALIDATION --------
    warnings = validate_output(data)

    # -------- TEMPLATE --------
    st.subheader("COREP Template Extract")

    table_data = {
        "Field": [
            "CET1 Capital",
            "AT1 Capital",
            "Tier2 Capital",
            "Total Own Funds"
        ],
        "Value": [
            data.get("CET1 Capital"),
            data.get("AT1 Capital"),
            data.get("Tier2 Capital"),
            data.get("Total Own Funds")
        ]
    }

    st.table(table_data)

    # -------- WARNINGS --------
    if warnings:
        st.subheader("Validation Warnings")
        for w in warnings:
            st.warning(w)

    # -------- AUDIT --------
    st.subheader("Audit Log")
    st.write("Rule Reference Used:")
    st.info(data.get("rule_reference", "Not provided"))