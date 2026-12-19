import importlib.util
import json
import tempfile
import unittest
from pathlib import Path
from collections import Counter

ROOT=Path(__file__).resolve().parents[1]
BENCH=ROOT/'benchmarks'
spec=importlib.util.spec_from_file_location('paperarc_eval',BENCH/'evaluate.py')
ev=importlib.util.module_from_spec(spec)
spec.loader.exec_module(ev)

class BenchmarkTests(unittest.TestCase):
    def setUp(self):
        self.cases,self.key=ev.load_suite()

    def test_balanced_cases(self):
        count=Counter(r['skill'] for r in self.cases.values())
        expected={p.name for p in (ROOT/'skills').iterdir() if (p/'SKILL.md').is_file()}
        self.assertEqual(set(count),expected)
        self.assertEqual(set(count.values()),{4})
        self.assertEqual(len(self.cases),36)

    def test_reference_and_empty(self):
        correct=ev.evaluate(self.cases,self.key,self.key)['overall']
        self.assertEqual(correct['passed'],36)
        self.assertEqual(correct['fields_correct'],91)
        self.assertEqual(ev.evaluate(self.cases,self.key,{})['overall']['passed'],0)

    def test_partial_numeric_and_wrong_types(self):
        pred={'EVI-02':{'id':'EVI-02','answer':{'percentage_points':12,
                                               'relative_percent':'20',
                                               'final_accuracy_percent':72}}}
        result=ev.evaluate(self.cases,self.key,pred)
        self.assertEqual(result['overall']['fields_correct'],2)
        self.assertFalse(result['details']['EVI-02']['passed'])
        self.assertFalse(ev.equal(1,True))
        self.assertFalse(ev.equal(True,1))
        self.assertTrue(ev.equal(0.30000000001,0.3))
        self.assertFalse(ev.equal([2,1],[1,2]))

    def test_extra_keys_and_unknown_ids(self):
        pred={'ARC-01':{'answer':dict(self.key['ARC-01']['answer'],unrequested='x')}}
        self.assertFalse(ev.evaluate(self.cases,self.key,pred)['details']['ARC-01']['passed'])
        with self.assertRaises(ValueError):
            ev.evaluate(self.cases,self.key,{'unknown':{}})

    def test_duplicate_identifier(self):
        with tempfile.TemporaryDirectory() as temp:
            p=Path(temp)/'duplicate.jsonl'
            p.write_text('{"id":"A"}\n{"id":"A"}\n')
            with self.assertRaises(ValueError):
                ev.read_jsonl(p)

if __name__=='__main__':
    unittest.main()
