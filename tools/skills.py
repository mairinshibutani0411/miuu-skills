"""Manage the catalogue and produce one portable ZIP per skill. Python 3.9+."""
import argparse
import json
from pathlib import Path
import re
import sys
from zipfile import ZIP_DEFLATED, BadZipFile, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
START, END = "<!-- skills:start -->", "<!-- skills:end -->"
NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
FILES = {"SKILL.md", "LICENSE", "references", "assets", "agents", "scripts"}
PRIVATE = {".env", ".git", ".DS_Store", "__pycache__", "evals", "node_modules"}
LINK = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
VERSION = (ROOT / "VERSION").read_text(encoding="utf-8").strip()


def require(test, message):
    if not test:
        raise ValueError(message)


def read(path):
    return path.read_text(encoding="utf-8")


def dump(obj):
    return json.dumps(obj, ensure_ascii=False, indent=2) + "\n"


def local(root, target):
    path = root / target
    require(not Path(target).is_absolute() and path.resolve().is_relative_to(root.resolve())
            and path.exists(), f"缺失或越界的相对路径 {target}")
    return path


def check_links(path, base):
    for target in LINK.findall(read(path)):
        target = target.split("#", 1)[0].strip("<>")
        if target and not target.startswith(("http://", "https://", "mailto:")):
            require(not Path(target).is_absolute(), f"{path.name} 使用绝对路径")
            local(base, (path.parent.relative_to(base) / target).as_posix())


def contents(folder):
    for p in sorted(folder.rglob("*")):
        rel = p.relative_to(folder)
        require(not p.is_symlink(), f"不要打包软链接 {rel}")
        require(rel.parts[0] in FILES and not PRIVATE.intersection(rel.parts)
                and not p.name.startswith(".") and p.suffix.lower() not in
                {".zip", ".pem", ".key", ".pyc", ".log"}, f"请检查非分发文件 {rel}")
        if p.is_file():
            if p.suffix.lower() == ".md":
                check_links(p, folder)
            yield p


def inspect(name, info):
    require(isinstance(info, dict), f'{name} 的目录记录应为对象')
    require(NAME.fullmatch(name) and len(name) <= 64, f"技能名无效 {name}")
    folder = SKILLS / name
    files = list(contents(folder))
    require((folder / "LICENSE").read_bytes() == (ROOT / "LICENSE").read_bytes(),
            f"{name} 需要附上和仓库一致的 MIT 许可")
    entry = folder / "SKILL.md"
    text = read(entry)
    head = re.match(r"\A---\n(.*?)\n---\n", text, re.S)
    require(head, f"{name} 缺少 YAML 头")
    fields = dict(re.findall(r"^(name|description):[ \t]*([^\n]+)$", head[1], re.M))
    require(fields.get("name", "").strip(" '\"") == name, f"{name} 目录和技能名不一致")
    desc = fields.get("description", "").strip(" '\"")
    require(0 < len(desc) <= 1024 and not set("<>") & set(desc), f"{name} 需要单行简介")
    for key in ("title", "when", "version"):
        s = info.get(key)
        require(isinstance(s, str) and s.strip() and not set("|\n") & set(s), f"{name} 检查 {key}")
    require(re.fullmatch(r"\d+(?:\.\d+){1,2}", info["version"]), f"{name} 版本格式无效")
    declared = re.search(r"(?i)(?<![a-z0-9])v(\d+\.\d+(?:\.\d+)?)(?![\d.])", desc)
    if declared:
        require(declared[1] == info["version"], f"{name} 技能版本与目录不同")
    if "guide" in info:
        require(local(folder, info["guide"]).is_file(), f"{name} 指南应是文件")
    return files


