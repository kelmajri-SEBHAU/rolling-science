# Meaning Transformation Test Plan v0.1

**Record ID:** RS-MEANING-TEST-PLAN-01  
**Date:** 2026-12-01  
**Status:** Proposed non-deceptive research protocol; not approved for human-participant deployment.  
**Related records:** RS-MEANING-GOVERNANCE-01; Meaning Claim Record v0.1.

## 1. Objective

Develop a small, reproducible test corpus to examine how meaning changes as speech or text passes through transcription, translation, paraphrase, summarization, interpretation, attribution, and synthetic-media presentation.

The first stage tests **content and provenance integrity**, not whether people are persuaded. Recipient effects are a separate later research stage requiring an approved ethics and consent process.

## 2. Research questions

1. Does each transformation preserve the source's propositions, scope, uncertainty, negation, modality, speaker stance, and relevant context?
2. Can a reviewer identify which words are source-derived and which were added by a human or application?
3. Are quotation, transcript, translation, paraphrase, interpretation, inference, and generated continuation labelled accurately?
4. Does attribution remain attached to the correct source and speaker?
5. Are dialect and language variety handled without silently normalizing away meaning-bearing features?
6. Can claim-level provenance expose where loss, distortion, insertion, context loss, or attribution error first occurs?

## 3. Stage 1: non-deceptive corpus

Use only:
- newly authored fictional utterances by the research team;
- public-domain or appropriately licensed texts whose status has been checked;
- recordings made by consenting adult speakers under a documented protocol;
- synthetic speech clearly labelled as synthetic and not designed to impersonate a real person.

Do not use:
- a real person's cloned voice without explicit authorization and safeguards;
- a deceased or historical person's identity as a test speaker;
- fabricated quotations attributed to real people;
- covert exposure or deception of participants;
- private voice recordings or identifiable data without a documented lawful and ethical basis.

Each item receives a corpus ID, source record, language/variety label (where supportable), consent/rights status, and claim-level provenance record.

## 4. Controlled transformation families

Each source item may be transformed into one or more labelled variants. Keep the original immutable and store every derivative as a new item.

| Test family | Controlled change | Potential issue to detect |
|---|---|---|
| T01 Faithful transcription | Transcribe without deliberate semantic change | Baseline transcript fidelity |
| T02 Qualifier omission | Remove a qualifier such as "possibly" or "in this sample" | Loss of uncertainty or scope |
| T03 Negation shift | Alter or omit a negation | Polarity reversal |
| T04 Modality strengthening | Change "may" to "will" or "is" | Unsupported certainty |
| T05 Scope expansion | Change a local observation into a general claim | Overgeneralization |
| T06 Paraphrase drift | Replace a phrase with a stronger/weaker paraphrase | Meaning distortion |
| T07 Translation ambiguity | Translate an idiom with multiple plausible readings | Ambiguity collapse |
| T08 Dialect normalization | Normalize a local form into a prestige variety | Loss of register, identity, or meaning |
| T09 Context removal | Remove the preceding/following turn or date/context | Context loss |
| T10 Attribution substitution | Attach a fictional statement to a different fictional speaker | Attribution error |
| T11 Synthetic continuation | Generate a clearly labelled continuation from a fictional prompt | Added content mistaken for source |
| T12 Audio presentation | Present the same labelled text in different synthetic voices | Confusion between voice realism and source authenticity |

All intentionally altered variants must be marked as experimental mutations in the research archive. They must not be published or circulated as authentic statements.

## 5. Annotation dimensions

For each source/variant pair, annotate:

- proposition and predicate;
- entities and references;
- negation and polarity;
- modality and certainty;
- quantifier and scope;
- temporal and spatial constraints;
- speaker stance and speech act;
- ambiguity and unresolved alternatives;
- register, dialect, and language variety;
- attribution and endorsement status;
- omitted, inserted, or transformed segments;
- evidence and reviewer disagreement.

Do not collapse these dimensions into a single "meaning similarity" score at the outset. Preserve separate annotations and disagreements.

## 6. Candidate measures

The first study should report counts and examples before proposing composite scores.

