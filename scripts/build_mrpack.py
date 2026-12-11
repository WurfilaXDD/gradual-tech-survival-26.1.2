#!/usr/bin/env python3
"""Собирает готовый Modrinth-пакет dist/Gradual-Tech-Survival-26.1.2.mrpack из исходников репозитория.

Использование:
  python scripts/build_mrpack.py
  python scripts/build_mrpack.py --profile "C:\\Users\\...\\Gradual-Tech-Survival-26.1.2"
"""

import argparse
import hashlib
import json
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def build_datapack_zip(out_zip: Path):
    dp_dir = ROOT / "datapacks" / "gradual-tech-progression"
    out_zip.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out_zip, "w", zipfile.ZIP_DEFLATED) as z:
        for p in sorted(dp_dir.rglob("*")):
            if p.is_file():
                z.write(p, p.relative_to(dp_dir).as_posix())


def main():
    parser = argparse.ArgumentParser(description="Build Gradual Tech Survival .mrpack from repo sources")
    parser.add_argument(
        "--profile",
        type=Path,
        default=None,
        help="Путь к установленному профилю Modrinth (или папке vendor/), откуда подхватить 3 порта CurseForge и ассеты Create 6.0.10",
    )
    args = parser.parse_args()

    pack = json.loads((ROOT / "pack.json").read_text(encoding="utf-8"))
    mods = json.loads((ROOT / "manifests" / "mods-modrinth.json").read_text(encoding="utf-8"))
    shaders = json.loads((ROOT / "manifests" / "shaders-modrinth.json").read_text(encoding="utf-8"))
    cf_manual = json.loads((ROOT / "manifests" / "curseforge-manual.json").read_text(encoding="utf-8"))

    dist_dir = ROOT / "dist"
    dist_dir.mkdir(parents=True, exist_ok=True)

    dp_zip = dist_dir / "gradual_tech_progression.zip"
    build_datapack_zip(dp_zip)

    index_files = []
    for m in mods:
        index_files.append({
            "path": f"mods/{m['filename']}",
            "hashes": {"sha1": m["sha1"], "sha512": m["sha512"]},
            "env": {"client": "required", "server": "required"},
            "downloads": [m["url"]],
            "fileSize": m["size"],
        })
    for s in shaders:
        index_files.append({
            "path": f"shaderpacks/{s['filename']}",
            "hashes": {"sha1": s["sha1"], "sha512": s["sha512"]},
            "env": {"client": "required", "server": "unsupported"},
            "downloads": [s["url"]],
            "fileSize": s["size"],
        })

    mr_index = {
        "formatVersion": 1,
        "game": "minecraft",
        "versionId": pack["version"],
        "name": f"{pack['name']} {pack['minecraft']}",
        "summary": pack["summary"],
        "files": index_files,
        "dependencies": {
            "minecraft": pack["minecraft"],
            "neoforge": pack["neoforge"],
        },
    }

    mrpack_path = dist_dir / f"Gradual-Tech-Survival-{pack['minecraft']}.mrpack"
    bundled_cf = 0
    with zipfile.ZipFile(mrpack_path, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("modrinth.index.json", json.dumps(mr_index, ensure_ascii=False, indent=2).encode("utf-8"))
        z.write(dp_zip, "overrides/config/paxi/datapacks/gradual_tech_progression.zip")
        z.write(ROOT / "config" / "paxi" / "datapack_load_order.json", "overrides/config/paxi/datapack_load_order.json")
        z.write(ROOT / "config" / "DistantHorizons.toml", "overrides/config/DistantHorizons.toml")

        theseus_dir = ROOT / "quests" / "theseus"
        for p in sorted(theseus_dir.rglob("*")):
            if p.is_file():
                rel = p.relative_to(theseus_dir).as_posix()
                z.write(p, f"overrides/config/theseus/{rel}")

        # Optionally bundle local CurseForge ports + Create assets if --profile or vendor/ is provided
        search_root = args.profile or (ROOT / "vendor")
        if search_root.exists():
            for entry in cf_manual:
                candidates = [
                    search_root / entry["target_path"],
                    search_root / entry["filename"],
                ]
                found = next((c for c in candidates if c.is_file()), None)
                if found:
                    actual_sha = sha256_file(found)
                    if actual_sha != entry["sha256"]:
                        raise RuntimeError(f"SHA-256 mismatch for {found.name}: expected {entry['sha256']}, got {actual_sha}")
                    z.write(found, f"overrides/{entry['target_path']}")
                    bundled_cf += 1

    with zipfile.ZipFile(mrpack_path, "r") as chk:
        if chk.testzip() is not None:
            raise RuntimeError("Built .mrpack failed ZIP integrity check!")

    print(f"Built {mrpack_path} ({mrpack_path.stat().st_size:,} bytes, {len(index_files)} Modrinth files, {bundled_cf}/{len(cf_manual)} local CF/asset overrides)")


if __name__ == "__main__":
    main()
