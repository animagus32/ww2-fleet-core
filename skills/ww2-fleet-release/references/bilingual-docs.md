# 双语文档规则

面向读者的文档一律「英文为默认路径，中文另存一份」。这条约定由 `tools/split/verify.py` 的 `check_bilingual_docs()` 在每次发布前强制检查。

## 哪些文档要双语

| 类别 | 例子 | 是否双语 |
| --- | --- | --- |
| 仓库根说明 | `README.md` | 是 |
| 建模说明 | `tools/blender/*/README.md`、`tools/blender/akagi/*-refit.md` | 是 |
| 史料索引 | `海战场景选题.md`、`tools/blender/ww2-naval-scenes.md` | 是 |
| 资产署名 | `参考模型/Sketchfab-坦克/README.md` | 是 |
| 协作者说明 | `AGENTS.md`、`skills/**` | 否，保持中文 |
| 站点页面 | `*.html` | 页面内用 `lib/i18n/` 切换，不另存副本 |

## 配对与路径

英文保持原路径，中文存为 `<同名>.zh-CN.md`：`notes.md` 对应 `notes.zh-CN.md`，**不是** `notes.md.zh-CN.md`。

```python
def twin_path(path):
    """The Chinese twin of a document: `notes.md` -> `notes.zh-CN.md`."""
    return path[:-3] + ".zh-CN.md" if path.endswith(".md") else path + ".zh-CN.md"
```

写这类路径时一律用这个函数，不要手拼字符串。

## 语言切换行

英文版放在一级标题之后：

```markdown
# Battleship Yamato · April 1945

**English** | [中文](README.zh-CN.md)
```

中文版同一位置：

```markdown
# 大和号 · 1945 年 4 月

[English](README.md) | **中文**
```

校验脚本据此判断：英文版里出现 `zh-CN.md` 才算有中文链接，中文版里出现 `English` 才算有英文链接。

## 翻译规则

- 保留原样：舰名、机型、文件名、命令、编号、日期、数值、URL。
- 术语沿用 `README.md` 与 `lib/i18n/en.mjs` 已确立的译法（exhibit/replay/offline exhibit/modelling notes/hull/turret/deck/flight deck），英式拼写 modelling/armour/licence/colour。
- 保留标题层级、表格列、列表结构和代码块。
- 译文不要自行造罗马字。人名若仓库里已有既有写法，沿用它；确实没有，保留原文并说明推定。

## 链接与锚点

**跨仓引用**用绝对地址，因为各仓是独立仓库，相对路径到不了别的仓：

```markdown
[现有对决入口](https://animagus32.github.io/ww2-fleet-midway/fleet.html)
```

**同仓内引用**用相对路径，跨语言各指各的版本：

| 场景 | 正确写法 |
| --- | --- |
| 英文文档链英文文档 | `../articulation/README.md#editing-and-rebuilding` |
| 英文文档链中文文档 | `../articulation/README.zh-CN.md#编辑与重建` |
| 中文文档链中文文档 | `../articulation/README.zh-CN.md#编辑与重建` |
| 中文文档链英文文档 | `../articulation/README.md#editing-and-rebuilding` |

**标题锚点由标题文字决定**，两个语言版本的标题不同，锚点就不同：

| 英文标题 | 锚点 |
| --- | --- |
| `## Editing and rebuilding` | `#editing-and-rebuilding` |
| `## 编辑与重建` | `#编辑与重建` |

中文文档（`skills/`、`README.zh-CN.md`）链建模说明时，一律指 `.zh-CN.md` 并用中文锚点。

**Markdown 里的磁盘路径**保留原样，不要翻译文件名：`飞机材质前后对比.jpg`、`参考模型/ijn-yamato-battleship/source/yamato.zip`。这是文件在磁盘上的真实名字。

## 校验判定逻辑

英文文档里出现汉字**不等于**漏译。判定时先剔除下列内容再查正文：

1. 语言切换行（含 `English` 与 `zh-CN` 的行）。
2. 代码块内容。
3. 链接目标 `(...)` 里的路径。
4. 语言链接本身（标签为「中文」「English」「Chinese」的链接）。

剩下的正文里还有汉字，才算漏译。这套逻辑在两处实现，改一处要同步另一处：

- `skills/ww2-fleet-release/scripts/check_docs.py` 的 `residual_chinese()`：单体工作区。
- `tools/split/verify.py` 的 `residual_chinese()`：发布后的逐仓校验。

`check_docs.py` 还检查 README 里的本地文档链接是否指向存在的文件。注入一个坏链接即可自检：

```sh
rtk python3 skills/ww2-fleet-release/scripts/check_docs.py
```

## 已知遗留

`tools/blender/yamato/` 的 `田宫比对-全舰.jpg` 与 `田宫比对-近景.jpg` 两张图板在本机与 GitHub 上都不存在，四个文档共 8 处引用因此是死链。这在英文化之前的中文原文里就存在，不是翻译引入的。要修得重新渲染这两张对照板。
