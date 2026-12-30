from pathlib import Path
import json, subprocess, sys, unittest, zipfile
import yaml
from jsonschema import Draft202012Validator
root=Path(__file__).resolve().parents[1]
class TestPackage(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        subprocess.run([sys.executable,root/'tools/build.py'],check=True)
    def test_contracts(self):
        for kind in ['brief','result']:
            schema=json.loads((root/f'schemas/logo-{kind}.schema.json').read_text())
            Draft202012Validator.check_schema(schema)
            v=Draft202012Validator(schema)
            for file in (root/'examples').glob(f'*.{kind}.json'):
                v.validate(json.loads(file.read_text()))
            self.assertFalse(v.is_valid({}))
    def test_limits(self):
        validator=Draft202012Validator(json.loads((root/'schemas/logo-brief.schema.json').read_text()))
        for task in ['refine','audit','adapt','finalize']:
            brief=dict(task=task,goal='Test',applications=[dict(scene='Store')])
            self.assertFalse(validator.is_valid(brief))
            brief['iteration']={'base':'A'}
            validator.validate(brief)
            brief['applications'][0]['size']={'width':-1,'unit':'mm'}
            self.assertFalse(validator.is_valid(brief))
    def test_packages(self):
        for id in ['logo-studio','h8ab-logo-studio']:
            with zipfile.ZipFile(root/'dist'/(id+'-'+json.loads((root/'dist/Logo-Agent.json').read_text())['version']+'.zip')) as z:
                self.assertIsNone(z.testzip())
                self.assertTrue(all(n.startswith(id+'/') and '..' not in n.split('/') for n in z.namelist()))
                info=yaml.safe_load(z.read(id+'/SKILL.md').decode().split('---',2)[1])
                self.assertEqual(id,info['name'])
                if id.startswith('h8ab'):
                    for field in ['version','display_name','display_name_en','author','description','description_en','description_zh']:
                        self.assertTrue(info[field])
    def test_first_run(self):
        from xml.etree import ElementTree
        version=json.loads((root/'dist/Logo-Agent.json').read_text())['version']
        for name in ['logo-studio','h8ab-logo-studio','logo-studio-web']:
            path=root/'dist'/f'{name}-{version}.zip'
            with zipfile.ZipFile(path) as z:
                if name.endswith('-web'):
                    for f in ['Start.html','Studio.html','Proof.html']:
                        self.assertIn('回风Logo设计',z.read(name+'/'+f).decode())
                    continue
                body=z.read(name+'/SKILL.md').decode()
                self.assertIn('回风Logo设计',body)
                self.assertTrue(z.read(name+'/examples/coffee.png').startswith(b'\x89PNG'))
                for key in 'ABC':
                    f='examples/coffee-'+key+'.svg'
                    self.assertIn(f,body)
                    self.assertTrue(ElementTree.fromstring(z.read(name+'/'+f)).tag.endswith('svg'))
                if name.startswith('h8ab'):
                    meta=yaml.safe_load(body.split('---',2)[1])
                    self.assertEqual(meta['display_name'],'回风Logo设计')
                    self.assertEqual(len(meta['examples_zh']),3)
                    self.assertIn('栖岸',meta['examples_zh'][0])
                    self.assertLess(path.stat().st_size,3000000)
        single=(root/'dist/Start.html').read_text()
        self.assertNotIn('href="Studio.html"',single)
        self.assertIn('logo-studio-web-'+version+'.zip',single)
        self.assertIn((root/'web/Instructions.txt').read_text().strip(),json.loads((root/'web/Studio.html').read_text().split('systemText=',1)[1].split(', el=id=>',1)[0]))
