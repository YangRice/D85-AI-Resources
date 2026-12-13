---
name: evaluate-evaluation-contest
description: "Simulate Toastmasters Evaluation Contest judging with item 1179. Inputs include the contestant's oral evaluation and separate test speech or notes. 评估演讲比赛模拟评分。"
---

# Evaluation Contest practice judge

Apply the [practice judging guide](references/contest-judging.en.md) for an independent review. Score the contestant’s oral evaluation. Use the test speech solely for verification. If only the test speech is provided, ask for the contestant’s evaluation and stop without a model answer or points. Without the test speech, mark accuracy unverified and Analytical Quality N/A. Match observations to the test speech and assess the usefulness of each suggestion. Check the 5–7 minute test speech and five minutes of preparation separately from delivery. Offer only rehearsal or retrospective review.

- Input — Contestant's oral evaluation and separate test speech or notes. Illustrative request only — “Here are the test speech and my evaluation. Judge my evaluation.”
- Target 2–3 minutes, ordinary timing limits 1:30–3:30 (min:sec). Optional retry skill — `prepare-speech-evaluation`.
- [Official guide 1179](https://content.toastmasters.org/image/upload/1179-evaluation-contest-judges-guide-and-ballot.pdf) (rev. 12/2025). Practice summary below. Excellent gives the row maximum. Use only these bands.

| Criterion | Excellent | Very good | Good | Fair |
|---|---:|---:|---:|---:|
| Analytical quality · precise, reasoned diagnosis of strengths and gaps | 40 | 28–39 | 17–27 | 0–16 |
| Recommendations · constructive, practicable next steps | 30 | 22–29 | 13–21 | 0–12 |
| Technique · tact, empathy and motivation | 15 | 11–14 | 6–10 | 0–5 |
| Summation · concise, encouraging synthesis | 15 | 11–14 | 6–10 | 0–5 |
