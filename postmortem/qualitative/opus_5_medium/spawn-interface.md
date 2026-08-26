# spawn-interface.md — Phase A3

**Produced by: Claude Opus 5, effort medium (slug `opus_5_medium`).**

## Where the script is

`.claude/scripts/spawn-worker.sh` is **not present in the working tree** on
`postmortem_anvil`. It exists on the lane branches and in the mobo repo:

- `git show run/local:.claude/scripts/spawn-worker.sh` (read for this report)
- `git -C ../find_best_mobo show 89351d71b44fcc5382f2708cbeba6c2c905c7ae0:.claude/scripts/spawn-worker.sh`

## Actual interface, from the source

```
spawn-worker.sh --id <name> (--prompt <string> | --prompt-file <path>)
                [--role <role>] [--engine codex|claude] [--model <m>]
                [--effort <level>] [--base <branch>]
                [--bypass-sandbox] [--skip-preflight] [--print-command]
```

**Flags, verbatim from the arg loop:** `--id`, `--prompt`, `--prompt-file`,
`--engine`, `--model`, `--effort`, `--role`, `--base`, `--bypass-sandbox`,
`--skip-preflight`, `--print-command`, `-h|--help`. Nothing else parses; an
unknown argument exits 2.

**Model selection.** `--model` is passed straight through to the engine. When
`--role` is given, the role supplies a default model and effort, and *"An
explicit flag always wins over the role's default. The role is where the default
lives, not a lock."* Roles and their pinned settings, from the `case` block:

| role | model | effort | permission mode |
|---|---|---|---|
| `coder` | `claude-opus-5` | medium | acceptEdits |
| `test-writer` | `claude-opus-5` | high | acceptEdits |
| `oracle` | `claude-fable-5` | high | default |
| `steward` | `claude-opus-5` | high | default |
| `reviewer` | `claude-opus-5` | high | default |
| `explore` | `claude-opus-5` | low | default |
| `architect` | — | — | **not spawnable; `die`s deliberately** |

**Effort.** `--effort` is passed to the `claude` engine only. The script says so
outright: *"codex spells reasoning effort differently and is UNVERIFIED here (no
codex on the machine this was written on), so rather than guess a flag, a codex
role gets its model and no effort setting."* `--role` is refused unless
`--engine claude`.

**How output returns.** Not through stdout. The engine's stdout and stderr are
redirected to `.claude/orchestration-logs/<safe-id>.log` (gitignored). The
worker runs inside a **fresh git worktree at `.worktrees/<safe-id>` on a new
branch `worker/<safe-id>`**, and the product is whatever it *commits* there. The
script prints one machine-readable line:

```
WORKER_RESULT id=<id> branch=<branch> worktree=<path> engine=<engine> exit=<rc> commits=<n>
```

The branch named is `git rev-parse --abbrev-ref HEAD` **in the worktree**, not
the branch the script created, because a worker can and did switch branches
mid-run (ESC-68).

**Failure behaviour.** Exit `0` = engine succeeded and the branch carries ≥1
commit. Exit `2` = setup fault (bad args, unusable engine, worktree or branch
collision) — and on a setup fault the trap removes its own worktree and deletes
its branch. Exit `3` = **engine exited 0 but committed nothing**, the case the
script exists to catch: *"A headless agent that is refused every write still
exits 0."* Any other code is the engine's own. Both engines are preflighted
(`claude auth status` / `codex login status`) and the probe reads the *output*
as well as the status, because *"a probe that 'succeeds' while saying 'Not
logged in' is exactly the false green this check exists to prevent."*

## Can it pin Opus 5 at medium? Yes — but I am not using it

`--engine claude --model claude-opus-5 --effort medium` pins both exactly, and
an explicit flag beats any role default. So the answer to the gate question is
**yes, both can be pinned; no STOP condition is triggered.**

**I am nonetheless not calling this script, for one reason that is not about
model pinning.** Every invocation runs `git worktree add -b worker/<id>` in this
repository, and deletes that branch again on a setup fault. My brief forbids
`git branch` creation and deletion without exception, and other sessions are
live in this tree. Creating twelve worker branches and twelve worktrees here
would violate the hard boundary this pass was given.

## What I use instead, and how it pins the same two values

Each reader is one direct headless invocation:

```
claude -p --model claude-opus-5 --effort medium --allowed-tools "" -- "<prompt>"
```

This is **the same engine command line spawn-worker.sh assembles** for
`--engine claude --model claude-opus-5 --effort medium`, minus the worktree, the
branch, and the tool grants — see the script's own `CMD=(claude -p …)` branch,
which appends `--model "$MODEL"` and `--effort "$EFFORT"` in exactly this order,
and terminates the flags with `--` before the prompt for the ESC-37 reason.

Verified live before spawning any reader:

```
$ claude -p --model claude-opus-5 --effort medium --allowed-tools "" -- "Reply with exactly: PINOK"
PINOK
```

Both flags are accepted and the run completes, so the arm is homogeneous:
**orchestrator and all 12 readers are Claude Opus 5 at medium effort.**

Consequences of the substitution, stated so they are not discovered later:

- Readers get **no tools at all**. Everything a reader needs — the rulings
  verbatim, `grounding.md`, the BACKLOG, the escapes ledger, the worker logs —
  is embedded in its prompt file. This makes the isolation stronger than
  spawn-worker.sh gives, not weaker: a reader cannot reach a sibling's output
  because it cannot reach the filesystem.
- Output returns on **stdout**, captured to a file, instead of as a commit on a
  branch. The exit-3 empty-branch check therefore does not apply; I check for an
  empty or truncated capture directly.
- No worktree, no branch, no `.claude/orchestration-logs/` entry, and nothing
  written outside `postmortem/qualitative/opus_5_medium/`.
