# 发布流水线

`tools/split/` 下的四个脚本把单体工作区拆成五个公开仓库：`manifest.json` 记录归属，`build.py` 物化，`verify.py` 校验，`publish.py` 推送。

## 仓库拓扑

每个发布仓在 `dist/publish/<仓库名>/` 下自带独立 `.git`，有 `main` 与 `gh-pages` 两个分支：

- `main` 放仓库内容：页面、内核快照、`runtime/` 资产、建模说明、测试、导出脚本。
- `gh-pages` 是孤儿分支，只含站点文件：`index.html`、`lib/`、`runtime/` 和各场景的 `.html`。Pages 从这里发布。

各场景仓的 `vendor/core-manifest.json` 记录内核快照的逐文件 sha256 与内核提交号。

## 清单 `manifest.json`

| 字段 | 作用 |
| --- | --- |
| `files` | 本仓拥有的文件。写法：`dir/**` 整树、`dir/prefix*` 同目录前缀、`dir/name.ext` 精确文件 |
| `core_subset` | 从 core 仓复制进本仓的内核文件，复制后**相对路径不变**，import 无需改写 |
| `catalog` | `runtime/fleet/catalog.json` 的裁剪规则，`mode` 为 `full` 或 `trimmed` |
| `vendor` | 第三方运行库与许可证 |
| `exhibits` | 本仓产出的离线展品文件名 |
| `release_assets` | 随 Release 分发但不进 Git 的文件（`.blend`、`.mp4`） |
| `model_docs` | README 里的建模说明表：中文名、英文名、原路径 |
| `tests` | 本仓要跑的 Node 与 Python 测试 |

改仓库结构**先改清单**，再跑 `make split-build`。手改 `dist/publish/` 下的文件会在下次构建时被覆盖。

## 构建 `build.py`

```sh
python3 tools/split/build.py                      # 全部五个仓
python3 tools/split/build.py --only ww2-fleet-core
python3 tools/split/build.py --core-version <sha> # 写入内核版本号
```

流程：按清单展开文件 → 复制内核子集 → 按 `catalog` 裁剪清单并补齐被引用的资产 → 渲染 `index.html`、两份 README、`LICENSE`、`AGENTS.md`、`Makefile`、`.gitignore`、`serve.py` → 写 `vendor/core-manifest.json`。

内置跳过规则：`.blend`、`.mp4` 等渲染产物不入 Git；`.git`、`dist`、`__pycache__` 等目录忽略。

## 校验 `verify.py`

```sh
.venv/bin/python tools/split/verify.py
```

逐仓检查：模块导入闭包、`runtime/` 资源引用、清单裁剪结果、HTML 本地引用、第三方许可证、双语文档配对与语言链接、单文件与仓库总体积、Node 与 Python 测试、离线展品能否从本仓独立导出。任一项不过就整体失败，不发布。

## 发布 `publish.py`

```sh
.venv/bin/python tools/split/publish.py --visibility public --assets exhibits --skip-release
```

| 参数 | 取值 | 说明 |
| --- | --- | --- |
| `--visibility` | `public` / `private` | 新建仓库的可见性 |
| `--only` | 仓库名 | 只发指定仓库（一般不用，会破坏内核版本顺序） |
| `--assets` | `exhibits` / `all` / `none` | Release 附件：仅离线展品 / 加 Blender 工程与短片 / 不传 |
| `--skip-pages` | — | 不动 `gh-pages` 分支与 Pages 配置 |
| `--skip-release` | — | 不改动 Release，附件已存在时用 |

执行顺序：core 先发 → 取 core 的 `main` 提交号 → 每个场景仓用该号重新构建并发布。

**发布顺序不能打乱。** 场景仓的 `vendor/core-manifest.json` 记的是 core 的提交号，core 没先落地就没有这个号。

**强推保护。** 远端提交数超过 3 个时 `push_main()` 会拒绝强推并报错，需要人工处理；这挡住了误覆盖已发布的历史。

## Release 附件

`.blend` 原生工程和渲染短片体积大，**不进 Git 仓库**，改由 Release 附件分发；附件清单写在 `dist/publish/_assets/<仓库名>/sources.md`。

`--assets exhibits` 只传离线展品（8 份，约 497MB），是当前的选择。`--assets all` 会追加 `.blend` 与 `.mp4`（34 个文件，约 1.6GB）。

## 跨仓引用

各仓是独立仓库，相对路径到不了别的仓。跨仓引用一律用绝对地址：

```markdown
[现有对决入口](https://animagus32.github.io/ww2-fleet-midway/fleet.html)
```

Pages 不渲染 Markdown。索引页要链文档时，链 GitHub 的 blob 地址：

```markdown
<a href="https://github.com/animagus32/ww2-fleet-core/blob/main/海战场景选题.md">Scene selection and archival index</a>
```

## 故障处理

| 现象 | 原因与处理 |
| --- | --- |
| `split-verify` 报「仍是中文内容」 | 英文文档正文里真有汉字。若只出现在路径、代码块或语言切换标签里，那是判定逻辑太严，按[双语文档规则](bilingual-docs.md)调整 `residual_chinese()` |
| `split-verify` 报「缺少对应的英文文档」 | 英文版没进本仓。检查 `manifest.json` 的 `files` 是否覆盖了 `.zh-CN.md` |
| README 双语表点开是 404 | 路径拼成了 `X.md.zh-CN.md`，应为 `X.zh-CN.md` |
| 页面 404 | 该页所属仓库的 `gh-pages` 没推上去，或 `make run` 没起服务 |
| `push_main` 拒绝强推 | 远端历史比预期长，人工确认后再推 |
| 展品与仓库不一致 | `make exhibits` 没跑或跑在错误目录；`split-verify` 会比对导出结果 |
| 发布后仓库停在 `gh-pages` 分支 | `push_pages_branch` 若边遍历目录边删除，漏下的未跟踪文件会挡住 `git checkout main`。脚本已改为先把目录项取成列表再删，并强制切回 `main`；`build.py` 物化前也会先 `git checkout -f main`。若仓库已卡在该分支，手动执行 `git -C dist/publish/<仓库名> checkout -f main` 修复 |
