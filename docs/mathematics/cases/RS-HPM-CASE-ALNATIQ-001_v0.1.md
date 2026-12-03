# Retrospective Case File: Alnatiq Development Path — v0.1

**Case ID:** RS-HPM-CASE-ALNATIQ-001  
**Date:** 2026-12-01  
**Status:** Preliminary retrospective; not a completed technical audit.  
**Scope:** Reported transition from a Flutter/Android development path to a single-file local HTML prototype.

## 1. Purpose

This case examines the mathematical assumptions and output-oriented priorities that may have shaped earlier Alnatiq production decisions. It is intended to establish a historical baseline for later comparison with a comparable workflow in which Harm-Prevention Mathematics (رياضيات دفع الضرر) is explicitly considered before and during execution.

This review does **not** presume that the earlier work was harmful, that the decisions were irrational, or that harm-prevention reasoning was absent. It does not retrospectively apply today's labels to earlier decisions without evidence.

Governing principle:

> رياضيات دفع الضرر لا تعني التوقف عن الإنتاج، بل تعني التوقف عن إنتاجٍ لا يراعي الضرر.

The case therefore asks which particular steps could have been modified while preserving safe and useful production.

## 2. Evidence boundary

### 2.1 Repository evidence

The repository archive at docs/projects/alnatiq/README.md states that the 2026-11-26 repository inspection did not locate the Flutter application source, pubspec.yaml, application tests, or audio assets. It explicitly limits this statement to the inspected repository and says that runtime behaviour, Android builds, recording, playback, storage, and privacy controls were not tested.

The archived review docs/projects/alnatiq/reviews/SCIENCE_REVIEW_DRAFT_2026-11-24.md records that its scientific review was interim and awaiting specified inputs and independent reference verification at the time of archiving.

These are documentary facts about the archive and its recorded inspection, not proof that no application source exists elsewhere.

### 2.2 Conversation-reported development history

Prior project records describe:
- a Flutter project at C:\\Users\\hp\\Documents\\alnatiq;
- Flutter SDK previously reported at C:\\Users\\hp\\develop\\flutter, version 3.50.1, Dart 3.14.0;
- successful dependency resolution (pub get) and analysis reporting informational messages;
- later build friction associated with network/Gradle and Android environment dependencies;
- a subsequent shift toward a one-file, offline-oriented HTML implementation;
- a reported HTML prototype with local storage and image handling, initially focused on the Arabic letter ب;
- later changes to prototype versions and image/data adapters.

These items are **conversation-reported historical statements**, not independently reproduced build results in this case. Version numbers and paths are preserved as previously reported and have not been revalidated against the current machine.

### 2.3 Unknown or not inspected

The following are not established by the current repository evidence:
- complete Flutter source and commit history;
- exact number and duration of build attempts;
- exact network failures, Gradle logs, and Android SDK state;
- measured time, quota, compute, electricity, or monetary consumption;
- a complete diff between Flutter and HTML features;
- whether all earlier data and images were preserved;
- runtime reliability, privacy behaviour, and usability of either implementation.

Unknown values must remain unknown, not be converted to zero.

## 3. Reconstructed production path

This is a provisional sequence based on available historical records. It is not a verified event log.

| Stage | Reported action or state | Evidence class | What must be recovered |
|---|---|---|---|
| A | Flutter project established | USER_REPORTED / historical record | Source snapshot, project files, dates |
| B | Dependencies resolved and static analysis run | USER_REPORTED | Terminal logs and exact command outputs |
| C | Android build encountered environment/network/Gradle friction | USER_REPORTED | Full error logs, attempts, durations |
| D | Production direction shifted to local HTML | USER_REPORTED | Decision note and comparison made at the time |
| E | Single-file HTML prototype developed | USER_REPORTED | Exact HTML versions and change history |
| F | Anatomy image storage and letter ب content were added or planned | USER_REPORTED | Versioned assets, schema, runtime test records |

Do not infer that every stage was completed, or that the transition was caused by a single factor.

## 4. Candidate output mathematics and traces to investigate

The following are hypotheses for inspection, not findings.

| Candidate trace | Possible output-oriented assumption | Potential benefit | Possible cost or omitted value | Evidence needed |
|---|---|---|---|---|
| Platform/tool selection | Prefer a framework capable of a full native application | Richer application architecture and device integration | Setup complexity, SDK/Gradle dependencies, maintenance burden | Initial requirements, project files, setup logs |
| Build success as a progress proxy | Treat a successful APK build as a major milestone | Produces an installable deliverable | May undercount scientific content, model validity, and local learning value | Milestone definitions and progress records |
| Dependency resolution | Treat successful pub get as evidence that setup is sufficiently ready | Confirms package resolution | Does not establish successful Android compilation or runtime | Exact logs and later build result |
| Environment compatibility | Assume required network and SDK services are accessible | Enables standard development workflow | May make progress fragile under intermittent connectivity or limited local resources | Environment record, failed requests, retry logs |
| Framework transition | Prefer the path with lower immediate execution friction | Preserves momentum and may improve local accessibility | Possible loss of native features, architectural continuity, or prior implementation effort | Feature inventory before/after and decision rationale |
| Single-file delivery | Prefer portability and no external dependencies | Easier local opening, transfer, and offline use | Potential code coupling, maintainability and testability costs | HTML versions, dependency inventory, tests |
| Local storage | Prefer local persistence without central infrastructure | Supports privacy and offline use | Device-specific persistence, backup, recovery, and data-loss risks | Storage tests, export/import tests, browser behaviour |
| Image handling | Prioritize usable anatomical images | Enables visual learning content | Risk of treating illustrative images as validated anatomy or losing provenance | Asset sources, labels, image metadata, approval record |

