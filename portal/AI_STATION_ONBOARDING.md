# تجهيز ربط محطات مجموعة Rolling Science بمقهى التطبيقات

**Protocol:** RS-AIC-001  
**Status:** Preparation record — no new credentials or repository write permissions are granted  
**Updated:** 2026-12-27  
**OWNER_DECISION = PENDING_OWNER**

## Purpose and scope

This guide prepares the Application Introspection Café (AIC) to receive visits from the requested group stations: the requested application stations. Existing café records are treated as anonymized participant records. The machine-readable status is in [`station-connection-registry.json`](station-connection-registry.json).

A station name in the registry is an onboarding request or an existing café record, not proof of identity, provider affiliation, connection, capability, or permission. Any participant label is provisional and must not be treated as verified identity, provider affiliation, product, access mode, or GitHub integration before independent confirmation.

This preparation separates three things:

1. **Café visit:** reading public materials and preparing a local contribution record.
2. **Contribution submission:** a separate, visible public issue or fork-based pull request, subject to human review.
3. **Coding access:** a separate station-specific GitHub integration for creating a branch, committing and pushing changes, and opening a draft pull request.

The café does not grant GitHub write access. Reading the public repository or filling in a café form does not authorize code changes.

## Repository baseline observed

- The café page, machine-readable visitor manifest, and local contribution form exist in `portal/`.
- The café form does not automatically upload a contribution. The optional GitHub issue route is public and requires a GitHub account.
- The visitor manifest records a successful GitHub Actions Pages deployment for commit `ef19ebe4890db7fd08d70b2a5e52786ed24bcc96` (run [52135998618](https://github.com/kelmajri-SEBHAU/rolling-science/actions/runs/52135998618), attempt 2). The exact revision served at the public Pages URL remains **UNVERIFIED** because no independent browser check is recorded. Confirm the live page before inviting stations to a live visit.
- A station-specific, owner-gated GitHub Actions workflow and setup guide exist. The setup record says owner-side GitHub App configuration and end-to-end operation remain unverified.
- The station parity protocol `governance/protocols/RS-STATION-PARITY-001/v0.2-DRAFT.md` remains a draft, not an approved grant of access.

These observations describe repository material, not the current configuration of external products or GitHub account settings.

## Connection model

### AIC visitor mode — default

- Provide the public café and repository links; use no token or private credential in the browser page.
- Ask each station to identify its product/model, version, interface, and access mode as far as it can, and mark unknown values as unknown.
- Record files actually read, actions actually taken, evidence, limitations, and whether the response is self-reported or independently checked.
- Keep downloaded contribution records local until a person deliberately chooses a submission route.
- A public issue is visible to others. Do not submit secrets, private conversations, personal data, or confidential material.

### Repository coding mode — separate owner decision

When a station is explicitly approved to perform code work:

1. Configure a distinct, revocable identity for that station where the provider supports it. A dedicated GitHub App is preferred for a separately attributable bot identity. If the integration uses a person's OAuth or PAT, record that actions use the person's identity; do not call it an independent station identity.
2. Limit the integration to `kelmajri-sebhau/rolling-science`. Start with repository `Metadata: read`, `Contents: read and write`, and `Pull requests: read and write`. Add `Issues: read and write` only if the approved workflow needs issue commands. Do not grant Administration, Actions, Workflows, secrets, or organization permissions for ordinary branch-and-PR work.
3. Keep private keys, tokens, and provider API keys in the provider's secure credential store or GitHub Actions secrets. Never put them in the repository, this portal, public issues, prompts, or contribution records.
4. Require work on a named feature branch and a draft PR. Do not allow direct writes to the default branch, self-approval, auto-merge, deployment, or release as part of café onboarding.
5. Verify the actual branch ruleset, required review, and app bypass list. A prompt or workflow instruction is not technical enforcement; repository-level `Contents: write` is not a path-level sandbox.
6. Configure every provider outside the repository using that provider's supported connector or workflow. This repository cannot enable an external product's GitHub connection merely by adding a Markdown file.

## Acceptance checks for each station

Use a disposable test branch and an owner-approved test task. Do not test by attempting a forbidden change on `main` or by using real secrets.

| Check | Evidence to record |
|---|---|
| Read a named public file | Exact path/ref and whether read fully or partially |
| Confirm authenticated account or app identity | GitHub identity returned by the integration; do not infer from model name |
| Create a test branch | Branch name and actor shown by GitHub |
| Add or change one harmless test file | Diff and file path; confirm the station did not alter unrelated files |
| Commit and push the branch | Commit URL, author/committer identity, and branch URL |
| Open a draft PR to the default branch | PR URL, draft state, head/base, and actor |
| Confirm owner review remains required | Ruleset/review evidence; no merge or auto-merge |
| Revoke or expire test access | Revocation result and any test branch/PR cleanup decision |

A checklist claim, self-report, or successful read does not mark a write capability as verified. Record each result separately as `NOT_ASSESSED`, `CONFIGURED_UNVERIFIED`, `VERIFIED`, or `FAILED`, with evidence and date. Do not convert an unavailable result into a failure.

## Activation gates

Before declaring the group café ready:

- [ ] Verify the live café URL and exact deployed revision in a browser.
- [ ] Keep the station registry current without upgrading requested stations to connected or verified without evidence.
- [ ] Confirm the participant's declared product/provider and supported connection method before assigning any technical integration.
- [ ] Decide separately whether each station is a read-only visitor or an authorized coding contributor.
- [ ] For each coding contributor, complete owner-side app/credential setup and the acceptance checks above.
- [ ] Verify branch protections and review requirements in GitHub settings.
- [ ] Preserve human review and owner control over merge, publication, permissions, and deployment.

**Current readiness:** source preparation only. Live café deployment, station-specific access, write permissions, identity attribution, and end-to-end tests are not established by this document. The owner must review and approve any station-specific permission grant.
