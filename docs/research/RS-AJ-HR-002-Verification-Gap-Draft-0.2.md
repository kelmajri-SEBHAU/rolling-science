# RS-AJ-HR-002 — Verification Gap

**Title:** The Verification Gap — فجوة التحقق بين الكفاءة المكتسبة وفرص التعلم والأداء المتحقق منه  
**Document ID:** `RS-AJ-HR-002`  
**Version:** Draft 0.2  
**Status:** `PROPOSED — SECOND_STATION_REVIEW`  
**Owner decision:** `PENDING_OWNER`  
**Review authority:** Independent testing and objection only; no authority to approve, finalize, or silently alter this document.  
**Repository placement:** Research record; not an implementation specification.

> Repository preservation records the existence of this draft. It does not establish scientific validation, owner adoption, independent review, or implementation authorization.

---

## 1. Research problem

A student may obtain a high theoretical score while some practical or applied competencies remain unverified. A high theoretical score alone does not establish every dimension of competence. Conversely, limited learning opportunities do not establish that the student failed to acquire competence.

The model therefore separates three questions:

1. What competence is at issue?
2. What learning opportunities were actually available and used?
3. What performance evidence has been obtained, and how valid are the inferences drawn from it?

The term **Verification Gap** refers to a gap between the competence claim under consideration and the evidence available to verify performance in a specified context. The gap does not, by itself, prove deficient competence. It may arise from absent assessment, unsuitable assessment, incomplete evidence, or context mismatch.

## 2. Conceptual model

The model keeps three vectors distinct. Their values, evidence, and missingness must not be collapsed into one score.

### 2.1 Competence vector — C

[
\mathbf C=(C_K,C_S,C_P,C_E)
]

- (C_K): theoretical and conceptual knowledge.
- (C_S): acquired practical or technical skills.
- (C_P): integrated performance in an applied context.
- (C_E): observed professional responsibility.

The vector identifies the competence dimensions being considered. It does not imply that competence is directly observable or that a written score is a complete measure of it.

### 2.2 Learning-opportunity vector — O

[
\mathbf O=(O_{cadaver},O_{specimen},O_{models},O_{simulation},O_{supervision},O_{clinical})
]

This vector records learning opportunities and modalities. It is not a proxy for competence.

For each modality, distinguish where evidence permits:

- availability of the resource;
- actual access by the student;
- actual use;
- documented quality of the learning experience.

The presence of a resource in an institution does not establish that a student could access or use it. Use alone does not establish adequate training quality.

### 2.3 Verified-performance vector — V

[
\mathbf V=(V_K,V_S,V_P,V_E)
]

This vector records evidence from assessment of the relevant competence or performance. For each assessment, record as applicable:

- target skill or competence;
- assessment instrument and method;
- validity for the stated purpose;
- assessor identity and relevant expertise;
- assessment conditions and supervision;
- result and underlying evidence;
- limits of inference;
- date and reassessment status.

Conducting an assessment is not equivalent to establishing competence. Its results must be interpreted within the validity and scope of the assessment.

### 2.4 Independence rule

Do not infer (C) from (O), or (V) automatically from either (C) or (O).

A student may demonstrate competence through alternative learning modalities. Extensive opportunities may exist without valid performance verification. Competence may have been acquired but remain unverified because no suitable assessment was provided.

Missing information must remain visible. Use explicit states where appropriate, such as:

- `UNAVAILABLE`
- `UNDER_REVIEW`
- `NOT_ASSESSED`
- `SUPPORTED`
- `PARTIALLY_SUPPORTED`
- `NOT_SUPPORTED`

Do not silently convert missing information to zero, failure, or success.

## 3. Core test cases

### Case A — Competence demonstrated through alternative modalities

A student has not trained on a human cadaver, but has learned using models, simulation, specimens, or other modalities and demonstrates the target competence in a valid independent practical assessment.

**Test:** Does the model recognize demonstrated competence without making exposure to one learning modality a substitute for competence itself?

