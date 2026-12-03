# HPM-INTENT-REPRESENTATION-001 — A First Evidence-Governed Mathematical Representation of Intent

**Date:** 2026-12-03  
**Status:** PROPOSED — exploratory research record; not approved, validated, or adopted  
**Authority:** GP-001 retains final authority over acceptance, revision, publication, and implementation.  
**Scope:** A first representational proposal for examining intention/intent in relation to action, output, harm, prevention, and responsibility. It is not a psychological diagnostic, legal test, or claim that inner mental states are directly measurable.

## 1. Research purpose

This record proposes a first mathematical representation of *intent* for discussion with the rigorous mathematical and scientific community.

The purpose is not to claim that intent is a newly invented mathematical object, nor to reduce human intention to a single number. The purpose is to make intent examinable without confusing:
- what an actor says they intended;
- what their conduct and decisions operationally indicate;
- what they knew or could reasonably foresee;
- what effects occurred;
- what evidence supports each statement;
- what remains unknown or contested.

The representation should help prevent two opposite errors:
1. treating a declared good intention as proof that no harm was caused;
2. treating a harmful outcome as proof, by itself, of a harmful inner intention.

Intent is relevant to some questions about action and responsibility, but it is neither necessary nor sufficient for the existence of harm.

## 2. Core distinction: intent is not the outcome

Keep at least four records separate:

- **Declared intent** — the goal or purpose an actor explicitly reports.
- **Operational orientation** — goals, priorities, choices, means, and trade-offs evidenced in conduct and decisions.
- **Knowledge/foreseeability** — what the actor knew, was informed of, or could reasonably have anticipated in the documented context.
- **Effects** — actual, reported, projected, avoided, or unknown consequences, including benefits and harms.

A harmful effect does not by itself establish a harmful intent. A declared benevolent intent does not erase a harmful effect. An intention to prevent harm can itself produce harm and must be evaluated in the harm ledger.

## 3. Candidate first representation

A first descriptive representation is a structured tuple, not a scalar score:

```text
I(a, t, c) = <D, O, K, F, B, C, U, E>
```

Where:
- **a** — actor or decision-making unit under examination; identity and agency status must be stated.
- **t** — relevant time or interval; intent may change over time.
- **c** — context and decision situation.
- **D** — declared purpose(s), recorded with source and date.
- **O** — operational orientation evidenced by actions, choices, priorities, and resource allocation.
- **K** — knowledge, warnings received, and foreseeable consequences supported by evidence.
- **F** — framing and selection: which question, outcomes, affected parties, and alternatives were included or excluded from the decision.
- **B** — beneficiary and burden orientation: who was expected to benefit, who was expected to bear costs, and how this was represented.
- **C** — constraints and feasible alternatives documented at the time.
- **U** — uncertainty, disagreement, missing evidence, and limits on inference.
- **E** — evidence map linking each component to records, sources, observations, and provenance.

This is a *record schema / descriptive scaffold*. The tuple is not yet a mathematical measure, validated scale, probability distribution, or universal model of a person's mind. Its components may be categorical, textual, temporal, relational, or quantitative depending on the study. Numeric encoding must not be imposed before operational definitions and measurement validity are established.

## 4. Four-layer intent record

For practical research, preserve the following four-layer record:

```text
P = (P_declared, P_operational, P_knowledge, P_evidence)
```

1. **P_declared:** stated purpose, including changes or contradictions across statements.
2. **P_operational:** observed decisions and conduct relevant to the stated purpose.
3. **P_knowledge:** evidence of knowledge, warnings, foreseeability, and available alternatives at the relevant time.
4. **P_evidence:** sources, provenance, confidence limits, counter-evidence, and unresolved questions.

Effects are recorded separately in the relevant benefit and harm ledgers; they must not be folded into the intent record as if outcome and intention were identical.

## 5. Candidate relational representation

Intent may be distributed across people, institutions, procedures, and technical systems. A single-actor vector may therefore be insufficient.

A later model may represent a decision as a time-indexed graph:
- nodes: actors, decision units, affected parties, goals, actions, means, constraints, and evidence;
- edges: authorization, influence, knowledge transfer, dependency, delegation, benefit, burden, and causal contribution;
- time: when each actor knew, decided, acted, changed course, or received a warning.

This graph is a candidate extension, not an adopted model. It must not attribute a unified inner intention to an organization or technical system without specifying the human and procedural mechanisms through which decisions were made.

## 6. Candidate axioms / safeguards for representation

These are proposed methodological constraints, not established mathematical axioms:

