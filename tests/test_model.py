import importlib.util
from pathlib import Path
import unittest
spec=importlib.util.spec_from_file_location('model',Path(__file__).resolve().parents[1]/'custom_components/techathome_covers/model.py')
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
class ModelTests(unittest.TestCase):
    def test_empty(self):
        d=m.summarize([]);self.assertEqual(d['total'],0);self.assertIsNone(d['position_average']);self.assertEqual(m.status(d),'Sem estores')
    def test_partition(self):
        d=m.summarize([('open',50),('closed',0),('opening',20),('closing',70),('unknown',100),('unavailable',100)])
        self.assertEqual([d[k] for k in m.STATES],[1,1,1,1,2]);self.assertEqual(d['total'],6);self.assertEqual(d['position_average'],35)
    def test_missing_position(self):
        d=m.summarize([('open',None),('closed',None)]);self.assertIsNone(d['position_average']);self.assertEqual(d['open'],1)
    def test_invalid_positions(self):
        d=m.summarize([('open',x) for x in [-1,101,True,'50',float('nan'),float('inf'),50]]);self.assertEqual(d['position_known'],1);self.assertEqual(d['position_average'],50)
    def test_closed(self):
        self.assertEqual(m.status(m.summarize([('closed',0)])),'Tudo Fechado')
    def test_unavailable(self):
        self.assertEqual(m.status(m.summarize([('unknown',None)])),'Tudo Indisponível')
    def test_motion(self):
        d=m.summarize([('opening',10),('closing',80)]);self.assertEqual(d['open'],0);self.assertIn('em abertura',m.status(d));self.assertIn('em fecho',m.status(d))
    def test_position_only(self):
        self.assertNotEqual(m.summarize([('open',25)])['position_average'],m.summarize([('open',50)])['position_average'])
if __name__=='__main__': unittest.main()
