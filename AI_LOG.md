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

## 2026-12-07: Nondeterminism test
- **Test:** Ran the same question (Log4Shell in tests/load-test/pom.xml) twice with no changes.
- **AI result:** P3 on the first run, P2 on the second.
- **My judgment:** The priority isn't stable between runs, so the LLM can't be the
  source of truth for the score. P2 is the correct answer here.
- **Fix planned:** Compute the priority score in code from the tool results; the
  model only explains it.
