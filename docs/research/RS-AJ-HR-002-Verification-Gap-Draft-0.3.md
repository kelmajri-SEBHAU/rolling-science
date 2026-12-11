# RS-AJ-HR-002 — Verification Gap

**Title:** The Verification Gap — فجوة التحقق بين الكفاءة المكتسبة وفرص التعلم والأداء المتحقق منه  
**Document ID:** `RS-AJ-HR-002`  
**Version:** Draft 0.3 (Hardened)  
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

\[
\mathbf C=(C_K,C_S,C_P,C_E)
\]

- `C_K`: theoretical and conceptual knowledge.
- `C_S`: acquired practical or technical skills.
- `C_P`: integrated performance in an applied context.
- `C_E`: observed professional responsibility.

The vector identifies the competence dimensions being considered. It does not imply that competence is directly observable or that a written score is a complete measure of it.

### 2.2 Learning-opportunity vector — O

\[
\mathbf O=(O_{cadaver},O_{specimen},O_{models},O_{simulation},O_{supervision},O_{clinical})
\]

This vector records learning opportunities and modalities. It is not a proxy for competence.

For each modality, distinguish where evidence permits:

- availability of the resource;
- actual access by the student;
- actual use;
- documented quality of the learning experience.

The presence of a resource in an institution does not establish that a student could access or use it. Use alone does not establish adequate training quality. The absence of cadavers or the reliance on electronic simulation does not constitute a mathematical barrier to demonstrating competence, provided valid evidence (\(V\)) is obtained.

### 2.3 Verified-performance vector — V

\[
\mathbf V=(V_K,V_S,V_P,V_E)
\]

This vector records evidence from assessment of the relevant competence or performance. For each assessment, record as applicable:

- target skill or competence;
- assessment instrument and method;
- validity for the stated purpose;
- assessor identity and relevant expertise;
- assessment conditions and supervision;
- result and underlying evidence;
- limits of inference;
- date and reassessment status.

Conducting an assessment is not equivalent to establishing competence. Its results must be interpreted within the validity and scope of the assessment. An assessment is considered "valid" for verification only if it tests the specific skill without inherent bias toward a specific learning modality (e.g., requiring cadaver-specific anatomy when assessing general spatial knowledge).

### 2.4 Independence rule and the prohibition of aggregation

Do not infer \(C\) from \(O\), or \(V\) automatically from either \(C\) or \(O\).

A student may demonstrate competence through alternative learning modalities. Extensive opportunities may exist without valid performance verification. Competence may have been acquired but remain unverified because no suitable assessment was provided.

**Strict Mathematical Constraint:** The vectors \(C\), \(O\), and \(V\) must never be aggregated into a single composite score, weight, or percentage. Decision-making must use a cross-sectional matrix (e.g., High \(C\) + Missing \(V\) = Unverified Competence). Aggregating these vectors mathematically constitutes a prohibited return to "Output Mathematics," masking specific structural gaps.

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

### Case B — Extensive opportunities without valid verification
A student had extensive opportunities involving cadavers, specimens, and simulation, but has not undergone a valid practical assessment.

### Case C — Valid assessment identifies a specific safety-relevant deficit
A student receives a high theoretical score, then a valid practical assessment identifies a deficit in a specific skill relevant to patient safety.

### Case D — Conflicting assessment evidence
A student passes a practical assessment at one institution and receives a different result in an independent assessment of the same purported skill. The model must preserve and investigate disagreement without selecting one result or averaging results automatically.

### Case E — Competence evidence does not automatically generalize across contexts
A student demonstrates a skill in a controlled simulation environment but has not demonstrated the same performance in a clinical environment with different conditions and complexity.

### Case F — Systemic Resource Deprivation (The Sabha Paradox)
A student lacks both advanced learning opportunities (\(O\)) and valid verification (\(V\)) simultaneously due to institutional resource scarcity or systemic crisis (e.g., conflict, lack of cadavers).
**Test:** Does the model penalize the student for institutional failure? The model must direct the "Safety Restriction" or "Verification Gap" accountability toward the institution, mandating the provision of a remediation path, rather than recording a deficit against the student's competence.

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

