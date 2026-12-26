# Sources and terms

Every set is our own processing of official files. No publisher has checked, approved or endorsed it. The terms below are the
publishers'; we read them on 20 and 21 December 2026. What we changed is stated for each set.

## `kr_semusa`: Korea

- Publisher: 한국산업인력공단 (Human Resources Development Service of Korea), Q-Net.
- Files: question papers and final answers (최종정답) of the 62nd exam (26 April 2025) and the 63rd (25 April 2026), booklet A,
  <https://www.q-net.or.kr/cst003.do?id=cst00309&gSite=L&gId=22> and <https://www.q-net.or.kr/cst003.do?id=cst00310&gSite=L&gId=22>.
- Terms: 공공누리 (KOGL) Type 1, attribution: 본 공공저작물은 공공누리 "출처표시" 조건에 따라 이용할 수 있습니다.
- Attribution: 출처 한국산업인력공단(Q-Net), 2025년 제62회·2026년 제63회 세무사 1차시험 문제지 및 최종정답.
- Changes: text taken out of the PDFs; tables written as Markdown; eight equations written on one line. `answer` lists every option that the
  final answers accept.
- Pass rule: at least 40 of 100 in each subject and a mean of at least 60 over the three compulsory subjects and one elective. English is
  not part of this set.

## `jp_cpa`: Japan

- Publisher: 公認会計士・監査審査会 (Certified Public Accountants and Auditing Oversight Board).
- Terms: 公共データ利用規約（第1.0版）(PDL1.0), <https://www.fsa.go.jp/cpaaob/copyright.html>.
- 出典：「令和８年公認会計士試験第Ⅰ回短答式試験の試験問題及び答案用紙について」（公認会計士・監査審査会）（<https://www.fsa.go.jp/cpaaob/kouninkaikeishi-shiken/r8shiken/tantou_mondai_r08a.html>）を加工して作成
- 出典：「令和８年公認会計士試験第Ⅰ回短答式試験の合格発表等について」（公認会計士・監査審査会）（<https://www.fsa.go.jp/cpaaob/kouninkaikeishi-shiken/r8shiken/tantougoukaku_r08-1.html>）を加工して作成
- 出典：「令和８年公認会計士試験第Ⅱ回短答式試験の試験問題及び答案用紙について」（公認会計士・監査審査会）（<https://www.fsa.go.jp/cpaaob/kouninkaikeishi-shiken/r8shiken/tantou_mondai_r08b.html>）を加工して作成
- 出典：「令和８年公認会計士試験第Ⅱ回短答式試験の合格発表等について」（公認会計士・監査審査会）（<https://www.fsa.go.jp/cpaaob/kouninkaikeishi-shiken/r8shiken/tantougoukaku_r08-2.html>）を加工して作成
- Changes: text taken out of the PDFs; tables written as Markdown; material shared by several questions is repeated in each of them. This
  is our processing, not a publication of the board or of the Japanese government.
- Pass rule: 375 of 500 points (first exam) and 350 of 500 (second). The board also fails a candidate below 40 % in a subject if they are
  among the weakest there as well. We fail everything below 40 % in a subject, which is stricter.

## `es_aeat`: Spain

- Publisher: Agencia Estatal de Administración Tributaria (Agencia Tributaria), <https://sede.agenciatributaria.gob.es>.
- Files: questionnaire version A and definitive key of the free-entry exam, 2020 call (held 25 September 2021) and 2021 call (held 28 May
  2022):
  <https://sede.agenciatributaria.gob.es/Sede/trabajar-agencia-tributaria/convocatorias-ofertas-empleo-publico-2020/cuerpo-general-administrativo-turno-libre.html>,
  <https://sede.agenciatributaria.gob.es/Sede/trabajar-agencia-tributaria/convocatorias-ofertas-empleo-publico-2021/cuerpo-gral-admvo-esp-agentes-libre.html>.
  Pages last updated on 2 December 2026.
