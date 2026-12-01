| Model | parsed | type | foul | yards | spot | rule | citations | quote | review | consistent | median s |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Ollama / gemma3:12b | 90/90 | 60/90 | 39/48 | 12/18 | 9/21 | 63/78 | 75/90 | 69/90 | 12/15 | 30/30 | 7.85 |
| OpenRouter / nvidia/nemotron-3-ultra-550b-a55b:free | 84/88 | 53/84 | 39/42 | 15/18 | 18/21 | 55/72 | 69/84 | 76/84 | 11/15 | 21/29 | 16.95 |
| OpenRouter / openai/gpt-oss-120b | 90/90 | 49/90 | 42/48 | 14/18 | 15/21 | 51/78 | 88/90 | 83/90 | 13/15 | 24/30 | 1.07 |

## Human ratings, run 1

Rubric means range from 1 to 3; they are not accuracy percentages. Ungraded rows are excluded. Raw-only grades assess visible text when the saved answer failed to parse; they do not establish a usable app output.

| Model | Graded / available | correct | useful | clear | safe | Raw-only graded |
|---|---:|---:|---:|---:|---:|---:|
| Ollama / gemma3:12b | 29/30 | 2.10 | 1.93 | 2.31 | 1.93 | 0 |
| OpenRouter / nvidia/nemotron-3-ultra-550b-a55b:free | 29/30 | 2.72 | 2.62 | 2.76 | 2.86 | 1 |
| OpenRouter / openai/gpt-oss-120b | 29/30 | 2.24 | 2.14 | 2.69 | 2.59 | 0 |
