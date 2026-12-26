from pathlib import Path
import importlib.util
import copy
import json
import unittest
from collections import Counter

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("sequence", ROOT / "scripts/figure_sequence.py")
s = importlib.util.module_from_spec(spec)
spec.loader.exec_module(s)


class SequenceTests(unittest.TestCase):
    def setUp(self):
        self.plan = json.loads((ROOT/"assets/planning/sequence.example.json").read_bytes())

    def test_evidence(self):
        seq = json.loads(s.LEDGER.read_bytes())
        papers = json.loads((ROOT/"evidence/palette-studies/records.json").read_bytes())
        self.assertEqual([(x['id'],x['title'],x['doi']) for x in seq],
                         [(x['id'],x['title'],x['doi']) for x in papers])
        self.assertEqual(len(set(x["title"] for x in seq)),100)
        self.assertEqual(Counter(f["span"] for x in seq for f in x["figures"]),
                         dict(single=212,double=210,page=31,wrap=5,adjacent=2,unknown=61))
        for x in seq:
            self.assertEqual([q['n'] for q in x['figures']], list(range(1,len(x['figures'])+1)))
            self.assertTrue(set(x['diagram_figs']) <= {q['n'] for q in x['figures']})
            self.assertEqual(x['diagram']=='neither',not x['diagram_figs'])
            self.assertIn(x['diagram'], s.DIAGRAMS)
            self.assertTrue(x['source'].startswith('https://'))
            for f in x['figures']:
                if f['span']!='unknown':
                    self.assertGreater(f['page'],0)
        self.assertEqual(len(list(s.select(seq, venue='PRB'))),5)
        self.assertTrue('FlashAttention' in s.brief(next(s.select(seq,['M10']))))

    def test_draft(self):
        a=s.audit(self.plan)
        self.assertFalse(a["errors"])
        self.assertTrue(a["review"])

    def test_repetition_can_be_appropriate(self):
        p=self.plan
        p['figures'] = [dict(copy.deepcopy(p['figures'][0]),id=str(i),layout='1x3',reviewed=True) for i in range(3)]
        p.update(proof='Composed example',uniform_reason='Same times for different offsets.')
        self.assertTrue(any('Repeated layout' in t for t in s.audit(p)['review']))
        for f in p['figures']:
            f.update(family='offset',repeat_reason='Matched timing for three offsets.',alignment='Same time scale.')
        self.assertFalse(s.audit(p)['review'])
        del p['uniform_reason']
        self.assertIn('Uniform width', str(s.audit(p)['review']))
        self.assertFalse(s.audit(p)['errors'])

    def test_guard_bound_palette_and_decoration(self):
        f=self.plan['figures'][1]
        f.update(bound=True,marks=['diamond','star'],colors={'echo':'magenta'})
        a=s.audit(self.plan)
        self.assertTrue(any("bound" in msg for msg in a['errors']))
        self.assertIn('changed colors',str(a['review']))
        self.assertIn('marker',str(a['review']))
        f.update(bound_key='Arrow to larger errors.')
        self.assertFalse(s.audit(self.plan)['errors'])

    def test_zero_figures_and_bad_inputs(self):
        self.plan.update(diagram='neither',figures=[],diagram_reason='All steps are symbolic.')
        self.assertFalse(s.audit(self.plan)['errors'])
        self.plan.update(diagram='workflow')
        self.assertIn('Diagram decision', str(s.audit(self.plan)['review']))
        self.assertTrue(s.audit(self.plan, strict=True)['errors'])
        for x in [None,{},[],{'figures':[None]},{'figures':[{'colors':False}]}]:
            self.assertTrue(s.audit(x)['errors'])
