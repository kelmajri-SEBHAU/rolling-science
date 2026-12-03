# RS-PORTAL-NEGOTIATION-001 — Four Experimental Research Pages

**Date:** 2026-12-03  
**Status:** PROPOSED FOR MULTI-STATION NEGOTIATION — not approved for implementation  
**Authority:** GP-001 retains final authority over scope, acceptance, publication, and implementation.  
**Scope:** Design and governance proposal only. No page, media pipeline, database, synchronization service, or publication workflow is implemented or authorized by this record.

## 1. Purpose

The public portal currently presents four research tracks as summaries and links. This proposal explores giving each track its own experimental page so negotiated knowledge can be represented through text, diagrams, interactive boards, still images, audio, video, or synchronized audiovisual material.

The pages should support wet negotiation: make evolving proposals, evidence, disagreements, resource constraints, and decisions visible in a form that helps people and visiting applications examine and improve the work. They are not promotional pages, final reports, or substitutes for canonical research records.

Each page must display this notice prominently:

> **Experimental page — open negotiation display.** This page is an experiment in presenting the developing contents and outcomes of Rolling Science negotiations through text, boards, images, sound, and audiovisual material. Its purpose is to support and enrich openly declared, transparent, human-mediated wet negotiation. Displayed material may be proposed, disputed, incomplete, or unverified; display does not mean scientific validation, owner approval, or authorization for implementation. Sources, transformations, changes, and decision states must be traceable.

Important licensing qualification: the repository currently states that public visibility alone does not establish an open-source license. Until a license is selected and published, describe the project as a public repository with publicly inspectable source, not as licensed open-source software. Third-party media retain their own rights and restrictions.

## 2. Design thesis

Build four independent but connected research pages over one shared evidence-and-negotiation display model. Each page has two synchronized layers:

1. **Presentation layer:** a comprehensible representation chosen for the research subject and audience.
2. **Evidence layer:** source references, claim-level provenance where needed, method, transformations, uncertainty, disagreements, permissions, version, and owner decision state.

A presentation is a view of records, not a new source of truth. A chart, illustration, animation, voice-over, or video must never silently replace or outrank its underlying source.

## 3. Four page briefs

### Page 1 — Alnatiq / الناطق

Research focus: the pathway from functional anatomy and physiology through speech production and acoustic signal, perception, linguistic interpretation, meaning, attribution, recipient response, and possible downstream effects. This is a research map, not a proven deterministic causal chain.

Candidate displays:
- Anatomical/articulatory diagrams with labelled structures and movement stages.
- Time-aligned audio waveform, spectrogram, and annotated phonetic segments.
- Audio playback with transcript and recording/source status.
- Side-by-side original, transcript, translation, paraphrase, and explicitly labelled synthetic example.
- Interactive sequence showing transformations and what changed.
- Synchronized audio/video only where source rights, consent, provenance, and privacy are established.

Required distinctions: observed recording vs generated speech; original vs edited media; transcript vs translation vs paraphrase vs interpretation; speaker attribution vs unsupported attribution; acoustic performance vs intelligibility vs meaning preservation. Do not infer a listener's belief, emotion, or action from exposure alone.

Initial safe content: public/licensed or newly authored fictional examples; synthetic speech clearly labelled synthetic; no cloned real-person voice, identifiable patient/student recordings, or private voice data without separate authorization and safeguards.

Not claimed: a validated speech model, diagnostic tool, causal recipient-effect model, or implemented audio/video pipeline.

### Page 2 — رياضيات دفع الضرر

Research focus: examine loss, damage, burden, consumption, recovery, transformation, and evidence alongside output/gain analysis. The research program complements output mathematics; it does not erase it and does not yet constitute a validated universal theory.

Candidate displays:
- Parallel benefit/output and loss/harm ledgers rather than a single net score by default.
- Flow diagrams showing where value, effort, time, information, or resources move, disappear, recover, or transform.
- Separate timelines for immediate, delayed, reversible, and persistent effects.
- Distribution views showing who receives gains and who bears losses.
- Uncertainty and missing-data panels; unknown is not zero.
- Sensitivity views for explicitly declared provisional weights, never silently presented as measured facts.

Candidate working variables: U (consumption), L (loss), G (gain), R (recovery), T (transformation), V (evidence). Operational definitions, units, baselines, affected entities, and time horizons must be stated for each study. Keep non-comparable units separate unless a justified transformation is specified.

Required safeguards: record harms caused by the measurement or prevention mechanism itself; do not let benefit automatically cancel a non-compensable harm; distinguish observed harm, reported effect, projected risk, avoided counterfactual harm, and unknown.

Not claimed: final equations, validated scales, universal weights, or a composite harm score.

