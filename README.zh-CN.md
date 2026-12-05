# 二战舰队 · 共享内核

二战舰船与陆战展览共用的浏览器内核：i18n、Three.js 运行时、模型与海面加载、音效与放映工具、共享海面贴图与建模方法。

[English](README.md) | **中文**

仓库：<https://github.com/animagus32/ww2-fleet-core> ·
在线站点：<https://animagus32.github.io/ww2-fleet-core/>

二战舰队 · 共享内核 是「二战舰队」项目的独立子仓库，与其他场景共用同一套浏览器内核（见 [ww2-fleet-core](https://github.com/animagus32/ww2-fleet-core)）。

## 页面

| 页面 | 内容 |
| --- | --- |


## 本地运行

需要 Python 3.13、`make` 和支持 WebGL 2 与 JSON 模块导入的现代浏览器。前端使用原生 HTML、CSS 和 JavaScript 模块，无需前端构建。

```sh
make setup
make run
```

浏览器打开 <http://127.0.0.1:8023/>。服务仅监听本机；如需更换端口，运行 `make run PORT=8024`。

本仓库不提供大模型决策接口；页面只依赖本机静态服务。

## 离线展品

离线展品把页面、模型、贴图与音频打包进单个 HTML，用浏览器直接打开即可查看。本仓库不产出离线展品。

```sh

```

每个展品同时作为 GitHub Release 附件分发。Blender 工程不随 Release 分发；重建命令见 [tools/blender/](tools/blender/) 下各展品的建模说明。

## 开发与建模

```sh
make check
```

该命令运行 Python 和 Node.js 测试，并检查 Git 差异中的空白符问题。

- 页面逻辑、展览与回放、WebGL 场景和中英文界面。[lib/](lib/)
- 网页读取的 GLB 模型、贴图、音频和第三方运行库。[runtime/](runtime/)
- 离线导出脚本、Blender 重建源码和建模说明。[tools/](tools/)
- Node 对战、场景与回放测试，Python 服务与导出校验。[tests/](tests/)

建模说明记录史料依据、复原取舍和重建命令。原生 Blender 工程（`.blend`）体积较大，不随仓库发布；按各目录的建模说明可从源码重建。运行网页和导出离线展品使用 `runtime/` 内的资产。

## 建模说明

| 文档 | English | 中文 |
| --- | --- | --- |
| 海战场景选题与史料索引 | [English](海战场景选题.md) | [中文](海战场景选题.zh-CN.md) |
| 海战场景档案说明 | [English](tools/blender/ww2-naval-scenes.md) | [中文](tools/blender/ww2-naval-scenes.zh-CN.md) |

## 任务技能

本仓库随附两个技能，用中文书写，面向在项目工作区协作的人和智能体。它们分别记录建模方法与发布流程，让新的协作者或智能体可以接着用同一套做法。

- [二战舰艇与舰载机建模](skills/ww2-naval-modeling/SKILL.md) — 新建或精修二战舰艇与舰载机的外观模型：核对时期、亚型与档案照片，交付可重建资产与同机位前后对照。
- [二战舰队多仓发布](skills/ww2-fleet-release/SKILL.md) — 发布五个公开仓库：拆分清单、内核快照、离线展品、Pages 站点与 Release 附件的物化流程，以及双语文档约定与验收关卡。

## 内核快照

本仓库携带 [ww2-fleet-core](https://github.com/animagus32/ww2-fleet-core) 的内核快照：core-582f63ca0751。内核文件按**相同相对路径**存放，因此模块引用与资源清单无需改写。

- 快照清单：[vendor/core-manifest.json](vendor/core-manifest.json)（逐文件 sha256）
- 共享海面贴图：`runtime/fleet/`；第三方运行库与其许可证：`runtime/vendor/`

修改内核请在项目工作区完成，再由发布脚本重新物化本仓库；不要单独改动快照文件。

## 史料、署名与许可

展览页面与对应的 Blender 建模文档列出照片、模型和参考资料的来源。复用第三方资产时，请遵循对应作品的许可与署名要求。本仓库的原创代码采用 MIT 许可，见 [LICENSE](LICENSE)；第三方素材按其原许可提供。

- 浏览器运行库的许可随库文件提供。[Three.js](runtime/vendor/three.LICENSE) · [meshoptimizer](runtime/vendor/meshoptimizer.LICENSE) · [Yuka](runtime/vendor/yuka.LICENSE)
- 参考模型署名与下载来源：[参考模型/](参考模型/)。
