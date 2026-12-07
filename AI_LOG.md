# AI Log

## 2026-12-07: Agent loop prototype
- **AI suggested:** Claude generated the initial agent loop in spikes/agent.py.
- **What I checked / changed:** (fill in after you run your experiments)


## 2026-12-07: Context-aware priority test
- **Test:** Same CVE (Log4Shell) in claims-api vs tests/load-test.
- **AI result:** P1 vs P3. Context changed the priority as intended.
- **My judgment:** P3 is too low. Test code runs in CI, which holds secrets,
  so an actively exploited RCE there is still P2.
- **Fix planned:** Floor rule (KEV-listed CVEs never below P2) and a runs_in_ci signal.

## 2026-12-07: Nondeterminism + tool description test
- **Test:** Vague tool description ("a tool"), same load-test input.
- **Result:** Model still called the tool (the name and system prompt gave enough context).
  Priority came back P2 this time vs P3 on the previous identical run.
- **Takeaway:** LLM priority is not stable run to run. Plan: temperature=0,
  compute the score in code from tool facts, LLM only explains. Run evals multiple times.