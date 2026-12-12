import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
MARKETPLACE = ROOT / ".claude-plugin" / "marketplace.json"


def read_json(path: Path) -> dict:
    assert path.is_file(), f"missing {path.relative_to(ROOT)}"
    return json.loads(path.read_text(encoding="utf-8"))


def test_marketplace_is_named_urbar():
    assert read_json(MARKETPLACE)["name"] == "urbar"


def plugin_dir() -> Path:
    (entry,) = read_json(MARKETPLACE)["plugins"]
    return ROOT / entry["source"]


def test_marketplace_source_holds_plugin_manifest():
    assert (plugin_dir() / ".claude-plugin" / "plugin.json").is_file()


def test_plugin_is_urbar_at_0_1_0():
    (entry,) = read_json(MARKETPLACE)["plugins"]
    plugin = read_json(plugin_dir() / ".claude-plugin" / "plugin.json")
    assert (entry["name"], plugin["name"], plugin.get("version")) == ("urbar", "urbar", "0.1.0")
