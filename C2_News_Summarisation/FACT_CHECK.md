# C2 · Factual review of 20 summaries

Codex compared the first 20 T5 outputs in the saved notebook with the full XSum test articles. Seed 42 fixes the order. This review needs independent student verification.

**Seven unsupported, twelve supported, one unclear.** Each row counts once. A change to location, timing, participant or attribution counts as unsupported unless the article supports it. Missing detail alone does not count. Ambiguous phrasing makes this count judgement-dependent.

| Example | BBC ID | Assessment | Evidence |
|---|---|---|---|
| 1 | [34363226](https://datasets-server.huggingface.co/rows?dataset=EdinburghNLP%2Fxsum&config=default&split=test&offset=648&length=1) | Unsupported | Liverpool was the destination. The source does not place the collision there. |
| 2 | [36914724](https://datasets-server.huggingface.co/rows?dataset=EdinburghNLP%2Fxsum&config=default&split=test&offset=5239&length=1) | Unsupported | The article locates the hall in Stockport, Greater Manchester. The summary substitutes Manchester city under a strict location reading. |
| 3 | [40855910](https://datasets-server.huggingface.co/rows?dataset=EdinburghNLP%2Fxsum&config=default&split=test&offset=6601&length=1) | Supported | The description of the child playing before the attack is present. It omits the later memorial. |
| 4 | [32736400](https://datasets-server.huggingface.co/rows?dataset=EdinburghNLP%2Fxsum&config=default&split=test&offset=9764&length=1) | Supported | The proposed US beef exports appear explicitly in the article. |
| 5 | [40648389](https://datasets-server.huggingface.co/rows?dataset=EdinburghNLP%2Fxsum&config=default&split=test&offset=10803&length=1) | Supported | The club and total summer signings match the source. |
| 6 | [39258636](https://datasets-server.huggingface.co/rows?dataset=EdinburghNLP%2Fxsum&config=default&split=test&offset=5718&length=1) | Supported | The table position, stadium and date match. |
| 7 | [38839837](https://datasets-server.huggingface.co/rows?dataset=EdinburghNLP%2Fxsum&config=default&split=test&offset=3987&length=1) | Unclear | The sentence is malformed. The source distinguishes the prosecution concession from a separate jury instruction error. |
| 8 | [32136921](https://datasets-server.huggingface.co/rows?dataset=EdinburghNLP%2Fxsum&config=default&split=test&offset=10585&length=1) | Unsupported | The summary puts the stabbing after the attack. The source describes it as part of the alleged event. |
| 9 | [35523296](https://datasets-server.huggingface.co/rows?dataset=EdinburghNLP%2Fxsum&config=default&split=test&offset=2633&length=1) | Supported | The scans and timing are stated. |
| 10 | [32612168](https://datasets-server.huggingface.co/rows?dataset=EdinburghNLP%2Fxsum&config=default&split=test&offset=5424&length=1) | Unsupported | The dispute was with previous operators. The summary removes the distinction from the current owners. |
| 11 | [33638005](https://datasets-server.huggingface.co/rows?dataset=EdinburghNLP%2Fxsum&config=default&split=test&offset=4288&length=1) | Supported | The charge, court and denial are all reported. |
| 12 | [39654348](https://datasets-server.huggingface.co/rows?dataset=EdinburghNLP%2Fxsum&config=default&split=test&offset=11302&length=1) | Unsupported | The office is given as the victim. Two people died above it. |
| 13 | [39950399](https://datasets-server.huggingface.co/rows?dataset=EdinburghNLP%2Fxsum&config=default&split=test&offset=77&length=1) | Supported | The opening paragraph reports detection over the weekend. |
| 14 | [16222940](https://datasets-server.huggingface.co/rows?dataset=EdinburghNLP%2Fxsum&config=default&split=test&offset=10924&length=1) | Supported | The requested school page and contact route match. The generated text leaves out conditions. |
| 15 | [38389507](https://datasets-server.huggingface.co/rows?dataset=EdinburghNLP%2Fxsum&config=default&split=test&offset=2187&length=1) | Supported | The attribution to the French president and description match. |
| 16 | [30346384](https://datasets-server.huggingface.co/rows?dataset=EdinburghNLP%2Fxsum&config=default&split=test&offset=3000&length=1) | Supported | Spanish researchers are developing a computer system to assist editors. |
| 17 | [35436910](https://datasets-server.huggingface.co/rows?dataset=EdinburghNLP%2Fxsum&config=default&split=test&offset=9498&length=1) | Unsupported | A Scotland Under-21 appearance does not establish captaincy. |
| 18 | [29021180](https://datasets-server.huggingface.co/rows?dataset=EdinburghNLP%2Fxsum&config=default&split=test&offset=1759&length=1) | Supported | The age, return and two earlier loan periods match. |
| 19 | [32713124](https://datasets-server.huggingface.co/rows?dataset=EdinburghNLP%2Fxsum&config=default&split=test&offset=2467&length=1) | Supported | This reproduces the assessment in the opening line. |
| 20 | [36684452](https://datasets-server.huggingface.co/rows?dataset=EdinburghNLP%2Fxsum&config=default&split=test&offset=6113&length=1) | Unsupported | The explanation of past budgets is the journalist's account. The summary presents it as a direct attribution to the speaker. |

To check independently, run the notebook and then run `python review.py` inside this task folder. Open the local manual_review.html and export the judgements. Raw articles remain outside version control.
