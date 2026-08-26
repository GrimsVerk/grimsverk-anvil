"""Path and ref resolution shared by the three extraction scripts.

Nothing here is specific to the machine that first ran them. Override with:
  ANVIL_REPO  path to the grimsverk-anvil clone      (default: the parent of extract/)
  ANVIL_WORK  scratch dir for the branch exports     (default: <repo>/.postmortem-work)
  ANVIL_OUT   where the three outputs are written    (default: <repo>)
"""
import os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.environ.get("ANVIL_REPO") or os.path.dirname(HERE)
WORK = os.environ.get("ANVIL_WORK") or os.path.join(REPO, ".postmortem-work")
OUT  = os.environ.get("ANVIL_OUT")  or REPO

# main at the point the experiment branched off it; every walk is MAIN..<branch>
MAIN = "b366d62523eba985c438c9fb8ffba8d1d3a17c7f"

BRANCH = {"rl": "run/local", "rw": "run/web",
          "tl": "chore/test-report-local", "tw": "chore/test-report-web"}

# TREE values are the labels written into events.jsonl's source_ref. They are
# fixed so a re-run produces byte-identical output wherever the refs live.
TREE = {k: "origin/" + v for k, v in BRANCH.items()}


def _resolve(b):
    for cand in ("origin/" + b, b):
        if subprocess.run(["git", "-C", REPO, "rev-parse", "--verify", "--quiet",
                           cand + "^{commit}"], capture_output=True).returncode == 0:
            return cand
    sys.exit(f"_paths: cannot resolve branch {b!r} in {REPO}.\n"
             f"        run: git -C {REPO} fetch origin "
             f"'refs/heads/*:refs/remotes/origin/*' --prune")


REFS   = {k: _resolve(v) for k, v in BRANCH.items()}
REF_OF = {TREE[k]: REFS[k] for k in TREE}          # label -> real ref


def ensure_export():
    """Materialise each branch's tree under WORK/<key>/ via git archive."""
    for k in BRANCH:
        d = os.path.join(WORK, k)
        if os.path.isdir(d) and os.listdir(d):
            continue
        os.makedirs(d, exist_ok=True)
        p = subprocess.Popen(["git", "-C", REPO, "archive", REFS[k]], stdout=subprocess.PIPE)
        subprocess.run(["tar", "-x", "-C", d], stdin=p.stdout, check=True)
        p.wait()
    os.makedirs(os.path.join(WORK, "out"), exist_ok=True)
