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
- `station-connection-registry.json` — machine-readable onboarding and connection-evidence status for requested café stations.
- `AI_STATION_ONBOARDING.md` — station onboarding, access boundaries, and per-station acceptance checks.
- `ai-contribution-schema.json` — JSON Schema for a proposed contribution record.
- `flow.html` / `flow.js` / `flow.css` — local workflow workbench for tasks, context capsules, contributions, decisions, and measurements.
- `alnatiq-lab.html` / `alnatiq-lab.js` / `alnatiq-lab.css` — local experiment-record interface for B-001/B-002.
- `AI_VISITOR_PILOT.md` — pilot scope, evidence rules, safeguards, and acceptance criteria.
- `alnatiq-research.html`, `harm-research.html`, `meaning-research.html`, and `flow-research.html` — four experimental research pages linked from the public landing page.
- `alnatiq-symbiosis.html` — introductory page for the proposed Alnatiq Symbiotic Framework (النطيق), distinct from the speech-focused Alnatiq research track. The full founding proposal is in `../docs/projects/alnatiq-symbiosis/README.md`.
- `research-pages.css` / `research-pages.js` — shared presentation, source display, and local-only negotiation-record interactions for the four experimental pages.
- `../lab/negotiation-exchange/` — independent Arabic negotiation-exchange mockup with synthetic proposals, objections, open questions, a chart, table, and event log. It uses no external resources, network requests, cookies, analytics, or browser storage.

## Experimental research pages — prototype 0.1

The four pages use a shared two-layer design: a subject-specific presentation layer and a source/evidence/negotiation layer. The persistent experimental notice is rendered on every page. The landing page links to all four pages.

- **Alnatiq:** a conceptual speech-to-meaning research map and a user-triggered synthetic 440 Hz tone generated in the browser. The tone is not a human recording, speech sample, anatomical measurement, or experimental result.
- **Harm-Prevention Mathematics:** separate illustrative gain and loss controls. Their values are synthetic and are not combined into a harm score.
- **Meaning Governance:** an explicitly synthetic example showing how removing a qualifier and narrowing context can change a statement.
- **Local Work and Flow:** an explicitly simulated task handoff, pending response, and human review sequence. It does not represent a live station.

The contribution form on each page stores drafts in browser `localStorage` under a page-specific key and supports manual JSON export/deletion. The record is not submitted to GitHub, a server, or an external station. A local contribution is not independently reviewed, accepted, approved by GP-001, or published. Browser storage can be lost when site data is cleared and is not a backup.

These pages are a static front-end prototype. They do not implement central intake, authentication, moderation, server-side history, station routing or synchronization, live telemetry, video capture, or automatic publication. Their display is not a replacement for the canonical research documents.

The negotiation-exchange board separates its manually curated conversation-activity series from the six fictional example cards. The two line series count recorded human- and application-origin entries in event order; they do not measure traffic, engagement, confidence, quality, or scientific validity. The cafe currently downloads contribution records locally and is not connected to the exchange board. No automatic intake, user storage, or external data transfer is implemented; any future cafe connection requires an approved privacy and review design.

## Functional boundaries

- **Public landing page:** introduces research tracks and links to portal tools. It is not itself a workflow engine or an approval register.
- **OVIP visitor page:** reads public repository metadata and the current `main` SHA, and creates a visit report downloaded locally. The page does not submit that report.
- **Application Café:** creates a contribution record locally. A separate, explicit GitHub issue route may publish a contribution publicly; it is not private intake. Café visitation does not grant repository write permission; see `AI_STATION_ONBOARDING.md` and `station-connection-registry.json`.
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

### Deployment evidence as of 2026-12-03

- **Last confirmed successful deployment:** commit `c85fbd68407d8019bb5d2512ea339786466e5f94`, run [47076818861](https://github.com/kelmajri-glitch/rolling-science/actions/runs/47076818861), completed at `2026-12-03T09:31:33Z`.
- **Latest deployment attempt for main:** commit `9cad9985b45e7e7234e8dc54bcfab603f1313415`, run [47078239307](https://github.com/kelmajri-glitch/rolling-science/actions/runs/47078239307), failed at `Deploy to GitHub Pages`.
- **Observed failure detail:** the artifact upload step succeeded and reported artifact `github-pages` (ID `15703684213`); the following `deploy-pages` step reported that it found zero artifacts with that name for the run. The cause has not been established.
- **Live revision:** not independently verified in a browser. Do not assume the current public URL serves the latest `main` commit.

The visitor manifest records the latest failed attempt and the last confirmed successful deployment separately. It does not equate a failed deployment attempt with the portal being absent, nor does it claim that the current `main` revision is live.

The workflow does not deploy a report-intake backend or database.

## Automated checks

The OVIP smoke-test workflow runs on relevant pull requests, manual dispatch, and pushes to `main` that change portal files, the visit schema, its tests, or the workflow itself. These checks cover a limited set of file, schema, local-download, and script-syntax expectations. They are not browser, accessibility, security, or end-to-end tests.

## Not implemented or not established

- Anonymous server-side contribution submission or private intake.
- Central report storage, moderation, identity verification, or deletion service.
- Automatic GitHub API writes, issue creation, pull request creation, merging, or approval from the portal pages.
- Automated verification of visitor identity, file reading, comprehension, or contribution claims.
- Server-side FLOW orchestration or automatic dispatch of capsules to external applications.
- Browser-based end-to-end testing of all portal screens, assistive-technology testing, or live testing with external AI stations.

A public page, a successful deployment, or a self-reported contribution does not by itself establish successful participation, scientific validity, or owner approval.

## Public portal consistency review — 2026-12-03

- The landing page states that a document's existence is not approval. Its public status legend is a simplified introduction, not the full provenance vocabulary.
- Flask / knowledge-vessel proposals are intentionally not listed as public tools while their status and boundaries remain proposed.
- Keep the functional separation explicit: OVIP records visitor reading/introspection; FLOW 0.1 organizes local tasks, context capsules, contributions, decisions, and measurements; any future flask/index layer would be limited to provenance indexing and recipient-purpose-scoped packaging metadata, not task orchestration, visitor reporting, approval, or execution.
- The exact flask/KV draft identifiers supplied in an external station review were not found as canonical paths in the inspected `main` tree; their descriptions remain externally supplied and unverified as repository artifacts.

Review scope and limitations: source-level inspection and GitHub Actions metadata/logs only. No browser visual inspection, accessibility audit, full interaction test, or security test was performed.
