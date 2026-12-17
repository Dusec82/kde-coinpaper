"""Bundle only runtime files from the pinned core, or use the vendored copy."""
from pathlib import Path
import hashlib
import json
import subprocess
import sys
import zipfile

ROOT = Path(__file__).resolve().parent
PKG = ROOT / "package"
CORE = PKG / "contents/core"
TAG = "v0.1.0-alpha.1"
COMMIT = "80c09bb7ba3625f43894f8502e2a3ad7a7e882ba"
FILES = """LICENSE ORIGIN.md Stage.qml Aurora.qml Chart.qml LandscapeLayers.qml
Market.js Draft.js Colors.js Landscape.js Seasons.js Sky.js assets.json
aurora.frag aurora.frag.qsb curtains.frag curtains.frag.qsb build.sh
scripts/quotes.py scripts/cities.py data/NOTICE.md data/SunCalc-LICENSE.txt
data/SunCalc.mjs data/cities.db tools/build_cities.py""".split()


def bundle(repo):
    def git(*args):
        return subprocess.check_output(["git", "-C", repo, *args])
    if git("rev-parse", TAG + "^{commit}").decode().strip() != COMMIT:
        raise ValueError("unexpected core revision")
    hashes = {}
    for name in FILES:
        path = CORE / name
        path.parent.mkdir(parents=True, exist_ok=True)
        data = git("show", COMMIT + ":" + name)
        path.write_bytes(data)
        hashes[name] = hashlib.sha256(data).hexdigest()
    (CORE / "origin.json").write_text(json.dumps(dict(tag=TAG, commit=COMMIT, files=hashes), indent=2)+"\n")


def build():
    info = json.loads((CORE / "origin.json").read_text())
    if info["commit"] != COMMIT or info["tag"] != TAG:
        raise ValueError("core revision mismatch")
    for name in FILES:
        if hashlib.sha256((CORE / name).read_bytes()).hexdigest() != info["files"][name]:
            raise ValueError(name)
    metadata = json.loads((PKG/"metadata.json").read_text())["KPlugin"]
    out = ROOT / "dist" / (metadata["Id"] + "-" + metadata["Version"] + ".zip")
    out.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as archive:
        for name in ["metadata.json","contents/config/main.xml","contents/ui/main.qml",
                     "contents/ui/config.qml","contents/worker.py","contents/core/origin.json",
                     *["contents/core/"+name for name in FILES]]:
            # Keep the archive independent of checkout times and local file modes.
            item = zipfile.ZipInfo(name)
            item.external_attr = (0o100755 if name.endswith("/build.sh") else 0o100644) << 16
            archive.writestr(item, (PKG/name).read_bytes(), compress_type=zipfile.ZIP_DEFLATED)
    print(out)


if __name__ == "__main__":
    if len(sys.argv) == 2:
        bundle(sys.argv[1])
    build()