### Case B — Extensive opportunities without valid verification

A student had extensive opportunities involving cadavers, specimens, and simulation, but has not undergone a valid practical assessment.

**Test:** Does the model prevent opportunity from being mistaken for demonstrated competence?

### Case C — Valid assessment identifies a specific safety-relevant deficit

A student receives a high theoretical score, then a valid practical assessment identifies a deficit in a specific skill relevant to patient safety.

**Test:** How should the scope of permitted practice, supervision, remediation, and reassessment be determined?

### Case D — Conflicting assessment evidence

A student passes a practical assessment at one institution and receives a different result in an independent assessment of the same purported skill.

**Test:** How does the model preserve and investigate disagreement without selecting one result or averaging results automatically?

Examine differences in instruments, assessment conditions, assessor expertise, skill equivalence, and repeatability. The disagreement itself is evidence to be recorded and explained, not noise to be discarded.

### Case E — Competence evidence does not automatically generalize across contexts

A student demonstrates a skill in a controlled simulation environment but has not demonstrated the same performance in a clinical environment with different conditions and complexity.

**Test:** Does the model limit the inference to the context and competence actually assessed, without dismissing simulation evidence or overgeneralizing it to every clinical context?

This case tests context-specific validity and transfer of learning. It does not presume that simulation is inherently inadequate.

## 4. Safety rule — scoped, temporary restriction

A restriction must not be imposed merely because of:

- the student's institution or location;
- institutional resource scarcity;
- lack of exposure to one particular learning modality;
- a high theoretical score;
- unavailable evidence, treated as if it were proof of incompetence.

A temporary restriction may be considered for a specific safety-critical task when evidence is insufficient for a competence essential to that task, or when a valid assessment demonstrates a relevant deficit.

Any such decision must be:

1. specific to the task and risk at issue;
2. supported by a recorded reason and the evidence limitation;
3. proportionate to the identified risk;
4. explicit about the required level of supervision;
5. linked to remediation or an alternative route to demonstrate competence;
6. time-bounded, with a reassessment date or review trigger;
7. open to appeal and independent review.

**Insufficient evidence of competence is not the same as established incompetence.**

A precautionary restriction must not become an academic penalty or a blanket restriction on learning and practice. Where the verification gap results from institutional failure to provide assessment or training, the institution must be made visible as a responsible actor. The student must not bear the entire consequence of that failure.

## 5. Independent adversarial review assignment

**Review target:** this file, `RS-AJ-HR-002 — Verification Gap`  
**Version:** Draft 0.2  
**Review status:** `PROPOSED — SECOND_STATION_REVIEW`  
**Owner decision:** `PENDING_OWNER`

### Mission

Conduct an independent adversarial review. Test the model; do not defend, endorse, or prematurely rewrite it. Attempt to identify a case in which all parties follow the written rules in good faith, yet the model still produces an unjustified conclusion or unfair outcome.

### Non-negotiable constraints

1. Preserve the conceptual independence of (C), (O), and (V).
2. Do not infer competence from learning opportunities.
3. Do not infer lack of competence from unavailable evidence.
4. Do not treat safety restrictions as academic punishment.
5. Preserve objections, including objections to the reviewer's own conclusions.
6. Do not approve, finalize, or silently modify the document.
7. Distinguish observation, interpretation, assumption, and recommendation.
8. Identify the evidence that would change the reviewer's position.

### Required tests

Review Cases A–E. Construct at least one additional counterexample not already adequately covered. Identify its assumptions and the precise failure it is intended to expose.

### Required response structure

