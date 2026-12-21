"""Exercise the workflow in a temporary copy, never in the user's live install."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from zipfile import ZipFile


class CatalogueTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        source = Path(__file__).resolve().parents[1]
        for part in ("tools", "skills", "docs", ".claude-plugin", "downloads"):
            shutil.copytree(source / part, self.root / part, symlinks=True)
        for name in ("README.md", "CONTRIBUTING.md", "VERSION", "UPDATE.json", "LICENSE"):
            shutil.copyfile(source / name, self.root / name)
        self.index = self.root / "tools/catalog.json"
        self.data = json.loads(self.index.read_text(encoding="utf-8"))
        self.first = next(iter(self.data))

    def run_tool(self, *args, success=True):
        result = subprocess.run([sys.executable, "tools/skills.py", *args],
                                cwd=self.root, capture_output=True, text=True)
        self.assertEqual(result.returncode == 0, success, result.stdout + result.stderr)
        if not success:
            self.assertIn("检查失败", result.stderr)

    def test_new_skill(self):
        name = "demo-in-temporary-copy"
        folder = self.root / "skills" / name
        folder.mkdir()
        shutil.copyfile(self.root / "LICENSE", folder / "LICENSE")
        demo = f"---\nname: {name}\ndescription: '测试场景的临时示例'\n---\n# 示例\n"
        (folder / "SKILL.md").write_text(demo, encoding="utf-8")
        self.run_tool("check", success=False)
        self.data[name] = {"title": "示例", "when": "临时测试", "version": "1.0"}
        self.index.write_text(json.dumps(self.data), encoding="utf-8")
        self.run_tool("check", success=False)
        self.run_tool("sync")
        self.run_tool("check")
        self.run_tool("pack")
        self.assertEqual(len(list((self.root / "dist").glob("*.zip"))), len(self.data))
        with ZipFile(self.root / "dist" / f"{name}_v1.0.zip") as z:
            self.assertEqual(sorted(z.namelist()), [f"{name}/LICENSE", f"{name}/SKILL.md"])
            self.assertEqual(z.read(f"{name}/LICENSE"), (self.root / "LICENSE").read_bytes())
            self.assertEqual(z.read(f"{name}/SKILL.md").decode(), demo)
        self.assertIn(name, (self.root / "README.md").read_text(encoding="utf-8"))
        plugin = json.loads((self.root / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
        self.assertIn(f"./skills/{name}", plugin["skills"])

    def test_link_must_travel_with_skill(self):
        entry = self.root / "skills" / self.first / "SKILL.md"
        with entry.open("a", encoding="utf-8") as doc:
            doc.write("\n[越界](../../README.md)\n")
        self.run_tool("pack", self.first, success=False)

    def test_private_material_excluded(self):
        data = self.root / "skills" / self.first / "references" / ".env"
        data.parent.mkdir(exist_ok=True)
        data.touch()
        self.run_tool("pack", success=False)

    def test_download_must_be_current(self):
        entry = self.root / "skills" / self.first / "SKILL.md"
        self.run_tool("check")
        with entry.open("a", encoding="utf-8") as doc:
            doc.write("\n调整示例\n")
        self.run_tool("check", success=False)
        self.run_tool("sync")
        self.run_tool("check")

    def test_license_travels_with_skill(self):
        notice = self.root / "skills" / self.first / "LICENSE"
        notice.write_text("missing copyright", encoding="utf-8")
        self.run_tool("sync", success=False)

    def test_invalid_identifier(self):
        self.run_tool("pack", "../not-a-skill", success=False)


if __name__ == "__main__":
    unittest.main()
