# gitlab-axi

> **Not installed yet?** The installer's « Outils » step already flagged
> `gitlab-axi` **« non configuré »** in its summary if no artifact matched
> your OS. Do not improvise a workaround with `curl` or a hand-rolled REST
> call — tell the user to re-run the installer (`git pull && ./install.sh` /
> `install.ps1`) once an artifact for their OS is published (today: Linux
> and Windows x64; macOS is not built yet).

## Auth — never the installer's job

`gitlab-axi` authenticates with its own credential — **the marketplace installer
never collects, prompts for, or stores it**. You (the agent) set it up with the
user, without them ever opening a terminal:

1. `gitlab-axi doctor` — `canWrite: true` means you are done.
2. `gitlab-axi login start` — show the user the printed `url` and `code` (the
   browser has usually opened already). Tell them to click **Authorize**, then to
   ignore the code-entry page GitLab shows afterwards. Its SUCCESS body has a
   top-level `status: "pending"` alongside `url`/`code`/… — only an ERROR body
   nests everything under `details` (see below).
3. `gitlab-axi login wait --timeout 100` — exit 5 means "still waiting": run it
   again, until the expiry `login start` printed. Exit 3 means denied or
   expired: say so and offer to start over. Exit 2 can also come from `login
   wait` (`GitLab injoignable` — a network error, `details.error: "network"`):
   that means RETRY, just run `login wait` again, not "target not found" (see
   the exit-code table). `login wait` defaults to a 240s wait, but a Bash tool
   call here defaults to a 120s timeout — always pass `--timeout 100` in the
   command itself (or raise the tool's own timeout) so you get exit 5 back
   instead of the shell killing the command first.
4. `gitlab-axi doctor` again; require **`canWrite: true`**.

`login start` exits 3 with `details.status: pat_kept` when a personal token is
already stored: it is kept. Only after the user explicitly agrees, run
`gitlab-axi login start --replace-pat`. It exits 3 with `details.fallback:
terminal` when this GitLab refuses browser login: only then ask the user to run
`gitlab-axi` bare in a real terminal (its wizard also accepts a pasted
`api`-scoped token). On an ERROR body, the details payload always nests under
`details` — never a top-level `status:`/`fallback:` key; a SUCCESS body (like
`login start`'s own `pending` response above) is not an error and is not
bound by this.

Exit 3 with `session GitLab expirée` from any command: go back to step 2. Only
`GITLAB_TOKEN` forces a personal-token login — setting it always overrides the
stored credential with a PAT. `GITLAB_URL` alone just overrides which GitLab
instance/group is targeted; it does not change the stored credential's kind
(oauth login still stands if that is what is stored). Never display a token,
never ask for one in the conversation.

To push over https with this login (the user's own push — gitlab-axi itself still
never pushes): `git -c credential.helper= -c credential.helper='!gitlab-axi git-credential' push …`.
The helper answers only for the configured GitLab host over https and stays silent
for anything else (a foreign host, ssh) — with no usable session, nothing goes to
stdout, but it prints a French hint on stderr; it never prints a token except
inside git's own `password=` line.

## The boundary — read this first

**gitlab-axi never approves, never merges, and never pushes commits.** Those
commands do not exist. Git operations belong to the user.

## Absence is not emptiness

GitLab returns 404 for both "does not exist" and "you may not see it", on purpose.
When gitlab-axi says

    project alter-si/foo: not found, or not visible to your token

it means exactly that and nothing more. **Do not report it as "the project is empty"
or "there are no merge requests".** In group-wide reads, a `skipped: N not visible to
your token` line means the list is incomplete — say so rather than summarising it as
complete.

## Commands

| Command | Transport | Notes |
|---|---|---|
| `login start [--replace-pat]` | OAuth | show the printed `url`/`code`; browser device-flow sign-in |
| `login wait [--timeout N]` | OAuth | poll for the browser confirmation — see "Auth" above |
| `git-credential <get\|store\|erase>` | — | git credential helper, `!gitlab-axi git-credential` |
| `mr list [--mine] [--author U] [--project P] [--state S] [--limit N] [--merged-after D] [--merged-before D]` | GraphQL | approvals, notes, pipeline in one call |
| `mr view <iid> [--with-ticket]` | GraphQL | header only — never the diff |
| `mr diff <iid> [--file PATH] [--stat]` | REST | run `--stat` first, then `--file` |
| `mr create --source <b> --title <t> [--description-file F]` | REST | write — put text taken from a ticket in a file, never in a quoted argument |
| `mr update <iid> [--title / --description / --label / --draft / --ready]` | REST | write |
| `mr comment <iid> [--body <t>` or `-]` | REST | write, idempotent |
| `mr thread reply <iid> --thread <id> --body <t>` | REST | write, idempotent |
| `mr thread resolve <iid> --thread <id>` | REST | write, naturally idempotent |
| `repo tree [proj] [--ref] [--path]` | GraphQL | paths only |
| `repo file <path...> [--ref] --project P` | GraphQL | **N files in one call** — pass them all at once |
| `repo search <query> [--ref] --project P` | REST | path + matching line, never whole blobs |
| `log list [proj] [--author] [--since] [--until] [--ref]` | REST | |
| `log view <sha>` | REST | |
| `log activity [--author me] [--since 7d]` | REST fan-out | group rollup, budget 6 |
| `ci status [project] [--limit N]` | GraphQL | recent pipelines |
| `ci failures [--limit N]` | GraphQL | every failing project in the group, one call |
| `ci trace <job>` or `--pipeline N` `[--fail] [--tail N]` | REST | `--fail` extracts the error block |
| `ci dev-status <project> --job <deploy-dev…> [--param SPE_BRANCH]` | REST | who ran that DEV job last, with which module branch, how many minutes ago |
| `ci deploy-dev <project> --ref R --param SPE_BRANCH=<branch> --param-type variable\|input --build <build-axelor…> --job <deploy-dev…>` | REST | write — start a DEV deploy: creates the pipeline, plays the build job |
| `ci deploy-dev <project> --follow <pipeline> --build … --job … [--timeout N]` | REST | write — wait for the build, play the DEV job, wait for it; exit 5 = still running, run again |
| `project list [--archived] [--refresh]` · `doctor [--schema]` | both | |
| `setup [--status]` | — | owner-run: installs the SessionStart hook, not a token step |

Every command takes `--project <path-or-id>`. Without it the project is resolved from
a positional name against the cached group index, then from the cwd's git remote.
`gitlab-axi` resolves a project name **fuzzily against the group**, so `sye-module`
works as well as `alter-si/sye-module`. If the name is ambiguous it says so and lists
the candidates rather than guessing.

## Reading efficiently

- **`repo file a b c` — always pass every path you need at once.** One call.
- **`ci trace --fail` before anything else** when a build broke. It extracts just the
  error block from the trace instead of the whole log. Only reach for `--tail` or
  `--raw` if `--fail` reports `mode: stderr-tail`, which means it did not recognise
  the format.
- **`mr view` then `mr diff --stat` then `mr diff --file`** — never fetch the whole
  diff to answer a question about the header.
- `log activity` needs a warm group index: run `project list` once first.
- `mr list` carries a derived **`ticket`** field per row: the Redmine reference
  extracted from the source branch name and the title (`redmine-3721`, `evol_2996`,
  `RM#4994`, `feat/3961-...` all parse). `ticket` is a single string, not a list — it
  is the ONE ticket the branch is named for. A title referencing several tickets is
  not reflected in `ticket`; read `title` for those.

## A comment body that begins with `--`

Pass it on stdin: `gitlab-axi mr comment 503 -`. Flags are rejected rather than
guessed, so a leading `--` in a body must be disambiguated. Mid-string `--` is fine.

## Writes need an `api`-scoped token

`read_api` covers every read. `mr comment`, `mr thread`, `mr create` and `mr update`
return exit 2 with a GitLab 403 without the `api` scope. `doctor` reports
`canWrite: false` when that is the case — check it before attempting a write.

## The DEV deploy boundary

`ci deploy-dev` is the only command that runs jobs, and it is built so it can
never reach recette or prod:

- It plays exactly two jobs: the `--build` job (`build-axelor…`) and the `--job`
  DEV job (`deploy-dev…`). Any job name containing `rec`, `prod` or `preprod` is
  refused, whatever flag is passed. These rules are constants, not settings.
- Before creating anything it checks the pipeline's jobs (CI lint, dry run) and
  **refuses (exit 4)** when any other job would start without a manual click —
  for example a `push-to-recette` that runs by itself after the build. It checks
  again on the pipeline GitLab really created (rules can add jobs the dry run
  never saw); if one would run by itself it **cancels that pipeline** and exits
  4 with `details.autoStart` and `details.canceled`.
- The only variable it sets is `SPE_BRANCH`; any other `--param` key is refused.
- `--follow` only touches pipelines `ci deploy-dev` created on this machine.
- It never retries or deletes, and cancels only a pipeline it just created and
  refused. The pipeline it creates still holds the
  other manual jobs (`deploy-recette…`) unplayed: **never play them**.
- A GitLab 403 comes back as exit 2 with `details.reason: "forbidden"` — the
  account lacks the right to run this pipeline; that is for the infra team.
- A failed build or deploy comes back as exit 2 with `details.failedJob`:
  read it with `ci trace <failedJob> --fail`.

Run `ci dev-status` first and show the user who is on DEV before replacing it.
`lastRun: null` with `history: "complete"` means the DEV job never ran;
`history: "partial"` means it was not found in the recent history: say you
do not know who is on DEV, and ask anyway.

## Exit codes

| Code | Meaning |
|---|---|
| 0 | success |
| 1 | usage or argument error (your command was malformed) |
| 2 | GitLab error, or the target is not found / not visible — from `login wait` specifically, it can instead mean `GitLab injoignable` (a network error): that means RETRY, run `login wait` again, not "not found" |
| 3 | one of four things — configuration missing; the browser session can no longer be renewed (« session GitLab expirée ») → go back to `gitlab-axi login start`; `login start` reporting `pat_kept` (a PAT is already stored and kept) → do **not** loop back to `login start`, only re-run it with `--replace-pat` after explicit user agreement; or `login start` reporting `fallback: terminal` (browser login unavailable for this GitLab) → ask the user to run `gitlab-axi` bare in a real terminal instead |
| 4 | the write was rejected by gitlab-axi before it was sent |
| 5 | still waiting: `login wait` (the browser) or `ci deploy-dev --follow` (the pipeline) — run it again |

## Output

Compact TOON by default. `--json` for parsing. `--raw` gives the upstream payload
for whichever transport the command uses.