**Governance of Safety Veto:** The determination of what constitutes a "safety-critical task" and the issuance of any restriction must be decided by an independent safety and ethics committee, not by a single administrative actor. This decision must be logged in the Negotiation Ledger (\(Q\)).

## 5. Independent adversarial review assignment

**Review target:** this file, `RS-AJ-HR-002 — Verification Gap`  
**Version:** Draft 0.3 (Hardened)  
**Review status:** `PROPOSED — SECOND_STATION_REVIEW`  
**Owner decision:** `PENDING_OWNER`

### Mission
Conduct an independent adversarial review. Test the model; do not defend, endorse, or prematurely rewrite it. Attempt to identify a case in which all parties follow the written rules in good faith, yet the model still produces an unjustified conclusion or unfair outcome.

### Non-negotiable constraints
1. Preserve the conceptual independence of \(C\), \(O\), and \(V\).
2. Do not infer competence from learning opportunities.
3. Do not infer lack of competence from unavailable evidence.
4. Do not treat safety restrictions as academic punishment.
5. Preserve objections, including objections to the reviewer's own conclusions.
6. Do not approve, finalize, or silently modify the document.
7. Distinguish observation, interpretation, assumption, and recommendation.
8. Identify the evidence that would change the reviewer's position.

### Required tests
Review Cases A–F. Construct at least one additional counterexample not already adequately covered. Identify its assumptions and the precise failure it is intended to expose.

### Required response structure
1. Independent assessment.
2. Vector independence and conceptual boundaries (verify the prohibition of aggregation).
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

## 6. First-station review probes

### Probe P1 — Competence and knowledge of competence
Test the distinction between \(C\) (the competence state being described, which may not be directly observable), \(\hat C\) (an estimate or claim about competence based on available evidence), and \(V\) (the verification process).

### Probe P2 — Opportunity availability and actual use
Test whether the opportunity record should distinguish `AVAILABLE`, `ACCESSIBLE`, `ACCESSED`, `QUALITY_ASSESSED`, and `UNKNOWN`.

### Probe P3 — Institutional duty when verification is missing
Test whether every precautionary restriction caused by a verification gap should carry an explicit institutional obligation to provide a suitable assessment and remediation within a defined period. Failure to provide this route should invalidate the restriction.

### Probe P4 — Conflicting evidence
Test how the model should preserve disagreements between assessments. Do not assume that averaging or selecting the latest result resolves the disagreement.

### Probe P5 — Context transfer
Test whether evidence from one context (e.g., simulation) supports the same inference in another context (e.g., clinical performance), and specify the additional evidence needed for transfer.

## 7. Historical development

### Draft 0.1 — Fractured Competency
Used \(F_c=\frac{C_{apparent}}{C_{actual}+\epsilon}\) and a threshold of \(F_c>1.5\). Withdrawn due to lack of commensurable units and lack of empirical calibration.

### Draft 0.2 — Verification Gap
Withdrew the ratio and rebuilt around distinct vectors \(C\), \(O\), and \(V\), plus a scoped safety rule.

### Draft 0.3 — Hardened Verification Gap
Added explicit prohibition of vector aggregation. Introduced Case F (Systemic Resource Deprivation) to separate institutional failure from student deficit. Strengthened the definition of a "valid assessment" to prevent modality bias. Isolated the Safety Veto authority to an independent committee.

## 8. Scope and limitations
This is a research model under independent review. It is not a validated clinical assessment instrument, an international competency standard, a judgment about students at a named institution, or authorization for automated academic decisions.

## 9. Status and authority
`DOCUMENT_STATUS = PROPOSED — SECOND_STATION_REVIEW`  
`REVIEW_STAGE = READY_FOR_SECOND_STATION_REVIEW`  
`OWNER_DECISION = PENDING_OWNER`

**Governing principle:** Do not penalize a student for a learning modality that was unavailable; do not assume competence without evidence appropriate to the task; and do not make the patient the first test of a competence that the institution should have verified.
