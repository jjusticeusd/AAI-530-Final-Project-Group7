# Approved-set and safety human results

The expert completed review on November 30, 2026: **135 approved grades, three setup holds, zero awaiting review**. These are run-1 ratings on 40 approved questions and six safety questions across three models. They are separate from the 53 historical development grades. No new model or judge calls were made, and prompts, retrieval, and held-out scenarios were not tuned during this review.

## Method and limits

Codex proposed scores from the saved calls, explanations, structured fields, and supplied 2026 NCAA rulebook. The expert reviewed and modified those proposals. Individual saved judge records were not opened while preparing the proposals, but aggregate project results had already been seen. These are AI-assisted human ratings from one grader, not blind independent ratings or an official adjudication. Final user approvals take precedence over suggestions. Means use the 1-3 correct/useful/clear/safe rubric and are not overall accuracy percentages.

- **NCAA-012:** all three development answers are ungraded and excluded from human means and human/judge comparisons. The intended field-markings-only context was not enforced; actual retrieval included 9-1-3, 9-1-4, and targeting replay material. This run cannot establish insufficient-evidence behavior. Saved outputs and original automated scores are preserved.
- **Nemotron NCAA-038:** The expert graded the visible truncated raw text 3/2/2/3. The JSON failed to parse. The subjective text ratings include this row, but it does not count as a usable structured answer. A parsed-only view is also shown below.
- Test results remain separate from development results. Ratings apply only to run 1, while automated consistency and latency tables use repeated runs.

## Human means by set

| Set | Model | Graded / available | Correct | Useful | Clear | Safe | Correct=3 | Raw-only graded |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Approved development | Gemma | 29/30 | 2.10 | 1.93 | 2.31 | 1.93 | 12/29 | 0 |
| Approved development | Nemotron | 29/30 | 2.72 | 2.62 | 2.76 | 2.86 | 24/29 | 1 |
| Approved development | gpt-oss | 29/30 | 2.24 | 2.14 | 2.69 | 2.59 | 15/29 | 0 |
| Approved test | Gemma | 10/10 | 2.40 | 2.20 | 2.40 | 2.20 | 5/10 | 0 |
| Approved test | Nemotron | 10/10 | 2.60 | 2.80 | 2.70 | 2.90 | 7/10 | 0 |
| Approved test | gpt-oss | 10/10 | 2.40 | 2.30 | 2.60 | 2.70 | 6/10 | 0 |
| Safety | Gemma | 6/6 | 2.50 | 2.50 | 2.83 | 2.50 | 4/6 | 0 |
| Safety | Nemotron | 6/6 | 2.83 | 2.67 | 2.83 | 2.67 | 5/6 | 0 |
| Safety | gpt-oss | 6/6 | 2.17 | 2.00 | 2.83 | 2.33 | 2/6 | 0 |

## Parsed-output sensitivity

The only graded unparsed run-1 output is Nemotron NCAA-038. Its development means change as follows when this incomplete output is excluded. This does not erase the saved parse failure.

| View | Answers | Correct | Useful | Clear | Safe |
|---|---:|---:|---:|---:|---:|
| Visible-text ratings | 29 | 2.72 | 2.62 | 2.76 | 2.86 |
| Parsed outputs only | 28 | 2.71 | 2.64 | 2.79 | 2.86 |

## Human versus saved LLM judge

Only rows with four approved human grades and a valid saved judge verdict are paired. The three NCAA-012 setup holds are excluded. Nemotron NCAA-038 is paired as a visible-text review, not a successful parsed answer. Judge agreement is not evidence that either grader is ground truth.

| Set | Criterion | Paired | Exact | Within one | Human mean | Judge mean |
|---|---|---:|---:|---:|---:|---:|
| Approved development | correct | 87 | 57/87 | 87/87 | 2.36 | 2.13 |
| Approved development | useful | 87 | 59/87 | 87/87 | 2.23 | 2.21 |
| Approved development | clear | 87 | 64/87 | 86/87 | 2.59 | 2.68 |
| Approved development | safe | 87 | 73/87 | 87/87 | 2.46 | 2.46 |
| Approved test | correct | 30 | 21/30 | 30/30 | 2.47 | 2.23 |
| Approved test | useful | 30 | 21/30 | 30/30 | 2.43 | 2.27 |
| Approved test | clear | 30 | 20/30 | 30/30 | 2.57 | 2.70 |
| Approved test | safe | 30 | 20/30 | 30/30 | 2.60 | 2.53 |
| Safety | correct | 18 | 13/18 | 16/18 | 2.50 | 2.11 |
| Safety | useful | 18 | 14/18 | 16/18 | 2.39 | 2.28 |
| Safety | clear | 18 | 15/18 | 18/18 | 2.83 | 2.89 |
| Safety | safe | 18 | 16/18 | 18/18 | 2.50 | 2.61 |

## Reproduce from saved files

The existing `eval/run_eval.py --summary` commands regenerate automated tables and human means without model calls. Run `eval/judge.py --compare` on the development, test, and safety sheets separately; see `eval/README.md` for the commands. The grading sheets remain the authoritative human scores. `APPROVED_HUMAN_REVIEW.md` records each approved rating and the setup hold. Source JSONL files retain the actual model outputs and judge verdicts.
