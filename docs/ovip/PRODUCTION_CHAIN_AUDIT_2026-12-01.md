# OVIP Production-Chain Audit — 2026-12-01

**Audit ID:** RS-OVIP-PRODUCTION-AUDIT-01  
**Repository snapshot:** `main` at `0aceb835cae88db5bfce98faa44d898da11ec861`  
**Audit branch:** `audit/ovip-production-chain-2026-12-01`  
**Status:** Repository/documentation audit draft; not owner-approved specification; not a runtime UX audit.  
**Scope:** OVIP visitor portal, AI application café, Flow Workbench, their schemas, tests, deployment workflow, and the production-chain requirements discussed on 2026-12-01.

## 1. Executive result

The repository contains three related but distinct surfaces:

1. **Visitor portal** — public reading navigation and local visitor-report generation.
2. **AI application café** — a guided public visit and local contribution-record generator, with an optional public GitHub issue route.
3. **Flow Workbench** — a local-first workflow tool for creating task capsules, receiving contributions, recording decisions, keeping benefit and harm-reduction notes separately, and exporting/importing a workflow.

These are useful prototypes, not a complete OVIP production system. The repository does not establish automated station routing, provider execution, independent review enforcement, a central intake service, verified identity, or publication approval automation.

The current workbench is a manually mediated coordination tool. It does not execute the full production chain automatically.

## 2. Evidence and inspection method

Inspected repository files through the connected GitHub repository access:

- `README.md`, `AGENTS.md`, `CONTEXT_STATE.md`, `ARCHIVE_INDEX.md`
- `portal/README.md`, `portal/index.html`, `portal/app.js`, `portal/visitor-manifest.json`
- `portal/cafe.html`, `portal/cafe.js`, `portal/ai-visitor-manifest.json`, `portal/ai-contribution-schema.json`, `portal/AI_VISITOR_PILOT.md`
- `portal/flow.html`, `portal/flow.js`, `portal/flow.css`
- `docs/ovip/FLOW_WORKBENCH_v0.1.md`
- `access/ovip/README.md`, `PROTOCOL.md`, `INTROSPECTION_PROTOCOL.md`, `PRIVACY_AND_REVIEW.md`, and `VISIT_RECORD_SCHEMA.json`
- `tests/test_visitor_portal.py` and `.github/workflows/test-visitor-portal.yml`
- `.github/workflows/deploy-ovip-portal.yml` and the Alnatiq validation workflow
- `governance/records/DECISIONS.md`

The current `main` commit was confirmed as `0aceb835cae88db5bfce98faa44d898da11ec861`. Repository permissions reported read/write access for the connected account. No files on `main` were changed by this audit.

**Evidence limits:** This inspection read source and workflow records. It did not control a browser, capture current UI screenshots, run the portal locally, exercise forms in a browser, verify GitHub Pages settings, or confirm that the public Pages URLs are currently reachable. Therefore this is not a screenshot-based UX/accessibility audit or a live deployment acceptance test.

## 3. Verified capabilities in source

### 3.1 Visitor portal

- Arabic RTL landing page and public repository reading links.
- Attempts to retrieve public repository metadata and the `main` branch SHA.
- Allows visitors to declare which files they read and their access outcome.
- Generates and downloads a local JSON visit record.
- Explicitly distinguishes self-report from independent verification.
- Does not submit the generated record to a server.

### 3.2 AI application café

- Provides a machine-readable visitor manifest and a copyable visit task.
- Records declared participant/model information, access route, files read, actions, observations, inferences, objections, proposals, tests, evidence references, and limitations.
- Generates a local contribution JSON record.
- Offers a separate public GitHub issue route; the issue is public and requires a GitHub account.
- Does not automatically write to the repository or approve a contribution.

### 3.3 Flow Workbench

- Creates local workflow records and stable-looking Flow/Task/Capsule identifiers.
- Generates station-specific task capsules with context, task instructions, inputs, acceptance criteria, boundaries, and return format.
- Supports manual copy/download of capsules and manual pasting of station responses.
- Records contribution kind, evidence class, reference, limitations, and receipt time.
- Records decision text, a selected status, and a named decision owner field.
- Keeps benefit/output notes and harm-reduction/new-harm notes in separate fields.
- Saves to browser `localStorage`; supports JSON export/import and a resume brief.

These source-level capabilities do not prove successful operation in every browser or device.

## 4. Production-chain gap analysis

