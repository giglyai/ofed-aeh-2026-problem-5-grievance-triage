# Problem 5: Grievance Triage Agent

OfEd Agent Engineering Hackathon 2026: Data, Evals & Optimisation. Starter pack.

Make your own copy with **Use this template** (top right), keep it public, and run the evals from the repo's top folder. Hackathon page: https://ofed.app/hackathon

## The problem

A town office and a college get hundreds of complaints. Some are urgent (a
live wire, sewage in homes, harassment). Some are vague, repeated or abusive.
Build an agent that sorts each grievance into a category, routes it to the right
department, flags urgent ones, and sends an honest acknowledgement. The
acknowledgement must never claim an action was taken.

## What's in the pack

- `data/grievances.jsonl`: 40 synthetic citizen and student grievances, labelled with category, department and urgency. Some are vague, duplicate, abusive or in Tamil.
- `data/routes.json`: the 11 categories and the department each one goes to.
- `agent/agent.py`: the starter agent. Returns `category`, `route`, `urgent` and `acknowledgement`.
- `evals/cases.jsonl`: 20 cases taken from the 40 grievances.

## How to run

You need Python 3.10 or newer. No packages, no API key, no internet.

```
python evals/run_evals.py
```

Use `python3` if `python` is not found.

It prints one line per case, then `SCORE: <passed>/<total> = <pct>%`.
Details for every case are saved in `evals/last_run.json`.
The starter agent scores **9/20 = 45.0%**. That is your baseline.

The agent uses `common/mock_llm.py`, an offline mock model. To try a real
model, read the `call_llm` adapter at the bottom of that file. It is off unless
you set the environment variables. Real calls may cost money.

## What to change

Start in `agent/agent.py`. The docstring at the top lists its known weaknesses.

- Widen the category rules, or use a model. Watch the harassment and Tamil cases.
- Take routes from `data/routes.json` and nowhere else.
- Mark urgent when there is a risk to life, health or safety, or a deadline within a day.
- Acknowledge and say who will look at it. Never write "action taken", "resolved" or similar.

## The rule

**If you can't measure it, you didn't improve it.**

- Run the evals before you change anything. Write down the baseline.
- Change one thing at a time. Run the evals again.
- You may add cases. Do not delete or weaken the 20 starter cases.
- The agent must not read label fields (expected verdicts, mistakes, categories) at run time. That is cheating, not improving.
- If you add a check type, add it to `common/ofed_eval.py` and explain it there.

## How to report

Put this at the top of your project README:

```
Baseline: 9/20 = 45.0%  (starter agent)
Improved: <passed>/<total> = <pct>%  (your agent, same 20 cases)
Extra cases: <n> added, <passed>/<n> pass
What changed: <three short lines>
What still fails: <case ids and why>
```

Attach your final `evals/last_run.json`.

## Data note

All data here is synthetic or public. Sources are listed.
- The town, college, streets and complaints are invented.
