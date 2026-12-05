"""Local, dependency-free activation checks and conservative route suggestions."""
import argparse
import hashlib
import importlib.util
import json
import re
import shutil
import stat
import zipfile
from pathlib import Path

NAME = "visual-intelligence-core"
VERSION = "0.3.1"
FILES = ("SKILL.md", "references/activation.md", "references/routing.md",
         "references/visual-inspection.md", "scripts/runtime.py")
ROUTES = {
    "web_scene": (("webgpu", "webgl2", "canvas2d", "static")),
    "editable_3d": (("blender", "trimesh")),
    "image_restore": (("opencv", "pillow")),
    "animation": (("blender", "canvas2d", "svg")),
}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def verify(archive, expected):
    if not isinstance(expected, str) or not re.fullmatch(r"[a-f0-9]{64}", expected):
        raise ValueError("independently supplied lowercase SHA-256 required")
    path = Path(archive)
    if path.is_symlink() or not path.is_file() or path.stat().st_size > 1_000_000:
        raise ValueError("invalid archive")
    raw = path.read_bytes()
    actual = digest(raw)
    if actual != expected:
        raise ValueError("archive digest mismatch")
    from io import BytesIO
    with zipfile.ZipFile(BytesIO(raw)) as z:
        infos = z.infolist()
        names = [i.filename for i in infos]
        if sorted(names) != sorted(NAME + "/" + f for f in FILES):
            raise ValueError("unexpected, duplicate or missing member")
        if any(i.flag_bits & 1 or i.compress_type != zipfile.ZIP_STORED or
               not 0 < i.file_size <= 100_000 or
               stat.S_IFMT(i.external_attr >> 16) != stat.S_IFREG for i in infos):
            raise ValueError("unsafe member")
        data = {f: z.read(NAME + "/" + f) for f in FILES}
    header = data["SKILL.md"].decode("utf-8").split("\n---\n", 1)[0]
    if not header.startswith("---\n") or not re.search(r"(?m)^name: " + NAME + "$", header):
        raise ValueError("skill identity mismatch")
    if not re.search(r'(?m)^  version: "' + re.escape(VERSION) + '"$', header):
        raise ValueError("skill version mismatch")
    for f in FILES[1:4]:
        if VERSION not in data[f].decode("utf-8").splitlines()[0]:
            raise ValueError("reference version mismatch")
    return {"version": VERSION, "archive_sha256": actual,
            "members": {f: digest(data[f]) for f in FILES},
            "archive_identity_control_result": "PASS",
            "native_installation_control_result": "NOT_VERIFIED",
            "authenticity_control_result": "NOT_VERIFIED"}


def discover():
    modules = {"pillow": "PIL", "opencv": "cv2", "trimesh": "trimesh"}
    commands = ("blender", "ffmpeg", "node", "inkscape")
    result = {}
    for name, module in modules.items():
        try:
            found = importlib.util.find_spec(module) is not None
        except (ImportError, ValueError, AttributeError):
            found = False
        result[name] = {"discovered": found, "control_result": "NOT_VERIFIED"}
    for name in commands:
        result[name] = {"discovered": shutil.which(name) is not None,
                        "control_result": "NOT_VERIFIED"}
    for name in ("webgpu", "webgl2", "canvas2d", "svg", "static"):
        result[name] = {"discovered": None, "control_result": "NOT_VERIFIED"}
    return result


def route(intent, observations, context, allow_static=False):
    if intent not in ROUTES or not isinstance(context, str) or not context.strip():
        raise ValueError("unknown intent or missing context")
    if not isinstance(observations, dict) or type(allow_static) is not bool:
        raise ValueError("invalid observations or fallback policy")
    for engine in ROUTES[intent]:
        if engine == "static" and not allow_static:
            continue
        o = observations.get(engine)
        if (isinstance(o, dict) and o.get("control_result") == "PASS" and
                o.get("context") == context and isinstance(o.get("evidence"), str) and
                o["evidence"].strip()):
            return {"suggested_engine": engine, "basis": "CALLER_REPORTED",
                    "execution_control_result": "NOT_VERIFIED"}
    return {"suggested_engine": None, "basis": "NO_MATCHING_OBSERVATION",
            "execution_control_result": "NOT_VERIFIED"}


def main():
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="cmd", required=True)
    v = sub.add_parser("verify")
    v.add_argument("archive")
    v.add_argument("expected")
    sub.add_parser("discover")
    r = sub.add_parser("route")
    r.add_argument("intent", choices=ROUTES)
    r.add_argument("observations", type=Path)
    r.add_argument("context")
    r.add_argument("--allow-static", action="store_true")
    a = p.parse_args()
    if a.cmd == "verify":
        out = verify(a.archive, a.expected)
    elif a.cmd == "discover":
        out = discover()
    else:
        out = route(a.intent, json.loads(a.observations.read_text()), a.context, a.allow_static)
    print(json.dumps(out, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
