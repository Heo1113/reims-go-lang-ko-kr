"""Build and verify a declaration-only package. Uses the official Reims-Go CLI."""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
from zipfile import ZipFile

SRC = Path(__file__).resolve().parents[1] / "src"
ID = "heo1113.lang.ko-kr"
DOMAINS = ("core", "native", "plugins", "settings", "vm", "wizard", "macos-glossary")
VARIABLE = re.compile(r"\{\s*([a-zA-Z_]\w*)\s*(?=[,}])")
FORMAT = re.compile(r"<[^<>\n]+>|\x60[^\x60]+\x60|https?://[\w.\-/]+|\n|\t|\\|…|%[dsfv]|^ +| +$|\{\w+,\s*number[^}]*\}|\{\w+,\s*(?:plural|select(?:ordinal)?),")


def check(ok, error):
    if not ok:
        raise ValueError(error)


def unique(pairs):
    out = {}
    for k, v in pairs:
        check(k not in out, "duplicate key " + k)
        out[k] = v
    return out


def load(p):
    return json.loads(p.read_text(encoding="utf-8"), object_pairs_hook=unique)


def msg(x):
    return x if isinstance(x, str) else x["message"]


def meta(x):
    return None if isinstance(x, str) else {k: v for k, v in x.items() if k != "message"}


def catalogs(host):
    counts, plain, long_labels, variables = {}, {}, [], set()
    objects = with_vars = limits = 0
    for folder in (host / "locales/en-US", host / "locales/zh-CN", SRC / "locales"):
        check({f.stem for f in folder.glob("*.json")} == set(DOMAINS), f"domains: {folder}")
    for d in DOMAINS:
        en, zh, ko = [load(f / (d + ".json")) for f in
                      (host / "locales/en-US", host / "locales/zh-CN", SRC / "locales")]
        check(en.keys() == zh.keys() == ko.keys(), f"{d}: keys differ, KO vs EN {sorted(en.keys() ^ ko.keys())}")
        counts[d] = len(en)
        for k, obj in en.items():
            key = d + "/" + k
            ref, text = msg(obj), msg(ko[k])
            check(isinstance(text, str) and text.strip(), key + " empty")
            check(meta(obj) == meta(ko[k]), key + " object metadata")
            objects += isinstance(obj, dict)
            args = set(VARIABLE.findall(ref))
            check(args == set(VARIABLE.findall(text)), key + " arguments")
            with_vars += bool(args)
            variables.update(args)
            check(Counter(FORMAT.findall(ref)) == Counter(FORMAT.findall(text)), key + " formatting")
            check(("#" in ref) == ("#" in text), key + " plural/number sign")
            check(not re.search(r"[\u3400-\u9fff\ufffd\x00]", text), key + " CJK or bad character")
            if not re.search("[가-힣]", text):
                plain[key] = text
            if isinstance(obj, dict) and "$maxLength" in obj:
                limits += 1
                check(len(text) <= obj["$maxLength"], key + " maxLength")
            # Width heuristic only. Fonts, wrapping and display scaling require a real window.
            width = lambda s: sum(2 if ord(c) >= 0x1100 else 1 for c in VARIABLE.sub("", s))
            if d != "native" and width(text) > max(14, 1.35 * width(ref)):
                long_labels.append(key)
    return dict(domains=counts, total=sum(counts.values()), objects=objects, max_length_checked=limits,
                messages_with_arguments=with_vars, variables=sorted(variables),
                no_hangul_review=plain, width_review=long_labels)


def validate_src(man):
    check(man["schema"] == 1 and man["id"] == ID and man["publisher"] == "Heo1113", "identity")
    check(re.fullmatch(r"\d+\.\d+\.\d+", man["version"]), "version")
    check(not (set(man) - {"schema","id","name","description","publisher","license","version","engines","contributes","icon"}), "unexpected manifest fields")
    check(man["engines"] == {"pluginApi": "^1.0.0", "reims-go": ">=" + man["version"]}, "engines")
    check(set(man["contributes"]) == {"locales"}, "not locale-only")
    loc, = man["contributes"]["locales"]
    check(loc["locale"] == "ko-KR" and loc["fallback"] == "en-US", "locale")
    mapping = {("macosGlossary" if d == "macos-glossary" else d): "locales/" + d + ".json" for d in DOMAINS}
    check(loc["files"] == mapping and man["icon"]["svg"] == "icon.svg", "paths")
    paths = set(mapping.values()) | {"icon.svg", "plugin.json", "LICENSE", "README.md"}
    all_files = list(SRC.rglob("*"))
    check(not any(f.is_symlink() for f in all_files), "unexpected symlink")
    check({f.relative_to(SRC).as_posix() for f in all_files if f.is_file()} == paths, "unexpected file")
    return paths


def verify_zip(p, paths):
    with ZipFile(p) as z:
        check(z.testzip() is None and Counter(z.namelist()) == Counter(paths | {"SHA256SUMS"}), "ZIP structure or CRC")
        sums = z.read("SHA256SUMS").decode("utf-8").splitlines()
        expected = []
        for name in paths:
            data = z.read(name)
            check(data == (SRC / name).read_bytes(), "ZIP content " + name)
            expected.append(hashlib.sha256(data).hexdigest() + "  " + name)
        check(sorted(sums) == sorted(expected), "internal SHA256SUMS")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--host", required=True, type=Path, help="official source root at the target tag")
    ap.add_argument("--cli", required=True, type=Path, help="official CLI executable")
    ap.add_argument("--out", required=True, type=Path, help="new output directory")
    args = ap.parse_args()
    out = args.out.resolve()
    check(not out.exists(), "choose a new --out directory")
    manifest = load(SRC / "plugin.json")
    paths = validate_src(manifest)
    report = catalogs(args.host)
    name = ID + "-" + manifest["version"] + ".zip"
    with tempfile.TemporaryDirectory() as temp:
        tmp = Path(temp)
        source = tmp / "src"
        shutil.copytree(SRC, source)
        for item in paths:
            (source / item).chmod(0o644)

        def cli(*opts):
            cmd = [str(args.cli.resolve()), "--data-root", str(tmp / "profile"), "plugin", *map(str, opts)]
            return json.loads(subprocess.check_output(cmd).decode("utf-8"))

        info, = cli("locale", "check", "--json", source)
        check(info["total_translated"] == info["total_reference"] == report["total"] and
              not info["errors"] and not info["warnings"], info)
        report["official_locale"] = info
        package = tmp / name
        report["source_doctor"] = cli("doctor", "--json", source)
        pack = cli("pack", "--json", "--out", package, source)
        verify_zip(package, paths)
        digest = hashlib.sha256(package.read_bytes()).hexdigest()
        check(digest == pack["sha256"] and pack["tier"] == "L1", "pack result")
        report["zip_doctor"] = cli("doctor", "--json", package)
        for gate in (report["source_doctor"], report["zip_doctor"]):
            check(gate["plugin_id"] == ID and gate["version"] == manifest["version"] and gate["tier"] == "L1"
                  and gate["passed"] and not gate["hard_blocked"] and not gate["needs_approval"], gate)
        report.update(filename=name, sha256=digest, size=package.stat().st_size, entries=len(paths)+1)
        out.mkdir(parents=True)
        shutil.copyfile(package, out / name)
        (out / "SHA256SUMS.txt").write_bytes((digest + "  " + name + "\n").encode())
        (out / "verification.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(name, digest, report["total"], "messages, L1")


if __name__ == "__main__":
    main()