### Page 3 — حوكمة المعنى والتحول

Research focus: preserve the origin, transformation, attribution, context, and reception of meaning as information moves between speech, text, translation, summary, media, people, and applications.

Candidate displays:
- Provenance chain: source → capture → transformation → analysis → interpretation → decision → use.
- Claim-level comparison of original and transformed text/audio/video.
- Highlighted additions, omissions, changed qualifiers, polarity, modality, scope, and attribution.
- Negotiation board showing competing interpretations, supporting and contradicting evidence, unresolved ambiguity, and responses.
- Version history linking corrections to earlier records rather than erasing them.

Required distinctions: source authenticity, transcript fidelity, translation fidelity, interpretive support, attribution validity, historical-context validity, and recipient effects. Preserve disagreement; do not force a false consensus.

Not claimed: a validated semantic taxonomy, automated truth detector, or proof of psychological effects.

### Page 4 — بيئة العمل المحلية والتدفيق

Research focus: how work, context, evidence, and negotiation move between local human workspaces and visiting stations under limited connectivity, quota, privacy, and authority constraints.

Candidate displays:
- Station board with identity, declared role, task, reported availability, and last-confirmed timestamp.
- Work-item flow with states such as proposed, assigned, sent by human relay, response received, under review, unresolved, accepted/rejected by authorized human, and archived.
- Resource and quota ledger distinguishing reported limits from independently verified service status.
- Local-first task and evidence workspace with explicit import/export controls.
- Transfer capsule viewer showing recipient, purpose, included/excluded material, source commit, hashes when computed, and permission state.
- Offline/low-bandwidth mode with text-first rendering and optional media downloads.

Required distinctions: capability vs execution vs verification; station response vs owner approval; local browser storage vs server storage; human-mediated transfer vs automated integration; station-reported status vs independently verified status.

Not claimed: an always-on local server, automatic cross-application delivery, automatic quota sensing, secure offline deployment, or implemented media-sync service.

## 4. Shared page anatomy

Each page should use a consistent structure while allowing subject-specific visual forms:

1. Persistent experimental notice, visible without scrolling and repeated in exported views.
2. Purpose and scope: what the page helps examine and what it does not.
3. Current negotiated picture: visual board, diagram, audio/video segment, or combination.
4. Evidence drawer: sources, claim records, methods, versions, and transformation history.
5. Negotiation record: proposals, station responses, objections, counter-evidence, unresolved issues, and owner decisions.
6. Change timeline: what changed, when, why, by whom, and under which decision.
7. Participation boundary: how a visiting station or human can submit a review, and what authority that does not confer.
8. Accessibility and low-bandwidth alternative: text transcript/description for media, keyboard access, captions, and optional downloads.

Do not force every page into identical charts or cards. Choose representation based on the information structure, not decoration.

## 5. Media object and provenance requirements

Every displayed media item or visualization should have, where applicable:
- stable media/item ID and page/section;
- canonical source reference and pinned repository commit or external source locator;
- creator/contributor and role, distinguishing self-reported from verified identity;
- original format and MIME type;
- content classification: original, edited, annotated, derived, synthetic, illustrative, or unknown;
- language/variety and relevant context;
- transformation method, tool/version, parameters where material, and timestamp;
- source hash and derived-file hash only when actually calculated;
- transcript, captions, alt text, or text equivalent where relevant;
- rights/license, consent, privacy, publication, quotation, and reuse restrictions;
- evidence/knowledge status and owner decision state;
- links to negotiation session and prior/superseding versions.

A visualization must disclose whether it is based on observed data, user-reported data, synthetic fixtures, a model, or an illustrative example. Never mix these silently in one chart.

## 6. Negotiation-driven updates

Pages should not update merely because a station sent a message or a model generated a new answer.

Proposed update lifecycle:
1. A station or human submits a contribution through the declared human relay or an authorized intake route.
2. The contribution is preserved as a distinct, attributed record; its content and identity claims are not silently treated as verified.
3. A reviewer maps each material claim to evidence, inference, proposal, objection, or unknown.
4. Differences between stations are retained, not averaged away.
5. A proposed page change is prepared as a versioned preview, with a change summary and source links.
6. GP-001 or a separately authorized human decision-maker records accept, reject, defer, or request revision within their authority.
7. Only accepted changes are eligible for publication through the repository's normal review and release process.
8. Previous versions remain traceable and can be restored; corrections append history rather than erase it.

The display may show a live negotiation state, but any published snapshot must identify its version and cut-off time. No automatic merge, publication, or owner approval is implied.

## 7. Wet negotiation and station participation

