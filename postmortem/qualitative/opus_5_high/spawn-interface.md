# spawn-interface.md — Phase A3

**Produced by:** Claude Opus 5, effort `high` (slug `opus_5_high`).

## Where the script is

There is no `.claude/scripts/` in `grimsverk-anvil`. Its `.claude/` holds only
`app-identity`, `deliver-loop--run-local/` and `orchestration-logs/`. The
orchestration scripts live in `find_best_mobo`:

```
/home/loke/code/GrimsVerk/find_best_mobo/.claude/scripts/
  app-token.sh          11 969 B
  budget-probe.sh        7 580 B
  collect-evidence.sh   10 549 B
  deliver-loop.sh       70 950 B
  deliver-phase.sh      17 393 B
  spawn-worker.sh       24 636 B
```

`spawn-worker.sh` is the spawn primitive. What follows is read from the script,
not assumed.

## The actual interface

```
spawn-worker.sh --id <name> (--prompt <string> | --prompt-file <path>)
                [--role <role>] [--engine codex|claude] [--model <m>]
                [--effort <level>] [--base <branch>]
                [--bypass-sandbox] [--skip-preflight] [--print-command]
```

| flag | behaviour |
|---|---|
| `--id` | required; names the branch `worker/<id>` and the log `.claude/orchestration-logs/<id>.log` |
| `--prompt` / `--prompt-file` | the task; exactly one is required |
| `--engine` | `codex` (**the default**) or `claude` |
| `--model` | passed straight through to the engine |
| `--effort` | **passed to the `claude` engine only.** codex spells reasoning effort differently and the script says so rather than guessing a flag |
| `--role` | sets model + effort + tool grants; "An explicit `--model` or `--effort` overrides the role's default. The role is where the default lives, not a lock." |
| `--base` | defaults to the **current HEAD** — the script's own header calls that "silently wrong for more than one" feature |
| `--bypass-sandbox` | drops the sandbox; the header argues against it explicitly |
| `--skip-preflight` | skips the engine auth probe |
| `--print-command` | prints the assembled engine command line, one argument per line, and exits without creating a worktree or running anything |

### Roles table, as the script defines it

| role | model | effort |
|---|---|---|
| `oracle` | `claude-fable-5` | high |
| `steward` | `claude-opus-5` | high |
| `test-writer` | `claude-opus-5` | high |
| `reviewer` | `claude-opus-5` | high |
| `coder` | `claude-opus-5` | **medium** |
| `explore` | `claude-opus-5` | low |
| `architect` | exists but is **not spawnable** — see `/design` |

The script also records: "The orchestrator is opus-5 high. It is not spawned by
this script — it is the session you are sitting in — so it is recorded here and
set by `/config`."

An unknown `--role` is a hard error, deliberately: "A typo would otherwise land
silently on the engine's own defaults — a wide tool grant and whatever model
happened to be configured."

### How output returns

- stdout+stderr of the worker → `.claude/orchestration-logs/<id>.log`, gitignored.
- On success the script leaves the worktree and branch in place and prints one
  line:
  `WORKER_RESULT id=<id> branch=<branch> worktree=<path> engine=<engine> exit=<n> commits=<n>`
- The **work product is the commit on the branch**, not the stdout.

### Failure behaviour

| exit | meaning |
|---|---|
| 0 | engine succeeded **and** the branch carries at least one commit |
| 2 | setup fault — bad arguments, unusable engine, worktree collision |
| 3 | **the engine exited 0 but committed nothing** |
| * | otherwise the engine's own exit code |

Exit 3 is the interesting one and the script explains why it exists: "A headless
agent that is refused every write still exits 0. Reporting that as success put
the entire burden of noticing on the caller remembering to diff each branch
against its base."

Two other failure lessons are baked in and worth recording because they explain
artifacts in the corpus:

- **Worktrees live under `.worktrees/`, not `.claude/`.** A worker whose tree sat
  under `.claude/` "was refused every write… and headless mode cannot prompt, so
  every denial was silent. The worker produced nothing and exited 0."
- **`--` before the prompt, always.** Without it a prompt beginning with YAML
  frontmatter `---` is read as a flag. "That is how the first unattended run
  failed at its first dispatch, eight times in thirty seconds (ESC-37)." The
  eight 9 746-byte `oracle-2026081822264x` logs in the imported corpus are that
  failure.
- **A bare `claude -p` cannot write anything** in a fresh worktree: the
  workspace is untrusted, so the project's own allow list is ignored. Grants
  must arrive on the command line. Every anvil worker log in this corpus opens
  with exactly that warning:
  `Ignoring 2 permissions.allow entries from .claude/settings.json: this workspace has not been trusted.`

## Can it pin Claude Opus 5 at high effort? — YES

Verified by running the script's own `--print-command`, which needs no engine
and creates nothing:

```
$ spawn-worker.sh --print-command --id probe --engine claude --role steward --prompt "hello"
claude
-p
--allowed-tools
Read
Grep
Glob
…
--permission-mode
default
--model
claude-opus-5
--effort
high
--
hello
```

Both `--model claude-opus-5` and `--effort high` reach the engine. The script can
pin both. **No STOP condition applies.**

## What I actually used, and why it is not this script

`spawn-worker.sh` creates a git worktree and a `worker/<id>` branch in the repo
it runs in, and its work product is a commit. This run's hard boundary forbids
creating branches in `grimsverk-anvil` and forbids any write to
`find_best_mobo`. Using the script as written would have broken the boundary in
either repo.

I therefore invoked the **same engine command the script assembles**, directly,
with no worktree and no branch:

```
claude -p --model claude-opus-5 --effort high \
       --allowed-tools Read Grep Glob --permission-mode default \
       -- "<the reader pack>"
```

and captured the worker's stdout to
`postmortem/qualitative/opus_5_high/readers/<shard>__reader-<a|b>.md`.

Probed before dispatch:

```
$ claude -p --model claude-opus-5 --effort high --allowed-tools Read \
         --permission-mode default -- "Reply with exactly: PROBE_OK"
PROBE_OK
```

Every reader in Phase B ran with those exact flags. The arm is homogeneous:
**Claude Opus 5, effort high, orchestrator and all 14 readers.**
