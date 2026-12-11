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

class ArchitectureStrokeTests(unittest.TestCase):
    def setUp(self):
        import xml.etree.ElementTree as ET
        self.et = ET
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.work = Path(tmp.name)
        self.source = self.work / 'arch.drawio'
        self.xml = ET.fromstring('''<mxGraphModel><root><mxCell id="0"/><mxCell id="1" parent="0"/>
          <mxCell id="p" vertex="1" parent="1" value="分区" style="swimlane;"/>
          <mxCell id="a" vertex="1" parent="p" value="virtio-dfbus"/>
          <mxCell id="b" vertex="1" parent="p" value="nsm-forwarder" style="dashed=1;"/>
          <mxCell id="r" edge="1" parent="1" source="a" target="b" value="Service API" style="dashed=1;"/>
          <mxCell id="note" vertex="1" parent="1" style="text;strokeColor=none;"/>
          <mxCell id="key1" vertex="1" parent="1" value="已采用"/>
          <mxCell id="key2" edge="1" parent="1" value="候选" style="dashed=1;"/>
        </root></mxGraphModel>''')
        self.plan = {'diagram_class':'topology', 'zones':[{'id':'p'}], 'elements':[{'id':'a'},{'id':'b'}],
                     'relations':[{'id':'r','from':'a','to':'b'}], 'encoding_plan':{
                         'stroke_axis':{'mode':'semantic','dimension':'采纳状态','no_stroke':{'note':'说明文字'}},
                         'lines':[{'id':'active','style':'solid','meaning':'已采用','targets':['p','a']},
                                  {'id':'candidate','style':'dashed','meaning':'候选','targets':['b','r']}]},
                     'legend_plan':{'required':True,'entries':[
                         {'encoding_id':'active','label':'已采用','sample_cell':'key1'},
                         {'encoding_id':'candidate','label':'候选','sample_cell':'key2'}]}}

    def cell(self, ident):
        return self.xml.find(f"root/mxCell[@id='{ident}']")

    def invoke(self, cmd='check', *extra, source=None, plan_only=False):
        sem = self.work / 's.json'
        sem.write_text(json.dumps(self.plan), encoding='utf-8')
        if source is None:
            source = self.source
            self.et.ElementTree(self.xml).write(source, encoding='utf-8')
        output = self.work / ('out-' + str(len(list(self.work.iterdir()))) + ('.svg' if cmd=='render' else '.json'))
        args = [sys.executable,str(SCRIPT),cmd,'--semantics',str(sem),'--output',str(output),*extra]
        if cmd == 'check' and not plan_only:
            args.extend(['--drawio',str(source)])
        r = subprocess.run(args, capture_output=True, text=True)
        self.assertNotIn('Traceback', r.stderr)
        return r, output

    def assert_check(self, code, needle=None):
        r, _ = self.invoke()
        self.assertEqual(r.returncode, code, r.stdout + r.stderr)
        if needle:
            self.assertIn(needle, r.stdout)

    def test_scoped_readings_share_one_mapping(self):
        self.assert_check(0)
        self.cell('r').set('style','dashed=1;strokeColor=#ff0000;strokeWidth=2;')
        self.cell('r').set('value','异步 / 同步')
        self.assert_check(0)
        for ident in ('r','b','key2'):
            with self.subTest(ident=ident):
                self.cell(ident).set('style','dashed=0;')
                self.assert_check(1, ident)
                self.cell(ident).set('style','dashed=1;')
        self.cell('key2').set('value','异步授权')
        self.assert_check(1,'key2')

    def test_complete_inventory_and_one_dimension(self):
        rows = self.plan['encoding_plan']['lines']
        rows[1]['targets'].remove('r')
        self.assert_check(1,'r')
        rows[1]['targets'] = ['b','ghost','a','r']
        self.assert_check(1,'ghost')
        self.assert_check(1,'multiple')
        rows[1]['targets'] = ['b','r']
        rows[1]['scope'] = 'relation'
        self.assert_check(1,'scope')
        del rows[1]['scope']
        rows[1]['style'] = 'solid'
        self.assert_check(1,'solid')

    def test_uniform_and_explicit_nonsemantic(self):
        enc = self.plan['encoding_plan']
        enc.update(lines=[], stroke_axis={'mode':'uniform','style':'solid','no_stroke':{'note':'装饰文字'}})
        self.plan.pop('legend_plan')
        for key in ('key1','key2'):
            self.xml.find('root').remove(self.cell(key))
        for ident in ('r','b'):
            self.cell(ident).set('style','dashPattern=6 4;dashed=0;')
        self.assert_check(0)
        self.cell('p').set('style','swimlane;dashed=1;')
        self.assert_check(1,'p')
        self.cell('p').set('style','swimlane;')
        self.cell('note').set('style','shape=note;dashed=1;')
        self.assert_check(1,'note')
        self.cell('note').set('style','text;strokeColor=none;dashed=1;')
        self.assert_check(0)
        self.cell('r').set('style','strokeColor=none;')
        self.assert_check(1,'r')

    def test_external_legend_is_checked_not_just_present(self):
        for entry in self.plan['legend_plan']['entries']:
            self.xml.find('root').remove(self.cell(entry.pop('sample_cell')))
        r, svg = self.invoke('render')
        self.assertEqual(r.returncode,0,r.stdout)
        r, _ = self.invoke('check','--legend-svg',str(svg))
        self.assertEqual(r.returncode,0,r.stdout)
        svg.write_text(svg.read_text().replace('stroke-dasharray="6 4"',''),encoding='utf-8')
        r, _ = self.invoke('check','--legend-svg',str(svg))
        self.assertEqual(r.returncode,1,r.stdout)

    def test_plan_only_native_uml_and_unsupported_source(self):
        r, _ = self.invoke(plan_only=True)
        self.assertEqual(json.loads(r.stdout)['stroke_readback'],'manual_required')
        self.cell('a').set('style','myCustomStyle;')
        r, _ = self.invoke()
        self.assertEqual(r.returncode,1,r.stdout)
        self.assertEqual(json.loads(r.stdout)['stroke_readback'],'unsupported')
        self.plan = {'diagram_class':'uml-component','elements':[{'id':'a'}], 'relations':[{'id':'r'}],
                     'encoding_plan':{'lines':[{'id':'dep','style':'dashed','meaning':'UML 依赖','targets':['r']}]},
                     'legend_plan':{'required':True,'entries':[{'encoding_id':'dep','label':'UML 依赖'}]}}
        r, _ = self.invoke(plan_only=True)
        self.assertEqual(r.returncode,0,r.stdout)
        self.assertEqual(json.loads(r.stdout)['stroke_readback'],'not_requested')
        self.assert_check(1,'stroke_axis')

    def test_no_silent_exemptions_or_blanket_single_style(self):
        self.cell('a').set('style','strokeColor=none;')
        self.assert_check(1,'cell a: expected solid, got none')
        self.cell('a').set('style','')
        self.plan['encoding_plan']['stroke_axis']['no_stroke'].pop('note')
        self.assert_check(1,'cell note: unaccounted')
        self.xml.find('root').remove(self.cell('note'))
        self.xml.find('root').remove(self.cell('r'))
        self.assert_check(1,'cell r: not found')
        self.plan['encoding_plan']['lines'] = 'malformed'
        self.assert_check(1,'lines must be a list')

    def test_real_v20_mixed_strokes_are_not_a_uniform_plan(self):
        source = ROOT.parents[2]/'data/projects/04_知识管理/artifacts/rund3-db-arch/rund3-db-arch-v20.drawio'
        if not source.is_file():
            self.skipTest('local v20 source unavailable')
        self.xml = self.et.parse(source).getroot()
        cells = self.xml.findall('.//mxGraphModel/root/mxCell')
        self.plan = {'elements':[{'id':c.get('id')} for c in cells if c.get('vertex')=='1'],
                     'relations':[{'id':c.get('id')} for c in cells if c.get('edge')=='1'],
                     'encoding_plan':{'stroke_axis':{'mode':'uniform','style':'solid'}}}
        r, _ = self.invoke(source=source)
        self.assertEqual(r.returncode,1,r.stdout)
        errors = json.loads(r.stdout)['errors']
        for ident in ('p1','n43','n170','e29'):
            self.assertTrue(any(f'cell {ident}:' in msg for msg in errors),ident)
        self.assertFalse(any('cell n133:' in msg for msg in errors))

if __name__=='__main__': unittest.main()
