# Eval cases

| # | CVE | File | Agent said | Correct | Why |
| - | - | - | - | - | - |
| 1 | CVE-2021-44228 | services/claims-api/pom.xml | P1 | P1 | Actively exploited RCE in code that handles PHI |
| 2 | CVE-2021-44228 | tests/load-test/pom.xml | P3, then P2 | P2 | Test code runs in CI, which holds secrets |
