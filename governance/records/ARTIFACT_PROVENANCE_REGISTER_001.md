# Artifact Provenance Register — RS-PROV-001

**Status:** Initial evidence register — exploratory, incomplete, and pending owner review.  
**Updated:** 2026-12-27  
**Purpose:** Distinguish the origin of an idea, assistance with drafting or implementation, the Git identity that recorded a commit, and evidence of independent review. A commit author or committer field alone does not establish intellectual authorship.

## Recording rules

For each artifact, record separately:

1. **Idea origin:** who first supplied the problem, question, or conceptual direction, and the evidence supporting that attribution.
2. **Drafting contribution:** who materially proposed wording, structure, examples, equations, or code.
3. **Implementation contribution:** who wrote or changed the actual repository artifact.
4. **Git record:** commit SHA, timestamp, displayed author/committer, and account identity returned by GitHub.
5. **Review and approval:** independent review, owner decision, and publication state. A commit or merge is not automatically scientific validation.
6. **Uncertainty:** what the available evidence cannot establish.

Use these labels: `OWNER-ORIGIN-REPORTED`, `ASSISTANT-DRAFTING-ASSISTED`, `GIT-ACCOUNT-RECORDED`, `INDEPENDENTLY-REVIEWED`, `OWNER-APPROVED`, `UNVERIFIED`. Do not infer a label from another label.

## Initial artifact records

### 1. Fair negotiation value research draft

- **Artifact:** `lab/negotiation-exchange/fair-negotiation-value.md`
- **Initial commit:** `aba283eb5d3303e8de5c4a842227aaf31fba6b08`
- **Commit timestamp:** `2026-12-21T08:47:01Z`
- **GitHub account recorded for commit:** `kelmajri-SEBHAU`
- **Commit message:** `Add anonymized fair negotiation value research draft`
- **Idea origin:** OWNER-ORIGIN-REPORTED — the research direction and problem framing were supplied by the repository owner in the preceding human–assistant research discussion.
- **Drafting contribution:** ASSISTANT-DRAFTING-ASSISTED — the assistant contributed to structuring the draft, including the distinction between parties/offers, exploitation and vulnerability vectors, and preliminary hypotheses.
- **Implementation contribution:** GIT-ACCOUNT-RECORDED — the commit was recorded under the GitHub account above. This does not prove who typed or independently authored every line.
- **Review/approval:** UNVERIFIED — no independent mathematical validation or peer review is established by the commit record.
- **Limits:** This entry records the available collaboration history and Git metadata; it is not a legal authorship determination.

### 2. Evidence-governed intent representation

- **Artifact:** `docs/mathematics/HPM_INTENT_REPRESENTATION_001.md`
- **Initial commit:** `f76a942481471c80bbec577b73bc756d4391942e`
- **Commit timestamp:** `2026-12-03T16:05:15Z`
- **GitHub account recorded for commit:** `kelmajri-glitch`
- **Commit message:** `Add proposed evidence-governed intent representation`
- **Idea origin:** OWNER-ORIGIN-REPORTED — the artifact itself describes the proposed representation as arising from a research direction supplied by the owner.
- **Drafting contribution:** ASSISTANT-DRAFTING-ASSISTED — the artifact explicitly describes assistant drafting based on that direction.
- **Implementation contribution:** GIT-ACCOUNT-RECORDED — the commit is associated with the account above.
- **Review/approval:** UNVERIFIED — the artifact describes itself as a proposal not independently validated mathematically, through external literature review, or experimentally.
- **Limits:** The commit account is not evidence that the account holder originated every concept or wrote every line.

### 3. Intellectual-property negotiation loss working model

- **Artifact:** `docs/mathematics/RS-LOSS-IP-001.md`
- **Recorded commits:**
  - `46c78efee49fbd21325647a77c6ff3f24cf4819b` — `2026-12-20T18:33:56Z`
  - `8631b015f7850dae8ea328480326cdccaa6fbccb` — `2026-12-20T18:41:56Z`
  - `481a1904559e828d96a6ecad910a194968821494` — `2026-12-21T05:30:09Z`
- **GitHub account recorded:** `kelmajri-SEBHAU`
- **Commit messages:** `Add working model for intellectual-property negotiation loss`; `Correct research framing: float indicators, not prices`; `Apply anonymized research record and remove public pricing card`.
- **Idea origin and drafting contribution:** UNVERIFIED in this initial register — the commit history establishes the sequence of repository changes, but the detailed conversational provenance has not yet been mapped line by line.
- **Implementation contribution:** GIT-ACCOUNT-RECORDED — the commits are associated with the account above.
- **Review/approval:** UNVERIFIED — commit history does not establish independent validation.
- **Limits:** Do not attribute all mathematical definitions to the Git account solely from the commit metadata.

### 4. Assistant methodological error record

- **Artifact:** `governance/records/RS-ASSISTANT-ERROR-001.md`
- **Recorded commits:** `da30f3bb61a15c019015dc228cbea1e616a21169` (2026-12-20T18:40:30Z) and `e0137ec0ed7866e29e9a85c981b915833e7c5728` (2026-12-21T05:30:19Z).
- **GitHub account recorded:** `kelmajri-SEBHAU`
- **Commit messages:** `Document assistant methodological error and correction`; `Apply anonymized research record and remove public pricing card`.
- **Contribution classification:** The artifact is explicitly an assistant-error record; repository metadata alone is not used to infer the conceptual origin of the correction.
- **Review/approval:** The record's own state must be checked before treating the correction as owner-approved.
- **Limits:** This register does not alter the status already declared inside the error record.

## Account identity and authorship caveat

The repository history contains commits recorded under both `kelmajri-glitch` and `kelmajri-SEBHAU`. Those account names are observable GitHub metadata. Their relationship, the human or agent operating each credential at a particular time, and the intellectual authorship of every artifact must not be inferred from the names or commit metadata alone.

## Outstanding work

- Extend this register to the remaining research, governance, code, and public-portal artifacts.
- Attach exact conversation or review evidence where available, without publishing private conversations or sensitive data.
- Record line-level drafting/implementation attribution only where evidence supports it.
- Add owner review and correction history without converting a draft into an approved result.
- Keep provenance distinct from scientific validity, ethics approval, permission to publish, and permission to merge.

**Boundary:** This register is a traceability aid, not a declaration of legal authorship, ownership, institutional endorsement, or scientific validation.
