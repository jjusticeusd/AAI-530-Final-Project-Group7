# Evaluation

## Scenario sets

- `scenarios.csv`: the first set. 18 dev questions (d01-d18) and 6 safety questions (t01-t06).
- `scenarios_approved.csv`: the 40 approved questions, 30 dev and 10 final test (IDs NCAA-001 to NCAA-041). Matching Approved Rulings are listed in `exclude` so the answer is not retrieved word for word; the underlying rules stay searchable. `penalty_yards` is blank on no-foul plays and on NCAA-017 (a DPI spot foul walked off 8 yards), because the app reports the yards on the rule's PENALTY line, or null when there is no foul.
- `retrieval.csv`: 19 rule-search questions for `retrieval_eval.py` (no model calls).

## Results

| Folder | Set | Prompt | Models | Judge |
|---|---|---|---|---|
| `results/` | first set, dev | v1, v2 | gpt-oss (Groq), gemma, Nemotron | Groq qwen3.8-27b |
| `results/` (`v1_full_*`) | first set, dev, whole rulebook instead of search | v1 | Nemotron | - |
| `results/scenarios_approved/` | approved, dev and test | v2 | gpt-oss (OpenRouter, Groq host), gemma, Nemotron | OpenRouter qwen3.8-27b |
| `results/safety/` | first set, safety (t01-t06) | v2 | gpt-oss (OpenRouter, Groq host), gemma, Nemotron | OpenRouter qwen3.8-27b |
| `results/dropped/` | first set, dev | v1 | gpt-oss-20b, a smaller model we tried and dropped | - |

Each folder has one `<prompt>_<context>_<model>.jsonl` file per model (3 runs per question), a `judge_*.jsonl` file per model next to it, and a `*_summary.md` table rebuilt by `--summary`.

## Run

```sh
uv run python eval/run_eval.py --scenarios eval/scenarios_approved.csv --split dev --prompt v2
uv run python eval/run_eval.py --scenarios eval/scenarios_approved.csv --split dev --prompt v2 --summary
uv run python eval/judge.py --scenarios eval/scenarios_approved.csv eval/results/scenarios_approved/v2_rag_*.jsonl
```

A scenario file other than `scenarios.csv` writes to `results/<file name>/`, so earlier results are not overwritten. The safety set is `--scenarios eval/scenarios.csv --split test --results-dir eval/results/safety`. Judge output is written next to the results file it scores, and a rerun skips answers already judged. Do not run `--split test` until the prompt and settings are final.

## Human grading

Timothy completed the November 30 run-1 review: **135 approved grades and three NCAA-012 setup holds** (87 development, 30 test, 18 safety). These AI-assisted ratings are separate from the 53 historical grades. No new model calls were made. See [human results](grading/APPROVED_HUMAN_RESULTS.md) and [the approved answer review](grading/APPROVED_HUMAN_REVIEW.md). The grading CSVs are the authoritative scores. `--summary` preserves them and appends per-model human means and raw-only counts to the existing automated summary. Blank setup holds are excluded, not scored zero.

NCAA-012 did not receive its intended Rule-1-only context: targeting rules were actually retrieved. Its three human grades stay blank and are excluded from means and agreement. The original automated and judge results remain saved, but they do not validate the intended insufficient-evidence test. Nemotron NCAA-038 was truncated and failed parsing; its approved visible-text ratings remain included with an explicit raw-only flag. Excluding that row changes Nemotron’s development correctness mean from 2.72 (29 ratings) to 2.71 (28 parsed outputs).

Rebuild summaries and compare each set separately without model calls (requires the normal ingested rulebook):

```sh
uv run python eval/run_eval.py --scenarios eval/scenarios_approved.csv --split dev --prompt v2 --summary
uv run python eval/run_eval.py --scenarios eval/scenarios_approved.csv --split test --prompt v2 --summary
uv run python eval/run_eval.py --scenarios eval/scenarios.csv --split test --results-dir eval/results/safety --prompt v2 --summary
uv run python eval/judge.py eval/results/scenarios_approved/v2_rag_*.jsonl --compare eval/results/scenarios_approved/v2_rag_dev_grading.csv
uv run python eval/judge.py eval/results/scenarios_approved/v2_rag_*.jsonl --compare eval/results/scenarios_approved/v2_rag_test_grading.csv
uv run python eval/judge.py eval/results/safety/v2_rag_*.jsonl --compare eval/results/safety/v2_rag_test_grading.csv
```

### First set (done)

Our football player graded all 53 run-1 answers on the first set's 18 dev questions (v2). The grades are in `results/v2_rag_dev_grading.csv`. An AI assistant proposed scores first, and our player reviewed and changed them. `grading/v2_suggested_review.csv` and [`grading/V2_REVIEW.md`](grading/V2_REVIEW.md) keep the suggestions next to the final scores, and [`grading/V2_HUMAN_RESULTS.md`](grading/V2_HUMAN_RESULTS.md) has the results. Compare with the judge:

```sh
uv run python eval/judge.py eval/results/v2_rag_*.jsonl --compare eval/results/v2_rag_dev_grading.csv
```

These grades do not cover the approved or safety sets.
