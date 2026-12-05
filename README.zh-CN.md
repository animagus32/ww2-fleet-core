# 二战舰队 · 共享内核

二战舰船与陆战展览共用的浏览器内核：i18n、Three.js 运行时、模型与海面加载、音效与放映工具、共享海面贴图与建模方法。

[English](README.md) | **中文**

[![在线体验](https://img.shields.io/badge/在线浏览-项目首页-2ea44f?style=for-the-badge)](https://animagus32.github.io/ww2-fleet-core/) [![MIT 许可](https://img.shields.io/badge/License-MIT-blue?style=for-the-badge)](LICENSE)

[![二战舰队 · 共享内核](docs/media/core-collage.webp)](https://animagus32.github.io/ww2-fleet-core/)

本仓库是「二战舰队与陆战」系列的共享浏览器内核、共用海面贴图、史料索引与项目首页。

## 核心亮点

- 零构建原生架构：纯 HTML、CSS、ES Module、WebGL 2 与 Web Audio 实时音频合成
- 为四个二战三维场景共用的 Three.js、Meshopt 与中英文双语运行时内核
- 支持单文件离线 HTML 打包（`tools/export_core.py`），断网双击即看
- 全部核心场景附带可重建 Blender 源码与双语史料考据文档

## 系列仓库导航

| 仓库 | 内容 | 在线站点 |
| --- | --- | --- |
| [**ww2-fleet-midway**](https://github.com/animagus32/ww2-fleet-midway) | 1942 年 6 月中途岛：赤城号与约克城号三维展览、舰载机与甲板作业展示，以及可回放的单人舰队对决。 | [在线体验](https://animagus32.github.io/ww2-fleet-midway/) |
| [**ww2-fleet-denmark**](https://github.com/animagus32/ww2-fleet-denmark) | 1941 年 5 月 24 日丹麦海峡：胡德、威尔士亲王、欧根亲王与俾斯麦的模型展览，以及按时间轴播放的交战回放。 | [在线体验](https://animagus32.github.io/ww2-fleet-denmark/) |
| [**ww2-fleet-yamato**](https://github.com/animagus32/ww2-fleet-yamato) | 1945 年 4 月最终型的大和号：舰桥、前甲板、舰艉与水线近景，与榛名号同尺度并航对照，以及两份来源模型合建的版本。 | [在线体验](https://animagus32.github.io/ww2-fleet-yamato/) |
| [**ww2-tank-battle**](https://github.com/animagus32/ww2-tank-battle) | 1944 年夏诺曼底：浏览器即玩的 3D 坦克对战（美/德/苏/意 4 阵营 10 款坦克、2 张可切换战场、实车引擎 Web Audio 实时合成）、10 车三维装甲展览与 54 秒果园遭遇沙盘。 | [在线体验](https://animagus32.github.io/ww2-tank-battle/) |

## 本地运行

需要 Python 3.13、`make` 和支持 WebGL 2 与 JSON 模块导入的现代浏览器。前端使用原生 HTML、CSS 和 JavaScript 模块，无需前端构建。

```sh
make setup
make run
```

浏览器打开 <http://127.0.0.1:8023/>。服务仅监听本机；如需更换端口，运行 `make run PORT=8024`。

本仓库不提供大模型决策接口；页面只依赖本机静态服务。

## 开发与建模

```sh
make check
```

该命令运行 Python 和 Node.js 测试，并检查 Git 差异中的空白符问题。

- 页面逻辑、展览与回放、WebGL 场景和中英文界面：[lib/](lib/)
- 网页读取的 GLB 模型、贴图、音频和第三方运行库：[runtime/](runtime/)
- 离线导出脚本、Blender 重建源码和建模说明：[tools/](tools/)
- Node 对战、场景与回放测试，Python 服务与导出校验：[tests/](tests/)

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

## 史料、署名与许可

展览页面与对应的 Blender 建模文档列出照片、模型和参考资料的来源。复用第三方资产时，请遵循对应作品的许可与署名要求。本仓库的原创代码采用 MIT 许可，见 [LICENSE](LICENSE)；第三方素材按其原许可提供。

- 浏览器运行库的许可随库文件提供：[Three.js](runtime/vendor/three.LICENSE) · [meshoptimizer](runtime/vendor/meshoptimizer.LICENSE) · [Yuka](runtime/vendor/yuka.LICENSE)
