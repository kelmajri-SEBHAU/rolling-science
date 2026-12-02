# Governance Changelog

## 2026-12-02 — Harm-Prevention Mathematics research package (proposed)

**Change:** Added a first structured research package to the mathematical research area.

**Files:**
- `docs/mathematics/HARM_PREVENTION_MATHEMATICS_RESEARCH_PROGRAM_v0.1.md`
- `docs/mathematics/HPM_INDICATOR_BOUNDARIES_v0.1.md`
- `docs/mathematics/LOSS_EVENT_RECORD_GUIDE_v0.1.md`
- `docs/schemas/loss-event-record-v0.1.schema.json`
- `docs/examples/LOSS_EVENT_RECORD_SYNTHETIC_001.json`
- Updated `docs/mathematics/README.md` to index the package.

**Research boundaries preserved:**
- رياضيات دفع الضرر complements rather than replaces output/gain mathematics.
- Production is not halted by default; the target is production that ignores or fails to examine harm.
- U/L/G/R/T/V remain separate record dimensions; no unsupported total score is calculated.
- Unknown, unavailable, and unmeasured values are not converted to zero.
- Qualitative harm descriptions are not assigned invented weights or scales.
- The provisional expression `H = P × S × (1 − E)` is restricted to a candidate detection-gap question; E is not a containment or repair measure.
- No numeric P, S, or λ values are assigned without operational definitions and data.
- `H_merge` and `H_delay` remain separate and undefined pending further work.
- Detection, containment, and repair are recorded as distinct stages.
- Identity or authorship is not inferred from style alone.

**Validation and status:**
- The example is explicitly synthetic and not evidence about a real project.
- The schema and example require independent validator testing before acceptance.
- No mathematical theory, validated metric, causal result, production standard, or owner-approved final specification is claimed.
- This entry records a proposed research contribution on a draft branch; it does not alter the owner decisions register.

## Initial repository insertion

**Change:** Added a governance documentation hub, three protocol working drafts, two negotiation records, an owner decisions register, and a protocol crosswalk.

**Basis:** The available conversation record containing the review report, the owner's explicit decisions, and the consolidated draft prepared for review.

**Included:**
- RGP-001 working draft.
- GGP-001 working draft.
- Provisional HPI-001 working draft.
- Conditional negotiation record for RGP-001 Article 3.
- Open negotiation record for the GGP-001 ambiguity issue.
- Owner decisions register.
- Deviation-register template.
- Protocol crosswalk.

**Preserved limitations:**
- No complete original protocol texts were available for line-by-line comparison.
- No final approval of the complete protocol set is claimed.
- RGP-001 Article 11 numbering remains unresolved.
- GGP-001 review point 9 remains subject to wet negotiation.
- RGP-001 Article 3 remains conditional negotiation, not final wording.
- The proposed local/shared record architecture is not a settled record-ownership decision.

A repository commit records the preservation of these working materials only. It is not evidence of independent review, source matching, implementation, or owner approval.
