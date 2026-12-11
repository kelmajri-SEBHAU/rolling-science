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
