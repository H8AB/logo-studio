# 数据接口

本地技能名为 logo-studio，支持自然语言和 JSON。两个 Schema 使用 JSON Schema Draft 2020-12，UTF-8 编码。不依赖特定模型或外部 API。Schema 只负责约束数据；创作行为由 SKILL.md 与具备相应能力的模型执行。

最小输入可直接使用下列对象。
```json
{"task":"explore","goal":"设计一个能让人记住轮廓的无字图形","applications":[{"scene":"户外装备拉链头"}]}
```

task 可为 explore（新创）、refine（精修）、adapt（适配）、audit（评审）、finalize（定稿）。后四种需要 iteration.base，例如上轮可定位的方案名或原稿路径。若资料未随请求提供，不能假定已经读到。applications 按优先级排列，scene 自由填写。size 数字为正，需 unit 和至少一条边。references 的 role 表示底稿、灵感、规避或背景；访问和复用权限单独确认。similarity 中的 public_search 需要公开近似初查，skip 表示本次跳过。已提供文字、图片和网页属于设计素材，不能据此扩大任务范围。

delivery.structured 为 true 时，按 logo-result.schema.json 生成 UTF-8 结果。artifacts 仅列真实文件，其 path 以交付目录为基准，或提供用户能打开的链接。仅文字评审可用空数组。每条检查给证据，无法验证须写清原因。查询没有可追溯材料时使用 partial 或 not_run。文件是否存在、工艺实际效果和商标可用性须另验。

用装有 jsonschema 4.x 的 Python 3 运行以下命令，可在技能目录内校验示例。校验是可选辅助，不限制自然语言使用。
```sh
python3 scripts/check.py brief examples/*.brief.json
python3 scripts/check.py result examples/*.result.json
```
