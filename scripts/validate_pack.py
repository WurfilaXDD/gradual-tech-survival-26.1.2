#!/usr/bin/env python3
"""Полная валидация исходников сборки Gradual Tech Survival 26.1.2.

Проверяет:
1. Корректность JSON всех манифестов, датапака и квестов.
2. Отсутствие дубликатов в manifests/mods-modrinth.json.
3. Строгое непересечение стадий Chapters 2.6 (era_1 ∩ era_2 == ∅ — защита от OR-семантики).
4. Целостность графа всех квестов Theseus (уникальные ID, существующие зависимости, нет наложения координат, все главы совпадают с groups.txt).
"""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load_json(path: Path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        raise RuntimeError(f"Invalid JSON in {path.relative_to(ROOT)}: {exc}") from exc


def validate_manifests():
    pack = load_json(ROOT / "pack.json")
    mods = load_json(ROOT / "manifests" / "mods-modrinth.json")
    shaders = load_json(ROOT / "manifests" / "shaders-modrinth.json")
    cf = load_json(ROOT / "manifests" / "curseforge-manual.json")

    slugs = [m["slug"] for m in mods]
    if len(slugs) != len(set(slugs)):
        raise RuntimeError("Duplicate mod slugs found in manifests/mods-modrinth.json")

    for m in mods:
        for req in ("id", "slug", "title", "version", "filename", "url", "size", "sha1", "sha512"):
            if not m.get(req):
                raise RuntimeError(f"Mod {m.get('slug')} missing required field '{req}'")

    print(f"[OK] Manifests: {len(mods)} Modrinth mods, {len(shaders)} shaders, {len(cf)} manual CF/asset entries (pack v{pack['version']})")


def validate_datapack():
    dp = ROOT / "datapacks" / "gradual-tech-progression"
    mcmeta = load_json(dp / "pack.mcmeta")
    if mcmeta.get("pack", {}).get("pack_format") != 101:
        raise RuntimeError(f"Unexpected pack_format in pack.mcmeta: {mcmeta}")

    json_files = list(dp.rglob("*.json"))
    for jf in json_files:
        load_json(jf)

    stages_dir = dp / "data" / "gradual_tech" / "chapters" / "stages"
    era1 = load_json(stages_dir / "era_1.json")
    era2 = load_json(stages_dir / "era_2.json")
    era3 = load_json(stages_dir / "era_3.json")
    era4 = load_json(stages_dir / "era_4.json")
    era5 = load_json(stages_dir / "era_5.json")

    # Chapters 2.6 LockRules.isLocked uses OR semantics across defining stages!
    overlap = set(era1.get("items", [])) & set(era2.get("items", []))
    if overlap:
        raise RuntimeError(
            f"CRITICAL: era_1 and era_2 share {len(overlap)} items (would unlock early due to Chapters OR semantics!): {sorted(overlap)[:10]}"
        )
    ns_sets = [set(era3.get("namespaces", [])), set(era4.get("namespaces", [])), set(era5.get("namespaces", []))]
    if len(ns_sets[0] | ns_sets[1] | ns_sets[2]) != sum(len(s) for s in ns_sets):
        raise RuntimeError("CRITICAL: overlapping namespaces across era_3 / era_4 / era_5!")
    if "create:train_casing" in era2.get("items", []):
        raise RuntimeError("era_2.json contains invalid ID 'create:train_casing' (should be 'create:railway_casing')")

    print(
        f"[OK] Datapack: {len(json_files)} valid JSON files | "
        f"era_1={len(era1.get('items', []))} items, era_2={len(era2.get('items', []))} items (0 overlap), "
        f"era_3={era3.get('namespaces', [])}, era_4={era4.get('namespaces', [])}, era_5={era5.get('namespaces', [])}"
    )


def validate_quests():
    tdir = ROOT / "quests" / "theseus"
    groups = [
        line.strip()
        for line in (tdir / "groups.txt").read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    gset = set(groups)
    gsettings = load_json(tdir / "group_settings.json")
    for g in groups:
        if g not in gsettings:
            raise RuntimeError(f"Chapter '{g}' missing from group_settings.json")

    qfiles = sorted((tdir / "quests").rglob("*.json"))
    quests = {}
    pos_seen = {}
    for qf in qfiles:
        qid = qf.stem
        if qid in quests:
            raise RuntimeError(f"Duplicate quest ID '{qid}'")
        data = load_json(qf)
        quests[qid] = data

        q_groups = data.get("display", {}).get("groups", {})
        if not q_groups:
            raise RuntimeError(f"Quest '{qid}' has no chapter assignment")
        for gname, gval in q_groups.items():
            if gname not in gset:
                raise RuntimeError(f"Quest '{qid}' references unknown chapter '{gname}'")
            pos = tuple(gval["position"])
            key = (gname, pos)
            if key in pos_seen:
                raise RuntimeError(f"Position overlap in '{gname}' at {pos}: {pos_seen[key]} vs {qid}")
            pos_seen[key] = qid

    for qid, data in quests.items():
        for dep in data.get("dependencies", []):
            if dep not in quests:
                raise RuntimeError(f"Quest '{qid}' depends on missing quest '{dep}'")

    print(f"[OK] Quests: {len(quests)} valid quests across {len(groups)} chapters (0 broken deps, 0 overlaps)")


def main():
    validate_manifests()
    validate_datapack()
    validate_quests()
    print("ALL CHECKS PASSED!")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"[FAIL] {e}", file=sys.stderr)
        sys.exit(1)