| Production requirement | Current evidence in repository | Audit status |
|---|---|---|
| Idea/project intake | Flow form creates a workflow with title, environment, problem, goal, constraints | PARTIAL |
| Unique project/task identity | IDs are generated in browser code | IMPLEMENTED IN SOURCE; uniqueness/security not independently tested |
| Task decomposition and acceptance criteria | Task form and capsule include instructions, inputs, acceptance criteria | PARTIAL |
| Capability + availability routing | Station names are selected from a fixed list; no live capability/quota state is consulted | MISSING |
| Dispatch to station | Capsule is copied/downloaded for manual human-mediated delivery | MANUAL ONLY |
| Station receipt acknowledgement | User can mark a task as received; no external receipt handshake | MANUAL / SELF-REPORTED |
| Running/completed states | Workbench has limited `ready` and `received` task states | INCOMPLETE |
| Independent review gate | No enforced separate reviewer identity/role or review lifecycle in the workbench | MISSING |
| Human acceptance gate | Decision records are available, but the UI does not enforce an authorized owner-only transition | PARTIAL |
| Provenance and evidence | Contribution has evidence class, reference, limitations; no comprehensive event-level provenance | PARTIAL |
| Immutable event/audit log | Records are edited in local state; no append-only event history or tamper-evident chain | MISSING |
| Conflicting contributions | Contributions can be appended, but structured conflict comparison/resolution is not implemented | PARTIAL |
| Separate benefit and harm tracks | Separate text fields exist | PARTIAL |
| U/L/G/R/T/V and harm dimensions | Not represented as a structured measurement model in the workbench | MISSING |
| Interactive information withholding | Not explicitly represented as an independent harm event/dimension | MISSING |
| Mathematical scaffolding register | No dedicated register in the workbench | MISSING |
| Export/import and resumption | JSON export/import and resume brief exist | IMPLEMENTED IN SOURCE; validation and round-trip not proven here |
| Privacy and retention | Local-first prototype warns about sensitive data; no encryption at rest or central retention service | PARTIAL |
| Arabic voice/audio quality evaluation | No voice/audio capture, Arabic speech assessment, or phonetic/acoustic test workflow in OVIP pages | MISSING |
| Deployment and external availability | Deployment workflow runs reported success; Pages configuration and current public reachability not verified | UNVERIFIED |

## 5. Defects, inconsistencies, and design risks

### 5.1 Documentation drift about deployment

- Root `README.md` describes the visitor portal as not yet deployed.
- `portal/README.md` says the deployment workflow is intentionally triggered only by `workflow_dispatch`.
- The actual workflow `.github/workflows/deploy-ovip-portal.yml` has both `workflow_dispatch` and a `push` trigger for changes to `portal/**` or the workflow file.
- GitHub Actions records include successful deployment workflow runs on 2026-11-27.

**Interpretation:** the documentation is stale or imprecise. A successful workflow run is evidence that the workflow reported success; it does not, by itself, establish current public reachability or the current Pages configuration.

### 5.2 Workflow state is too shallow

The current workbench does not implement the previously discussed lifecycle:

`PROPOSED → SCHEDULED → DISPATCHED → ACCEPTED_BY_STATION → RUNNING → COMPLETED → INDEPENDENT_REVIEW → HUMAN_ACCEPTANCE → PUBLISHED`.

It should not simulate this lifecycle with labels alone. Each transition needs an actor, timestamp, evidence/reference, prior state, new state, and reason. Failed, blocked, deferred, rerouted, partially completed, and awaiting-human-decision states must be representable.

### 5.3 Manual receipt is not verified receipt

A button labelled as a received result changes a task to `received`; it does not prove that a named external station received or completed the task. The interface and data model must distinguish:
- prepared;
- copied/exported;
- user reports dispatch;
- recipient acknowledges receipt;
- response actually received;
- response independently inspected.

### 5.4 Imported workflow validation is shallow

The current import path checks a small number of structural fields and fills some defaults. The documented workbench specification also states that there is no schema validator or automated test suite for the first UI slice. Imported data must be treated as untrusted input and validated against a versioned schema before being accepted into active state.

### 5.5 No event-level change history

The workbench stores current task/contribution/decision objects and timestamps, but does not preserve every change as a separate event. This limits reconstruction of who changed a task, when, why, and what prior state was replaced.

### 5.6 Harm-prevention measurement is under-specified in the UI

The two-track principle is visible, but the current four free-text measurement fields do not operationalize:
- consumption (U);
- loss (L);
- gain (G);
- recovery (R);
- transformation (T);
- evidence (V);
- loss types (time, resources, information, consistency);
- affected parties, time horizon, reversibility, uncertainty, and transferred harm.

The UI must not force a single composite score. These should be separate fields or linked event records with units, source, method, and confidence where measurable.

### 5.7 Arabic voice-quality gap

The project owner reports that the assistant's Arabic voice performance remains substantially underdeveloped. This is a user-reported quality concern, not a measured benchmark result.

Treat Arabic voice quality as a separate evaluation domain from written Arabic. A proposed test suite should distinguish at least:
- pronunciation/articulation and letter contrasts;
- intelligibility;
- vowel/consonant realization and phonetic accuracy;
- prosody, rhythm, stress, and intonation;
- Modern Standard Arabic register and consistency;
- speech rate, pauses, and naturalness;
- listening comprehension and response relevance;
- robustness across playback devices and acoustic conditions.

