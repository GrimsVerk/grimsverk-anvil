"""harness.py — the single shared loader for the post-mortem query pass.

FROZEN v1 (2026-08-26). Every query worker imports this module. No worker may
write its own loader, parser, tier filter, timezone handling, id scoping or
check-run join. If you need a change, return to the orchestrator; the harness
gets versioned there. Never patch it locally.

Data facts this harness encodes (sources: postmortem/extracted/*/coverage.md,
postmortem/reconciled/mapping.md — those files are authoritative):

  * events_unified.jsonl holds 1650 records: 616 repo=="mobo", 1034
    repo=="anvil". mobo lanes: local, web, ledger-local, ledger-web, runner.
    anvil lanes: local, web.
  * evidence_tier is one of {recorded, derived, reconstructed}. The anvil
    A/B/C/D vocabulary was already collapsed by reconcile.py (A->recorded,
    B/D->derived, C->reconstructed); the original letter survives in
    evidence_tier_source.
  * timestamp_utc is ALREADY UTC on every record (mapping.md §"Time
    normalisation" via each extractor). anvil local commits were authored at
    +02:00 and web at +00:00; that conversion was done upstream. to_utc()
    exists to parse the strings uniformly and to normalise any raw
    offset-bearing string a worker meets in ts_raw / raw text.
  * 493 of 1034 anvil records (48%) have timestamp_utc null. Every wall-clock
    figure on anvil runs on the surviving half — say so via provenance().
  * gap_seconds is null unless both sides are recorded tier; only mobo lane
    "local" has recorded events, so gap_seconds is mobo-local-only (453 of
    616 mobo records null, all 1034 anvil records null).
  * files_touched, gap_seconds, oracle_bytes_added are MOBO-ONLY (null on
    all anvil records). file_class is populated on BOTH repos but with
    DIFFERENT semantics: on mobo rows it classifies the touched paths
    (plan / docs / mixed ...); on anvil rows it classifies the EVIDENCE
    SOURCE (ledger, driver_log, commit_metadata, worker_log ...). Never
    pool file_class across repos.
  * ids_referenced: mobo rows carry objects {family, id, source}; anvil rows
    carry plain strings. Use ids_for() — never read the field raw.
  * The web lanes of BOTH repos have no machine driver log; their timing is
    prose-derived (reconstructed tier).

Id scoping — the reason ids_for()/key_for() exist:

  mobo OD-13 and anvil OD-13 are DIFFERENT rulings; crossing them silently
  corrupts any result. Within mobo, run/local and run/web each define their
  own OD/BL space (coverage.md C5), and the ledger lanes reference their
  paired run lane's space. Within anvil, each (lane, round) restarts the id
  space (anvil coverage.md §3c). Scoped key shapes (per the plan brief):

      anvil: anvil:<lane>:<round>:<family>-<n>
      mobo:  mobo:<lane>:<family>-<n>      (lane = the run-lane pair)

  mobo lane pairing: local & ledger-local -> "local"; web & ledger-web ->
  "web"; runner -> "local" (mobo coverage.md's F-namespace table routes the
  runner's references to ledger-local; the same ruling is applied to the
  other families — a stated judgment, flagged here, not silent).

  anvil round alias: round "final" IS round 3.6 seen from the lane branch
  instead of the ledger (anvil coverage.md §1: "they are not double-counted
  rounds"), so key_for() canonicalises "final" -> "3.6". Round None (ledger-
  branch commits) stays None and such keys end ":None:..." — an id there is
  NOT attributable to a round; treat those separately, never merge them into
  a round by guesswork.

Provenance is MANDATORY: every filter a worker applies must be logged with
provenance(before, after, reason). dump_provenance() returns all lines for
the query's output file.
"""

import json
import re
from datetime import datetime, timezone, timedelta
from pathlib import Path

HARNESS_VERSION = "1.0.1-frozen-20260826"  # 1.0.1: doc-only fix (anvil file_class semantics)

_ROOT = Path(__file__).resolve().parent.parent  # postmortem/
EVENTS_PATH = _ROOT / "reconciled" / "events_unified.jsonl"
CHECKS_PATH = _ROOT / "api" / "pr_checks.jsonl"

