#!/usr/bin/env python3
"""把公开仓库 skills/ 下的方法论拼成一份给人读的单文件版。

用法：python3 scripts/build-gaozhao-handbook.py
输出：仓库根目录的高招<版本>-完整版.md（版本号取自 SKILL.md 标题）。
仅依赖 Python 3 标准库；路径相对于脚本定位，不依赖运行时的工作目录。
请修改 skills/ 源文件后重新生成；旧版本文件保留不动。
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS = os.path.join(ROOT, "skills")
SKILL = os.path.join(SKILLS, "gaozhao")
with open(os.path.join(SKILL, "SKILL.md"), encoding="utf-8") as source:
    _m = re.search(r"^# 高招 · ([0-9]+(?:\.[0-9]+)*)\s*$", source.read(), re.M)
if not _m:
    sys.exit("无法从 skills/gaozhao/SKILL.md 标题读取版本号，停止生成。")
VERSION = _m.group(1)
OUT = os.path.join(ROOT, f"高招{VERSION}-完整版.md")

PARTS = [
    ("第一部分 · 总览", ["SKILL.md"]),
    ("第二部分 · 八个步骤", [f"steps/{n}" for n in sorted(os.listdir(os.path.join(SKILL, "steps"))) if n.endswith(".md")]),
    ("第三部分 · 专题资料", ["references/ai-talent-standards.md", "references/talent-map.md", "references/hm-funnel.md",
                       "references/hm-os.md", "references/offer-ownership.md"]),
    ("第四部分 · 案例", [f"cases/{n}" for n in sorted(os.listdir(os.path.join(SKILL, "cases")))
                      if n.endswith(".md") and n != "_template.md"] + ["cases/_template.md"]),
    ("第五部分 · 底层原则", ["principles.md"]),
    ("附录 · 配套环节包", ["../vuca-intake/SKILL.md", "../star-engage/SKILL.md", "../talent-read/SKILL.md"]),
    ("版本说明", ["CHANGELOG.md"]),
]

HUMAN_WORDING = {
    "先读本文件。定位到哪一步，再读对应的 `steps/` 文件；不要一次塞全包。":
        "先读这一部分。定位到卡在哪一步，再翻第二部分对应的步骤。",
    "专题资料放在 `references/`，真实案例放在 `cases/`，都由步骤文件按需指过去：":
        "专题资料在第三部分，真实案例在第四部分，各步骤会按需指过去：",
    "见 SKILL.md「": "见「",
}

SIBLINGS = {"vuca-intake": "附录 A", "star-engage": "附录 B", "talent-read": "附录 C"}


def read(rel):
    with open(os.path.join(SKILL, rel), encoding="utf-8") as f:
        return f.read()


def strip_frontmatter(text):
    if text.startswith("---\n"):
        end = text.find("\n---\n", 4)
        if end != -1:
            return text[end + 5:]
    return text


def title_of(text, rel):
    if rel.endswith("_template.md"):
        return "案例模板"
    for line in strip_frontmatter(text).splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return rel


def drop_section(text, heading):
    """删掉某个二级标题到下一个同级标题（或文末）之间的内容。"""
    lines, out, skipping = text.splitlines(), [], False
    for line in lines:
        if line.startswith("## "):
            skipping = line.strip() == heading
        if not skipping:
            out.append(line)
    return "\n".join(out)


def main():
    titles = {}
    for _, files in PARTS:
        for rel in files:
            titles[os.path.normpath(rel)] = title_of(read(rel), rel)

    def resolve(src_rel, target):
        target = target.split("#")[0]
        if not target:
            return None
        path = os.path.normpath(os.path.join(os.path.dirname(src_rel), target))
        if path in titles:
            return titles[path]
        if path.rstrip("/") == "cases":
            return "第四部分 · 案例"
        return None

    def rewrite(text, src_rel):
        def md_link(m):
            label, target = m.group(1), m.group(2)
            t = resolve(src_rel, target)
            if t is None:
                return m.group(0)
            if label == t:
                return label
            if label.strip("`").endswith((".md", "/")):
                return f"「{t}」"
            return f"{label}（见「{t}」）"

        text = re.sub(r"\[([^\]]+)\]\(([^)\s]+\.md(?:#[^)]*)?|[^)\s]*cases/)\)", md_link, text)

        def code_path(m):
            t = resolve(src_rel, m.group(1)) or resolve("SKILL.md", m.group(1))
            return f"「{t}」" if t else m.group(0)

        text = re.sub(r"`((?:\.\./)?(?:references|cases|steps)/[^`]+\.md)`", code_path, text)
        for name, appx in SIBLINGS.items():
            text = re.sub(rf"`{name}`(?!（)", f"`{name}`（{appx}）", text)
        return text

    def shift(text):
        out, fence = [], False
        for line in text.splitlines():
            if line.lstrip().startswith("```"):
                fence = not fence
            if not fence and re.match(r"#{1,5} ", line):
                line = "#" + line
            out.append(line)
        return "\n".join(out)

    body = []
    toc = []
    for part, files in PARTS:
        body.append(f"# {part}\n")
        toc.append(f"- {part}")
        for i, rel in enumerate(files):
            text = strip_frontmatter(read(rel))
            if rel == "SKILL.md":
                text = drop_section(text, "## AI 在每个环节只准做这些")
            if rel.endswith("_template.md"):
                text = re.sub(r"^# .+$", "# 案例模板", text, count=1, flags=re.M)
            if part.startswith("附录"):
                letter = "ABC"[i]
                text = re.sub(r"^# (.+)$", lambda m: f"# 附录 {letter} · {m.group(1)}", text, count=1, flags=re.M)
            text = rewrite(text, rel)
            for old, new in HUMAN_WORDING.items():
                text = text.replace(old, new)
            body.append(shift(text).strip() + "\n")
            toc.append(f"  - {title_of(text, rel)}")

    head = f"""> 本文件由 `skills/` 下的 skill 自动合成，内容以 `skills/` 为准。
# 高招 · {VERSION} 完整版

给招聘同事和 HRBP 读的完整版本。和 AI 用的 skill 内容一致，只是合成一份、按顺序排好。

**怎么读**
- 第一次读：先看第一部分「总览」，了解两条线、硬规则和八个步骤；其余部分遇到对应卡点再翻。
- 每个步骤都分四层：目标与完成标准 / 判断点 / 模板 / 案例。**判断点是核心**：看到什么信号，往哪里走。
- 文中提到 `vuca-intake`、`star-engage`、`talent-read` 时，指附录 A、B、C 的配套环节包。

## 目录

""" + "\n".join(toc) + "\n\n---\n\n"

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(head + "\n".join(body) + "\n")
    print(f"wrote {os.path.relpath(OUT, ROOT)}")


if __name__ == "__main__":
    sys.exit(main())
