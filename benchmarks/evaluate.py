#!/usr/bin/env python3
"""Offline, deterministic evaluator for PaperArc's synthetic research tasks."""
import argparse
import json
import math
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def read_jsonl(path):
    rows = {}
    with open(path, encoding='utf-8') as handle:
        for lineno, line in enumerate(handle, 1):
            if not line.strip():
                continue
            try:
                record = json.loads(line)
            except json.JSONDecodeError as exc:
                raise ValueError(f'{path}:{lineno}: invalid JSON') from exc
            if not isinstance(record, dict) or not isinstance(record.get('id'), str):
                raise ValueError(f'{path}:{lineno}: record must have a string id')
            if record['id'] in rows:
                raise ValueError(f'{path}:{lineno}: duplicate id {record["id"]}')
            rows[record['id']] = record
    return rows

def equal(actual, expected):
    """Strict booleans and types; ordered lists; numeric tolerance of 1e-7."""
    if type(expected) is bool:
        return type(actual) is bool and actual is expected
    if type(expected) in (int, float):
        return (type(actual) in (int, float) and math.isfinite(actual)
                and math.isclose(actual, expected, rel_tol=1e-7, abs_tol=1e-7))
    if isinstance(expected, list):
        return (isinstance(actual, list) and len(actual) == len(expected)
                and all(equal(a, e) for a,e in zip(actual,expected)))
    return type(actual) is type(expected) and actual == expected

def load_suite(tasks_path=ROOT/'tasks.jsonl', key_path=ROOT/'reference_answers.jsonl'):
    cases, key = read_jsonl(tasks_path), read_jsonl(key_path)
    if set(cases) != set(key) or not cases:
        raise ValueError('task ids and reference ids must match')
    for cid, task in cases.items():
        answer = key[cid].get('answer')
        fields = task.get('answer_fields')
        if (not isinstance(answer,dict) or not isinstance(fields,list)
                or not fields or len(fields) != len(set(fields))
                or set(fields) != set(answer)):
            raise ValueError(f'{cid}: missing or mismatched answer fields')
    return cases, key

def evaluate(cases, key, predictions):
    extra = sorted(set(predictions) - set(cases))
    if extra:
        raise ValueError(f'unknown prediction IDs: {extra}')
    groups = defaultdict(lambda: {'total':0,'passed':0,'fields_correct':0,'fields_total':0})
    details = {}
    for cid,task in cases.items():
        expected = key[cid]['answer']
        supplied = predictions.get(cid,{}).get('answer',{})
        invalid = not isinstance(supplied,dict)
        if invalid:
            supplied = {}
        unknown_fields = sorted(set(supplied)-set(expected))
        wrong = [name for name,v in expected.items() if name not in supplied or not equal(supplied[name],v)]
        passed = not (wrong or unknown_fields or invalid)
        c = groups[task['skill']]
        c['total'] += 1
        c['passed'] += int(passed)
        c['fields_total'] += len(expected)
        c['fields_correct'] += len(expected)-len(wrong)
        details[cid] = {'passed': passed,'incorrect_or_missing':wrong,'unknown_fields':unknown_fields}
    total = {k:sum(x[k] for x in groups.values()) for k in ('total','passed','fields_correct','fields_total')}
    total['case_accuracy'] = total['passed']/total['total']
    total['field_accuracy'] = total['fields_correct']/total['fields_total']
    return {'overall':total,'by_skill':dict(sorted(groups.items())),'details':details}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--predictions',type=Path,help='Agent predictions JSONL')
    p.add_argument('--self-check',action='store_true',help='Exercise evaluator with reference-answer fixture and empty baseline')
    p.add_argument('--output',type=Path,help='Write JSON report in addition to terminal')
    args=p.parse_args()
    if bool(args.predictions) == bool(args.self_check):
        p.error('choose exactly one of --predictions or --self-check')
    cases,key=load_suite()
    try:
        if args.self_check:
            correct=evaluate(cases,key,key)
            empty=evaluate(cases,key,{})
            if correct['overall']['case_accuracy'] != 1 or empty['overall']['case_accuracy'] != 0:
                raise ValueError('self-check failed')
            result={'mode':'fixture_self_check','reference_fixture':correct['overall'],
                    'empty_fixture':empty['overall']}
        else:
            result={'mode':'prediction_evaluation',**evaluate(cases,key,read_jsonl(args.predictions))}
    except ValueError as exc:
        p.error(str(exc))
    raw=json.dumps(result,indent=2)
    print(raw)
    if args.output:
        args.output.write_text(raw+'\n',encoding='utf-8')

if __name__ == '__main__':
    main()
