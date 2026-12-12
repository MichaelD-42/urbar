import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]


def test_checkout_can_fetch_a_sha256_repository():
    # The repo uses the SHA-256 object format; checkout before v6 runs a plain `git init` (SHA-1)
    # and then cannot fetch a 64-hex commit id ("couldn't find remote ref").
    workflows = sorted((ROOT / ".github" / "workflows").glob("*.yml"))
    uses = [u for w in workflows for u in re.findall(r"uses:\s*actions/checkout@v(\d+)", w.read_text(encoding="utf-8"))]
    assert uses, "no actions/checkout step found"
    assert all(int(major) >= 6 for major in uses), f"actions/checkout majors {uses} include one below v6"
