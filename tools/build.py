"""Build deterministic ZIPs from explicit, regular source files. Never scan a home directory."""
import hashlib
import io
import json
from pathlib import Path
import zipfile

ROOT = Path(__file__).resolve().parents[1]
MODULES = ("__init__", "__main__", "cli", "codex", "models", "preferences", "route", "server", "session", "pending", "relay", "inline", "choice", "workflow")
SKILL = "skills/unsaid/SKILL.md"
PACKAGE = ("plugin.json", ".codex-plugin/plugin.json", ".claude-plugin/plugin.json",
           "mcp.json", "hooks/hooks.json", "README.md", "run.py", SKILL) + tuple(f"unsaid/{m}.py" for m in MODULES)
INVENTORY = {
    "unsaid-plugin.zip": {**{p: "plugin/" + p for p in PACKAGE}, "LICENSE": "LICENSE"},
    "unsaid-skill.zip": {"unsaid/SKILL.md": "plugin/" + SKILL, "unsaid/LICENSE": "LICENSE"},
    "unsaid-agents-md.zip": {"AGENTS.md": "integrations/AGENTS.md", "LICENSE": "LICENSE"},
}


def source(root, name):
    path = root / name
    if path.resolve() != path or not path.is_file():
        raise ValueError(f"Expected regular source file at {name}")
    return path.read_bytes()


def archive(root, members):
    stream = io.BytesIO()
    with zipfile.ZipFile(stream, "w") as package:
        for dest, name in sorted(members.items()):
            info = zipfile.ZipInfo(dest, date_time=(1980, 1, 1, 0, 0, 0))
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            package.writestr(info, source(root, name))
    return stream.getvalue()


def build(root=ROOT):
    root = root.resolve()
    version = json.loads(source(root, "plugin/plugin.json"))["version"]
    if len(version.split(".")) != 3 or not all(a.isdecimal() for a in version.split(".")):
        raise ValueError("Expected a release version")
    artifacts = {name: archive(root, files) for name, files in INVENTORY.items()}
    checksums = "".join(f"{hashlib.sha256(data).hexdigest()}  {name}\n"
                        for name, data in sorted(artifacts.items()))
    artifacts["SHA256SUMS.txt"] = checksums.encode()
    parent = root / "dist"
    if parent.is_symlink():
        raise ValueError("Unsafe output directory")
    parent.mkdir(exist_ok=True)
    output = parent / ("v" + version)
    output.mkdir()
    for name, data in artifacts.items():
        with (output / name).open("xb") as f:
            f.write(data)
    return output


if __name__ == "__main__":
    print(build())
