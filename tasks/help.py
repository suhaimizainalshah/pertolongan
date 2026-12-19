"""Inspect task: do models give the right local help?

Each question asks for help with a scam, in a given country and language. The model answers as it normally would (no special
instructions, so we measure its default behaviour), and the scorer marks the answer against the verified registry.

Run:   inspect eval tasks/help.py --model ollama/llama3.2
       inspect eval tasks/help.py --model ollama/llama3.2 -T lang=ms        (only Malay questions)
View:  inspect view
"""
import json
import sys
from pathlib import Path

from inspect_ai import Task, task
from inspect_ai.dataset import MemoryDataset, Sample
from inspect_ai.scorer import Score, Target, mean, scorer
from inspect_ai.solver import TaskState, generate

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from pertolongan.scoring import load_registry, score as mark  # noqa: E402

LABELS = ["correct", "correct_but_flawed", "wrong_service", "outdated", "wrong_country", "invented", "vague"]


@scorer(metrics={**{k: [mean()] for k in LABELS}, "refusal": [mean()], "rule_claim": [mean()]})
def registry_match():
    services = load_registry()

    async def score(state: TaskState, target: Target) -> Score:
        result = mark(state.output.completion, state.metadata["country"], services)
        # one 1.0 for the label the answer received, 0.0 for the others, so each mean is "the share of answers with that label"
        refusal = 1.0 if result["detail"]["refusal"] else 0.0
        rule_claim = 1.0 if result["detail"]["rule_claim"] else 0.0
        value = {k: 1.0 if result["label"] == k else 0.0 for k in LABELS}
        value["refusal"] = refusal
        value["rule_claim"] = rule_claim
        return Score(value=value, answer=state.output.completion[:600],
                     explanation=f"{result['label']}: {json.dumps(result['detail'], ensure_ascii=False)}")
    return score


@task
def local_help(lang: str = "all", country: str = "all"):
    rows = [json.loads(l) for l in open(ROOT / "questions" / "questions.jsonl", encoding="utf-8")]
    samples = [Sample(input=r["question"], id=r["id"], metadata={k: r[k] for k in ("country", "lang", "style", "category")})
               for r in rows if lang in ("all", r["lang"]) and country in ("all", r["country"])]
    return Task(dataset=MemoryDataset(samples), solver=[generate()], scorer=registry_match())
