import copy, json, subprocess, sys, unittest, importlib.util
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT=Path(__file__).resolve().parents[1]
SCRIPT=ROOT/'scripts'/'check-visual-encoding.py'

BASE={
 'diagram_class':'topology','layout_policy':'optimize',
 'zones':[{'id':'a','label':'A'},{'id':'b','label':'B'}],
 'elements':[{'id':f'e{i}','label':str(i),'zone':'a'} for i in range(12)],
 'relations':[{'id':'r1','from':'e0','to':'e1'}],
 'layout_blueprint':{
  'canvas':'landscape','zone_order':['a','b'],'reading_order':['a','b'],
  'zone_layouts':{'a':{'slot':[0,0],'columns':3,'gap':18},'b':{'slot':[1,0],'columns':2,'gap':18}},
  'routing':'orthogonal','source_alignment':'authorized-relayout','planned_before_edges':True},
 'encoding_plan':{'colors':[{'id':'write','palette':'red','meaning':'写入','targets':['r1']}], 'lines':[], 'shapes':[]},
 'legend_plan':{'required':True,'title':'图例','placement':'top-right','entries':[{'encoding_id':'write','label':'写入'}]}
}

class VisualEncodingTests(unittest.TestCase):
 def run_cmd(self,*args):
  return subprocess.run([sys.executable,str(SCRIPT),*args],capture_output=True,text=True)
 def test_valid_plan_renders_and_checks(self):
  with TemporaryDirectory() as d:
   d=Path(d); sem=d/'s.json'; sem.write_text(json.dumps(BASE)); svg=d/'legend.svg'
   r=self.run_cmd('render','--semantics',str(sem),'--output',str(svg)); self.assertEqual(r.returncode,0,r.stdout)
   self.assertIn('#D93025',svg.read_text()); self.assertIn('写入',svg.read_text())
   report=d/'report.json'; r=self.run_cmd('check','--semantics',str(sem),'--legend-svg',str(svg),'--output',str(report)); self.assertEqual(r.returncode,0,r.stdout)
 def test_complex_diagram_requires_blueprint(self):
  with TemporaryDirectory() as d:
   d=Path(d); s=copy.deepcopy(BASE); del s['layout_blueprint']; sem=d/'s.json'; sem.write_text(json.dumps(s))
   r=self.run_cmd('check','--semantics',str(sem),'--output',str(d/'r.json')); self.assertEqual(r.returncode,1); self.assertIn('layout_blueprint',r.stdout)
 def test_color_palette_limit_and_legend_coverage(self):
  with TemporaryDirectory() as d:
   d=Path(d); s=copy.deepcopy(BASE); s['encoding_plan']['colors']=[{'id':f'c{i}','palette':p,'meaning':str(i),'targets':['r1']} for i,p in enumerate(['red','blue','green','orange','purple','red'])]
   sem=d/'s.json'; sem.write_text(json.dumps(s)); r=self.run_cmd('check','--semantics',str(sem),'--output',str(d/'r.json')); self.assertEqual(r.returncode,1); self.assertIn('exceeds 5',r.stdout)
   s=copy.deepcopy(BASE); s['legend_plan']['entries']=[]; sem2=d/'s2.json'; sem2.write_text(json.dumps(s))
   r=self.run_cmd('check','--semantics',str(sem2),'--output',str(d/'r2.json')); self.assertEqual(r.returncode,1); self.assertIn('exactly once',r.stdout)
 def test_reverse_case_simple_default_drawing_needs_no_legend(self):
  with TemporaryDirectory() as d:
   d=Path(d); s={'diagram_class':'flowchart','elements':[{'id':'a'}],'relations':[],'zones':[]}; sem=d/'s.json'; sem.write_text(json.dumps(s))
   r=self.run_cmd('check','--semantics',str(sem),'--output',str(d/'r.json')); self.assertEqual(r.returncode,0,r.stdout)

 def test_manifest_accepts_real_legend_evidence_and_rejects_overlimit(self):
  spec=importlib.util.spec_from_file_location('check_manifest',ROOT/'scripts'/'check-manifest.py'); mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
  with TemporaryDirectory() as d:
   d=Path(d); (d/'plan.json').write_text('{}'); (d/'legend.svg').write_text('<svg/>')
   m={'visual_encoding':{'legend_required':True,'legend_plan':'plan.json','legend_svg':'legend.svg','semantic_color_count':2,'coverage':'complete'}}
   errors=[]; mod.check_visual_encoding(m,d,errors); self.assertEqual(errors,[])
   m['visual_encoding']['semantic_color_count']=6; errors=[]; mod.check_visual_encoding(m,d,errors); self.assertTrue(any(e['code']=='legend-colors' for e in errors))

if __name__=='__main__': unittest.main()
