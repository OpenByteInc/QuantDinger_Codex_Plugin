"""Pin PyPI wheel hashes for the macOS distribution; run only during release work."""
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
from pathlib import Path
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
requirements = [line for line in (ROOT / "plugins/quantdinger/build/requirements-win-x64.txt").read_text().splitlines()
                if line and not line.lower().startswith(("pywin32",))]


def resolve(requirement):
    package, version = requirement.split("==")
    if package == "quantdinger-mcp":
        wheel = ROOT / "plugins/quantdinger-macos/runtime" / f"quantdinger_mcp-{version}-py3-none-any.whl"
        if not wheel.is_file():
            raise ValueError("bundled_mcp_wheel_required")
        checksum = hashlib.sha256(wheel.read_bytes()).hexdigest()
        expected = json.loads((ROOT / "plugins/quantdinger/build/wheels-win-x64.lock.json").read_text())
        if expected.get(wheel.name) != checksum:
            raise ValueError("bundled_mcp_wheel_hash_mismatch")
        return requirement + " --hash=sha256:" + checksum
    with urllib.request.urlopen(f"https://pypi.org/pypi/{package}/{version}/json", timeout=30) as response:
        metadata = json.load(response)
    wheels = [item for item in metadata["urls"] if item["packagetype"] == "bdist_wheel"
              and ("-any.whl" in item["filename"] or "macosx" in item["filename"])]
    assert wheels, requirement
    hashes = sorted({item["digests"]["sha256"] for item in wheels})
    return requirement + " \\\n" + " \\\n".join("    --hash=sha256:" + value for value in hashes)


with ThreadPoolExecutor(max_workers=6) as pool:
    locked = list(pool.map(resolve, requirements))
destination = ROOT / "plugins/quantdinger-macos/runtime/requirements-macos.lock"
destination.parent.mkdir(parents=True, exist_ok=True)
destination.write_text("# Pinned wheel hashes; quantdinger-mcp is bundled alongside this lock.\n" + "\n".join(locked) + "\n")
print(f"Locked {len(locked)} dependencies")
