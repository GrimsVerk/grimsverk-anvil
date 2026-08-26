#!/usr/bin/env python3
"""build_universe.py — pass-two orchestration, step 1 preparation.

Mechanically enumerates every identifier key appearing in
postmortem/reconciled/events_unified.jsonl and harvests defining headlines where a
deterministic source exists. The single gloss worker then writes the
two-or-three-word glosses; it does not have to hunt for keys.

Key schemes (taken from the JSONL, per the pass-two brief):
  anvil : "anvil:" + id_key_scoped[i]   (pairwise aligned with ids_referenced)
  mobo  : family F ids are already lane-namespaced ("ledger-local/F21"), so
          their key is "mobo:" + id verbatim. Every other family gets
          "mobo:<homelane>:<id>", where homelane maps the record's lane to
          the lane pair that owns the id space:
            local, ledger-local, runner -> local     web, ledger-web -> web
          (the runner->local mapping follows the mobo coverage report's own
          F-namespace rule for the runner lane).

Statuses:
  harvested  — defining headline found mechanically (docs, id-map, seed, or
               the skeleton's own finding-heading records); worker writes
               the gloss.
  lookup     — no mechanical harvest; worker searches the four scoped docs
               for that repo/lane; if absent there, marks unresolved.
  unresolved — pre-decided by rule (ESC/template register, round not
               preserved, round unknown, duplicate id); worker copies the
               fixed gloss.

Read-only towards both repos (git show only). Deterministic.
"""
import collections
import json
import re
import subprocess
from pathlib import Path

ANVIL = Path("/home/loke/code/GrimsVerk/grimsverk-anvil")
MOBO = Path("/home/loke/code/GrimsVerk/find_best_mobo")

PINS = {
    "mobo_local": "89351d71b44fcc5382f2708cbeba6c2c905c7ae0",
    "mobo_web": "9525e3e6be747c972d3e046a3f0a22367416274b",
    "anvil_local": "8210f609df41bcd1aa434b8b52ee9f9f07f9735c",
    "anvil_web": "d83133224bd2ce2a8c61ed76d8561c7132d74a51",
    "anvil_seed": "b366d62523eba985c438c9fb8ffba8d1d3a17c7f",   # origin/main
    "anvil_postmortem": "76ea1a8f765146ed3213fa1e28f8f59e78ace0ab",
}
DOCS = ["docs/BACKLOG.md", "docs/DESIGN.md", "docs/DESIGN.oracle.md",
        "docs/VISION.md"]

# anvil rounds with a surviving DESIGN.oracle.md copy (id-map.md §6.0);
# 'final' and '3.6' are the same documents (id-map.md §1 note).
ANVIL_OD_SURVIVING = {
    ("local", "2.0"), ("local", "3.6"), ("local", "final"),
    ("web", "3"), ("web", "3.1"), ("web", "3.6"), ("web", "final"),
}
ANVIL_BL_SURVIVING_ROUNDS = {"3.6", "final"}
ANVIL_SEED_BLS = {"BL-1", "BL-2", "BL-3", "BL-4"}   # id-map.md §6.3

DEF_RE = re.compile(
    r"^(?:\s*(?:\d+\.|-)\s+\*\*|#{1,6}\s+|\*\*)"
    r"((?:BL|OD|ESC|RN)-\d+|[RVSF]\d+|C\d+)(?:\*\*)?\s*(?:—|-)")
HEAD_RE = re.compile(r"^([A-Z]+\d+|[A-Z]+-\d+)\s+—\s")


def show(repo, sha, path):
    r = subprocess.run(["git", "-C", str(repo), "show", f"{sha}:{path}"],
                       capture_output=True)
    if r.returncode != 0:
        raise SystemExit(f"FATAL: git show {sha}:{path} in {repo}: "
                         f"{r.stderr.decode().strip()}")
    return r.stdout.decode("utf-8")


def harvest_docs(repo, sha):
    """id -> (first defining line verbatim, 'path @ sha')."""
    out = {}
    for path in DOCS:
        for line in show(repo, sha, path).splitlines():
            m = DEF_RE.match(line)
            if m and m.group(1) not in out:
                out[m.group(1)] = (line.rstrip(), f"{path} @ {sha[:8]}")
    return out


def harvest_seed():
    out = {}
    path = "test-kit/canned/BACKLOG.md"
    for line in show(ANVIL, PINS["anvil_seed"], path).splitlines():
        m = DEF_RE.match(line)
        if m and m.group(1) not in out:
            out[m.group(1)] = (line.rstrip(),
                               f"{path} @ {PINS['anvil_seed'][:8]} (seed)")
    return out


