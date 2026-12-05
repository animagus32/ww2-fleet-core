#!/usr/bin/env python3
"""检查工作区里的读者文档：双语配对、语言链接、死链与失效锚点。

在提交或发布之前运行。发布后的逐仓校验由 `tools/split/verify.py` 负责；
这个脚本覆盖的是单体工作区，包括 `skills/` 下的参考文档。

用法：
    python3 skills/ww2-fleet-release/scripts/check_docs.py
    python3 skills/ww2-fleet-release/scripts/check_docs.py --quiet

退出码 0 表示没有发现问题，1 表示有。
"""
import argparse
import re
import sys
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SKIP_DIRS = {".git", "dist", "node_modules", ".venv", "__pycache__", "runtime"}

LINK = re.compile(r"\[([^\]]*)\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
CHINESE = re.compile(r"[一-鿿]")
CODE_SPAN = re.compile(r"`[^`]*`")
LINK_TARGET = re.compile(r"\]\([^)]*\)")
LANGUAGE_LINK = re.compile(r"\[[^\]]*(?:中文|English|Chinese)[^\]]*\]\([^)]*\)")

# 根目录的这几个文件不是「读者文档」，其余位置的 README.md 都是。
ROOT_EXCLUDED = {"README.md", "README.zh-CN.md", "AGENTS.md"}


def markdown_files():
    for path in sorted(ROOT.rglob("*.md")):
        if SKIP_DIRS & set(path.relative_to(ROOT).parts):
            continue
        yield path


def strip_fenced_code(text):
    """去掉围栏代码块。块里的内容是示例，不是真实链接，也不是正文。"""
    lines = []
    inside = False
    for line in text.splitlines():
        if line.lstrip().startswith("```"):
            inside = not inside
            continue
        if not inside:
            lines.append(line)
    return "\n".join(lines)


def slugify(heading):
    """GitHub 生成标题锚点的方式：小写、去掉标点、空格转连字符。"""
    text = heading.strip().lower()
    text = re.sub(r"[^\w\s-]", "", text, flags=re.UNICODE)
    return re.sub(r"\s+", "-", text.strip())


def anchors(text):
    """文档里所有标题的锚点，重名标题按 GitHub 的规则加序号。"""
    counts = {}
    result = set()
    for heading in re.findall(r"^#{1,6}\s+(.*)$", text, re.M):
        base = slugify(heading)
        index = counts.get(base, 0)
        counts[base] = index + 1
        result.add(base if index == 0 else f"{base}-{index}")
    return result


def residual_chinese(text):
    """正文里剩下的中文。排除语言切换行、代码块、链接目标与语言链接。

    英文文档里剩下的中文通常来自磁盘上的真实路径（例如 `飞机材质前后对比.jpg`），
    这些必须原样保留，不算漏译。
    """
    for line in strip_fenced_code(text).splitlines():
        if "English" in line and "zh-CN" in line:
            continue
        stripped = CODE_SPAN.sub("", line)
        stripped = LANGUAGE_LINK.sub("", stripped)
        stripped = LINK_TARGET.sub("]", stripped)
        if CHINESE.search(stripped):
            return True
    return False


def check_links(path, text, problems):
    """本地链接的目标是否存在，锚点是否还能解析。"""
    for match in LINK.finditer(strip_fenced_code(text)):
        target = match.group(2).strip()
        if target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        file_part, _, anchor = target.partition("#")
        file_part = file_part.split("?")[0]
        if not file_part:
            continue
        resolved = (path.parent / urllib.parse.unquote(file_part)).resolve()
        if not resolved.exists():
            problems.append(f"{path.relative_to(ROOT)} → {target}：目标文件不存在")
            continue
        if anchor and resolved.suffix == ".md":
            if anchor not in anchors(resolved.read_text(encoding="utf-8", errors="ignore")):
                problems.append(f"{path.relative_to(ROOT)} → {target}：锚点失效")


def check_pair(path, text, problems):
    """英文文档与中文副本必须成对，两边都要有语言链接。"""
    relative = path.relative_to(ROOT)
    if relative.name in ROOT_EXCLUDED and len(relative.parts) == 1:
        return
    if relative.parts[0] == "skills":
        return
    if path.name.endswith(".zh-CN.md"):
        english = path.with_name(path.name[:-len(".zh-CN.md")] + ".md")
        if not english.is_file():
            problems.append(f"{relative}：没有对应的英文文档")
        elif "English" not in text:
            problems.append(f"{relative}：缺少指向英文版的语言链接")
        return
    twin = path.with_name(path.name[:-3] + ".zh-CN.md")
    if not twin.is_file():
        if residual_chinese(text):
            problems.append(f"{relative}：只有中文版本，缺少英文版")
        return
    if residual_chinese(text):
        problems.append(f"{relative}：仍是中文内容，英文版应放在这个路径")
    elif "zh-CN.md" not in text:
        problems.append(f"{relative}：缺少指向中文版的语言链接")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--quiet", action="store_true", help="只输出问题，不输出统计")
    args = parser.parse_args()

    problems = []
    count = 0
    for path in markdown_files():
        text = path.read_text(encoding="utf-8", errors="ignore")
        count += 1
        check_links(path, text, problems)
        check_pair(path, text, problems)

    for problem in problems:
        print(f"✗ {problem}")
    if not args.quiet:
        print(f"检查了 {count} 个 Markdown 文档，{len(problems)} 个问题。")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