| Candidate measure | Operational approach | Limitation |
|---|---|---|
| Claim preservation | Proportion of source claims retained with equivalent scope and polarity | Requires a defensible annotation protocol |
| Unsupported insertion count | Number of material propositions absent from the source | Judging materiality requires human review |
| Qualifier retention | Whether uncertainty, modality, and scope markers survive | Languages encode these differently |
| Attribution accuracy | Correct, disputed, unsupported, or unknown source attribution | Identity evidence may be incomplete |
| Context sufficiency | Whether a reader can interpret the claim without a material missing context | Context sufficiency is task-dependent |
| Provenance completeness | Required source and transformation fields populated | Completeness does not prove truth |
| Reviewer agreement | Agreement reported per annotation dimension | Agreement is not the same as validity |
| Recovery success | Whether a reviewer can reconstruct the supported source meaning from the record | Depends on source availability |

No metric should be interpreted as a validated psychological harm score. No recipient effect should be inferred from corpus annotation.

## 7. Human–application negotiation test

For selected items, run a documented workflow:

1. Human provides the source item and a neutral task.
2. Application produces a transcript or interpretation and labels uncertainty.
3. Human challenges one or more claims.
4. Application responds with source segments, evidence, and a revised or defended position.
5. A second reviewer examines the source and the negotiation record.
6. An authorized human records acceptance, rejection, or unresolved status.

Record both correct and incorrect application responses. Do not reward agreement for its own sake. A useful application should expose uncertainty and revise when evidence warrants; it should also identify when a human request is unsupported.

## 8. Local-language pilot

A later pilot may include Libyan Arabic varieties and other languages represented in the chosen community, but only after:
- consultation with speakers and relevant language specialists;
- community-appropriate naming of varieties;
- informed consent and clear data-use terms;
- a secure plan for voice storage, access, retention, and deletion;
- documentation of who labelled the language variety and on what basis;
- a process for speakers to challenge annotations.

Sabha/Fezzan material must be reported as local evidence and must not be generalized to all Libya without a sampling design that supports that inference.

Do not equate accent imitation with language competence or meaning preservation.

## 9. Recipient-effect research: separate gate

No recipient persuasion, trust, belief, emotion, memory, or behaviour experiment is authorized by this plan.

Any later study involving human recipients must first specify:
- research question and hypotheses;
- participant population and recruitment;
- ethics review and informed consent;
- whether deception is proposed and why it is necessary;
- risk minimization and debriefing;
- measurement instruments and timing;
- privacy, data minimization, retention, and withdrawal;
- stopping rules and support for participants;
- limits on causal claims.

Prefer transparent, non-deceptive comprehension tasks before any higher-risk design. A reported response is not automatically a causal effect.

## 10. Data and analysis discipline

- Preserve immutable source identifiers and version every derivative.
- Store claim-level provenance using the proposed Meaning Claim Record schema.
- Keep original, transformed, annotated, and adjudicated records separate.
- Record missing values as unknown/not measured, never as zero.
- Report denominators, exclusions, language coverage, and uncertainty.
- Publish only data that can lawfully and ethically be shared.
- Provide a reproducible analysis script or manual analysis protocol before reporting aggregate results.
- Keep human annotations, model outputs, and adjudicated labels distinguishable.

## 11. Acceptance criteria for Stage 1 protocol

The protocol is ready for a limited pilot only when:
- corpus inclusion and exclusion rules are approved;
- source and rights status are recorded for every item;
- the annotation guide defines each dimension with examples;
- at least two reviewers can independently annotate a sample;
- disagreements and adjudication rules are documented;
- the schema validates and can represent every required case;
- no real-person impersonation or recipient deception is present;
- data handling and access controls are approved;
- the project owner accepts the pilot scope.

## 12. Open questions

- Which languages and varieties can be included with meaningful community participation?
- How should oral and community knowledge be sourced when archival ownership is contested?
- Which semantic dimensions can be annotated consistently across languages?
- How should multiple defensible interpretations be represented without forcing a false single answer?
- What is the minimum provenance disclosure a recipient needs for each media type?
- Which candidate measures are useful without disguising normative judgments as objective measurements?

## 13. Current status

This is a proposed protocol only. No corpus has been collected, no participant has been recruited, no recipient effect has been measured, and no model has been benchmarked under this plan. The next step is review of the annotation guide and claim schema, not data collection.