def harvest_idmap_rounds():
    """(lane, round, OD-id) -> (headline, source) from anvil id-map.md §6."""
    text = show(ANVIL, PINS["anvil_postmortem"], "id-map.md")
    out = {}
    cur = None
    rnd = None
    src = None
    for line in text.splitlines():
        m = re.match(r"^#### `(local|web):(OD-\d+)`", line)
        if m:
            cur = (m.group(1), m.group(2))
            rnd = None
            continue
        m = re.match(r"^- \*\*round `([^`]+)`\*\* — (.*)$", line)
        if m and cur:
            rnd = m.group(1)
            src = f"id-map.md @ {PINS['anvil_postmortem'][:8]} ({m.group(2).strip()})"
            continue
        m = re.match(r"^\s+> (.*)$", line)
        if m and cur and rnd:
            out[(cur[0], rnd, cur[1])] = (m.group(1).strip(), src)
            rnd = None
    return out


def main():
    recs = [json.loads(l) for l in
            open(ANVIL / "postmortem/reconciled/events_unified.jsonl")]

    # ------- enumerate keys ------------------------------------------------
    keys = {}   # key -> dict

    def add(key, repo, ident, lane, rnd):
        e = keys.setdefault(key, {
            "repo": repo, "id": ident, "lane": lane, "round": rnd,
            "refs": 0,
            "source_repo": "find_best_mobo" if repo == "mobo"
                           else "grimsverk-anvil",
        })
        e["refs"] += 1

    for r in recs:
        if r["repo"] == "mobo":
            for i in r["ids_referenced"] or []:
                ident = i["id"]
                if "/" in ident:                       # namespaced F
                    ns = ident.split("/")[0]
                    add(f"mobo:{ident}", "mobo", ident,
                        "local" if ns == "ledger-local" else "web", None)
                else:
                    home = ("local" if r["lane"] in
                            ("local", "ledger-local", "runner") else "web")
                    add(f"mobo:{home}:{ident}", "mobo", ident, home, None)
        else:
            ids = r["ids_referenced"] or []
            scoped = r["id_key_scoped"] or []
            assert len(ids) == len(scoped), r["event_id"]
            for ident, sk in zip(ids, scoped):
                lane, rnd, _ = sk.split(":", 2)
                add(f"anvil:{sk}", "anvil", ident, lane, rnd)

    # ------- harvest defining headlines ------------------------------------
    docs = {
        ("mobo", "local"): harvest_docs(MOBO, PINS["mobo_local"]),
        ("mobo", "web"): harvest_docs(MOBO, PINS["mobo_web"]),
        ("anvil", "local"): harvest_docs(ANVIL, PINS["anvil_local"]),
        ("anvil", "web"): harvest_docs(ANVIL, PINS["anvil_web"]),
    }
    seed = harvest_seed()
    idmap_rounds = harvest_idmap_rounds()

    # finding-heading harvest from the skeleton itself (F / C / ledger-R / RN)
    ev_heads = collections.defaultdict(list)   # key -> [(headline, source)]
    for r in recs:
        if r["repo"] == "mobo":
            note = r["notes"] or ""
            m = HEAD_RE.match(note)
            if not m:
                continue
            hid = m.group(1)
            if hid.startswith("RN-"):
                home = ("local" if r["lane"] in
                        ("local", "ledger-local", "runner") else "web")
                key = f"mobo:{home}:{hid}"
            elif hid.startswith("F") and hid[1:].isdigit():
                ns = ("ledger-local" if r["lane"] in
                      ("ledger-local", "runner", "local") else "ledger-web")
                key = f"mobo:{ns}/{hid}"
                if f"{ns}/{hid}" not in [i["id"] for i in
                                         r["ids_referenced"] or []]:
                    continue
            else:
                continue
            head = note.split(" | ")[0].strip()
            ev_heads[key].append(
                (head, f"skeleton {r['event_id']} ({r['source_ref']})"))
        else:
            raw = (r["raw"] or "").strip()
            m = HEAD_RE.match(raw)
            if not m:
                continue
            hid = m.group(1)
            for sk in r["id_key_scoped"] or []:
                if sk.endswith(f":{hid}"):
                    ev_heads[f"anvil:{sk}"].append(
                        (raw,
                         f"skeleton {r['event_id']} "
                         f"({r['source_path']}:{r['source_line']})"))

    # ------- assign status per key -----------------------------------------
    for key, e in sorted(keys.items()):
        ident, repo, lane, rnd = e["id"], e["repo"], e["lane"], e["round"]
        fam = re.match(r"(?:ledger-\w+/)?([A-Z]+)", ident).group(1)

        if fam == "ESC":
            e["status"] = "unresolved"
            e["gloss_fixed"] = "unresolved (template register)"
            e["unresolved_reason"] = ("ESC register lives in "
                                      "grimsverk-template, out of scope")
            continue
        if repo == "anvil" and rnd == "?":
            e["status"] = "unresolved"
            e["gloss_fixed"] = "unresolved (round unknown)"
            e["unresolved_reason"] = ("ledger-branch commit; round not "
                                     "recorded, ids differ across rounds")
            continue

        heads = ev_heads.get(key, [])
        uniq = sorted({h for h, _ in heads})
        if len(uniq) > 1:
            e["status"] = "unresolved"
            e["gloss_fixed"] = "unresolved (duplicate id)"
            e["unresolved_reason"] = "more than one defining heading in scope"
            e["headline"] = uniq
            e["source"] = "; ".join(s for _, s in heads)
            continue
        if len(uniq) == 1:
            e["status"] = "harvested"
            e["headline"] = uniq[0]
            e["source"] = heads[0][1]
            continue

        if repo == "anvil":
            if fam == "OD":
                if (lane, rnd) in (("local", "final"), ("local", "3.6"),
                                   ("web", "final"), ("web", "3.6")):
                    d = docs[("anvil", lane)]
                elif (lane, rnd) in ANVIL_OD_SURVIVING:
                    hit = idmap_rounds.get((lane, rnd, ident))
                    if hit:
                        e["status"] = "harvested"
                        e["headline"], e["source"] = hit
                    else:
                        e["status"] = "unresolved"
                        e["gloss_fixed"] = "unresolved (round not preserved)"
                        e["unresolved_reason"] = (f"{ident} not in the "
                                                  f"surviving round-{rnd} copy")
                    continue
                else:
                    e["status"] = "unresolved"
                    e["gloss_fixed"] = "unresolved (round not preserved)"
                    e["unresolved_reason"] = (f"no DESIGN.oracle.md copy "
                                              f"survives for {lane} round {rnd}")
                    continue
            elif fam == "BL":
                if rnd in ANVIL_BL_SURVIVING_ROUNDS:
                    d = docs[("anvil", lane)]
                elif ident in ANVIL_SEED_BLS:
                    hit = seed.get(ident)
                    e["status"] = "harvested"
                    e["headline"], e["source"] = hit
                    continue
                else:
                    e["status"] = "unresolved"
                    e["gloss_fixed"] = "unresolved (round not preserved)"
                    e["unresolved_reason"] = (f"no BACKLOG.md copy survives "
                                              f"for {lane} round {rnd}")
                    continue
            else:
                d = docs[("anvil", lane)]
        else:
            d = docs[("mobo", lane)]

        hit = d.get(ident)
        if hit:
            e["status"] = "harvested"
            e["headline"], e["source"] = hit
        elif repo == "anvil" and fam in ("F", "C", "R"):
            # cited in a round where no defining heading exists; headings of
            # the same id in other rounds may or may not be the same finding
            # (anvil coverage §3c leaves that undecided), so no extrapolation
            other = sorted(k.split(":")[2] for k in ev_heads
                           if k.startswith(f"anvil:{lane}:")
                           and k.endswith(f":{ident}"))
            e["status"] = "unresolved"
            e["gloss_fixed"] = "unresolved (defined in another round)"
            e["unresolved_reason"] = (
                f"no {ident} heading in {lane} round {rnd}; heading exists "
                f"in round(s) {', '.join(other) or 'none'} and cross-round "
                f"identity is not decided (anvil coverage §3c)")
        else:
            e["status"] = "lookup"
            e["lookup_hint"] = (f"search the four scoped docs of "
                               f"{e['source_repo']} lane {lane} at the "
                               f"pinned SHA; if absent, unresolved "
                               f"(not defined in the scoped documents)")

    out = ANVIL / "postmortem/glossed/work/id-universe.json"
    out.write_text(json.dumps(keys, indent=1, ensure_ascii=False,
                              sort_keys=True) + "\n", encoding="utf-8")

    st = collections.Counter((e["repo"], e["status"]) for e in keys.values())
    print(f"keys total: {len(keys)}")
    for k in sorted(st):
        print(f"  {k[0]:5s} {k[1]:10s} {st[k]}")
    lk = [k for k, e in keys.items() if e["status"] == "lookup"]
    print("lookup keys:", lk)


if __name__ == "__main__":
    main()
