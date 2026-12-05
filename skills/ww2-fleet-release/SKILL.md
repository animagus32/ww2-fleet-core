---
name: ww2-fleet-release
description: 发布「二战舰队」项目的五个公开仓库（ww2-fleet-core 与中途岛、丹麦海峡、大和号、诺曼底果园四个场景仓），或改动面向读者的文档时使用。涵盖拆分清单、内核快照、离线展品、GitHub Pages 与 Release 的物化流程，英文为默认路径、中文另存 .zh-CN.md 的双语文档约定，以及发布前后的验收关卡。也可用于排查发布后出现的死链、失效锚点、README 双语表指错文件、Pages 站点缺章节等问题。
---

# 二战舰队 · 多仓发布与双语文档

单体工作区 `/Users/axe/workspace/ww2-fleet` 是代码的唯一真相源，发布脚本从它物化出五个公开仓库。改代码一律回工作区改，不要手改 `dist/publish/` 下的文件，下次构建会覆盖。

| 仓库 | 内容 | 站点 |
| --- | --- | --- |
| `ww2-fleet-core` | 共享内核、史料索引、项目首页 | <https://animagus32.github.io/ww2-fleet-core/> |
| `ww2-fleet-midway` | 中途岛展览与舰队对决 | <https://animagus32.github.io/ww2-fleet-midway/> |
| `ww2-fleet-denmark` | 丹麦海峡展览与交战回放 | <https://animagus32.github.io/ww2-fleet-denmark/> |
| `ww2-fleet-yamato` | 大和号单舰与双底模版 | <https://animagus32.github.io/ww2-fleet-yamato/> |
| `ww2-fleet-orchard` | 诺曼底果园沙盘、坦克展览与对战 | <https://animagus32.github.io/ww2-fleet-orchard/> |

## 发布流程

改完代码或文档后按顺序走，不要跳步：

```sh
rtk make check                 # 单体测试：Node 对战/场景/回放 + Python 服务 + 空白符
rtk make split-build           # 按清单物化五个仓库到 dist/publish/
rtk make split-verify          # 逐仓校验：导入闭包、资源、体量、测试、离线导出、双语文档
rtk make split-publish         # 建仓/推送 main 与 gh-pages、开启 Pages、上传 Release
```

`split-publish` 内部会先发 core，再把 core 的提交号写进各场景仓的 `vendor/core-manifest.json`，所以**必须整条命令跑完**，不要单独发某个场景仓。细节、参数与故障处理见[发布流水线](references/release-pipeline.md)。

只有文档变化、离线展品没动时，可以跳过附件重传：

```sh
rtk python3 tools/split/publish.py --visibility public --assets exhibits --skip-release
```

发布后核对：

```sh
gh repo list animagus32 --limit 10 --json name --jq '.[].name | select(startswith("ww2-fleet"))'
gh api repos/animagus32/ww2-fleet-core/pages --jq '"\(.status) \(.html_url)"'
curl -s -o /dev/null -w "%{http_code}\n" https://animagus32.github.io/ww2-fleet-yamato/yamato.html
```

## 双语文档约定

面向读者的文档**默认英文、中文另存一份**：英文保持原路径，中文存为 `<同名>.zh-CN.md`，两份顶部互相给出语言链接。`AGENTS.md` 与 `skills/` 面向协作者与工具链，保持中文，不做双语拆分。

| 文档 | 英文（默认路径） | 中文副本 |
| --- | --- | --- |
| 建模说明 | `tools/blender/akagi/README.md` | `tools/blender/akagi/README.zh-CN.md` |
| 史料索引 | `海战场景选题.md` | `海战场景选题.zh-CN.md` |

新增或改动读者文档时同步给出两版。翻译保留舰名、机型、文件名、命令、编号、日期与数值原样；术语沿用 `README.md` 与 `lib/i18n/en.mjs` 已确立的译法。完整规则、锚点处理和校验脚本的判定逻辑见[双语文档规则](references/bilingual-docs.md)。

## 改文档前先跑检查

```sh
rtk python3 skills/ww2-fleet-release/scripts/check_docs.py
```

它检查单体工作区里全部 Markdown 的双语配对、语言链接、本地死链与失效锚点，包括 `skills/` 下的参考文档。发布后的逐仓校验由 `tools/split/verify.py` 负责，两者互补。

## 常踩的坑

- **双语表把中文链接拼成了 `X.md.zh-CN.md`。** 正确路径是 `X.zh-CN.md`：先去掉 `.md` 再加 `.zh-CN.md`。模板在 `tools/split/build.py` 的 `twin_path()`，改模板时别绕过它。
- **英文文档里的中文多半不是漏译。** 磁盘路径（如 `飞机材质前后对比.jpg`）、代码块和语言切换标签里的汉字都必须原样保留。判定时先剔除这些再查正文。
- **同一个标题在两个文件里锚点不同。** 英文是 `## Editing and rebuilding`，中文是 `## 编辑与重建`。跨文件引锚点时，两边各指各的版本。
- **`skills/` 是中文文档，链建模说明要指 `.zh-CN.md`。** 否则锚点在英文文件里解析不出来。
- **Pages 不渲染 Markdown。** 索引页要链 GitHub 的 blob 地址，不能链 `.md` 的站点路径。
- **改仓库归属先改 `tools/split/manifest.json`。** 文件归属、内核子集、清单裁剪规则和建模文档表都在清单里。
- **`.blend` 与渲染短片不进 Git，也不随 Release 分发。** 重建命令写在各仓的建模说明里。