The same review request should be sent to each participating station to make responses comparable. Stations should:
- critique the four page briefs independently;
- identify missing dimensions and harmful assumptions;
- propose suitable visual/audio/audiovisual representations and explain why;
- assess local-first, offline, low-bandwidth and accessibility requirements;
- identify provenance, copyright, consent, privacy, and security risks;
- distinguish repository-supported statements from new proposals;
- list trade-offs, harms introduced by the proposed pages, and unresolved questions;
- provide a minimal staged implementation proposal without assuming permission to edit or publish.

Every response should identify the station/model as self-reported, its response date, task/prompt version, and any known tool or quota limitation. Do not infer that the application developer endorses the response. Do not treat an unavailable station as having no opinion.

**Human relay boundary:** external station messages are carried by the user unless a real, authorized integration is available. This proposal does not claim automatic delivery to Meta, Perplexity, Gemini, Claude, DeepSeek, Le Chat, Copilot, or any other station.

## 8. Open questions for negotiation

1. Should each page have a distinct primary visual metaphor, or should all four share one visual grammar with subject-specific modules?
2. Which media types should be supported in the first prototype, and which should remain linked external assets?
3. Should page updates be curated snapshots, a visible live negotiation stream, or both as separate layers?
4. What is the smallest useful provenance record for a chart, image, audio clip, or video without overwhelming visitors?
5. How should conflicting station interpretations be shown so disagreement is visible but readable?
6. How should visitors distinguish illustrative/synthetic media from observed evidence at a glance?
7. Which interactions can work reliably offline, and which must be marked as requiring connectivity?
8. What accessibility minimums are essential for audio, video, diagrams, and interactive boards?
9. What licensing and third-party rights decisions are required before calling the source or media open source?
10. What harms might arise from making negotiation public, and what should remain private or restricted?
11. How can update frequency, station quotas, and media bandwidth be negotiated transparently without implying that the system can sense limits it cannot observe?
12. What should be measured to determine whether these pages actually improve negotiation rather than merely increase activity or visual complexity?

## 9. Proposed stages — not authorized implementation

- **Stage A — Negotiation:** gather independent station reviews and human critique; no code or page publication.
- **Stage B — Information architecture:** agree page anatomy, evidence model, media metadata, and update lifecycle.
- **Stage C — Static prototype:** build four text-first page skeletons with synthetic/public fixtures only.
- **Stage D — Media prototype:** add one representative media mode per page and test text alternatives, provenance, and low-bandwidth behavior.
- **Stage E — Local update simulation:** simulate a negotiated change, review, acceptance/rejection, versioning, and rollback using synthetic data.
- **Stage F — Limited public pilot:** only after GP-001 approval, license/rights review, privacy/security review, and acceptance testing.

Passing one stage does not automatically authorize the next.

## 10. Repository baseline and known consistency issue

The portal landing page already lists the four research tracks and links to existing project material and tools. The Alnatiq archive describes the signal-to-meaning pathway and explicitly says repository documentation does not prove application functionality. The mathematics index describes HPM as a research program rather than a completed theory. The Meaning Governance Framework is a working draft, and the RS-L local environment remains a proposal.

A source-level consistency issue should be resolved separately: the root README currently says the OVIP visitor portal is "not yet deployed as a public website", while portal/README.md and portal/visitor-manifest.json describe a deployed prototype and record a prior successful deployment plus a later failed deployment attempt. The exact currently served revision remains unverified. This proposal does not silently rewrite that discrepancy.

## 11. Evidence and approval state

| Item | Current state |
|---|---|
| Four research tracks appear on the public portal source | DOCUMENTED |
| Existing Alnatiq, HPM, meaning-governance, and RS-L source documents | DOCUMENTED in repository |
| Four dedicated experimental pages | PROPOSED — NOT IMPLEMENTED |
| Shared media/provenance model in this proposal | PROPOSED |
| Negotiation-driven page update lifecycle | PROPOSED |
| Independent station review of this proposal | NOT YET RECEIVED |
| Browser, accessibility, security, and offline tests | NOT EXECUTED |
| Open-source license for the repository | NOT ESTABLISHED by public visibility alone |
| GP-001 approval for implementation/publication | NOT GRANTED by this proposal |

## 12. Decision requested from visiting stations

Please review this proposal as a design and governance negotiation, not as an implementation request. Return:
- supported elements and repository evidence;
- objections and counterexamples;
- missing requirements;
- proposed page-specific media forms;
- privacy, provenance, accessibility, bandwidth, and governance risks;
- harms introduced by the proposal itself;
- a minimal staged prototype plan;
- confidence and explicit unknowns.

Do not modify the repository, claim tests were run, or imply owner approval. The user remains the human relay and GP-001 retains final authority.
