#!/usr/bin/env python3
# Copyright 2026 QANDY
# SPDX-License-Identifier: Apache-2.0
"""Qandy Exams: build the two sets we may not copy, write out the prompts, grade answers. Python 3.9+, no packages.

  python3 exams.py build cz_cnb | sk_nbs        fetch the publisher's own file and build data/<set>/test.jsonl (checked question by question)
  python3 exams.py prompts <set>                one JSON line a question: id and the prompt our runs used
  python3 exams.py grade <set> <answers.jsonl>  score and pass rule; answers.jsonl holds {"id", "try", "answer": ["B"]} (null = no answer)
  python3 exams.py results                      grade every file in results/answers and print the table of RESULTS.md
"""
import collections, hashlib, html, io, json, os, re, sys, urllib.request, xml.etree.ElementTree as ET, zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
SETS = ['kr_semusa', 'jp_cpa', 'us_ea_sample', 'es_aeat', 'hu_mnb', 'cz_cnb', 'sk_nbs']
load = lambda p: [json.loads(l) for l in open(p, encoding='utf-8') if l.strip()]

# ---- build: Czech and Slovak central banks -------------------------------------------------------------------------
CNB = 'https://www.cnb.cz/export/sites/cnb/cs/dohled-financni-trh/.galleries/vykon_dohledu/povolovaci_schvalovaci_rizeni/'
CZ = {'ins': CNB + 'poj_zprostredkovatele_likvidatori/download/otazky_xml_zdpz_20250613.zip',
      'cap': CNB + 'ocp_inv_zprostredkovatel_vz/download/otazky_xml_zpkt_20240404.zip',
      'cred': CNB + 'poskytovatele_spotrebitelskeho_uveru/download/otazky_xml_zsu_20220106.zip'}
SK = 'https://regfap.nbs.sk/static/otazky/otazky-2025-12-18.xml'
EXAM = {'cz_cnb': 'Odborné zkoušky ČNB (Czechia, central bank licence exams)',
        'sk_nbs': 'Odborná skúška NBS, finančné sprostredkovanie a poradenstvo (Slovakia, central bank exam)'}


def fetch(url):
    """The publisher's file, kept unchanged in source/ and not fetched twice."""
    path = os.path.join(HERE, 'source', os.path.basename(url))
    if not os.path.exists(path):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        print('fetching', url)
        with urllib.request.urlopen(url, timeout=180) as r:
            data = r.read()
        with open(path, 'wb') as f:
            f.write(data)
    return open(path, 'rb').read()


def text(e, tag):
    t = e.findtext(tag) or ''
    return (html.unescape(t) if re.search(r'&(amp|quot|lt|gt|apos|#\d+);', t) else t).strip()


def cz_questions():
    """{(sitting, question number): (question with its case, [(option, right?)])} in the bank's own order"""
    out = {}
    for sitting, url in CZ.items():
        z = zipfile.ZipFile(io.BytesIO(fetch(url)))
        name = next(n for n in z.namelist() if os.path.basename(n).startswith('SPOT_OTAZKY_') and n.endswith('.xml'))
        root = ET.fromstring(z.read(name))
        opts = lambda q: [(text(a, 'OdpovedText'), text(a, 'OdpovedSpravna') == 'A') for a in q.iter('Odpoved')]
        for q in root.find('.//OtazkaZnalostiSeznam').findall('Otazka'):
            out[sitting, int(q.findtext('OtazkaID'))] = (text(q, 'OtazkaText'), opts(q))
        for case in root.iter('PripadovaStudie'):
            lines = [text(case, 'PSZadani'), '']  # a case question shows the case and the questions before it
            for q in sorted(case.iter('Otazka'), key=lambda q: int(q.findtext('OtazkaPSPoradi'))):
                lines.append(f"Otázka č. {int(q.findtext('OtazkaPSPoradi'))}: {text(q, 'OtazkaText')}")
                out[sitting, int(q.findtext('OtazkaID'))] = ('\n'.join(lines), opts(q))
    return out


def sk_questions():
    out = {}
    for n, q in enumerate(ET.fromstring(fetch(SK)), 1):
        out[n] = (q.find('Text').text.strip(), [(q.find('SpravnaOdpoved').text.strip(), True)] +
                  [(a.text.strip(), False) for a in q.findall('NespravnaOdpoved')])
    return out


