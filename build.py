"""Bundle only runtime files from the pinned core, or use the vendored copy."""
from pathlib import Path
import argparse
import json
import re
import zipfile

import delivery

ROOT = Path(__file__).resolve().parent
PKG = ROOT / "package"


def build():
    files = delivery.check()
    descriptor = json.loads((PKG/"metadata.json").read_text())
    metadata = descriptor["KPlugin"]
    if descriptor["KPackageStructure"] != "Plasma/Wallpaper" or metadata["Id"] != "org.dusec.coinpaper":
        raise ValueError("unexpected wallpaper identity")
    version = metadata["Version"]
    if not re.fullmatch(delivery.VERSION, version):
        raise ValueError("invalid KDE version")
    for doc in ("README.md", "README.ru.md"):
        text = (ROOT/doc).read_text()
        if not text.splitlines()[0].endswith(" · " + version) or f"org.dusec.coinpaper-{version}.zip" not in text:
            raise ValueError("incorrect package version in " + doc)
    out = ROOT / "dist" / (metadata["Id"] + "-" + metadata["Version"] + ".zip")
    out.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as archive:
        for name in ["metadata.json","contents/config/main.xml","contents/ui/main.qml",
                     "contents/ui/config.qml","contents/worker.py","contents/core/origin.json",
                     *["contents/core/"+name for name in files]]:
            # Keep the archive independent of checkout times and local file modes.
            item = zipfile.ZipInfo(name)
            item.external_attr = (0o100755 if name.endswith("/build.sh") else 0o100644) << 16
            archive.writestr(item, (PKG/name).read_bytes(), compress_type=zipfile.ZIP_DEFLATED)
    return out


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repository", nargs="?", help="verify against a local core repository")
    args = parser.parse_args()
    if args.repository:
        delivery.verify(args.repository)
    print(build())
