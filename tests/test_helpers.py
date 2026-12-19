from pathlib import Path
from importlib.util import spec_from_file_location, module_from_spec
from tempfile import TemporaryDirectory
import unittest
import math

ROOT=Path(__file__).resolve().parents[1]

def load(name, skill, file):
    spec=spec_from_file_location(name,ROOT/"skills"/skill/"scripts"/file)
    mod=module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

bib=load("bib","paperarc-discovery","bib_order.py")
paired=load("paired","paperarc-evidence","paired_delta.py")
plot=load("plot","paperarc-visuals","interval_plot.py")

class HelperTests(unittest.TestCase):
    def test_citation_keys(self):
        with TemporaryDirectory() as t:
            root=Path(t)
            (root/"supp.aux").write_text(r"\citation{b,a}\@input{chapter.aux}\citation{c,b}")
            (root/"chapter.aux").write_text(r"\citation{d,c}")
            self.assertEqual(bib.ordered_keys(root/"supp.aux"),["b","a","d","c"])

    def test_wildcard_rejected(self):
        with TemporaryDirectory() as t:
            p=Path(t)/"main.aux"
            p.write_text(r"\citation{*}")
            with self.assertRaises(ValueError):
                bib.ordered_keys(p)

    def test_equal_unit_effects(self):
        vals=paired.effects([
            dict(unit="A",baseline=.1,proposed=.3),
            dict(unit="A",baseline=.2,proposed=.4),
            dict(unit="B",baseline=.3,proposed=.1),
        ])
        n,delta,lo,hi=paired.estimate(vals,1000,.95,123)
        self.assertEqual(n,2)
        self.assertAlmostEqual(delta,0)
        self.assertLessEqual(lo,delta)
        self.assertGreaterEqual(hi,delta)
        self.assertEqual(paired.estimate(vals,1000,.95,123),(n,delta,lo,hi))

    def test_bad_interval(self):
        with self.assertRaises(ValueError):
            plot.parse([dict(label="A",estimate=.2,lower=.3,upper=.4)])
        self.assertEqual(plot.parse([dict(label="A",estimate=.2,lower=.1,upper=.4)]),[("A",.2,.1,.4)])

if __name__=="__main__":
    unittest.main()
