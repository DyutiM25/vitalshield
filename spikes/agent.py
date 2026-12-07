"""
Tiny triage agent: the seed of VitalShield.
LLM + loop + tools, no framework.

Setup:
    pip install -r requirements.txt
    export GEMINI_API_KEY=...   # or: set -a && source .env && set +a
    .venv/bin/python agent.py
"""
import json
import os

from openai import OpenAI

client = OpenAI(
    api_key=os.environ["GEMINI_API_KEY"],
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)
MODEL = "gemini-2.5-flash"   # free tier, OpenAI-compatible endpoint
# MODEL = "gpt-4o-mini"      # cheap and good enough for learning
MAX_STEPS = 5              # safety stop so the loop can't run forever

# ---------- Fake tools (hardcoded data for now) ----------
FAKE_CVES = {
    "CVE-2021-44228": {
        "name": "Log4Shell",
        "cvss": 10.0,
        "known_exploited": True,   # on the CISA KEV list
        "package": "log4j-core",
        "fixed_in": "2.17.1",
    }
}

FAKE_CLASSIFICATION = {
    "services/claims-api/pom.xml": "PHI",   # touches member health data
    "tests/load-test/pom.xml": "none",      # test-only code
}

def lookup_vulnerability(cve_id):
    return FAKE_CVES.get(cve_id, {"error": f"{cve_id} not found"})

def get_data_classification(file_path):
    return {"file": file_path, "classification": FAKE_CLASSIFICATION.get(file_path, "unknown")}

# Map tool names to real Python functions (the harness uses this)
TOOL_FUNCTIONS = {
    "lookup_vulnerability": lookup_vulnerability,
    "get_data_classification": get_data_classification,
}

# What the MODEL sees: name, description, JSON schema for arguments
TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "lookup_vulnerability",
            "description": "Get details about a CVE: severity score, whether it is actively exploited, affected package and fixed version.",
            "parameters": {
                "type": "object",
                "properties": {"cve_id": {"type": "string", "description": "e.g. CVE-2021-44228"}},
                "required": ["cve_id"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_data_classification",
            "description": "Check whether a file in the codebase handles PHI (health data), financial data, or nothing sensitive.",
            "parameters": {
                "type": "object",
                "properties": {"file_path": {"type": "string"}},
                "required": ["file_path"],
            },
        },
    },
]

SYSTEM_PROMPT = (
    "You are a security triage assistant for a healthcare payments company. "
    "Use the tools to gather facts before answering. Give a priority from P1 (fix now) "
    "to P4 (low), and explain why in 2-3 sentences. Rate higher if the code touches PHI "
    "or financial data, or if the vulnerability is actively exploited."
)

# ---------- The harness: the agent loop ----------
def run_agent(question):
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": question},
    ]

    for step in range(MAX_STEPS):
        response = client.chat.completions.create(model=MODEL, messages=messages, tools=TOOLS)
        msg = response.choices[0].message
        messages.append(msg)   # keep history: the API is stateless

        # No tool calls means the model has its final answer -> stop the loop
        if not msg.tool_calls:
            return msg.content

        # The model asked for tools. The HARNESS decides and runs them.
        for call in msg.tool_calls:
            name = call.function.name
            args = json.loads(call.function.arguments)
            print(f"  step {step + 1}: {name}({args})")

            fn = TOOL_FUNCTIONS.get(name)
            result = fn(**args) if fn else {"error": f"unknown tool {name}"}  # guardrail

            messages.append({
                "role": "tool",
                "tool_call_id": call.id,
                "content": json.dumps(result),
            })

    return "Stopped: hit max steps. Flag this finding for a human."


if __name__ == "__main__":
    question = "A scan found CVE-2021-44228 in services/claims-api/pom.xml. How risky is this?"
    print(f"Q: {question}\n")
    print("\nA:", run_agent(question))