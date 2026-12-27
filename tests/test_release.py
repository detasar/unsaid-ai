"""Distribution checks use only the project and private temporary folders."""
import hashlib
import io
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import build


class Distribution(unittest.TestCase):
    def test_manifests(self):
        def load(name):
            return json.loads((ROOT / name).read_text(encoding="utf8"))

        version = load("plugin/plugin.json")["version"]
        for name in ("plugin.json", ".codex-plugin/plugin.json", ".claude-plugin/plugin.json"):
            manifest = load("plugin/" + name)
            self.assertEqual((manifest["name"], manifest["version"]), ("unsaid", version))
        for name in (".agents/plugins/marketplace.json", ".claude-plugin/marketplace.json"):
            store = load(name)
            self.assertEqual(store["name"], "unsaid-lab")
            item, = store["plugins"]
            self.assertEqual(item["name"], "unsaid")
            src = item["source"]
            self.assertEqual(src if isinstance(src, str) else src["path"], "./plugin")
        # A host can accept the marketplace but silently drop a malformed MCP file.
        mcp = load("plugin/mcp.json")
        self.assertEqual(mcp["$schema"], "https://agent-plugins.org/schemas/1.0.0/mcp.schema.json")
        tool = mcp["mcpServers"]["unsaid"]
        self.assertEqual((tool["type"], tool["cwd"]), ("stdio", "${PLUGIN_ROOT}"))
        self.assertEqual(tool["command"], "python3")
        self.assertEqual(tool["args"], ["-I", "-B", "run.py", "mcp"])

    def test_installed_archive(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            for entries in build.INVENTORY.values():
                for source in entries.values():
                    path = root / source
                    path.parent.mkdir(exist_ok=True, parents=True)
                    shutil.copyfile(ROOT / source, path)
            (root / "plugin" / "unlisted.txt").write_text("Exclude this")
            result = build.build(root)
            hashes = (result / "SHA256SUMS.txt").read_text().splitlines()
            self.assertEqual(len(hashes), 3)
            for file, items in build.INVENTORY.items():
                raw = (result / file).read_bytes()
                self.assertIn(f"{hashlib.sha256(raw).hexdigest()}  {file}", hashes)
                self.assertEqual(raw, build.archive(ROOT, items))
                with zipfile.ZipFile(io.BytesIO(raw)) as package:
                    self.assertEqual(package.namelist(), sorted(items))
                    for dest, source in items.items():
                        self.assertEqual(package.read(dest), (ROOT / source).read_bytes())
                    if file == "unsaid-plugin.zip":
                        self.assertIn("unsaid/session.py", package.namelist())
                        package.extractall(root / "extracted")
            app = root / "extracted"
            mcp = json.loads((app / "mcp.json").read_bytes())["mcpServers"]["unsaid"]
            request = '{"jsonrpc":"2.0","id":7,"method":"tools/list"}'
            run = subprocess.run([sys.executable, *mcp["args"]], input=request, text=True,
                                 cwd=app, env={"HOME": str(root)}, capture_output=True, check=True, timeout=10)
            tool, = json.loads(run.stdout)["result"]["tools"]
            self.assertEqual(tool["name"], "unsaid_route")
            self.assertFalse((root / ".config").exists())
            with self.assertRaises(FileExistsError):
                build.build(root)

    def test_reject_symlink(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            (root / "link").symlink_to(ROOT / "LICENSE")
            with self.assertRaises(ValueError):
                build.archive(root, {"license": "link"})

    def test_portable_policy(self):
        body = (ROOT / "plugin" / build.SKILL).read_text().split("---", 2)[2].strip()
        marker = (ROOT / "integrations" / "AGENTS.md").read_text().strip()
        self.assertEqual(marker, f"<!-- UNSAID:START -->\n{body}\n<!-- UNSAID:END -->")


if __name__ == "__main__":
    unittest.main()