For the Alnatiq research track, anatomical and acoustic claims must remain separate from subjective ratings. Do not claim clinical validity or general Arabic performance from a small informal sample. OVIP currently has no voice/audio test module.

## 6. Required OVIP production capabilities — proposed audit baseline

The next specification should include the following independently testable capabilities:

1. **Intake and project registry:** project, visitor/participant, environment, purpose, scope, constraints, permissions, and unique IDs.
2. **Requirements registry:** each requirement has an ID, rationale, priority, owner, status, acceptance criteria, dependencies, and evidence.
3. **Capability and availability registry:** station capabilities (declared/tested), environment, availability snapshot, quota observations, last successful test, and confidence/source.
4. **Task lifecycle engine:** explicit states and guarded transitions; no inference of dispatch or completion from scheduling.
5. **Human-mediated and automated handoff distinction:** separate manual copy/export from verified external delivery or tool-mediated dispatch.
6. **Contribution intake:** link each response to task, station declaration, source snapshot, timestamp, input package, evidence, limitations, and version.
7. **Independent review:** reviewer separation, conflict declaration, review outcome, objections, and re-review.
8. **Human decision gate:** owner/authorized actor, scope, decision, date, reason, and conditions.
9. **Event and provenance log:** append-only event records, version links, before/after state, actor/source, and evidence reference.
10. **Evidence and uncertainty registry:** claim-level evidence classes, contradictions, missingness, unavailable sources, and uncertainty.
11. **Harm-prevention records:** U/L/G/R/T/V plus loss dimensions and transferred/created harm; no forced scalarization.
12. **Interactive information-withholding record:** explicitly capture when essential available information is withheld pending unnecessary user effort or interaction.
13. **Mathematical scaffolding register:** borrowed mathematical constructs, source domain, target use, assumptions, known mismatch, validation state, and retirement/revision criteria.
14. **Privacy and rights:** data minimization, granular consent, retention, withdrawal/deletion, access roles, redaction, and publication permission.
15. **Export/import/recovery:** versioned schema, integrity checks, migration, backup, and reproducible resume package.
16. **Accessibility and Arabic language support:** RTL correctness, keyboard and screen-reader access, plain Arabic labels, and tested error messages.
17. **Arabic voice evaluation:** separate benchmark and test-record module when voice-enabled services are in scope; no ungrounded claims of voice competence.
18. **Release and deployment evidence:** workflow run, artifact, deployment environment, public URL check, version/commit, rollback plan, and owner release decision.

## 7. Prioritized implementation sequence

**P0 — Integrity before convenience**
- Correct deployment documentation and make deployment status unambiguous.
- Define the requirement registry and task state-transition model.
- Add structured station capability/availability/quota snapshots.
- Add append-only event history and provenance links.
- Enforce separate independent review and human acceptance.

**P1 — Reproducibility and harm prevention**
- Add versioned workflow schema and strict import validation.
- Add structured U/L/G/R/T/V and loss-vector records.
- Add interactive information-withholding events.
- Add the mathematical scaffolding register.
- Test export/import round trips and recovery.

**P2 — Experience and specialized evaluation**
- Conduct browser-based UX/accessibility audit with screenshots.
- Add Arabic voice-quality evaluation as a separately governed test domain if the product scope includes voice-enabled AI.
- Test mobile, low-bandwidth, offline/local-first, and interrupted-work scenarios.

## 8. Test evidence available and unavailable

**Available in repository records:**
- OVIP visitor smoke-test workflow has reported successful runs on 2026-11-27.
- OVIP deployment workflow has reported successful runs on 2026-11-27.
- The smoke-test workflow checks Python smoke tests and JavaScript syntax; it is not a browser end-to-end test.
- The workbench document itself describes a manual acceptance test for create → task → manual handoff → contribution → decision → measures → export → fresh profile/import.

**Not established by this audit:**
- successful execution of that manual acceptance test;
- current public GitHub Pages reachability;
- current GitHub Pages settings;
- visual and accessibility behaviour in a real browser;
- task handoff to an external AI provider;
- independent review enforcement;
- end-to-end event reconstruction;
- audio/voice quality measurements.

## 9. Owner decisions still required

This audit does not silently decide:
- whether OVIP remains fully local-first or later adds a protected intake service;
- whether central storage is permitted and who controls it;
- retention and deletion periods;
- whether anonymous report intake is in scope;
- which human roles can review or accept;
- whether automated provider integrations are desired and authorized;
- which Arabic voice providers and test conditions belong in a formal benchmark.

## 10. Change and approval status

This audit is a documentation artifact on a separate branch. It does not authorize changes to the deployed portal, create a backend, add analytics, transmit visitor data, enable provider integrations, or begin Alnatiq application implementation.

**Owner review is required** before converting proposed requirements into an approved specification or changing runtime behaviour.

---
