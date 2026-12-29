"""Build platform-specific ZIP files from the tracked skill. No network access."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED, ZipInfo
import json, yaml
root=Path(__file__).resolve().parents[1]
out=root/'dist'
out.mkdir(exist_ok=True)
version='1.1.0'
meta=dict(name='h8ab-logo-studio',display_name='Logo 设计工作室',display_name_en='Logo Studio',
 description='为品牌、商品和活动设计 Logo，支持新创、精修、跨场景适配、评审和定稿。可比较视觉方案，检查印刷、刺绣和屏幕小图标。',
 description_zh='从品牌目标和使用场景出发，设计并比较多款标志，检查视觉居中、单色识别和制作风险，给出适配建议。',
 description_en='Design and refine logos for brands, products and events. Compare concepts and check alignment, small sizes and production constraints.',
 version=version,author='H8AB',
 examples_zh=['为一家社区咖啡馆设计三款标志，比较单色纸杯和店招上的表现。','使用虚构示例环屿，比较棉帽刺绣与帆布袋印刷。','检查我上传的标志在 16 像素和深色背景下是否清楚。'],
 examples_en=['Design three cafe marks for single-color cups and storefront signage.','Adapt the sample symbol to a cotton cap and a printed tote.','Review my logo at 16 pixels and on a dark background.'])
files={p.relative_to(root).as_posix():p.read_bytes() for folder in ('references','scripts','examples','schemas','agents') for p in (root/folder).iterdir() if p.suffix in ('.json','.svg','.yaml','.md','.py')}
src=(root/'SKILL.md').read_text()
files['SKILL.md']=src.encode()
def pack(folder,items):
    with ZipFile(out/(folder+'-'+version+'.zip'),'w') as archive:
        for name,data in sorted(items.items()):
            info=ZipInfo(folder+'/'+name)
            info.external_attr=0o100644<<16
            archive.writestr(info,data,compress_type=ZIP_DEFLATED)
pack('logo-studio',files)
body=src.split('---',2)[2].strip()
work={k:v for k,v in files.items() if not k.startswith('agents/')}
work['SKILL.md']=('---\n'+yaml.safe_dump(meta,allow_unicode=True,sort_keys=False,width=200)+'---\n'+body+'\n').encode()
pack(meta['name'],work)
obj={'name':'logo-studio','display_name':meta['display_name'],'version':version,'instructions':(root/'web/Instructions.txt').read_text(),'input_schema':json.loads(files['schemas/logo-brief.schema.json']),'output_schema':json.loads(files['schemas/logo-result.schema.json']),'examples':[json.loads(files[k]) for k in sorted(files) if k.endswith('.brief.json')]}
(out/'Logo-Agent.json').write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
pack('logo-studio-web',{k.name:k.read_bytes() for k in (root/'web').iterdir() if k.suffix in ('.txt','.html')}|{'examples/orbit.svg':files['examples/orbit.svg']})
