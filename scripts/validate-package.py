#!/usr/bin/env python3
"""Read-only validation of the shared skill and both client catalogs."""
from pathlib import Path
import hashlib, json, re, stat

ROOT = Path(__file__).resolve().parents[1]

def load(path):
    return json.loads((ROOT / path).read_text())

def package_digest(root):
    entries = []
    for p in [root, *root.rglob("*")]:
        mode = p.lstat().st_mode
        assert not p.is_symlink() and (stat.S_ISDIR(mode) or stat.S_ISREG(mode)), f"Regular path required: {p}"
        assert not mode & 0o7022, f"Unsafe permissions: {p}"
        directory = p.is_dir()
        assert mode & 0o400 and (not directory or mode & 0o100), f"Owner access required: {p}"
        executable = bool(mode & 0o111)
        assert not executable or mode & 0o100, f"Owner execute required: {p}"
        row = {"path": "." if p == root else p.relative_to(root).as_posix(), "type": "directory" if directory else "file", "mode": "0755" if directory or executable else "0644"}
        if not directory:
            data = p.read_bytes()
            row.update(size=len(data), digest=hashlib.sha256(data).hexdigest())
        entries.append(row)
    entries.sort(key=lambda row: row["path"])
    data = json.dumps({"format": "codex-skill-package-v1", "entries": entries}, ensure_ascii=False, separators=(",", ":")).encode()
    return hashlib.sha256(data).hexdigest()

def validate():
    upstream = load("UPSTREAM.json")
    root_manifest = load("plugin.json")
    claude = load(".claude-plugin/plugin.json")
    version = (ROOT / "skills/page-review/VERSION").read_text().strip()
    assert re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", version), "Skill VERSION must be semver"
    assert root_manifest["name"] == claude["name"] == "page-review"
    assert root_manifest["version"] == claude["version"], "Client package versions differ"
    assert upstream["version"] == version, "Upstream skill version differs"
    assert re.fullmatch(r"[0-9a-f]{40}", upstream["commit"]), "Full upstream commit required"
    assert upstream["repository"] == "btilus/projectstart-engineering-standards"
    assert upstream["path"] == "skills/page-review"
    assert package_digest(ROOT / "skills/page-review") == upstream["packageDigest"], "Skill differs from reviewed package digest"
    for name in (".claude-plugin/marketplace.json", ".agents/plugins/marketplace.json"):
        market = load(name)
        assert market["name"] == "projectstart-page-review"
        assert len(market["plugins"]) == 1
        entry = market["plugins"][0]
        assert entry["name"] == "page-review"
        source = entry["source"]
        assert source == "./" or source == {"source": "local", "path": "./"}, "Both catalogs must select the same root"
    for manifest in (root_manifest, claude):
        assert not any(k in manifest for k in ("hooks", "mcpServers", "commands", "agents")), "Package must remain skill-only"
    assert sorted(p.name for p in (ROOT / "skills").iterdir()) == ["page-review"]
    print(f"Page Review {version}: digest and both plugin catalogs valid (package {root_manifest['version']}).")

if __name__ == "__main__":
    validate()
