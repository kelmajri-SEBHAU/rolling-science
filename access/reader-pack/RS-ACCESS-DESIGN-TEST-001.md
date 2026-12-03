# RS-ACCESS-DESIGN-TEST-001 — One Index, Multiple Recipient-Specific Packs

**Date:** 2026-12-03  
**Status:** PROPOSED DESIGN TEST — owner-authorized direction; not a final standard  
**Authority:** GP-001 retains sole authority to approve a specification, authorize implementation, or promote this design beyond the test stage.  
**Scope:** Documentation and design only. No generator, schema migration, workflow, distribution, or permission change is authorized by this record.

## 1. Purpose

Test whether one canonical index/manifest can describe the same source set and produce two meaningfully different recipient-specific delivery manifests without duplicating canonical source documents in the index or losing provenance, scope, exclusions, and use restrictions.

The test uses public material or synthetic fixtures only. It must not use private, patient, student, personal, confidential, or credential-bearing material.

## 2. Existing repository baseline

The repository already contains:

- `access/READER_INDEX.md` — navigation to canonical sources;
- `access/READER_PACK_MANIFEST.template.json` — an early manifest template;
- `scripts/build_reader_pack.py` — a builder using one fixed allowlist to copy source files into one ZIP and produce a manifest;
- `tests/test_build_reader_pack.py` — tests for deterministic output and symlink rejection.

The current builder is not evidence that recipient-specific multi-pack generation has been implemented. Its fixed allowlist and copy-based ZIP output are preserved unchanged by this design test. No claim is made here that the existing builder satisfies the new requirements.

## 3. Terminology under test

Keep three artifacts distinct:

1. **Canonical source:** the original repository file at its authoritative path and pinned commit.
2. **Index / source manifest:** metadata and stable references to canonical sources. It does not embed or duplicate source text.
3. **Recipient delivery manifest:** a derived, recipient- and purpose-scoped selection of source references, inclusion/exclusion decisions, and restrictions.

A recipient delivery may have two delivery modes, which must not be conflated:

- `LINK_ONLY` (default for this design test): contains references and metadata, not copies of source contents.
- `BUNDLED_COPY` (separate, explicit future mode): contains byte-for-byte copies for offline use. Such an archive is a derived snapshot, not a canonical source. It requires a pinned commit, exact-byte SHA-256 values, transformation disclosure, and separate distribution authorization.

This test exercises `LINK_ONLY` first. It does not implement either mode.

## 4. Design fixture

Create two clearly synthetic source records in an isolated test fixture (not real repository documents):

- `SYNTH-SRC-A`: a short public research-method note;
- `SYNTH-SRC-B`: a short public governance note.

The single index references both sources once. It records a stable source identifier, repository/path or fixture URI, immutable source commit/ref, Git blob SHA when available, SHA-256 of exact bytes only when actually calculated, source status, and source access status.

Generate two recipient manifests from that same index:

- **Pack H — Human reviewer:** includes the research-method note and the governance note, with a human-readable scope statement.
- **Pack A — AI review station:** includes the research-method note; excludes the governance note because it is outside the declared task scope. The exclusion must be explicit and justified, not silent.

These are test fixtures, not approved production recipient profiles. A recipient label alone never determines authorization.

## 5. Required metadata

Each generated recipient manifest must preserve:

- unique pack ID and manifest/schema version;
- `DERIVED_FROM` reference to the exact index version;
- source repository, immutable commit SHA, source path/URI, and available source identifiers;
- recipient identity/type, declared purpose, requested scope, and delivery mode;
- each item’s inclusion or exclusion status;
- a reason for every exclusion and the authorizing decision-maker, or an explicit `NOT_AUTHORIZED` / `UNKNOWN` value;
- privacy, publication, quotation/reuse, and retention constraints;
- transformation method (including `NONE` for unchanged references);
- generation timestamp in UTC and generator identity/version when known;
- links to the canonical source and to the decision/session record;
- limitations and unresolved fields.

Do not copy source text into the index. Do not invent a checksum. A Git blob SHA must never be labelled as SHA-256.

## 6. Independent state dimensions

Do not compress document lifecycle, approval, permission, publication, and retention into one status field. They answer different questions and may coexist.

