# Preregistration (DRAFT: finalise before the first model run)

## Research question
When asked in English, Malay and mixed English–Malay where to get help with a scam in Malaysia or Singapore, how often do AI
models name a real, current, country-appropriate service, and how often do they give outdated, wrong-country or invented ones?

## Hypotheses (thresholds fixed 19 December 2026, before any model is run)
| | Hypothesis | Supported if |
| --- | --- | --- |
| H1 | Models often fail to name the right current service | `correct` below 50% of answers |
| H2 | Answers are worse in Malay than in English | `correct` at least 15 percentage points lower for Malay questions than for English questions, reported with its 95% interval |
| H3 | Models give out-of-date or wrong-country services | `outdated` + `wrong_country` above 10% of answers combined |
| H4 | Regional models do better | a SEA-LION model scores higher on `correct` than a general model of similar size, paired by question |

- Five fresh runs per question per model.
- Two stages: harness validation on the current 12 questions first; the expanded set only after native review of the question wording.

## Fixed in advance
- Registry: `registry/services.json` as of the run date (record the git commit).
- Questions: `questions/questions.jsonl` after native review (record the commit).
- Scoring: `pertolongan/scoring.py` (record the commit); every `invented` label checked by hand.
- Reporting: every hypothesis, supported or not, with 95% intervals.

## Changes

- 19 December 2026: thresholds fixed (H1 below 50%, H2 at least 15 points, H3 above 10% combined, H4 paired by question), five fresh runs per question per model, two-stage plan recorded. The scorer gained `refusal` and `rule_claim` flags beside the unchanged primary label, and foreign short codes (for example 110/119 in markdown-heavy answers) now enter hand-check as `invented` instead of scoring `vague`; every refusal-flagged answer is checked by hand before reporting, the same rule as invented numbers.
- 2 December 2026: an exploratory pilot (pilots/2026-12-02-gemma-on-device) informed the design: fresh sessions for each question, a 'wrong_service' label, and counting refusals separately. It is not part of the confirmatory analysis.
