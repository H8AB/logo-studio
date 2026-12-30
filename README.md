# 回风Logo设计

从一句需求出发，做出能在实际载体上比较的标志。支持新设计、精修、跨场景适配、评审和定稿。附离线交互示例、需求表单、预览工具与 JSON Schema，适用于 Codex、腾讯 WorkBuddy 及其他可配置指令的助手。

**[下载最新版本](https://github.com/H8AB/logo-studio/releases/latest)** · [需求示例](examples/) · [数据接口](references/data.md) · [应用判断表](references/use-cases.md)

## 先试一款

**[下载离线试用页 Start.html](https://github.com/H8AB/logo-studio/releases/download/v1.2.0/Start.html)**。保存后用浏览器打开即可切换纸杯、店招、纯图形与深浅底。选择 A、B 或 C，试排店名，复制带图形的精修要求。需要完整表单和预览功能时请下载网页工具包。

![虚构咖啡馆栖岸的三款示例在纸杯与店招上的对比](examples/coffee.png)

[A 朝汐](examples/coffee-A.svg) 用波浪把日出和杯沿连起来，适合近看。[B 泊位](examples/coffee-B.svg) 的拱洞留白在店招上更醒目。[C 风帆](examples/coffee-C.svg) 有动感，也最容易让人先想到航海。

安装后直接说「试试」可看内置示例，接着说「选 B，只把杯柄改细一点」。做自己的项目也可以从一句话开始。

> 给骑行社“折线”设计三款单色标志，用在头盔侧面。

## 选择使用方式

|方式|从发布页下载|如何用|
|---|---|---|
|WorkBuddy|以 `h8ab-logo-studio-` 开头的 ZIP|在技能页面的「添加技能」中选择上传技能，按提示导入原 ZIP。此处提供手动导入包，市场上架状态以平台为准。也可查看[官方使用说明](https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market)。|
|Codex|`logo-studio-1.2.0.zip`|解压，将 `logo-studio` 目录放入自己的技能目录，如 `~/.codex/skills/`。已有同名技能时先保留自定义内容。用 `$logo-studio` 加上需求调用。|
|离线工具|`logo-studio-web-1.2.0.zip`|解压后用浏览器先打开 Start.html，再按需进入 Studio.html 或 Proof.html。无须账户，无须上传原稿。|
|其他助手|`Logo-Agent.json` 或 [Instructions.txt](web/Instructions.txt)|按平台配置指令和数据约定。JSON 是可移植的配置数据，具体接入由平台决定。|

## 先看用途，再选形状

- **新创**　给出结构不同的方案，同条件对比。可从[应用图标](examples/app.brief.json)、[茶叶包装](examples/tea.brief.json)或[雕刻](examples/metal.brief.json)开始。
- **精修**　说清保留项，如“只修正视觉中心，保持字形和颜色”。
- **适配**　用随包的[虚构案例环屿](examples/orbit.svg)，比较棉帽与帆布袋。也可附自己的原稿。
- **评审与定稿**　区分效果模拟、实际检验和待确认事项。只有确实生成的文件才列为交付物。

### 标志预览台

用浏览器查看浅底、深底、圆形裁切和 16–96 像素下的表现。中线表示画布几何中心。实际视觉平衡、刺绣与印刷仍需结合实物判断。

### 设计需求生成器

选择示例或从空白开始，可复制自然语言任务，也可导出 JSON。页面在本机整理需求，图形创作由所用助手完成。图像生成、矢量导出和联网能力取决于运行环境。

## 边界与验证

示例均为演示用途。未获允许不向外部提交原稿。公开近似检索需要用户选择，不能替代商标核准。网页不收集或上传所选图稿，发给其他助手的材料受相应服务的数据处理规则约束。

技能可直接阅读。仅构建发行包或运行校验需要 Python 3.10+ 和以下依赖。

```sh
python3 -m pip install -r requirements.txt
python3 -m unittest discover -s tests
python3 scripts/check.py brief examples/*.brief.json
python3 scripts/check.py result examples/*.result.json
python3 tools/build.py
```

发布工具在 dist/ 生成两个平台包、网页工具包、独立试用页和统一配置。WorkBuddy 的双语信息按[开放平台说明](https://open.workbuddy.cn/docs/skill)生成。

**English** · Huifeng Logo Design is a Chinese-first, cross-media identity design skill. Ask in your preferred language. Download the platform ZIP or try the offline brief builder and proof sheet. The web pages require no account. Drawing and asset generation depend on your AI host.
