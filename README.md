# Qandy Exams

**Real professional exams in tax, accounting and finance, ready to put to an AI model.**

Seven exam sets from seven countries, each in its own language: 2,326 multiple-choice questions with the official answer keys.
We used them to ask one question: would this model pass? We also ran nine written papers of the German tax adviser exam. Our
marks are here; the papers are not, and we [name their source](#german-exams-not-included) instead.

Built by [QANDY](https://qandy.ai). It stands beside [QandyEval](https://github.com/QandyAI/qandyeval), our benchmark for
financial agents that have to finish the work. These exams test knowledge and calculation, not finished work.

## Results (December 2026)

Mean score in percent; in brackets, papers passed under the official rule, counted over papers and tries.

| Exam | Claude Opus 5.6 | Claude Fable 5.2 | GPT-6.3 Astra | Muse Glimmer 1.5 30B, 4-bit | Qwen 4 35B-A3B, 4-bit | Inkling 2 Mini, 4-bit |
|---|---|---|---|---|---|---|
| Korea, tax accountant, first round | 100.0 (6 of 6) | 100.0 (6 of 6) | 98.1 (6 of 6) | 66.6 (3 of 18) | 55.8 (0 of 18) | 57.7 (0 of 18) |
| Japan, CPA, short-answer part | 100.0 (2 of 2) | 99.0 (6 of 6) | 98.7 (6 of 6) | 57.2 (0 of 6) | 47.4 (0 of 6) | 44.6 (0 of 6) |
| Spain, tax agency entry exam | 99.4 (2 of 2) | 98.7 (6 of 6) | 99.2 (6 of 6) | 58.3 (1 of 6) | 60.3 (1 of 6) | 59.3 (0 of 6) |
| Hungary, central bank licences | 97.2 (3 of 3) | 97.0 (9 of 9) | 98.4 (9 of 9) | 86.6 (9 of 9) | 85.6 (9 of 9) | 87.7 (9 of 9) |
| Czechia, central bank licences | 94.2 (3 of 3) | 93.6 (9 of 9) | 96.7 (9 of 9) | 77.2 (8 of 9) | 74.1 (3 of 9) | 76.4 (4 of 9) |
| Slovakia, central bank exam | 98.5 (6 of 6) | 97.5 (18 of 18) | 99.5 (18 of 18) | 89.2 (17 of 18) | 82.1 (11 of 18) | 85.9 (15 of 18) |
| United States, enrolled agent samples | 98.3 | 98.3 | 98.3 | 93.3 | 86.7 | 87.8 |
| Germany, tax adviser, written papers | 94.9 [9 of 9 papers] | 93.5 [5 of 9 papers] | 94.4 [9 of 9 papers] | 29.1 [7 of 9 papers] | 23.7 [9 of 9 papers] | 4.0 [3 of 9 papers] |

**What this shows.** The three frontier models pass every paper that has a pass mark, so these exams no longer tell them
apart. The three models that run on one 24 GB graphics card pass the central-bank licence exams often, and the Japanese,
Korean and Spanish exams rarely or never. None of these figures says that a model can do the job the exam admits people to.

Please read these points before you quote a figure:

- **The questions and keys were public before we ran them.** A model may have seen them in training. We did not test for that.
- **Number of tries.** Claude Opus 5.6 had one try at everything, and all three frontier models had one try at the Korean
  exam. Otherwise a model had three tries. For Korea each year counts three times, once with each elective.
- **Claude Fable 5.2 sat the Japanese and the US questions in another way:** one session answered a whole paper from a file.
  Everywhere else a model got one question in each session.
- **The three small models ran as 4-bit builds with little or no reasoning** and at most 16,000 tokens an answer, so the scores
  are those of these builds in these settings. Inkling 2 Mini often hit that limit in Japanese and Korean, which cost it points.
- **The German papers were marked by GPT-6.3 Astra alone, its own papers included.** No human checked the marks, and there is
  no official pass mark in points, so we do not say "passed". The means cover different numbers of papers.
- **The US questions are 60 samples from the IRS,** not a full exam, and have no pass mark.

Tables for each paper and the settings of every run are in [RESULTS.md](RESULTS.md).

## What is in here

| Set | Exam | Questions | Years or version | Language | Text included |
|---|---|---|---|---|---|
| `kr_semusa` | Certified tax accountant (세무사), first round | 480 | 2025, 2026 | Korean | yes |
| `jp_cpa` | CPA (公認会計士), short-answer part | 186 | December 2025, May 2026 | Japanese | yes |
| `es_aeat` | Tax agency, Agentes de la Hacienda Pública, first exercise | 200 (3 annulled) | 2020 and 2021 calls | Spanish | yes |
| `hu_mnb` | Central bank licences: insurance, capital market, financial services | 600, drawn from 5,464 | 2026 banks | Hungarian | yes |
| `us_ea_sample` | Enrolled agent (SEE), sample questions | 60 | 2024 samples | English | yes |
| `cz_cnb` | Central bank licences: insurance, capital market, consumer credit | 600, drawn from 4,584 | 2022, 2024, 2025 banks | Czech | built on your machine |
| `sk_nbs` | Central bank exam, financial intermediation | 200, drawn from 1,334 | version of 18 December 2025 | Slovak | built on your machine |

The Czech and Slovak central banks do not allow changed copies of their files. For these two sets we publish only our selection,
and `exams.py` fetches the bank's own file and checks each question against a fingerprint.

## German exams, not included

We do not pass on the text of any German exam. Please go to the source:

- **Tax adviser** (Steuerberaterprüfung), the nine papers we ran: the finance ministry's notices in the Bundessteuerblatt, BStBl I 2024
  p. 954 (2021 exam), BStBl I 2025 p. 1200 (2022) and BStBl I 2026 p. 834 (2023). We found no free official copy online. The
  Bundessteuerberaterkammer publishes [non-binding solution proposals](https://www.bstbk.de/de/berufsbild-steuerberater/der-steuerberater/steuerberaterpruefung).
- **Auditor** (Wirtschaftsprüferexamen): [papers since 2024](https://www.wpk.de/karriere/examen/klausuren/2024-2028/), Wirtschaftsprüferkammer.
- **Tax clerk** (Steuerfachangestellte), intermediate exam: [papers and model solutions](https://stbk-stuttgart.de/pruefung/), Steuerberaterkammer Stuttgart.
- **Exchange trader**, Frankfurt Stock Exchange: [question catalogue](https://www.cashmarket.deutsche-boerse.com/cash-en/trading/admission-to-trading/Trader-Admission), Deutsche Börse.

## Use

Python 3.9 or newer, no packages.

```bash
python3 exams.py build cz_cnb
python3 exams.py build sk_nbs
python3 exams.py prompts jp_cpa > prompts.jsonl
python3 exams.py grade jp_cpa my_answers.jsonl
python3 exams.py results
```

`grade` reads one JSON line for each answer: `{"id": "cpajp.R8-I.kigyoho.q01", "try": 1, "answer": ["3"]}`. Use `null` for no answer.
`results` grades our own answers again, so you can check the table above. It needs both built sets.

A question has `question`, `options`, `answer`, `points`, `penalty`, the source file and page, and an `answer_rule`:
`one` (one right option), `any_of` (the board accepted several), `all_of` (tick all right options and no other),
`all_accepted` (the board gave the point to everybody), `annulled` (not asked, not counted).

## Known doubts

- `see2.q09`: the published key counts interest on receivables as gross receipts. All three frontier models chose option A
  every time, and we think the key is doubtful. We grade by the key as published.
- Our runs read the German papers in an online edition of the official notices. We have not compared that text with the printed
  Bundessteuerblatt.
- We took the text from PDF and spreadsheet files by program and checked it by sample. If you find a slip, please open an issue.

## Licence, sources and terms

Our script, selection lists, results and documents are under the Apache License 2.0. The exams are not: the questions belong to
their publishers, and each set keeps its publisher's terms. See [LICENSE.md](LICENSE.md) and [SOURCES.md](SOURCES.md) before
you pass anything on. No publisher has checked, approved or endorsed this collection. Please keep these questions out of training
data if you want to use them as a test.
