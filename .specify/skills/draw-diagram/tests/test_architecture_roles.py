import importlib.util
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
import xml.etree.ElementTree as ET


SCRIPTS = Path(__file__).resolve().parents[1] / 'scripts'


class ArchitectureRoleTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.work = Path(tmp.name)
        self.tree = ET.fromstring('<mxfile><diagram><mxGraphModel><root><mxCell id="0"/><mxCell id="layer" parent="0"/></root></mxGraphModel></diagram></mxfile>')
        self.root = self.tree.find('.//root')
        self.vertex('first','layer','zone',40,40,320,120,'swimlane;')
        self.vertex('second','layer','zone',40,184,320,120,'')
        self.vertex('key','layer','zone',40,328,320,120,'swimlane;','图例与约束')
        self.vertex('box','first','container',20,20,200,80,'')
        self.vertex('n','box','node',16,20,80,32,'swimlane;dashed=1;strokeWidth=2;','约束服务')
        self.vertex('peer','second','node',36,40,80,32,'')
        self.vertex('note','key','annotation',20,30,100,50,'shape=note;strokeColor=none;','只读环境')
        edge = ET.SubElement(self.root,'mxCell',id='r',edge='1',parent='layer',source='n',target='peer')
        ET.SubElement(edge,'mxGeometry',relative='1',**{'as':'geometry'})

    def vertex(self,cid,parent,role,x,y,w,h,style,label=''):
        cell = ET.SubElement(self.root,'mxCell',id=cid,vertex='1',parent=parent,value=label,
                             style=style+(f'architectureRole={role};' if role else ''))
        ET.SubElement(cell,'mxGeometry',x=str(x),y=str(y),width=str(w),height=str(h),**{'as':'geometry'})
        return cell

    def cell(self,cid):
        return self.root.find(f"mxCell[@id='{cid}']")

    def source(self,fmt='drawio'):
        path = self.work / ('source.'+fmt)
        if fmt == 'drawio':
            ET.ElementTree(self.tree).write(path,encoding='utf-8')
        else:
            cells = {}
            for c in self.root:
                row = dict(c.attrib)
                for key in ('edge','vertex'):
                    if key in row:
                        row[key] = int(row[key])
                if 'style' in row:
                    row['style'] = dict((t.split('=',1) if '=' in t else (t,True))
                                        for t in row['style'].split(';') if t)
                geom = c.find('mxGeometry')
                if geom is not None:
                    row['mxGeometry'] = geom.attrib
                cells[row['id']] = row
            path.write_text(json.dumps({'mxCellMap':cells,'mxCellList':list(cells)}),encoding='utf-8')
        return path

    def cli(self,script,*args,rc=0):
        p = subprocess.run([sys.executable,'-B',str(SCRIPTS/script),*map(str,args)],
                           capture_output=True,text=True,timeout=15)
        self.assertEqual(p.returncode,rc,p.stdout+p.stderr)
        return p.stdout

    def report(self,script,fmt='drawio',rc=0,*extra):
        dst = self.work/'report.json'
        args = ['--source'] if script=='check-zorder.py' else []
        self.cli(script,*args,self.source(fmt),'--format',fmt,'--report',dst,*extra,rc=rc)
        return json.loads(dst.read_text())

    def test_zorder_catches_late_solid_zone_not_dashed_leaf(self):
        for fmt in ('drawio','mxjson'):
            with self.subTest(fmt=fmt):
                result = self.report('check-zorder.py',fmt)
                self.assertEqual(result['stats'],{'total':8,'part':3,'box':1,'leaf':3,'edge':1})
        z = self.cell('second')
        self.root.remove(z)
        self.root.insert(list(self.root).index(self.cell('peer')),z)
        for fmt in ('drawio','mxjson'):
            result = self.report('check-zorder.py',fmt,1)
            self.assertIn(('part-under-all','second'),[(e['rule'],e['cell']) for e in result['errors']])

    def test_routing_measures_real_zones_and_rejects_one_pixel_gap(self):
        for fmt in ('drawio','mxjson'):
            result = self.report('check-routing-space.py',fmt,0,'--scale','small')
            pairs = {tuple(m['between']):(m['actual'],m['demand']) for m in result['stats']['measured'] if m['kind']=='zone_gutter'}
            self.assertEqual(pairs,{('first','second'):(24,1),('second','key'):(24,0)})
        self.cell('second').find('mxGeometry').set('y','161')
        for fmt in ('drawio','mxjson'):
            errors = self.report('check-routing-space.py',fmt,1,'--scale','small')['errors']
            self.assertIn((['first','second'],1),[(e['between'],e['actual']) for e in errors if e['rule']=='zone_gutter'])

    def test_annotation_not_confused_with_zone_or_keyword_in_node(self):
        for fmt in ('drawio','mxjson'):
            result = self.report('check-legend-isolation.py',fmt)
            self.assertEqual(result['legend_ids'],['note'])
            self.assertEqual(self.report('check-grid.py',fmt)['stats']['leaves'],3)
        self.cell('note').set('parent','second')
        errors = self.report('check-legend-isolation.py','drawio',1)['errors']
        self.assertIn(('R5-co-locate','note'),[(e['rule'],e['cell']) for e in errors])

    def test_readback_uses_structural_evidence_not_dashing(self):
        self.vertex('bare','second',None,20,30,100,25,'dashed=1;')
        self.vertex('legacy_group','first',None,20,40,100,50,'dashed=1;')
        self.vertex('child','legacy_group',None,10,20,30,20,'')
        out = self.work/'reading.json'
        self.cli('read-diagram.py','read','--source',self.source(),'--output',out,'--require-complete')
        self.cli('read-diagram.py','validate','--reading',out,'--require-complete')
        reading = json.loads(out.read_text())
        self.assertEqual({r['id']:r['kind'] for r in reading['groups']},
                         {'first':'zone','second':'zone','key':'zone','box':'group','legacy_group':'group'})
        kinds = {r['id']:r['kind'] for r in reading['elements']}
        self.assertEqual((kinds['bare'],kinds['n'],kinds['note']),('node','node','annotation'))

    def test_lateral_probe_and_route_obstacles(self):
        out = self.work/'lateral.json'
        self.cli('measure-lateral.py',self.source(),'--out',out)
        self.assertEqual(json.loads(out.read_text()),{'first|second':0,'second|key':0})
        probe = self.work/'probe.json'
        probe.write_text(json.dumps({'counts':{'entities':3,'clusters':4,'links':1},'clusters':[]}))
        counts = json.loads(self.cli('probe-conformance.py','--probe',probe,'--drawio',self.source(),
                                     '--report',self.work/'probe-report.json',rc=1))['drawio']
        self.assertEqual((counts['zones'],counts['containers'],counts['leaves']),(3,4,3))
        self.vertex('middle','layer','zone',40,145,300,35,'swimlane;')
        self.vertex('gate','middle','node',36,5,80,24,'swimlane;dashed=1;strokeWidth=2;')
        source = self.source()
        result = self.cli('check-routes.py',source,rc=1)
        self.assertIn('gate「',result)
        self.assertNotIn('middle「',result)
        spec = importlib.util.spec_from_file_location('route_edges',SCRIPTS/'route-edges.py')
        mod = importlib.util.module_from_spec(spec)
        with patch.object(sys,'path',[str(SCRIPTS),*sys.path]):
            spec.loader.exec_module(mod)
        router_model = mod.Model(source)
        self.assertTrue(router_model.is_part('middle'))
        self.assertFalse(router_model.is_part('gate'))

    def test_v20_unmarked_candidate_leaves_are_not_groups(self):
        source = SCRIPTS.parents[3]/'data/projects/04_知识管理/artifacts/rund3-db-arch/rund3-db-arch-v20.drawio'
        if not source.is_file():
            self.skipTest('local v20 source unavailable')
        out = self.work/'v20-reading.json'
        self.cli('read-diagram.py','read','--source',source,'--output',out,'--require-complete')
        reading = json.loads(out.read_text())
        self.assertTrue({'n43','n44'} <= {r['id'] for r in reading['elements']})
        self.assertIn('p1',{r['id'] for r in reading['groups']})
        data = self.cli('check-zorder.py','--source',source,'--report',self.work/'v20-zorder.json')
        self.assertEqual(json.loads(data)['stats']['part'],6)

    def test_unmarked_legacy_layout(self):
        for cid in ('first','second','key'):
            self.cell(cid).set('style','swimlane;dashed=1;strokeWidth=2;')
        self.cell('box').set('style','swimlane;')
        self.cell('n').set('style','dashed=1;')
        self.cell('peer').set('style','')
        self.cell('note').set('style','shape=note;')
        stats = self.report('check-zorder.py')['stats']
        self.assertEqual((stats['part'],stats['box'],stats['leaf']),(3,1,3))
        result = self.report('check-routing-space.py','drawio',0,'--scale','small')
        self.assertEqual(sum(m['kind']=='zone_gutter' for m in result['stats']['measured']),2)


if __name__ == '__main__':
    unittest.main()
