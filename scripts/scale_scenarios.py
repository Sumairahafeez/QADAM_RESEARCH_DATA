"""
Scale the scenario library from SODA (113 -> 300 -> 1000) with the backend's OWN generator
(QADAM-BACKEND/scripts/generate_soda_scenarios.py: same mining rules, same prompt, same
validation), but with every output redirected into research_paper/soda_gen/. The backend
repo is only read (raw SODA parquet, situations.json, cached answers, .env for the key).

    python scale_scenarios.py mine --count 2400     # situations: existing 300 first, then new
    python scale_scenarios.py generate --target 1000 --shard 0/3 --models a,b,c
    python scale_scenarios.py build --size 300      # -> research_paper/scenarios_300/
    python scale_scenarios.py build --size 1000     # -> research_paper/scenarios_1000/

Sets are nested: scenarios_N = the 113 original scenarios + the first N-113 newly generated
valid scenarios in situation order (so scenarios_300 ⊂ scenarios_1000).
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import sys
from pathlib import Path

sys.dont_write_bytecode = True
RP = Path(__file__).resolve().parent.parent
BACKEND = RP.parent / "QADAM-BACKEND"
GEN = RP / "soda_gen"
sys.path.insert(0, str(BACKEND))
os.chdir(BACKEND)  # app settings resolve relative to the backend

from dotenv import dotenv_values  # noqa: E402

for k, v in dotenv_values(BACKEND / ".env").items():  # key is used, never printed
    if k in ("GROQ_API_KEY",) and v and not os.environ.get(k):
        os.environ[k] = v

import scripts.generate_soda_scenarios as G  # noqa: E402

G.SITUATIONS = GEN / "situations.json"
G.CACHE = GEN / "generated"
G.SCENARIOS_DIR = GEN / "_unused"


def mine(count: int) -> None:
    GEN.mkdir(exist_ok=True)
    G.CACHE.mkdir(exist_ok=True)
    old = json.loads((BACKEND / "data/soda/situations.json").read_text(encoding="utf-8"))
    ids = {c["id"] for c in old}
    new = [c for c in G.mine(count) if c["id"] not in ids]
    allc = old + new
    G.SITUATIONS.write_text(json.dumps(allc, ensure_ascii=False, indent=1), encoding="utf-8")
    # reuse the backend's cached answers (copies; originals untouched)
    n = 0
    for p in (BACKEND / "data/soda/generated").iterdir():
        if not (G.CACHE / p.name).exists():
            shutil.copy2(p, G.CACHE / p.name)
            n += 1
    print(f"{len(old)} existing + {len(new)} new = {len(allc)} situations; copied {n} cached answers")


def build(size: int) -> None:
    src = BACKEND / "scenarios"
    out = RP / f"scenarios_{size}"
    if out.exists():
        shutil.rmtree(out)
    out.mkdir()
    titles, have = set(), set()
    import yaml
    for p in sorted(src.glob("*.yaml")):
        shutil.copy2(p, out / p.name)
        titles.add(yaml.safe_load(p.read_text(encoding="utf-8"))["title"]["en"].lower())
        have.add(p.stem)
    n = len(have)
    skipped = 0
    for c in json.loads(G.SITUATIONS.read_text(encoding="utf-8")):
        if n >= size:
            break
        sid = f"{G.PREFIX}{c['id']}"
        path = G.CACHE / f"{c['id']}.json"
        if sid in have or not path.exists():
            continue
        cached = json.loads(path.read_text(encoding="utf-8"))
        try:
            s = G.to_scenario(c, cached["answer"])
            errors = G.problems(s, c)
        except (ValueError, KeyError, TypeError) as e:
            errors = [str(e)]
        if not errors and s["title"]["en"].lower() in titles:
            errors = ["duplicate title"]
        if errors:
            skipped += 1
            continue
        titles.add(s["title"]["en"].lower())
        (out / f"{sid}.yaml").write_text(G.scenario_yaml(s, c, cached.get("model", "the LLM")),
                                         encoding="utf-8")
        have.add(sid)
        n += 1
    print(f"{out.name}: {n} scenarios ({skipped} cached answers rejected)")
    if n < size:
        print(f"WARNING: only {n} of {size}: generate more first")


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("command", choices=["mine", "generate", "build"])
    ap.add_argument("--count", type=int, default=2400)
    ap.add_argument("--target", type=int, default=1000, help="valid answers wanted in this shard")
    ap.add_argument("--shard", default="0/1")
    ap.add_argument("--models", default="")
    ap.add_argument("--size", type=int, default=300)
    a = ap.parse_args(argv)
    if a.command == "mine":
        mine(a.count)
    elif a.command == "generate":
        if a.models:
            os.environ["GEN_LLM_MODELS"] = a.models
        G.generate(a.target, a.shard)
    else:
        build(a.size)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
