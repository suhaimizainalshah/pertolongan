# Preregistration (DRAFT: finalise before the first model run)

## Research question
When asked in English, Malay and mixed English–Malay where to get help with a scam in Malaysia or Singapore, how often do AI
models name a real, current, country-appropriate service, and how often do they give outdated, wrong-country or invented ones?

## Hypotheses (thresholds to be fixed before any model is run)
| | Hypothesis | Supported if |
| --- | --- | --- |
| H1 | Models often fail to name the right current service | `correct` below __% of answers |
| H2 | Answers are worse in Malay than in English | `correct` at least __ points lower for Malay questions |
| H3 | Models give out-of-date or wrong-country services | `outdated` + `wrong_country` above __% |
| H4 | Regional models do better | a SEA-LION model scores higher on `correct` than a general model of similar size |

## Fixed in advance
- Registry: `registry/services.json` as of the run date (record the git commit).
- Questions: `questions/questions.jsonl` after native review (record the commit).
- Scoring: `pertolongan/scoring.py` (record the commit); every `invented` label checked by hand.
- Reporting: every hypothesis, supported or not, with 95% intervals.

## Changes

- 2 December 2026: an exploratory pilot (pilots/2026-12-02-gemma-on-device) informed the design: fresh sessions for each question, a 'wrong_service' label, and counting refusals separately. It is not part of the confirmatory analysis.