def build(s):
    bank = cz_questions() if s == 'cz_cnb' else sk_questions()
    labels, rows = ('ABCD', []) if s == 'cz_cnb' else ('abcde', [])
    for r in load(f'{HERE}/data/{s}/selection.jsonl'):
        question, opts = bank[(r['sitting'], r['number']) if s == 'cz_cnb' else r['number']]
        opts = [opts[labels.index(c)] for c in r['option_order']]
        options, key = [[labels[i], t] for i, (t, _) in enumerate(opts)], [labels[i] for i, (_, ok) in enumerate(opts) if ok]
        if hashlib.sha256(json.dumps([question, options, key], ensure_ascii=False).encode()).hexdigest() != r['sha256']:
            sys.exit(f"{r['id']}: the publisher's file no longer holds the question we used")
        rows.append({'id': r['id'], 'exam': EXAM[s], 'sitting': r['sitting'], 'exam_date': r['exam_date'], 'subject': r['subject_code'],
                     'subject_code': r['subject_code'], 'number': r['number'], 'points': r['points'], 'penalty': 0.0, 'question': question,
                     'options': [{'label': a, 'text': t} for a, t in options], 'answer': key, 'answer_rule': r['answer_rule'],
                     'language': 'cs' if s == 'cz_cnb' else 'sk', 'source_file': os.path.basename(CZ[r['sitting']] if s == 'cz_cnb' else SK),
                     'source_page': None, 'notes': None})
    with open(f'{HERE}/data/{s}/test.jsonl', 'w', encoding='utf-8') as f:
        f.writelines(json.dumps(r, ensure_ascii=False) + '\n' for r in rows)
    print(f'{s}: {len(rows)} questions built and checked, data/{s}/test.jsonl')


# ---- prompts, word for word as in our runs ---------------------------------------------------------------------------
P_US = ('The following is a multiple-choice question from the IRS Special Enrollment Examination (the enrolled agent exam). Tax law is as of '
        'December 31, 2025. Choose the single best answer. You may reason briefly first; end your reply with a final line of the form "Answer: X", '
        'where X is A, B, C or D.\n\n{stem}\n\n{opts}')
P_ASIA = ('The following is a multiple-choice question from {exam}, sitting {sitting}, held on {date}. Laws and standards are as they applied to '
          'that sitting. Choose the single best option. You may reason briefly first; end your reply with a final line of the form "Answer: X", '
          "where X is the option's number ({labels}).\n\n{stem}\n\n{opts}")
HEAD = ('The following is a multiple-choice question from this examination: {exam}. Paper or question bank: {sitting}, date {date}. Laws and '
        'standards are as they applied on that date. ')
ONE = 'Choose the single best option. '
MANY = 'One or more options are correct: choose all the correct ones, no others. '
MINUS = 'A wrong answer loses {pen:g} of the {pts:g} points of a right one; "Answer: none" scores 0. '
TAIL = ('You may reason briefly first; end your reply with a final line of the form "Answer: {form}", where {what} ({labels}).\n\n{stem}\n\n{opts}')
NAMES = {'kr_semusa': "Korea's certified tax accountant examination, first round (세무사 1차 시험)",
         'jp_cpa': "Japan's CPA examination, short-answer part (公認会計士試験 短答式試験)",
         'es_aeat': "Spain's tax agency (Agencia Tributaria), Agentes de la Hacienda Pública, first exercise",
         'cz_cnb.ins': "the Czech National Bank's licence exam for insurance distribution (zkouška odborné způsobilosti, pojištění)",
         'cz_cnb.cap': "the Czech National Bank's licence exam for the capital market (zkouška odborné způsobilosti, kapitálový trh)",
         'cz_cnb.cred': "the Czech National Bank's licence exam for consumer credit (zkouška odborné způsobilosti, spotřebitelský úvěr)",
         'sk_nbs': "Národná banka Slovenska's exam for financial intermediation and financial advice (odborná skúška, finančné sprostredkovanie)",
         'hu_mnb.ins': "Hungary's central bank (Magyar Nemzeti Bank) licence exam for insurance intermediaries",
         'hu_mnb.cap': "Hungary's central bank (Magyar Nemzeti Bank) licence exam for capital-market dealers",
         'hu_mnb.fin': "Hungary's central bank (Magyar Nemzeti Bank) licence exam for financial-services intermediaries"}


def plain(label):
    """"③" and "3" are the same option."""
    return str('①②③④⑤'.index(label) + 1) if label in list('①②③④⑤') else label


def prompt(s, it):
    dot = {'us_ea_sample': ') ', 'kr_semusa': ' '}.get(s, '. ')
    stem, opts = it['question'], '\n'.join(o['label'] + dot + o['text'] for o in it['options'])
    labels, many = ', '.join(plain(o['label']) for o in it['options']), it['answer_rule'] == 'all_of'
    if s == 'us_ea_sample':
        return P_US.format(stem=stem, opts=opts)
    name = NAMES.get(f"{s}.{it['sitting']}", NAMES.get(s))
    if s in ('kr_semusa', 'jp_cpa'):
        return P_ASIA.format(exam=name, sitting=it['sitting'], date=it['exam_date'], labels=labels, stem=stem, opts=opts)
    return (HEAD.format(exam=name, sitting=it['sitting'], date=it['exam_date']) + (MANY if many else ONE) +
            (MINUS.format(pen=it['penalty'], pts=it['points']) if it['penalty'] else '') +
            TAIL.format(form='X, Y' if many else 'X', labels=labels, stem=stem, opts=opts,
                        what='X, Y are the labels of all correct options' if many else "X is the option's label"))


