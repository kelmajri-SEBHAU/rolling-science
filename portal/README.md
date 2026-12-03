# Rolling Science Public Portal — OVIP 0.1

**Status:** Deployed prototype; individual capabilities remain bounded and are not thereby scientifically approved.  
**Purpose:** Public platform navigation, visitor introspection records generated locally, and an AI application café pilot.

## Portal contents

- `index.html` — public Rolling Science platform landing page.
- `platform.css` — responsive styles for the platform landing page.
- `visitor.html` — OVIP visitor introspection form and repository snapshot display.
- `styles.css` — responsive styles for visitor and café pages.
- `app.js` — GitHub snapshot lookup and local JSON visit-record generation.
- `visitor-manifest.json` — OVIP capability, deployment, and data-handling declaration.
- `cafe.html` / `cafe.js` — AI application café, visit mission, and local contribution JSON generation.
- `ai-visitor-manifest.json` — machine-readable AI café entry point, roles, capabilities, and permission boundaries.
- `ai-contribution-schema.json` — JSON Schema for a proposed contribution record.
- `flow.html` / `flow.js` / `flow.css` — local workflow workbench for tasks, context capsules, contributions, decisions, and measurements.
- `alnatiq-lab.html` / `alnatiq-lab.js` / `alnatiq-lab.css` — local experiment-record interface for B-001/B-002.
- `AI_VISITOR_PILOT.md` — pilot scope, evidence rules, safeguards, and acceptance criteria.

## Functional boundaries

- **Public landing page:** introduces research tracks and links to portal tools. It is not itself a workflow engine or an approval register.
- **OVIP visitor page:** reads public repository metadata and the current `main` SHA, and creates a visit report downloaded locally. The page does not submit that report.
- **Application Café:** creates a contribution record locally. A separate, explicit GitHub issue route may publish a contribution publicly; it is not private intake.
- **FLOW 0.1:** stores workflow records in browser `localStorage` on the current device. It creates task-context capsules for human-mediated transfer; it does not provide server-side orchestration or automatic cross-application delivery.
- **Alnatiq Lab:** stores experiment records in browser `localStorage` on the current device. It does not transmit records to GitHub or another server.

Local browser storage is therefore used by FLOW and Alnatiq Lab. It is not used by the OVIP visitor-report or café-contribution forms as described in their current scripts.

## Privacy and authority boundaries

- No repository credentials, personal access tokens, or secrets are embedded in client-side code.
- The OVIP and café forms generate downloadable records locally; they do not automatically submit those records to a server.
- FLOW and Alnatiq Lab use browser-local storage. Data remains in that browser profile unless the user exports or otherwise shares it; clearing browser data may remove it.
- The browser may contact GitHub API for public repository metadata. GitHub's own service terms and logs apply to that request.
- A downloaded record is not submitted, verified, accepted, or published.
- A public issue is an incoming contribution, not an approved scientific finding or permission to modify the repository.
- Reading the public repository does not grant write access, workflow execution, pull request merge, or approval authority.
- Do not enter passwords, access tokens, private conversations, identifiable patient/student data, or private recordings.

## Deployment

The workflow `.github/workflows/deploy-ovip-portal.yml` publishes only the contents of `portal/`. It supports:
- `workflow_dispatch` for a manually initiated deployment; and
- a `push` to `main` when files under `portal/**` or the deployment workflow itself change.

A successful deployment workflow run confirms that GitHub Actions completed its Pages deployment job. It does not by itself constitute a browser-based visual, accessibility, security, or end-to-end test.

**Last observed successful deployment:** commit `c85fbd68407d8019bb5d2512ea339786466e5f94`, workflow run [47076818861](https://github.com/kelmajri-glitch/rolling-science/actions/runs/47076818861), completed 2026-12-03T09:31:33Z.

The workflow does not deploy a report-intake backend or database.

## Not implemented or not established

- Anonymous server-side contribution submission or private intake.
- Central report storage, moderation, identity verification, or deletion service.
- Automatic GitHub API writes, issue creation, pull request creation, merging, or approval from the portal pages.
- Automated verification of visitor identity, file reading, comprehension, or contribution claims.
- Server-side FLOW orchestration or automatic dispatch of capsules to external applications.
- Browser-based end-to-end testing of all portal screens, assistive-technology testing, or live testing with external AI stations.

A public page, a successful deployment, or a self-reported contribution does not by itself establish successful participation, scientific validity, or owner approval.

## Public portal consistency review — 2026-12-03

A static source review compared the public landing page with the user-supplied external station review and the proposed flask / knowledge-vessel direction.

- The landing page already states that a document's existence is not approval. The public status legend is a simplified introduction, not the full provenance vocabulary.
- The flask / knowledge-vessel proposals are intentionally not listed as public tools while their status and boundaries remain proposed.
- Keep the functional separation explicit: OVIP records visitor reading/introspection; FLOW 0.1 organizes local tasks, context capsules, contributions, decisions, and measurements; any future flask/index layer would be limited to provenance indexing and recipient-purpose-scoped packaging metadata, not task orchestration, visitor reporting, approval, or execution.
- The named flask/KV draft identifiers in the external review were not found as canonical paths in the inspected `main` tree; their descriptions remain externally supplied and unverified as repository artifacts.
- The public landing page now clarifies that visible presence does not establish completion, testing, or approval, and that transfer does not transfer approval.

Review scope and limitations: source-level inspection and GitHub Actions deployment metadata only. No browser visual inspection, accessibility audit, full interaction test, or security test was performed. See the PR description for the evidence basis and outstanding checks.