The study must test both benefits and costs. A choice can reduce one burden while creating another.

## 5. U/L/G/R/T/V ledger — no unsupported numbers

For each stage, record:

- **U — Use/consumption:** time, attempts, quota, network, storage, device resources, human effort. Record units and evidence.
- **L — Loss:** abandoned work, unavailable features, lost context, inaccessible assets, rework, or opportunity cost. Distinguish actual loss from possible loss.
- **G — Gain:** working capability, portability, local availability, learning content, or reduced dependency, where demonstrated.
- **R — Recovery:** what was restored, reused, reconstructed, or made accessible after a change.
- **T — Transformation:** how the same educational objective or data changed representation, workflow, or technical form.
- **V — Verification:** logs, source files, repeatable tests, screenshots, dated decisions, or participant reports supporting each entry.

No total score is calculated. Time, quota, feature loss, accessibility, and scientific validity are unlike quantities and must not be added into one number without a defensible model.

## 6. Decision-point reconstruction

For each production decision, complete this record:

1. **Decision:** what was selected, changed, deferred, or abandoned?
2. **Decision-maker:** who made or authorized it?
3. **Information available then:** what was known at that date?
4. **Output objective:** what was the decision trying to produce or improve?
5. **Mathematical trace:** which metric, proxy, threshold, assumption, or resource constraint influenced it?
6. **Uncounted dimension:** what relevant cost, loss, risk, or distributional effect was not considered or not recorded?
7. **Observed consequence:** what actually happened, with evidence status?
8. **Alternative:** what smaller, reversible, or parallel action could have preserved production while addressing the concern?
9. **HPM-informed counterfactual:** what would have changed if the specific risk had been considered at the time?
10. **Confidence:** documented, user-reported, observed, inferred, or unknown.

A counterfactual is a hypothesis, not a claim about what certainly would have happened.

## 7. Preliminary learning hypotheses

These hypotheses should be accepted, rejected, or refined only after source recovery and testing.

- H1: A technical milestone such as dependency resolution or successful compilation may be an incomplete proxy for progress toward the educational objective.
- H2: A platform choice that optimizes feature capacity may underweight environmental availability and the cost of repeated setup.
- H3: A simpler local implementation may recover accessibility and continuity while transferring costs to maintainability, testing, and feature limits.
- H4: Changing implementation form can preserve the research objective while losing some implementation work; the two must be accounted for separately.
- H5: Explicitly recording potential losses before a transition may enable more work to be preserved or migrated.
- H6: Harm-prevention controls can themselves consume time and effort; their proportionality and net effect must be examined.

## 8. HPM-informed production protocol for the next comparable task

The prospective comparison should not halt Alnatiq development. It should change only the steps for which a relevant risk or uncounted cost is identified.

Before a comparable implementation task:
1. Define the educational output and minimum acceptance evidence separately from technical milestones.
2. Record available platforms, connectivity, device constraints, and dependencies.
3. Identify reversible and irreversible decisions.
4. List candidate losses and who may bear them.
5. Preserve a baseline and establish a migration/recovery route.
6. Continue separable scientific content, data definition, and reference review while a risky technical dependency is addressed.
7. At each intervention, record what changed, what continued, what was delayed, and what new burden was introduced.
8. Test the resulting output against the same acceptance criteria used for the baseline, adding harm-related criteria without silently changing the task.

This is a proposed protocol, not a claim that it has already been used.

## 9. Comparison design

A future comparison may use:
- a historical episode reconstructed from available records;
- a prospective episode of similar scope, performed with explicit HPM-informed decision records.

Compare separately:
- educational objective completion;
- technical function and reliability;
- resource use;
- work preserved, lost, or recovered;
- user effort;
- offline availability;
- maintainability and testability;
- provenance and evidence completeness;
- time to useful output;
- preventable and residual harm;
- burden introduced by preventive controls.

Do not claim causal superiority from one unmatched historical/prospective pair. Record differences in tools, participants, environment, task scope, and evidence quality.

## 10. Required evidence recovery

Priority order:
1. Locate the original Flutter source or an authorized dated archive, if available.
2. Recover pubspec.yaml, lockfile, source tree, and any build logs.
3. Locate exact HTML prototype versions and compare their changes.
4. Recover dated decision notes or conversation records for the Flutter-to-HTML transition.
5. Build a feature/data preservation matrix across versions.
6. Run controlled tests only on authorized copies, preserving originals.

If source recovery fails, retain the case as a limited process-history study and do not describe it as a code audit.

## 11. Acceptance criteria for this case file

The retrospective is ready for independent review only when:
- each factual statement has a source and evidence status;
- reported history is separated from repository-verified facts;
- the main decision points and alternatives are reconstructed;
- U/L/G/R/T/V entries identify units and evidence or remain explicitly unknown;
- gains and losses are separately represented;
- the HPM counterfactual does not assume stopping production;
- no unsupported total score or causal claim is presented.

## 12. Current conclusion

At present, the archive supports a **candidate case selection**, not a completed retrospective audit. The most important unresolved issue is the absence of the actual Flutter and HTML source snapshots and the contemporaneous decision/build records from the repository inspected so far.

The defensible next action is evidence recovery and a version-by-version feature/data comparison. Meanwhile, Alnatiq's scientific and educational work can continue independently of the unresolved historical source recovery.

**Owner review required:** confirm whether this case is the preferred first retrospective case and whether the recovered source snapshots may be inspected. No implementation change or production halt is authorized or implied by this document.
