# VitalShield

AI agent that triages security findings for a .NET HSA claims service on Azure
and opens draft fix PRs that a human must approve. Portfolio project for an
AI-assisted development role in healthcare. All data is synthetic.

## Structure
- claims-service/: .NET 10 API (target app with planted vulnerabilities)
- ingestion/: Node.js Azure Function that receives GitHub webhooks
- triage-agent/: Python agent with a hand-written tool-calling loop
- mcp-server/: Node.js MCP server exposing triage tools
- spikes/: prototypes (agent.py is the first agent loop)
- infra/: Bicep

## Rules
- I am learning this stack. Explain what you change and why, briefly.
- Never commit .env or secrets. Never push to main; use branches and PRs.
- Every feature needs tests (xUnit, Jest or pytest).
- Agent priority must be computed in code from tool facts; the LLM only explains.