def generated(cat):
    lines = [START, "", "| 技能 | 当前版本 | 什么时候用 | 使用说明 |", "| --- | --- | --- | --- |"]
    for name, info in cat.items():
        base = f"skills/{name}"
        guide = f"[使用指南]({base}/{info['guide']})" if info.get("guide") else "见技能正文"
        lines.append(f"| [{info['title']}]({base}/SKILL.md) · `{name}` | V{info['version']} | {info['when']} | {guide} |")
    path = ROOT / "README.md"
    doc = read(path)
    require(doc.count(START) == doc.count(END) == 1 and doc.index(START) < doc.index(END),
            "README 的技能目录标记有误")
    doc = doc.split(START)[0] + "\n".join(lines + ["", END]) + doc.split(END)[1]
    description = "米悠悠（miuu）的 AI 技能集。miuu Learning Assistant 陪你用真实工作练习判断，积累可复用的经验。"
    author = {"name": "米悠悠（miuu）"}
    plugin = {"name": "miuu", "license": "MIT", "version": VERSION, "description": description,
              "author": author, "skills": [f"./skills/{name}" for name in cat]}
    market = {"name": "miuu-skills", "owner": author, "metadata": {"version": VERSION,
              "description": description}, "plugins": [{"name": "miuu", "source": "./",
              "description": description, "version": VERSION, "strict": True}]}
    return {path: doc, ROOT / ".claude-plugin/plugin.json": dump(plugin),
            ROOT / ".claude-plugin/marketplace.json": dump(market)}


def write_package(archive, files):
    archive.parent.mkdir(exist_ok=True)
    require(not archive.parent.is_symlink() and not archive.is_symlink(), "不支持输出到软链接")
    with ZipFile(archive, "w") as z:
        for f in files:
            zi = ZipInfo(f.relative_to(SKILLS).as_posix())
            zi.create_system = 3
            zi.external_attr = (0o100755 if f.stat().st_mode & 0o111 else 0o100644) << 16
            z.writestr(zi, f.read_bytes(), compress_type=ZIP_DEFLATED)
    verify_package(archive, files)


def verify_package(archive, files):
    require(archive.is_file() and not archive.is_symlink(), f"请运行 sync 生成 {archive.name}")
    with ZipFile(archive) as z:
        require(z.testzip() is None and sorted(z.namelist()) ==
                sorted(f.relative_to(SKILLS).as_posix() for f in files), "压缩包清单与源文件不符")
        for f in files:
            require(z.read(f.relative_to(SKILLS).as_posix()) == f.read_bytes(), f"{f.name} 内容不一致")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["check", "sync", "pack"])
    parser.add_argument("skill", nargs="?")
    args = parser.parse_args()
    cat = json.loads(read(ROOT / "tools/catalog.json"))
    require(cat and isinstance(cat, dict), "需要技能目录")
    require(not args.skill or (args.action == "pack" and args.skill in cat), "pack 后可指定已收录的技能名")
    require(re.fullmatch(r"\d+\.\d+\.\d+", VERSION) and
            json.loads(read(ROOT / "UPDATE.json"))["version"] == VERSION, "请核对工具箱版本")
    require(not SKILLS.is_symlink() and all(not d.is_symlink() for d in SKILLS.iterdir()), "不支持技能软链接")
    require(set(cat) == {d.name for d in SKILLS.iterdir() if d.is_dir()}, "请核对 skills 与 tools/catalog.json")
    entries = {n: inspect(n, data) for n, data in cat.items()}
    for path, text in generated(cat).items():
        if args.action == "sync":
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
        require(read(path) == text, f"{path.name} 未同步，请运行 python3 tools/skills.py sync")
    for name, files in entries.items():
        public_zip = ROOT / "downloads" / f"{name}.zip"
        if args.action == "sync":
            write_package(public_zip, files)
        else:
            verify_package(public_zip, files)
    require({p.stem for p in (ROOT / "downloads").glob("*.zip")} == set(entries),
            "请核对 downloads 中的安装包与目录")
    for doc in [ROOT / "README.md", ROOT / "CONTRIBUTING.md", *(ROOT / "docs").glob("*.md")]:
        check_links(doc, ROOT)
    print(f"检查通过 · {len(cat)} 项技能 · 工具箱 {VERSION}")
    if args.action == "pack":
        for name in ([args.skill] if args.skill else cat):
            archive = ROOT / "dist" / f"{name}_v{cat[name]['version']}.zip"
            write_package(archive, entries[name])
            print(archive.relative_to(ROOT))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, TypeError, BadZipFile) as error:
        sys.exit(f"检查失败 · {error}")
