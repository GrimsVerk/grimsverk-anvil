# spawn-interface.md — the worker primitive, as it actually is

**Produced by:** Claude Opus 5 at xhigh effort (orchestrator). Run slug `opus_5_xhigh`.
Phase A3. Every flag below was read from the script or observed from a live probe.
Nothing here is assumed.

## 1. Where the script is

There is **no** `.claude/scripts/` in `grimsverk-anvil`'s `postmortem_anvil` working
tree. The spawn script exists in two places:

- `/home/loke/code/GrimsVerk/find_best_mobo/.claude/scripts/spawn-worker.sh` (24636 bytes)
- on the anvil lane branches, `run/local:.claude/scripts/spawn-worker.sh` and
  `origin/run/web:.claude/scripts/spawn-worker.sh`

## 2. The interface, verbatim from the script's own header

```
spawn-worker.sh --id <name> (--prompt <string> | --prompt-file <path>)
                [--role <role>] [--engine codex|claude] [--model <m>]
                [--effort <level>] [--base <branch>]
                [--bypass-sandbox] [--skip-preflight] [--print-command]
```

**Model selection.** `--model` sets it directly. `--role` sets a default that
`--model` overrides. The role table, from the script:

| role | model | effort |
| --- | --- | --- |
| `oracle` | `claude-fable-5` | high |
| `steward` | `claude-opus-5` | high |
| `test-writer` | `claude-opus-5` | high |
| `reviewer` | `claude-opus-5` | high |
| `coder` | `claude-opus-5` | medium |
| `explore` | `claude-opus-5` | low |

The script also records: "The orchestrator is opus-5 high. It is not spawned by this
script — it is the session you are sitting in."

**Effort.** `--effort` is passed to the `claude` engine only. The script says codex
"spells reasoning effort differently and is UNVERIFIED here", so a codex role gets its
model and no effort setting.

**How output returns.** stdout+stderr of the worker go to
`.claude/orchestration-logs/<id>.log` (gitignored). On success the script prints one
line to its own stdout:

```
WORKER_RESULT id=<id> branch=<branch> worktree=<path> engine=<engine>
              exit=<engine exit code> commits=<n>
```

The *work product* does not return through stdout at all — it returns as **commits on
a branch in a git worktree under `.worktrees/`**.

**Failure behaviour.** Exit codes: `0` engine succeeded and the branch carries at least
one commit; `2` setup fault (bad arguments, unusable engine, worktree collision); `3`
the engine exited 0 but committed nothing; otherwise the engine's own exit code. The
script preflights the engine (`claude auth status`) before creating any worktree,
because "an engine with no subscription behind it fails deep inside a headless run".

## 3. Verified: the script pins both model and effort

Run with `--print-command`, which assembles the command line and exits without
creating anything:

```
$ ./.claude/scripts/spawn-worker.sh --id probe --engine claude \
    --model claude-opus-5 --effort xhigh --prompt 'hello' --print-command
claude
-p
--allowed-tools
  Bash(git add:*) … Bash(xcodebuild:*)
--permission-mode
acceptEdits
--model
claude-opus-5
--effort
xhigh
--
hello
```

**Both are pinned.** The run may proceed as a homogeneous arm.

## 4. Why this pass does not call `spawn-worker.sh`

The script's normal operation **creates a git branch and a git worktree** in the repo
it is run from, and requires the worker to commit to that branch. This run's boundary
forbids `git branch` creation and forbids writing anywhere outside
`postmortem/qualitative/opus_5_xhigh/`. Using the script as designed would breach both,
in a tree where five sibling sessions are working concurrently.

So this pass calls the same underlying primitive the script calls, with the same two
flags, and without the worktree/branch layer:

```
claude -p --model claude-opus-5 --effort xhigh \
       --allowedTools Read Grep Glob "Bash(cat:*)" "Bash(sed:*)" "Bash(grep:*)" \
       --add-dir <packet dir> -- "$(cat <prompt file>)"
```

Readers are **read-only**: they get no write tool, no git tool, and no network tool.
Each reader's assessment returns on **stdout**, and the orchestrator captures it to a
file under `postmortem/qualitative/opus_5_xhigh/readers/`. No reader can write into the
repository, so no reader can disturb a sibling session.

## 5. Verified: the CLI accepts and validates both flags

```
$ claude -p --model claude-opus-5 --effort xhigh --output-format json -- 'Reply with exactly the word OK and nothing else.'
… "modelUsage":{"claude-opus-5":{…,"contextWindow":1000000,"canonicalModel":"claude-opus-5",…}}
… "result":"OK"
```

`--effort` is validated, not silently swallowed — an invalid value warns:

```
$ claude -p --model claude-opus-5 --effort bogus -- 'say hi'
Warning: Unknown --effort value 'bogus' — ignoring it and using the default effort.
         Valid values: low, medium, high, xhigh, max.
```

`xhigh` produces no such warning, so it is accepted as given.

**One honest caveat.** The `--output-format json` envelope reports which models were
billed, and a probe run shows a small `claude-haiku-4-5` line alongside the
`claude-opus-5` line (526 input / 12 output tokens). That is the CLI's own housekeeping
model — session titling and the like — not the worker's reasoning. Every reasoning
token in the probe was `claude-opus-5`. The arm is homogeneous in the sense that
matters; it is not literally free of every other model call, and that is recorded here
rather than glossed.

## 6. Settings that could override the pin

`grimsverk-anvil`'s `postmortem_anvil` tree has **no** `.claude/settings.json`, and
`/home/loke/code/GrimsVerk/.claude/settings.local.json` names neither `model` nor
`effort`. The user-level `/home/loke/.claude/settings.json` does set
`"model": "opus[1m]"`, and the explicit `--model claude-opus-5` flag takes precedence
over it. The probe's own envelope confirms what was actually used: `canonicalModel`
`claude-opus-5`, `contextWindow` 1000000 — Opus 5, in its 1M-context form, which is the
same model this orchestrator session runs. `find_best_mobo/.claude/settings.json` (3915
bytes) is not inherited, because no reader's working directory is inside that repo.
