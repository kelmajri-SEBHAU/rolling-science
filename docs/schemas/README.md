# Meaning Claim Record — Data Dictionary v0.1

**Status:** Proposed schema and field guide. Not yet validated against real records or accepted as a production standard.

## Purpose

The record tracks the origin and transformation of one claim or meaning unit. It is deliberately separate from a media-file inventory: one recording can contain multiple claims with different evidence, transformations, attributions, and publication decisions.

Machine-readable draft: [meaning-claim-record-v0.1.schema.json](meaning-claim-record-v0.1.schema.json)

## Design rules

1. One record should represent one claim or meaning unit, not an entire conversation.
2. Preserve source references; do not paste private or identifiable source material into a public record.
3. Record transformations in chronological order. Every output should point to its input references.
4. Do not treat model confidence, voice similarity, visual realism, or fluency as evidence of authorship or endorsement.
5. Distinguish quotation, transcript, translation, paraphrase, summary, interpretation, inference, generated continuation, and fiction.
6. Record disagreement rather than silently selecting one interpretation.
7. Keep recipient effects separate from content analysis. Exposure alone does not prove belief, emotion, or behaviour.
8. Null means not supplied or not established; it must not be converted to zero, false, or a negative finding.
9. The human decision-maker and the scope of their authority must be identifiable before acceptance or publication.
10. Public records should minimize personal data and follow consent, rights, and retention requirements.

## Core groups

| Group | Function |
|---|---|
| `claim` | The exact claim, language, type, time range, and ambiguity |
| `attribution` | Who the claim is attributed to and whether the attribution is supported |
| `provenance` | Source inventory and source inspection status |
| `transformations` | Human and application operations that changed the material |
| `evidence_assessment` | Supporting and contradicting evidence, reviewer type, and uncertainty |
| `harm_review` | Candidate meaning-level loss and harm observations |
| `negotiation` | Proposals, objections, corrections, and unresolved disagreements |
| `decision` | Human decision, authority, publication label, and disclosures |
| `harm_math_link` | Optional connection to U/L/G/R/T/V with units and method |

## Important status distinctions

- `reported_not_inspected` is not equivalent to `inspected`.
- `application_assisted_review` is not independent human review.
- `accepted_with_limits` must carry the limits and required disclosures.
- `causal_effect_not_established` means recipient effects may have been observed or reported, but causality has not been established.
- `public_domain_claimed_not_verified` is a rights-status warning, not a permission grant.

## Hypothetical example

The companion file [example-claim-record.json](examples/example-claim-record.json) contains a fictional, source-free record. It tests the structure only and must not be treated as a real statement, real attribution, or evidence of an actual recipient effect.

## Validation gates before real use

- Validate the JSON against the schema with a standards-compliant JSON Schema 2020-12 validator.
- Test whether one claim can link to multiple source segments and transformation outputs without ambiguity.
- Review language tags and local-variety identifiers with relevant language communities and specialists.
- Define access control, redaction, retention, and correction rules for identifiable voice and historical records.
- Confirm whether the schema captures disputes and multi-party authority without forcing false consensus.
- Run sample records through an independent human review before implementation.

## Open questions

- Should the schema support multiple competing interpretations as first-class claim variants?
- Should evidence references use repository-local IDs, resolvable URIs, or both?
- How should oral traditions and community-held knowledge be represented when no single archival source exists?
- What governance is required when a community disputes an outsider's attribution or transcription?
- Which fields must remain private, and which can safely be published?
- How should the record represent the difference between a person's words, a person's intent, and an audience's interpretation?