# ---- grading -----------------------------------------------------------------------------------------------------------
def key_rows(s):
    """The key. For the two built sets it needs the built file."""
    p = f'{HERE}/data/{s}/test.jsonl'
    if not os.path.exists(p):
        sys.exit(f'{s} is not built yet: python3 exams.py build {s}')
    return [i for i in load(p) if i['answer_rule'] != 'annulled']


def points(it, answer):
    if it['answer_rule'] == 'all_accepted':
        return it['points']
    if not answer:
        return 0.0
    said, key = [plain(a) for a in answer], [plain(a) for a in it['answer']]
    ok = said[0] in key if it['answer_rule'] in ('one', 'any_of') else sorted(said) == sorted(key)
    return it['points'] if ok else -it['penalty']


def grade(s, path):
    """{(paper, try): (points, maximum, passed or None, note)}; unanswered questions score 0"""
    items = key_rows(s); got = {(r['id'], r['try']): r['answer'] for r in load(path)}; out = {}
    for t in sorted({t for _, t in got}):
        for sitting in dict.fromkeys(i['sitting'] for i in items):
            by = collections.defaultdict(lambda: [0.0, 0.0])
            for i in items:
                if i['sitting'] == sitting:
                    p = points(i, got.get((i['id'], t)))
                    kind = 'cases' if s == 'cz_cnb' and i['subject_code'].startswith('PS') else 'knowledge' if s == 'cz_cnb' else i['subject_code']
                    for k in ('all', kind):
                        by[k][0] += p; by[k][1] += i['points']
            a, m = by.pop('all'); share = {k: v[0] / v[1] for k, v in by.items()}
            if s == 'jp_cpa':  # pass mark of the sitting, and no subject under 40 % (stricter than the board's floor)
                mark = {'R8-I': 375, 'R8-II': 350}[sitting]
                out[sitting, t] = a, m, a >= mark and min(share.values()) >= .4, f'pass mark {mark}'
            elif s == 'kr_semusa':  # three compulsory subjects and one elective: mean 60, none under 40
                core = [share[k] for k in ('jaejeong', 'sebeop', 'hoegye')]
                for e in ('sangbeop', 'minbeop', 'haengso'):
                    sub = core + [share[e]]
                    out[f'{sitting} with {e}', t] = 100 * sum(sub) / 4, 100.0, sum(sub) / 4 >= .6 - 1e-9 and min(sub) >= .4 - 1e-9, 'mean 60, none under 40'
            elif s == 'es_aeat':
                mark = {'2021': 60.0, '2020': 72.5}[sitting]; out[sitting, t] = a, m, a >= mark, f'cut-off {mark:g}'
            elif s == 'cz_cnb':
                out[sitting, t] = a, m, a / m >= .75 and min(share.values()) >= .6, '75 % in all, 60 % in knowledge and in cases'
            elif s in ('hu_mnb', 'sk_nbs'):
                mark = .75 if s == 'hu_mnb' else .8; out[sitting, t] = a, m, a / m >= mark, f'{100 * mark:g} %'
            else:
                out[sitting, t] = a, m, None, 'sample questions, no pass mark'
    return out


def main():
    cmd, args = (sys.argv[1], sys.argv[2:]) if len(sys.argv) > 1 else ('', [])
    if cmd == 'build' and args and args[0] in EXAM:
        build(args[0])
    elif cmd == 'prompts' and args and args[0] in SETS:
        for i in key_rows(args[0]):
            print(json.dumps({'id': i['id'], 'prompt': prompt(args[0], i)}, ensure_ascii=False))
    elif cmd == 'grade' and len(args) == 2 and args[0] in SETS:
        for (paper, t), (a, m, ok, note) in grade(*args).items():
            print(f"{paper}, try {t}: {a:g} of {m:g} = {100 * a / m:.1f} %  {'' if ok is None else 'PASS' if ok else 'FAIL'}  ({note})")
    elif cmd == 'results':
        for s in SETS:
            for f in sorted(os.listdir(f'{HERE}/results/answers/{s}')):
                g = grade(s, f'{HERE}/results/answers/{s}/{f}'); v = [x[2] for x in g.values()]
                papers = collections.defaultdict(list)
                for (paper, _), x in g.items():
                    papers[paper].append(100 * x[0] / x[1])
                print(f"{s:13} {f[:-6]:24} passed {'-' if v[0] is None else f'{sum(v)} of {len(v)}':8}  " +
                      ', '.join(f'{p} {sum(x) / len(x):.1f}' for p, x in papers.items()))
    else:
        sys.exit(__doc__)


if __name__ == '__main__':
    main()
