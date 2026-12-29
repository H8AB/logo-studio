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
            with zipfile.ZipFile(next((root/'dist').glob(id+'-[0-9]*.zip'))) as z:
                self.assertIsNone(z.testzip())
                self.assertTrue(all(n.startswith(id+'/') and '..' not in n.split('/') for n in z.namelist()))
                info=yaml.safe_load(z.read(id+'/SKILL.md').decode().split('---',2)[1])
                self.assertEqual(id,info['name'])
                if id.startswith('h8ab'):
                    for field in ['version','display_name','display_name_en','author','description','description_en','description_zh']:
                        self.assertTrue(info[field])