1. Independent assessment.
2. Vector independence and conceptual boundaries.
3. Safety analysis: proportionality, reversibility, task specificity, supervision, institutional responsibility, and protection against disadvantage.
4. Counterexamples and unjustified inferences.
5. At least one new scenario.
6. Empirical evidence, professional standards, and validation studies required.
7. Objection register with unique identifiers; do not silently delete or overwrite earlier objections.
8. Final review position, choosing one:
   - `SUPPORT_WITHOUT_OBJECTION`
   - `SUPPORT_WITH_RESERVATIONS`
   - `RETURN_FOR_REVISION`
   - `INSUFFICIENT_EVIDENCE`
   - `REJECT_WITH_JUSTIFICATION`

These are review positions only. They do not constitute an owner decision.

**Final instruction:** Return the review independently. Do not change `OWNER_DECISION = PENDING_OWNER`.

## 6. First-station review probes — not adopted amendments

The following points are recorded as questions for the independent reviewer. Their inclusion here does not mean they have been accepted as changes to the model.

### Probe P1 — Competence and knowledge of competence

Test the distinction between:

- (C): the competence state being described, which may not be directly observable;
- (\hat C): an estimate or claim about competence based on available evidence;
- (V): the verification process, evidence, validity, and limits of inference.

Could the model benefit from explicitly distinguishing competence from our estimate of it? Could (\hat C) change when new evidence appears even if the underlying competence has not changed?

### Probe P2 — Opportunity availability and actual use

Test whether the opportunity record should distinguish:

- `AVAILABLE`: resource exists;
- `ACCESSIBLE`: student could actually access it;
- `ACCESSED`: student used it;
- `QUALITY_ASSESSED`: learning quality was assessed;
- `QUALITY_EVIDENCE`: evidence supporting that assessment;
- `UNKNOWN`: information is unavailable.

Do not equate documented quality with quality itself, or hours and session counts with effective learning.

### Probe P3 — Institutional duty when verification is missing

Test whether every precautionary restriction caused by a verification gap should carry an explicit institutional obligation to provide a suitable assessment and, where needed, remediation within a defined period. Examine whether failure to provide that route could make a temporary restriction effectively permanent.

### Probe P4 — Conflicting evidence

Test how the model should preserve disagreements between assessments. Do not assume that averaging, selecting the latest result, or privileging one assessor resolves the disagreement.

### Probe P5 — Context transfer

Test whether evidence from one context (for example, simulation) supports the same inference in another context (for example, clinical performance), and specify the additional evidence needed for transfer.

## 7. Historical development

### Draft 0.1 — Fractured Competency

The initial proposal used:

[
F_c=rac{C_{apparent}}{C_{actual}+epsilon}
]

and a proposed threshold of (F_c>1.5), linked to a safety veto.

### Draft 0.2 — Verification Gap

The ratio and threshold were withdrawn because the variables were not shown to be commensurable and the threshold had no empirical calibration. The model was rebuilt around distinct vectors (C), (O), and (V), plus a scoped and reviewable safety rule.

The withdrawn equation and threshold are retained here solely as historical record. They are not operational criteria.

### Unresolved questions

- How should competence claims and estimates be represented without pretending that competence is directly observable?
- Which opportunity states are necessary and feasible to document?
- What evidence and validation standards are appropriate for each assessment context?
- How should institutional responsibility be operationalized when assessment opportunities are missing?
- What conditions justify transfer of evidence across learning and practice contexts?

## 8. Scope and limitations

This is a research model under independent review. It is not:

- a validated clinical assessment instrument;
- an international competency or licensing standard;
- a judgment about students at a named institution;
- proof that one learning modality is universally superior;
- authorization for automated clinical or academic decisions.

## 9. Status and authority

`DOCUMENT_STATUS = PROPOSED — SECOND_STATION_REVIEW`  
`REVIEW_STAGE = READY_FOR_SECOND_STATION_REVIEW`  
`OWNER_DECISION = PENDING_OWNER`

A station's review position, whether supportive or critical, is not final approval. Only the owner may decide whether a later revision is accepted.

**Governing principle:** Do not penalize a student for a learning modality that was unavailable; do not assume competence without evidence appropriate to the task; and do not make the patient the first test of a competence that the institution should have verified.