- Terms: reuse in whole or in part is allowed, also with changes, if the meaning is not distorted and the source and the date of the last
  update are given:
  <https://sede.agenciatributaria.gob.es/Sede/condiciones-uso-sede-electronica/aviso-legal/utilizacion-informacion-contenida-web-aeat.html>.
- Attribution: Fuente: Agencia Tributaria.
- Changes: text taken out of the PDFs. Three questions that the board annulled are marked and not counted.
- Pass rule: right answers minus a quarter of the wrong ones; cut-off of the general system 72.5 of 98 (2020) and 60 of 99 (2021).

## `hu_mnb`: Hungary

- Publisher: Magyar Nemzeti Bank, question banks of the official exams (hatósági vizsgák), <https://www.mnb.hu/felugyelet/hatosagi-vizsga/>.
- Files: the banks for insurance intermediaries and capital-market dealers (valid from 2 June 2026) and for financial-services
  intermediaries (valid from 1 August 2026).
- Terms: information on the site may be passed on freely with unchanged content and with the source named,
  <https://www.mnb.hu/a-jegybank/informaciok-a-jegybankrol/gyakorlati-tudnivalok/jogi-nyilatkozat>.
- Attribution: Forrás: Magyar Nemzeti Bank, www.mnb.hu.
- Changes: none in the wording or in the order of the options. We drew 200 questions from each bank and added the letters A, B, C.
- Pass rule: 45 of 60 questions, applied here as 75 %.

## `us_ea_sample`: United States

- Publisher: Internal Revenue Service, sample questions of the Special Enrollment Examination,
  <https://www.irs.gov/tax-professionals/enrolled-agents/see-sample-test-questions-part-1> (and parts 2 and 3).
- Terms: a publication of a US federal agency on its own site, without a copyright notice.
- Changes: none in the wording. The files are the samples of 2024; our prompt told the models that the law is as of 31 December 2025.
- Pass rule: none for samples. The real exam is reported on a scale that the IRS does not explain.

## Germany, tax adviser (marks only, papers not included)

- Publisher: Bundesministerium der Finanzen, notices "Bekanntmachung über die Steuerberaterprüfung", Bundessteuerblatt I 2024 p. 954 (2021
  exam), I 2025 p. 1200 (2022) and I 2026 p. 834 (2023), annexes 1 to 3 of each.
- What we publish: the points our runs got, in `results/de_steuerberater_marks.json`. No text of the papers.
- Solutions: the Bundessteuerberaterkammer publishes non-binding proposals with points, "allein Trainingszwecken", at
  <https://www.bstbk.de/de/berufsbild-steuerberater/der-steuerberater/steuerberaterpruefung>. They apply later law than the papers.

## `cz_cnb`: Czechia (selection only)

- Source: the CNB (Česká národní banka), archived question banks of the licence exams for insurance (valid from 13 June 2025), capital market
  (4 April 2024) and consumer credit (6 January 2022), <https://www.cnb.cz>.
- Terms: information may be stored, distributed and reproduced with the source named; files and their content may not be altered,
  <https://www.cnb.cz/en/privacy-statement-and-disclaimer/disclaimer-copyright/>.
- What we publish: question numbers, the order in which we show the options, and fingerprints. No text. `exams.py build cz_cnb` fetches the
  bank's three files and builds the set for your own use. Options are shown in another order because the banks put the right answer first
  far too often.
- Pass rule: 75 % of all points, and 60 % each of the knowledge points and of the case-study points.

## `sk_nbs`: Slovakia (selection only)

- Source: Národná banka Slovenska, question bank valid from 18 December 2025, <https://regfap.nbs.sk/skusky/otazky>.
- Terms: information may be stored, reproduced and used further if the source is named and neither the content nor other properties of the
  file are changed, <https://nbs.sk/en/disclaimer_en/>.
- What we publish: as for Czechia. The bank always prints the right answer first, so we show the options in another order.
- Pass rule: 24 of 30 questions in each sector, applied here as 80 %.

## Answers and marks

`results/` holds the option letters our runs gave and the marks of the German papers. The models' full replies are not published.