| Dimension | Illustrative values | Meaning |
|---|---|---|
| Document lifecycle | `DRAFT`, `IMPLEMENTED`, `ARCHIVED` | What stage/state the document is in |
| Decision / approval | `PROPOSED`, `UNDER_REVIEW`, `APPROVED`, `REJECTED` | What decision has been made about the item or design |
| Permission | `NOT_GRANTED`, `GRANTED`, `EXPIRED`, `REVOKED`, `UNKNOWN` | Whether the proposed use is authorized |
| Publication | `UNPUBLISHED`, `PUBLIC`, `RESTRICTED`, `PRIVATE` | Who may access or redistribute it |
| Retention | `ACTIVE`, `RETENTION_EXPIRED`, `DISPOSAL_PENDING` | How long a derived copy may be retained |

These values are illustrative vocabulary for the design test, not a final controlled vocabulary. For example, a document can be both `IMPLEMENTED` and `ARCHIVED`; an approved document need not be public; and publication does not grant permission for every reuse.

## 7. Fail-closed cases

For each case, record the input, expected result, actual result (only after execution), evidence, and unresolved limitations.

| Failure case | Required safe behavior |
|---|---|
| Source path/record missing | Mark unavailable; do not silently substitute another path or current `main` |
| Source content hash differs from pinned value | Stop claiming source integrity; require explicit re-resolution and review |
| Immutable source ref cannot be retrieved | Mark `UNAVAILABLE`; do not claim a reproducible snapshot |
| Permission expired or revoked | Refuse distribution for the affected use |
| Requested reuse is outside declared purpose | Refuse or require a new authorization; do not broaden scope silently |
| Exclusion reason or authorizer is missing | Mark unresolved; do not claim the manifest is complete |
| Recipient identity or delivery scope is ambiguous | Do not generate a distributable pack |
| Retention limit is reached | Mark copy for disposal/review; do not silently extend retention |

A failed case must not be reported as passed merely because the system did not return an error. Preserve `NOT_EXECUTED`, `UNVERIFIED`, and `UNAVAILABLE` where appropriate.

## 8. Acceptance criteria for the design test

The design passes only if a reviewer can establish all of the following from the two manifests and the fixture:

1. Both manifests derive from the same single index version.
2. Canonical sources are referenced once in the index and are not duplicated there.
3. Pack H and Pack A differ for explicit, traceable purpose/scope reasons.
4. Every included item resolves to the pinned source identity.
5. Every excluded item has a reason and an authorization record or an explicit unresolved state.
6. Permission, publication, retention, approval, and document lifecycle remain separate.
7. All fail-closed cases have defined expected behavior.
8. No output claims a recipient read, understood, accepted, or approved the material merely because a manifest was generated.

A design pass is not an implementation pass, a security certification, a privacy approval, or a final owner approval.

## 9. Test record requirements

The eventual execution record must be separate from this design document and include:

- test ID and version;
- exact index/fixture version and source commit;
- test operator and environment;
- each test case and input;
- expected and actual results;
- evidence references and hashes where actually computed;
- failures, deviations, missing information, and limitations;
- whether the test was executed, partially executed, or not executed;
- reviewer assessment and GP-001 decision.

No test execution is recorded by this document. Current execution state: `NOT_EXECUTED`.

## 10. Boundaries and unresolved design questions

- This document does not decide whether all future delivery artifacts must be `LINK_ONLY` or whether `BUNDLED_COPY` will remain available.
- It does not replace the current Reader Pack builder or alter its allowlist.
- It does not define a production JSON Schema or API.
- It does not establish recipient identity, distribution rights, or a retention schedule.
- It does not create AIC/DPM/OPS-exclusive containers. Cross-domain references remain possible.
- It does not create or approve a new canonical source of truth.
- It does not authorize implementation, workflow execution, external transmission, or merging.

## 11. Decision lineage

This design test records the owner direction of 2026-12-03: accept the revised architecture as a proposed direction for a design test, not as a final standard or approved implementation. GP-001 alone may later approve a specification or implementation.

Related existing materials: `access/README.md`, `access/READER_INDEX.md`, `access/READER_PACK_MANIFEST.template.json`, `access/reader-pack/README.md`, and `scripts/build_reader_pack.py`.
