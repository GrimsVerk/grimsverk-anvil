#!/usr/bin/env python3
"""Post-mortem pass three: join PR merge times against GitHub check runs.

Sequential, deterministic, re-runnable. Every API response is cached to
raw/; a re-run fetches nothing that is already on disk (404s included).
Uses `gh api` via subprocess for auth. One request at a time, with a
short pause, per GitHub secondary-rate-limit guidance.

Inputs (produced by the collection session, committed next to this file):
  mobo_prs.json / anvil_prs.json    distinct pr_number values from the
                                    pass-one events files (via git show)
  mobo_lanes.json / anvil_lanes.json  pr_number -> [lanes] from the same

Outputs:
  raw/<repo>_pr<N>.json             unmodified PR API response
  raw/<repo>_pr<N>_checkruns.json   unmodified check-runs API response
  raw/<repo>_pr<N>.404              marker: PR did not resolve
  pr_checks.jsonl                   one record per PR with computed deltas
  not-found.jsonl                   every PR number that did not resolve
"""

import json
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
RAW = HERE / "raw"
OWNER = "GrimsVerk"
PAUSE_SECONDS = 0.4

REPOS = [
    # (repo, short, prs file, lanes file, events source ref shown in output)
    ("find_best_mobo", "mobo", "mobo_prs.json", "mobo_lanes.json",
     "origin/postmortem_mobo:docs/postmortem/2026-08-20-window/events.jsonl"),
    ("grimsverk-anvil", "anvil", "anvil_prs.json", "anvil_lanes.json",
     "origin/postmortem_anvil:events.jsonl"),
]


def gh_api(path):
    """One `gh api` call. Returns (status, parsed_json_or_None).

    status is 'ok', '404', or raises on anything else after retries.
    Waits and retries on rate limiting instead of going concurrent.
    """
    attempt = 0
    while True:
        attempt += 1
        proc = subprocess.run(
            ["gh", "api", path], capture_output=True, text=True)
        if proc.returncode == 0:
            return "ok", json.loads(proc.stdout)
        err = (proc.stderr or "") + (proc.stdout or "")
        if "HTTP 404" in err or "Not Found" in err:
            return "404", None
        if "rate limit" in err.lower() or "HTTP 403" in err or "HTTP 429" in err:
            wait = min(120, 15 * attempt)
            print(f"    rate limited; sleeping {wait}s", flush=True)
            time.sleep(wait)
            continue
        if attempt < 3:
            time.sleep(5)
            continue
        raise RuntimeError(f"gh api {path} failed: {err.strip()[:300]}")


def cached_fetch(path, cache_file, marker_404):
    """Fetch `path`, caching to disk. Returns parsed JSON or None on 404."""
    if marker_404.exists():
        return None
    if cache_file.exists():
        return json.loads(cache_file.read_text())
    status, data = gh_api(path)
    time.sleep(PAUSE_SECONDS)
    if status == "404":
        marker_404.write_text("404\n")
        return None
    cache_file.write_text(json.dumps(data, indent=1, sort_keys=True))
    return data


def ts(s):
    if s is None:
        return None
    return datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ").replace(
        tzinfo=timezone.utc)


def compute(pr, runs):
    """The three deltas, from the review check runs (name == 'review',
    conclusion != 'skipped'; a skipped run never gated anything and its
    timestamps are degenerate). Seconds, signed; negative means the
    merge preceded the event."""
    merged = ts(pr["merged_at"])
    review = [r for r in runs
              if r["name"] == "review" and r["conclusion"] != "skipped"]
    out = {
        "review_run_count": len(review),
        "merge_minus_review_start": None,
        "merge_minus_review_end": None,
        "review_incomplete_at_merge": None,
    }
    if merged is None or not review:
        return out
    starts = [ts(r["started_at"]) for r in review if r["started_at"]]
    ends = [ts(r["completed_at"]) for r in review if r["completed_at"]]
    if starts:
        out["merge_minus_review_start"] = int(
            (merged - min(starts)).total_seconds())
    if ends:
        out["merge_minus_review_end"] = int(
            (merged - max(ends)).total_seconds())
    out["review_incomplete_at_merge"] = any(
        r["completed_at"] is None or ts(r["completed_at"]) > merged
        for r in review)
    return out


def main():
    RAW.mkdir(exist_ok=True)
    records = []
    not_found = []
    requested = 0

    for repo, short, prs_file, lanes_file, source in REPOS:
        numbers = json.loads((HERE / prs_file).read_text())
        lanes = json.loads((HERE / lanes_file).read_text())
        print(f"== {repo}: {len(numbers)} PRs ==", flush=True)
        for n in numbers:
            requested += 1
            pr_cache = RAW / f"{short}_pr{n}.json"
            pr_404 = RAW / f"{short}_pr{n}.404"
            pr = cached_fetch(
                f"repos/{OWNER}/{repo}/pulls/{n}", pr_cache, pr_404)
            if pr is None:
                print(f"  #{n}: 404", flush=True)
                not_found.append({
                    "repo": repo, "number": n,
                    "lanes": lanes.get(str(n), []),
                    "source": source,
                })
                continue
            head_sha = pr["head"]["sha"]
            cr_cache = RAW / f"{short}_pr{n}_checkruns.json"
            cr = cached_fetch(
                f"repos/{OWNER}/{repo}/commits/{head_sha}"
                "/check-runs?per_page=100",
                cr_cache, RAW / f"{short}_pr{n}_checkruns.404")
            runs = []
            if cr is not None:
                if cr["total_count"] > len(cr["check_runs"]):
                    raise RuntimeError(
                        f"{repo}#{n}: {cr['total_count']} check runs, "
                        "pagination needed — not implemented on purpose; "
                        "raise per_page handling before trusting output")
                runs = [{"name": r["name"], "started_at": r["started_at"],
                         "completed_at": r["completed_at"],
                         "conclusion": r["conclusion"]}
                        for r in cr["check_runs"]]
            rec = {
                "repo": repo,
                "number": pr["number"],
                "lanes": lanes.get(str(n), []),
                "merged_at": pr["merged_at"],
                "merge_commit_sha": pr["merge_commit_sha"],
                "head_sha": head_sha,
                "check_runs": runs,
            }
            rec.update(compute(rec, runs))
            records.append(rec)
            flag = ("REVIEW-INCOMPLETE" if rec["review_incomplete_at_merge"]
                    else "")
            print(f"  #{n}: {len(runs)} runs, "
                  f"d_start={rec['merge_minus_review_start']} "
                  f"d_end={rec['merge_minus_review_end']} {flag}",
                  flush=True)

    with (HERE / "pr_checks.jsonl").open("w") as f:
        for r in records:
            f.write(json.dumps(r, sort_keys=True) + "\n")
    with (HERE / "not-found.jsonl").open("w") as f:
        for r in not_found:
            f.write(json.dumps(r, sort_keys=True) + "\n")

    incomplete = sum(1 for r in records if r["review_incomplete_at_merge"])
    print(f"\nrequested={requested} returned={len(records)} "
          f"not_found={len(not_found)} review_incomplete_at_merge={incomplete}")


if __name__ == "__main__":
    sys.exit(main())