TIERS = ("recorded", "derived", "reconstructed")

# Fixed clock offsets of the raw sources (already normalised upstream; here
# for parsing raw strings only).
ANVIL_LOCAL_UTC_OFFSET = "+02:00"
WEB_UTC_OFFSET = "+00:00"

# mobo lane -> the run-lane whose id space its references resolve against.
_MOBO_LANE_PAIR = {
    "local": "local",
    "ledger-local": "local",
    "web": "web",
    "ledger-web": "web",
    "runner": "local",  # per mobo coverage.md F-namespace table; see module doc
}

# pr_checks.jsonl repo names -> unified repo names.
_REPO_NORM = {"find_best_mobo": "mobo", "grimsverk-anvil": "anvil"}

PROVENANCE_LOG = []


def load():
    """One canonical parse of events_unified.jsonl.

    Returns the 1650 records as a list of dicts, in file order (mobo 616
    first, then anvil 1034 — reconcile.py's input order). No filtering, no
    normalisation beyond json.loads.
    """
    rows = []
    with open(EVENTS_PATH, encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if line:
                rows.append(json.loads(line))
    if len(rows) != 1650:
        raise RuntimeError(
            f"events_unified.jsonl parsed to {len(rows)} records, expected 1650"
        )
    return rows


def filter_tier(rows, tiers, reason=None):
    """Keep rows whose evidence_tier is in `tiers` (str or iterable of str).

    Tier names are validated against {recorded, derived, reconstructed} —
    a typo raises instead of silently matching nothing. Logs provenance.
    """
    if isinstance(tiers, str):
        tiers = (tiers,)
    tiers = tuple(tiers)
    for t in tiers:
        if t not in TIERS:
            raise ValueError(f"unknown evidence_tier {t!r}; valid: {TIERS}")
    out = [r for r in rows if r.get("evidence_tier") in tiers]
    provenance(rows, out, reason or f"evidence_tier in {tiers}")
    return out


_ISO_RE = re.compile(
    r"^(\d{4})-(\d{2})-(\d{2})[T ](\d{2}):(\d{2})(?::(\d{2}))?"
    r"(Z|[+-]\d{2}:?\d{2})?$"
)


def to_utc(value, assume_offset="+00:00"):
    """Parse a timestamp into an aware UTC datetime, or None.

    Accepts the corpus's timestamp_utc strings ("2026-08-20T08:28:50Z"),
    minute-precision strings, and raw offset-bearing strings ("...+02:00").
    timestamp_utc fields are already UTC; assume_offset only applies to a
    NAIVE string (no Z, no offset) — pass ANVIL_LOCAL_UTC_OFFSET when
    parsing a raw anvil-local commit date, WEB_UTC_OFFSET (the default) for
    web sources. Returns None for None / unparseable input (e.g. "01:2xZ").
    """
    if value is None:
        return None
    if isinstance(value, datetime):
        return value.astimezone(timezone.utc) if value.tzinfo else value.replace(
            tzinfo=timezone.utc
        )
    m = _ISO_RE.match(str(value).strip())
    if not m:
        return None
    y, mo, d, h, mi = (int(m.group(i)) for i in range(1, 6))
    s = int(m.group(6) or 0)
    off = m.group(7) or assume_offset
    if off in ("Z", "z"):
        tz = timezone.utc
    else:
        off = off.replace(":", "")
        sign = 1 if off[0] == "+" else -1
        tz = timezone(sign * timedelta(hours=int(off[1:3]), minutes=int(off[3:5])))
    return datetime(y, mo, d, h, mi, s, tzinfo=tz).astimezone(timezone.utc)


def ts(record):
    """Shorthand: the record's timestamp_utc as an aware UTC datetime or None."""
    return to_utc(record.get("timestamp_utc"))


def _scope(repo, lane, rnd, ident):
    if repo == "mobo":
        pair = _MOBO_LANE_PAIR.get(lane, lane)
        return f"mobo:{pair}:{ident}"
    rnd = "3.6" if rnd == "final" else rnd
    return f"anvil:{lane}:{rnd}:{ident}"


def ids_for(record):
    """The record's referenced ids as REPO-SCOPED key strings.

    mobo rows carry [{family, id, source}, ...]; anvil rows carry plain
    strings. Both come back as scoped keys (see module doc for shapes).
    Returns [] for an empty reference list. Never read ids_referenced raw.
    """
    refs = record.get("ids_referenced") or []
    out = []
    for ref in refs:
        ident = ref["id"] if isinstance(ref, dict) else ref
        out.append(_scope(record["repo"], record["lane"], record.get("round"), ident))
    return out


def ids_for_detailed(record):
    """Like ids_for() but yields (scoped_key, bare_id, family, source).

    family/source are None on anvil rows (their references are plain
    strings); family is inferred from the id's leading letters there.
    """
    refs = record.get("ids_referenced") or []
    out = []
    for ref in refs:
        if isinstance(ref, dict):
            ident, fam, src = ref["id"], ref.get("family"), ref.get("source")
        else:
            ident, src = ref, None
            m = re.match(r"^([A-Za-z]+)", ident.split("/")[-1])
            fam = m.group(1) if m else None
        out.append(
            (
                _scope(record["repo"], record["lane"], record.get("round"), ident),
                ident,
                fam,
                src,
            )
        )
    return out


def key_for(record, ident=None):
    """Scoped key for the record's own subject id (or for `ident`).

    With ident=None uses the record's id_key (anvil extraction's own field;
    null on mobo rows and on anvil rows without a subject id; may be a
    single "<lane>:<family>-<n>" string OR a list of them) — returns None
    when there is nothing to key, a single key for a single subject id, a
    LIST of keys when id_key is a list. Shapes:

        anvil: anvil:<lane>:<round>:<family>-<n>   (round "final" -> "3.6")
        mobo:  mobo:<lane>:<family>-<n>            (lane = run-lane pair)
    """
    if ident is None:
        ik = record.get("id_key")
        if not ik:
            return None
        if isinstance(ik, list):
            return [key_for(record, i.split(":", 1)[1] if ":" in i else i) for i in ik]
        # anvil id_key is "<lane>:<family>-<n>"; strip the lane, re-scope
        # with the round so cross-round reuse (coverage §3c) stays separate.
        ident = ik.split(":", 1)[1] if ":" in ik else ik
    return _scope(record["repo"], record["lane"], record.get("round"), ident)


def load_checks():
    """postmortem/api/pr_checks.jsonl as a list of dicts.

    repo is normalised to "mobo"/"anvil" (originals kept in repo_source).
    Fields per record: repo, number, head_sha, merge_commit_sha, merged_at
    (None if unmerged), merge_minus_review_start/end, review_incomplete_at_
    merge, review_run_count, lanes, check_runs=[{name, started_at,
    completed_at, conclusion}]. Join to events on (repo, pr_number) — the
    two repos' PR numbers overlap, so never join on the number alone.
    """
    out = []
    with open(CHECKS_PATH, encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            rec = json.loads(line)
            rec["repo_source"] = rec["repo"]
            rec["repo"] = _REPO_NORM.get(rec["repo"], rec["repo"])
            out.append(rec)
    return out


def checks_by_pr(checks=None):
    """Dict {(repo, pr_number): check-record} over load_checks() output."""
    if checks is None:
        checks = load_checks()
    return {(c["repo"], c["number"]): c for c in checks}


def provenance(before, after, reason):
    """MANDATORY on every filter: records in, records out, why the rest dropped.

    before/after may be ints or sized collections. Returns the formatted
    line and appends it to PROVENANCE_LOG.
    """
    n_in = before if isinstance(before, int) else len(before)
    n_out = after if isinstance(after, int) else len(after)
    line = f"provenance: in={n_in} out={n_out} dropped={n_in - n_out} ({reason})"
    PROVENANCE_LOG.append(line)
    return line


def dump_provenance():
    """All provenance lines logged so far, newline-joined, for the query file."""
    return "\n".join(PROVENANCE_LOG)