1. **No outcome-only inference:** do not infer inner intent from an outcome alone.
2. **No declaration-only exoneration:** a stated benevolent purpose does not cancel operational evidence or actual harm.
3. **No harm-intent equivalence:** harm can occur without an intention to cause it; intention to cause harm and actual harm are separate claims.
4. **Temporal indexing:** do not assume intent, knowledge, or available alternatives remained constant over time.
5. **Plurality:** allow multiple, conflicting, changing, delegated, or partially aligned purposes.
6. **Evidence locality:** every material claim about intent must identify its evidence and the limits of that evidence.
7. **Unknown is not zero:** missing evidence, inaccessible mental states, and unresolved disagreement must remain explicitly unknown.
8. **No scalar collapse:** do not combine components into one intent score unless a specific, validated purpose justifies the operation and its information loss is disclosed.
9. **Separate responsibility questions:** descriptive intent representation does not by itself decide moral, legal, institutional, or causal responsibility.
10. **Reflexive harm review:** collecting, inferring, publishing, or scoring intent can itself cause harm; those effects require a separate review.

## 7. Relationship to the two mathematical wings

This record is intended to serve both wings without subordinating either:

- **Output mathematics** may examine how declared and operational goals shape the production process, resource allocation, and achieved outputs.
- **Harm-Prevention Mathematics (HPM)** may examine whether harm was anticipated, ignored, prevented, shifted, amplified, repaired, or left unresolved.

Neither wing may use the intent record to erase the other:
- high output does not prove benevolent intent or absence of harm;
- evidence of preventive intent does not prove that prevention succeeded;
- harmful outcomes do not automatically prove malicious intent;
- uncertainty about intent does not suspend examination or treatment of observed harm.

## 8. First research questions

1. Can declared purpose and operational orientation be distinguished reliably in real decision records?
2. Which evidence types support claims about knowledge and foreseeability without pretending to read private mental states?
3. How should multiple actors' intentions be represented when authority, knowledge, and execution are distributed?
4. How can changes in intent be represented over time?
5. What information is lost when the tuple is compressed into a vector, category, or score?
6. Which fields are useful across domains, and which require domain-specific definitions?
7. How can the representation avoid becoming a tool for surveillance, coercion, unjust profiling, or post-hoc blame?
8. Can independent reviewers reproduce the same descriptive record from the same evidence while preserving legitimate disagreement?

## 9. Initial test protocol

Begin with fictional or fully synthetic cases. Do not begin by scoring identifiable people.

For each case:
1. Record the actor, decision interval, context, and action.
2. Extract declared purposes verbatim with source attribution.
3. List operational choices without interpreting them as inner mental states.
4. Record warnings, knowledge, and feasible alternatives with timestamps.
5. Record beneficiaries, burden-bearers, and affected parties.
6. Keep actual and projected effects in separate benefit/harm records.
7. Mark every inference, uncertainty, contradiction, and missing item.
8. Ask independent reviewers to produce records from the same case.
9. Compare disagreements and identify ambiguous definitions.
10. Record harms caused by the assessment itself.

Suggested synthetic contrasts:
- benevolent declared purpose with harmful operational effects;
- harmful outcome with no evidence of intent to cause harm;
- warning received before a decision, followed by continuation;
- multiple actors with different knowledge and authority;
- intent changing after new evidence becomes available;
- prevention measure that creates a separate burden or harm.

No test result should be described as validation until the protocol, sample, agreement measure, limitations, and independent replication are specified.

## 10. Boundaries and non-claims

This proposal does not:
- claim direct access to private mental states;
- diagnose personality, morality, sincerity, or dangerousness;
- infer intent from gender, language style, facial expression, identity, or group membership;
- equate intent with causation, effect, culpability, or legal liability;
- establish a universal numerical scale;
- authorize surveillance or collection of sensitive personal data;
- claim that the mathematical community has accepted this representation.

## 11. Status and next step

**Current status:** PROPOSED · NOT VALIDATED · NOT APPROVED.

The first deliverable is a clear, reproducible descriptive schema and synthetic-case test set. Formal mathematical structure, operational measurement, and any numeric representation must follow only if the descriptive model survives criticism.

The proposal should be submitted to mathematical, philosophical, psychological, social-scientific, and human-factors reviewers as an invitation to criticize definitions, identify prior art, and provide counterexamples—not as a claim of novelty or completed theory.

## 12. Short statement for scholarly review

> We propose an evidence-governed, time-indexed representation of intent that separates declared purpose, operational orientation, knowledge/foreseeability, framing, beneficiary/burden distribution, constraints, uncertainty, and evidence. The proposal deliberately avoids reducing intent to a scalar or claiming direct measurement of inner mental states. Its initial purpose is methodological: to distinguish intention from conduct and effects, and to support independent examination of how intent relates to output and harm. We invite review of prior art, conceptual validity, operational definitions, counterexamples, and risks of misuse.

## 13. Change and provenance note

This proposal was drafted from a human–AI research discussion on 2026-12-03. It is an assistant-prepared draft based on the user's research direction; it is not an independently authored or peer-reviewed mathematical result. The repository insertion records a proposal for review only. No external literature review, empirical validation, or independent mathematical review is claimed by this record.
