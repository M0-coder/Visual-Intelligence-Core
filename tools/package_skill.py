"""Build the experimental skill ZIP from a strict, local file allowlist."""
import argparse
import hashlib
import re
import zipfile
from pathlib import Path

NAME = "visual-intelligence-core"
VERSION = "0.3.1"
FILES = ("SKILL.md", "references/activation.md", "references/routing.md",
         "references/visual-inspection.md", "scripts/runtime.py")


def collect(root):
    root = Path(root)
    if root.name != NAME or root.is_symlink() or not root.is_dir():
        raise ValueError("invalid skill root")
    paths = list(root.rglob("*"))
    if any(p.is_symlink() for p in paths):
        raise ValueError("symlink forbidden")
    if {p.relative_to(root).as_posix() for p in paths if p.is_file()} != set(FILES):
        raise ValueError("unexpected or missing file")
    data = {name: (root / name).read_bytes() for name in FILES}
    if any(not value or len(value) > 100_000 for value in data.values()):
        raise ValueError("empty or oversized resource")
    s = data["SKILL.md"].decode("utf-8")
    if not s.startswith("---\n") or "\n---\n" not in s[4:]:
        raise ValueError("frontmatter missing")
    header = s.split("\n---\n", 1)[0]
    if not re.search(r"(?m)^name: " + NAME + "$", header):
        raise ValueError("name mismatch")
    if not re.search(r'(?m)^  version: "' + re.escape(VERSION) + '"$', header):
        raise ValueError("version mismatch")
    desc = re.findall(r"(?m)^description: (.+)$", header)
    if len(desc) != 1 or len(desc[0]) > 1024:
        raise ValueError("invalid description")
    refs = re.findall(r"\]\(((?:references|scripts)/[^)]+)\)", s)
    if set(refs) != set(FILES[1:]):
        raise ValueError("reference mismatch")
    for name in FILES[1:4]:
        if VERSION not in data[name].decode("utf-8").splitlines()[0]:
            raise ValueError("reference version mismatch")
    compile(data["scripts/runtime.py"], "scripts/runtime.py", "exec")
    return data


def build(root, output):
    data = collect(root)
    output = Path(output)
    if output.exists():
        raise FileExistsError(output)
    with zipfile.ZipFile(output, "x", compression=zipfile.ZIP_STORED) as z:
        for name in sorted(data):
            info = zipfile.ZipInfo(NAME + "/" + name, (1980, 1, 1, 0, 0, 0))
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            z.writestr(info, data[name])
    with zipfile.ZipFile(output) as z:
        if z.testzip() is not None or z.namelist() != [NAME + "/" + n for n in sorted(data)]:
            raise ValueError("archive integrity failure")
        if any(z.read(NAME + "/" + n) != value for n, value in data.items()):
            raise ValueError("archive content mismatch")
    return hashlib.sha256(output.read_bytes()).hexdigest()


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("root", type=Path)
    p.add_argument("output", type=Path)
    a = p.parse_args()
    print(build(a.root, a.output))
