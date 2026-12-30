"""Build platform-specific ZIP files from the tracked skill. No network access."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED, ZipInfo
import json, yaml
root=Path(__file__).resolve().parents[1]
out=root/'dist'
out.mkdir(exist_ok=True)
version='1.2.0'
meta=dict(name='h8ab-logo-studio',display_name='回风Logo设计',display_name_en='Huifeng Logo Design',
 description='为品牌、商品和活动设计与精修 Logo。用一句话开始，比较不同方案在纸杯、店招、包装和屏幕上的表现。',
 description_zh='先看三款示例在纸杯和店招上的效果，选一款继续改。也可直接说品牌和用途，设计新标志，检查单色、居中和小尺寸表现。',
 description_en='Try three sample marks on cups and signs, then choose one to refine. Or describe a brand and use case for original concepts and visual checks.',
 version=version,author='H8AB',
 examples_zh=['展示栖岸示例，看看三款标志在纸杯和店招上的区别，推荐一款。','给虚构骑行社“折线”设计三款单色标志，用在头盔侧面。','用内置的环屿图形，检查 16 像素和深色背景下的表现。'],
 examples_en=['Show the three bundled Qian (栖岸) cafe marks on cups and signs and recommend one.','Design three one-color helmet logos for a fictional cycling club called Switchback.','Review the bundled orbit.svg at 16 pixels and on a dark background.'])
files={p.relative_to(root).as_posix():p.read_bytes() for folder in ('references','scripts','examples','schemas','agents') for p in (root/folder).iterdir() if p.suffix in ('.json','.png','.svg','.yaml','.md','.py')}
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
# The standalone download has no sibling files. Keep the local links in the full ZIP.
start=(root/'web/Start.html').read_text()
nav=start.split('<nav>',1)[1].split('</nav>',1)[0]
url=f'https://github.com/H8AB/logo-studio/releases/download/v{version}/logo-studio-web-{version}.zip'
(out/'Start.html').write_text(start.replace(nav,f'<a href="{url}">下载完整工具包 ↗</a>'))
