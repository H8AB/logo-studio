"""Check one or more Logo Studio briefs or results."""
import argparse
import json
import sys
from pathlib import Path
try:
    from jsonschema import Draft202012Validator
except ImportError:
    sys.exit("本地校验需要 Python 的 jsonschema 4.x 包。也可直接用兼容 Draft 2020-12 的校验器。")
parser=argparse.ArgumentParser()
parser.add_argument('kind',choices=['brief','result'])
parser.add_argument('files',nargs='+',type=Path)
args=parser.parse_args()
schema=Path(__file__).resolve().parents[1]/'schemas'/('logo-'+args.kind+'.schema.json')
model=json.loads(schema.read_text(encoding='utf-8'))
Draft202012Validator.check_schema(model)
validator=Draft202012Validator(model)
failed=False
for file in args.files:
    try:
        doc=json.loads(file.read_text(encoding='utf-8-sig'),parse_constant=lambda x: int(x))
        errors=[f'{e.json_path} {e.message}' for e in validator.iter_errors(doc)]
        if not errors and args.kind=='result':
            ids=[x['id'] for x in doc['concepts']]
            if len(ids)!=len(set(ids)):
                errors.append('方案 ID 重复')
            chosen=[doc['recommendation']['id']] if 'recommendation' in doc else []
            chosen.extend(x['concept_id'] for x in doc['artifacts'] if 'concept_id' in x)
            for ref in chosen:
                if ref not in ids:
                    errors.append('方案 ID 不存在 '+ref)
    except (ValueError,OSError) as exc:
        errors=[str(exc)]
    if errors:
        failed=True
        for error in errors:
            print(file,error,file=sys.stderr)
    else:
        print('OK',file)
sys.exit(1 if failed else 0)
