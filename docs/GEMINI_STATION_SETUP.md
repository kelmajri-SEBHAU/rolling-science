# Gemini independent GitHub station — setup and acceptance record

**Repository:** `kelmajri-glitch/rolling-science`  
**Status:** MERGED to `main` via PR #37; operational readiness remains UNVERIFIED pending owner-side GitHub App configuration and a successful end-to-end test.  
**Owner authority:** `OWNER_DECISION = PENDING_OWNER`

## Purpose

Provide Gemini CLI with its own GitHub App identity on this repository, separate from ChatGPT's GitHub connection. Gemini may inspect the repository, prepare plans, and—only after an explicit owner command—create a branch and draft Pull Request. It cannot merge, publish, deploy, change repository settings, manage secrets, or edit workflow files through this station.

## One-time owner action: create the GitHub App

Open [GitHub Developer settings — New GitHub App](https://github.com/settings/apps/new) while signed in as the repository owner.

Use:

- **GitHub App name:** `Rolling-Science-Gemini` (or the exact available unique name; if changed, update the expected bot login in `.github/workflows/gemini-station.yml` before accepting this PR).
- **Homepage URL:** `https://github.com/kelmajri-glitch/rolling-science`
- **Webhook Active:** off.
- **Where can this GitHub App be installed?** Only on this account.
- **Repository permissions:**
  - Metadata: Read-only (GitHub's required default).
  - Contents: Read and write.
  - Issues: Read and write.
  - Pull requests: Read and write.
  - All other permissions: No access, especially Administration, Actions, and Workflows.

Create the app, then generate and download its private key (`.pem`) locally. Do not send the key to ChatGPT, Gemini, Issues, or Pull Requests.

## Install on this repository only

From the app's **Install App** page, install it on account `kelmajri-glitch`, select **Only select repositories**, and choose `rolling-science` only.

The app installation must not include other repositories.

## Add repository Actions configuration

In `rolling-science` → Settings → Secrets and variables → Actions:

**Variables**
- `GEMINI_APP_CLIENT_ID`: the GitHub App **Client ID** shown on the app settings page.

**Secrets**
- `GEMINI_APP_PRIVATE_KEY`: the complete downloaded PEM file, including its BEGIN/END lines.
- `GEMINI_API_KEY`: already supplied by the owner; retain it as a secret. Never place it in a file.

The workflow uses `actions/create-github-app-token@v3` with the `client-id` input. It scopes the minted installation token to repository `rolling-science` and explicitly requests only the permissions needed by each job. Tokens are short-lived and are not stored.

## How to use the station after this setup PR is accepted

Open a GitHub Issue in this repository and comment as the repository owner:

1. `/gemini plan` — Gemini reads and proposes a plan. It cannot edit files in this phase.
2. Review the plan comment yourself.
3. If you accept that exact latest plan, comment `/gemini execute` on the same Issue.
4. Gemini verifies that the approval came from the repository owner and that a prior plan comment came from `rolling-science-gemini[bot]`. It then performs only the approved changes on a new branch and opens a **draft PR**.

The workflow ignores commands from non-owners and commands posted on PR conversations. The execution job refuses to run if it cannot verify the prior plan.


## Direct mode (`/gemini do`) — proposed

**Status:** PROPOSED. Not operational until this PR is accepted, owner-side configuration is verified, and end-to-end tests pass. `OWNER_DECISION = PENDING_OWNER`.

On an Issue authored by the repository owner, the owner may comment `/gemini do <task>`. The workflow binds the exact comment, records a default-branch baseline, and asks Gemini to create one `gemini/` branch and one draft PR. The PR must include a machine-checkable marker linking it to the Issue number and owner comment ID. The follow-up verification fails if no uniquely linked PR is found, or if the PR is not a draft, targets the wrong branch, has the wrong branch prefix, is merged, lacks the owner-pending marker, or changes protected paths.

**Concurrency and retries:** the workflow-level concurrency group serializes workflow runs for the same Issue. The direct job also has a repository-wide concurrency group, so direct jobs do not execute simultaneously; however, its separate verification job may overlap a later direct job. Each verifier filters PRs using the unique Issue/comment marker, so it checks only its own request. This is not a global lock covering the entire direct-plus-verification lifecycle. Re-running the same workflow for the same owner comment is not guaranteed to be idempotent: it may create a second PR with the same marker, in which case verification must fail and the owner should inspect both PRs before retrying. Existing plan/execute behavior is otherwise unchanged.

**Permissions and limits:** the App token still has repository-wide `contents: write`, `issues: write`, and `pull-requests: write`. The prompt's protected-path restrictions are not technical path-level permissions. The verify job is detective, not preventive. A Ruleset targeting `main`, with required PR review and no Gemini bypass, is required before relying on prevention of direct writes to `main`. This does not restrict writes to other branches.

**Parity claim:** parity means request-to-draft-PR workflow only. It does not claim identical permissions or security properties to ChatGPT's connection.

**Unverified:** App installation, App permissions, Actions variables/secrets, Gemini CLI behavior, and attribution of Contents API commits have not been verified end-to-end. No GitHub Actions acceptance test has been run by this change.

### Acceptance tests (not yet run)
- [ ] Non-owner command is ignored.
- [ ] Owner command on an Issue not authored by the owner is ignored.
- [ ] Command on a PR conversation is ignored.
- [ ] Empty task fails closed.
- [ ] Exactly one linked draft PR is produced, with Issue and comment IDs.
- [ ] Missing PR, duplicate linked PRs, non-draft PR, wrong base/branch, missing marker, or protected-path change causes verification failure.
- [ ] Concurrent direct jobs do not execute simultaneously; verification remains correctly isolated by the Issue/comment marker.
- [ ] Re-running the same command cannot be mistaken for one successful unique PR; duplicate linked PRs cause verification failure.
- [ ] Ruleset prevents Gemini App direct writes to `main`.
- [ ] Contents API commit author/committer attribution is confirmed by an actual run.
- [ ] Owner reviews the draft PR; no automatic merge or publication occurs.

## Observed status snapshot — 2026-12-11

- Setup PR #37 is merged into `main`.
- Issue #38 ("Gemini Station — Connection Test") is open. Its only recorded comment is the repository owner's `/gemini plan` command.
- No plan comment from `rolling-science-gemini[bot]` is present on Issue #38. Therefore, the plan phase has not been demonstrated to work.
- The available GitHub connection cannot inspect or manage the GitHub App's private key or repository Actions secret values. App installation and the presence of `GEMINI_APP_CLIENT_ID`, `GEMINI_APP_PRIVATE_KEY`, and `GEMINI_API_KEY` remain unverified.
- Do not interpret the absence of a bot response as proof of one specific cause. The App installation, repository selection, permissions, Actions configuration, and workflow run outcome still need owner-side verification.

## Acceptance tests after owner installation

- [ ] GitHub App exists and is installed on `rolling-science` only.
- [ ] `GEMINI_APP_CLIENT_ID` is configured as a repository Variable.
- [ ] `GEMINI_APP_PRIVATE_KEY` and `GEMINI_API_KEY` are configured as repository Secrets.
- [ ] Owner's `/gemini plan` produces a plan comment authored by `rolling-science-gemini[bot]`.
- [ ] A non-owner's command is ignored.
- [ ] Owner's `/gemini execute` without a prior Gemini plan fails closed.
- [ ] Owner approval of a plan produces a branch and draft PR authored by the Gemini App bot.
- [ ] Gemini cannot merge, publish, deploy, change settings, access secrets, or edit workflow files.
- [ ] Owner reviews and accepts or rejects the PR. No merge occurs automatically.

## Limitations and truthful status

This PR installs only the workflow and operating instructions. It does not create or install the GitHub App, generate a private key, or configure repository Variables/Secrets; those operations require the owner's GitHub account session and must be performed by the owner. The setup is not operational until those owner actions are complete and the acceptance tests pass.

The existing `.github/workflows/gemini-pr-review.yml` is intentionally left unchanged. This station adds owner-gated task execution rather than replacing or duplicating the existing PR-review workflow.
