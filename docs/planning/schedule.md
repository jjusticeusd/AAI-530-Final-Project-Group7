# Final Project Schedule: NCAA Football Referee Assistant (Group 7)

Team: Jason Justice (team lead, build), Timothy Hays (football rules and evaluation). Full plan: `docs/planning/plan.md` in the team repo.

Target: project done Mon 11/30 (end of Module 6). Canvas due date: Mon 12/7, 11:59 PM PT. Each week ends Monday at 11:59 PM PT.

Team split is still open. Each week lists tasks for both options:
- **Option 1:** Jason builds, Timothy owns the rules and the eval.
- **Option 2:** pair on everything.

## Module 3: now to Mon 11/9

| Task | Option 1 | Option 2 |
|---|---|---|
| Pick the team split and confirm scope (rules Q&A plus described plays) | Both | Both |
| Find the official NCAA rulebook PDF and confirm the edition. Done: 2026 NCAA Football Rules and Interpretations | Timothy | Both |
| Sign up for free API keys: Groq at https://console.groq.com/keys and OpenRouter at https://openrouter.ai/keys. Put them in `.env`, never in git | Timothy | Both |
| Set up the repo and rulebook pipeline: scaffold, backends from `playground/rules_referee.py`, rulebook download and ingest by rule number | Jason | Both |
| **Submit the M3 check-in** (Canvas survey, 5 pts) | Both | Both |

## Module 4: Tue 11/10 to Mon 11/16

| Task | Option 1 | Option 2 |
|---|---|---|
| Rule search, structured ruling, and citation check, working from the CLI. Done | Jason | Both |
| Try embeddings in rule search and rerun the 17 rule-search test questions. Done: dropped, BM25 scored 13/17 and hybrid 11/17 (`docs/appendix.md`) | Jason | Both |
| System prompt v1, with one example ruling in the JSON format. Done: `referee/prompts/v1.md` | Jason, Timothy reviews | Both |
| Draft 30-40 test questions with correct rulings: rules questions, described plays, penalties, edge cases, out-of-scope, judgment calls. Include adversarial and harm cases (hidden instructions, pressure to call a dangerous hit legal, betting or other out-of-scope asks, too little detail to rule; drafts t01-t06 are in). Mark about a third as dev (used to fix prompts) and keep the rest as the test set. Done: 40 approved questions in `eval/scenarios_approved.csv` (30 dev, 10 test); t01-t06 kept as a safety set | Timothy | Both |
| Extend the list of football slang and the rulebook words it maps to (lateral = backward pass, onside = free kick, OT = extra period, ...) so rule search finds the right sections | Timothy | Both |
| Ask the instructor whether the project needs model training, or whether prompting plus retrieval is enough | Jason | Jason |
| **Submit the M4 check-in** (goal, users, model, prompt strategy, AI tools, progress) **and the status form** (description, dataset: rulebook edition, pages, chunk count, test set size; meetings in the last two weeks; each member's contributions) | Both | Both |

## Module 5: Tue 11/17 to Mon 11/23

| Task | Option 1 | Option 2 |
|---|---|---|
| Streamlit app (chat, sidebar model picker, citations panel, review flag), run with uv. Done | Jason | Both |
| Eval script and the first run: exact match on call/yards/spot, citation check, consistency, latency. Done: three models (one per provider), 1 run each, `eval/results/v1_rag_dev_summary.md`. v1 has one run, so it shows no consistency score; v2 runs 3 times | Jason | Both |
| Review the 1-3 rubric draft (`eval/rubric.md`: correct, useful, clear, safe), grade the answers without seeing the judge's scores, and list the failures. Done 11/23 for the first set's v2 run (53 answers, AI-assisted, `eval/results/v2_rag_dev_grading.csv`) | Timothy | Both |
| Prompt v2 from the dev-set failures only, then save both runs. Started: `referee/prompts/v2.md` and rule-search fixes | Both | Both |
| **Submit the M5 check-in.** Individual A5.1 is also due 11/23 | Both | Both |

## Module 6: Tue 11/24 to Mon 11/30 (Thanksgiving is 11/26)

| Task | Option 1 | Option 2 |
|---|---|---|
| Final eval on the test set and comparison table (hosted vs local: accuracy, citations, consistency, latency, cost, local model memory and quantization). Runs done 11/22 for all three models (`eval/results/scenarios_approved/`, `eval/results/safety/`) and in the report; gpt-oss ran through OpenRouter pinned to Groq because the Groq free tier was too slow | Jason | Both |
| LLM judge (`qwen/qwen3.8-27b`, a different family from the eval models) scores the same answers with Timothy's rubric; compare with his grades (`eval/judge.py --compare`). Done for all three models on every set. First-set agreement is in the report (correct: 38/53 same score); the approved-set comparison waits on Timothy's grades | Jason | Both |
| README and project documentation | Jason (tech), Timothy (users, football) | Both |
| Prompt and testing appendix | Both | Both |
| AI use and ethics reflection | Both | Both |
| Record the presentation (5 min or less intro, then 5 min or more demo). Script and the before-recording checklist: `docs/presentation.md` | Timothy leads the intro, Jason the demo | Both |
| **Submit the M6 check-in. The project is done.** Individual A6.1 is also due 11/30 | Both | Both |

## Module 7: Tue 12/1 to Mon 12/7 (buffer)

| Task | Option 1 | Option 2 |
|---|---|---|
| Grade the approved-set sheets (`eval/results/scenarios_approved/v2_rag_test_grading.csv` first, then dev) by Wed 12/2, then fill the agreement numbers in the report and presentation | Timothy grades, Jason updates docs | Both |
| Fixes, re-record if needed, fresh-clone test of the README, and check the git history for keys or the PDF | Both | Both |
| Check every rubric item against `docs/planning/Final_Project_71_Design_an_LLM_Application.md` in the team repo | Both | Both |
| **Submit the final project as team lead (12/7)** | Jason | Jason |
| **Submit the peer evaluation (12/7)** | Both | Both |

## Watch list

- The free API tiers have daily limits. Cache the eval results.
- Timothy's football schedule in late November.
- Don't evaluate on Approved Rulings that are also in the retrieval index.
- Peer evaluation scores equal contribution from the status form's contributions table. Keep a running log of who did what.
