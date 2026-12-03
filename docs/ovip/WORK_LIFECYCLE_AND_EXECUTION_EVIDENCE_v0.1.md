# Work Lifecycle and Execution Evidence — v0.1

**Record ID:** RS-OVIP-LIFECYCLE-001  
**Date:** 2026-12-01  
**Status:** Proposed requirement; not implemented or owner-approved.

## 1. Purpose

Prevent the production system from treating creation, commitment, submission, review, approval, merging, execution, and verification as interchangeable achievements.

**A record of work is not proof that the work was carried out. A proposed change is not an accepted change. An accepted change is not proof of successful execution.**

This control supports harm prevention by preventing false progress reports, premature dependencies, duplicated work, and decisions based on unverified completion.

It does not stop production. It preserves accurate status while allowing independent and safe tasks to continue.

## 2. Lifecycle events

The following are distinct events, not a mandatory single linear chain for every artifact:

| Event | Meaning | Minimum evidence | Does not prove |
|---|---|---|---|
| CREATED | An artifact or task record exists | ID, creator, timestamp, initial content | That it was committed or delivered |
| COMMITTED | A version was recorded in version control | Repository, branch, commit SHA, path | That it was submitted for review |
| SUBMITTED | A review request or handoff was opened | PR/issue/handoff ID, source and target | That a reviewer inspected it |
| RECEIVED | A recipient or review process acknowledged receipt | Recipient identity/system, timestamp, acknowledgement | That the content was accepted |
| REVIEWED | A reviewer inspected a defined scope | Reviewer, scope, findings, evidence, timestamp | That it was approved |
| APPROVED | An authorized decision-maker accepted the defined change | Authority, decision, scope, timestamp | That it was merged or executed |
| MERGED | The change was integrated into the target branch | Target branch, merge commit SHA, timestamp | That the product deployed or behaved correctly |
| EXECUTED | The specified operation was performed | Execution environment, actor/system, inputs, timestamp, result | That the result is correct or safe |
| VERIFIED | A defined test or independent check passed | Test method, expected/observed result, evidence, verifier | That untested conditions are safe |
| PUBLISHED | An output was made available to its intended audience | Publication location, version, date, access state | That it is accurate, understood, or beneficial |

Some workflows may skip inapplicable events, but must record why. A direct commit to a branch, for example, does not automatically imply review or approval.

## 3. Non-success and interruption states

Use explicit states where relevant:

- DRAFT
- OPEN
- BLOCKED
- DEFERRED
- REJECTED
- SUPERSEDED
- CLOSED_WITHOUT_MERGE
- PARTIALLY_COMPLETED
- AWAITING_RECEIPT
- AWAITING_REVIEW
- AWAITING_HUMAN_DECISION
- FAILED
- ROLLED_BACK

A blocked step must not silently mark unrelated safe tasks as blocked. The workflow should identify dependencies and permit separable work to continue.

## 4. Transition record

Every consequential state transition should preserve:

- artifact/task ID and version;
- previous state and new state;
- actor or responsible system;
- timestamp and time zone;
- reason and decision basis;
- source/target branch or destination, where relevant;
- evidence reference (commit, PR, test, receipt, log, or document);
- whether the event is verified, user-reported, inferred, or unknown;
- affected dependencies;
- work that continued, paused, or changed;
- any new burden or risk introduced by the transition.

The event history should be append-only at the application level or otherwise preserve prior values and corrections. This is a design requirement, not a claim of cryptographic immutability.

## 5. GitHub-specific interpretation

For repository work:

- A local or remote commit proves a version-control event, not review.
- An open pull request proves a proposal was submitted, not accepted.
- A draft pull request signals work is not yet ready for final review; it is not a merged change.
- A review approval is distinct from merge.
- A merged pull request proves integration into the target branch, not deployment.
- A successful CI workflow proves only the checks that actually ran and passed.
- A deployment workflow success does not by itself prove current public reachability or correct user experience.
- A release or publication does not prove scientific validity or harm-free outcomes.

The interface must display the actual event and evidence rather than infer a later lifecycle state from an earlier one.

## 6. Harm-prevention implications

Potential harms from lifecycle confusion include:
- reporting unmerged work as implemented;
- building later work on an unaccepted proposal;
- duplicating work because submission was mistaken for receipt;
- treating a self-reported completion as independently verified;
- assuming a successful build establishes scientific or educational validity;
- losing the ability to reconstruct a decision or recover a prior state.

The corrective control is precise status and evidence, not a blanket halt. While a review is pending, independent documentation, research, tests on authorized branches, and other non-dependent work may continue.

## 7. Acceptance tests

1. Given an open draft PR, the system displays SUBMITTED / DRAFT, not MERGED or IMPLEMENTED.
2. Given a commit on a feature branch, the system does not infer that main changed.
3. Given an approval review without a merge commit, the system does not display MERGED.
4. Given a successful CI run, the system names the tests that ran and does not infer runtime or scientific validation.
5. Given a reported external handoff without recipient acknowledgement, the system displays AWAITING_RECEIPT.
6. Given a task blocked by one risky dependency, independent safe tasks remain available for execution.
7. Every state transition records actor, time, reason, evidence status, and previous/new state.
8. Corrections preserve the prior event rather than silently overwriting history.
9. Unknown evidence remains UNKNOWN, not false or zero.
10. The UI distinguishes user-reported, tool-confirmed, independently reviewed, and inferred states.

## 8. Current status and limits

This document is a proposed lifecycle requirement derived from the repository audit and the observed distinction between the open draft PR #20, the separate Alnatiq case branch, and actual merge/execution events. It is not implemented in OVIP, not independently reviewed, and not owner-approved.

No change to branch protection, merge permissions, deployment, or repository settings is made by this document.
