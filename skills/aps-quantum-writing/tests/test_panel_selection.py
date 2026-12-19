"""Panel-level guidance is optional and independent of chart family."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from mechanism_review import review_views
from validate_figure_plan import validate
from check_evidence import audit
from figure_sequence import audit as sequence


class PanelPlacement(unittest.TestCase):
    def setUp(self):
        self.visible = dict(id='timing', visual_use='relation',
                            visible_relation='The return moves with boundary distance.')
        self.values = dict(id='records', visual_use='endpoint')

    def test_mixed_figure_flags_only_lookup_panel(self):
        notes=[]
        self.assertEqual(validate(dict(panels=[self.visible, self.values]), notes=notes), [])
        self.assertIn('Main panel 2 (records)',str(notes))
        self.assertNotIn('timing',str(notes))
        self.assertIn('table',str(notes))
        self.assertIn('appendix',str(notes))

    def test_sequence_can_describe_a_mixed_composite(self):
        plan={'figures':[dict(self.visible,panels=[self.visible,self.values])]}
        result=sequence(plan)
        self.assertFalse(result['errors'])
        self.assertIn('panel 2 (records)', str(result['review']))
        self.assertNotIn('panel 1 (timing)', str(result['review']))

    def test_ledger_can_flag_summary_beside_another_result(self):
        rows=[dict(r,place='main_figure') for r in (self.values,self.visible)]
        errors,notes=audit({'items':rows})
        self.assertFalse(errors)
        self.assertIn('records',str(notes))
        self.assertIn('endpoint',str(notes))

    def test_table_and_appendix_do_not_get_figure_advice(self):
        for where in ('main_table','main_text','appendix','supplement','archive'):
            self.assertEqual(review_views([dict(self.values,place=where)]),([],[]))
        for where in ('appendix','supplement'):
            notes=[]
            self.assertEqual(validate({'place':where,'panels':[self.values]},notes=notes),[])
            self.assertFalse(notes)

    def test_contrast_does_not_depend_on_the_plot_family(self):
        for form in ('points','trace','sticks','bars','intervals','diagram','other'):
            self.assertEqual(review_views([dict(self.visible,form=form,source='summary')]),([],[]))
            self.assertEqual(review_views([{'form':form}]),([],[]))
            self.assertIn('table',str(review_views([dict(self.values,form=form)])[1]))
        self.assertIn('table',str(review_views([dict(source='summary')])[1]))
        self.assertEqual(review_views([dict(source='summary',visible_relation='Ordering switches at threshold.')]),([],[]))

    def test_missing_relationship_is_advisory_in_short_plans(self):
        p={'panels':[dict(visual_use='relation')]}
        notes=[]
        self.assertFalse(validate(p,notes=notes))
        self.assertIn('visible_relation',str(notes))
        self.assertFalse(validate({'panels':[dict(claim='Witness at a fixed field')]}))
        self.assertTrue(review_views([self.values],strict=True)[0])
