# Retrospective Study of Existing Output Mathematics — v0.2

**Record ID:** RS-HPM-OUTPUT-BASELINE-001  
**Date:** 2026-12-01  
**Status:** Proposed research method; terminology and scope remain subject to owner review.  
**Primary focus:** Identify the mathematical assumptions already embedded in existing products and completed work before designing a prospective comparison with Harm-Prevention Mathematics (رياضيات دفع الضرر).

## 1. Research direction

The immediate task is **not** to retrofit Harm-Prevention Mathematics into old work, nor to judge old products as harmful because they did not use it.

The immediate task is to investigate the existing mathematical structure that shaped those products and works: what they count, optimize, reward, penalize, rank, predict, simplify, or leave outside the calculation.

The working term **رياضيات الناتج** refers here to the mathematics that governs or materially influences the production, evaluation, selection, or presentation of an output. This is a provisional operational reading of the owner's term, not a final definition.

The phrase **ترسبات الرياضيات الحالية** refers provisionally to the traces left by those mathematical choices in a product, workflow, interface, dataset, decision, or delivered result. These traces may be explicit equations or metrics, but may also be implicit in defaults, ranking rules, thresholds, proxy variables, feedback loops, and omissions.

### Governing clarification: HPM does not mean stopping production

**رياضيات دفع الضرر لا تعني التوقف عن الإنتاج؛ بل تعني التوقف عن إنتاجٍ لا يراعي الضرر.**

This distinction is a governing principle for all later design and execution decisions:

- Production, research, experimentation, and useful delivery continue.
- The target of interruption is a specific production mode, step, assumption, or decision that proceeds without appropriate attention to foreseeable harm.
- A preventive intervention should correct, constrain, replace, or add verification to the relevant step; it should not halt the whole project by default.
- The response must be proportionate to the risk, evidence, reversibility, and cost of delay.
- When a risky step is paused, safe and separable work should continue where possible.
- HPM controls must themselves be examined for delay, exclusion, extra user effort, resource consumption, and other harms they may introduce.

Operationally, ask at each execution step: **What can continue safely? What specific action must change? What evidence or safeguard is needed before that action proceeds?** Do not translate uncertainty into blanket inactivity.

## 2. Main questions

For each previous product or work episode:

1. What outcome was the system designed to produce?
2. Which quantities were measured, optimized, ranked, rewarded, or penalized?
3. Which objective function, score, heuristic, threshold, constraint, or proxy was used?
4. Which assumptions made those calculations possible?
5. What was treated as fixed, negligible, external, unmeasurable, or outside scope?
6. Who received the measured gain, and who bore the resource cost, risk, loss, or downstream effect?
7. What traces of these choices remain visible in the final output and production path?
8. Which effects are evidenced, which are reported, which are inferred, and which remain unknown?
9. Which execution step would have changed if a relevant harm had been identified before the decision?
10. Could the work have continued through a safer alternative, parallel task, reversible test, or narrower scope?

The study must not assume that every product uses a formal optimization algorithm. A default setting or ranking rule can embody a mathematical preference without exposing an equation.

## 3. What counts as a mathematical trace

Inspect the following candidate locations. Mark each as **explicit**, **implicit but evidenced**, **not found in inspected material**, or **unknown / not inspected**.

| Trace class | What to look for | Examples of possible evidence |
|---|---|---|
| Objective | What counts as a successful output? | Product specification, optimization target, success metric |
| Measurement | What quantities are counted? | Latency, accuracy, engagement, completion, cost, error rate |
| Ranking and selection | How are outputs or users ordered? | Ranking formula, recommendation logic, priority rules |
| Reward and penalty | What behaviour is reinforced or discouraged? | Reward model, loss function, moderation penalty, performance bonus |
| Constraints and thresholds | What is permitted, blocked, or considered acceptable? | Limits, cut-offs, safety thresholds, eligibility rules |
| Proxy variables | What substitutes for a difficult-to-measure outcome? | Clicks as engagement, completion as learning, similarity as authenticity |
| Aggregation | Which different values are combined? | Weighted score, average, composite index, pass/fail total |
| Defaults and friction | Which path is easiest or most likely? | Default option, extra steps, required fields, hidden alternatives |
| Feedback loop | How does the system adapt after use? | User feedback, model updates, A/B tests, ranking adaptation |
| Exclusions and blind spots | What is omitted from the calculation? | Unrepresented languages, unmeasured harms, missing populations |
| Distribution | How are gains and burdens distributed? | User groups, workers, communities, recipients, downstream systems |
| Time horizon | Which effects are counted and for how long? | Immediate performance versus maintenance, delayed loss, reversibility |

These are inspection categories, not claims that every product contains all of them.

## 4. Evidence and classification

Every observation must carry one evidence status:

- **DOCUMENTED:** directly supported by inspected source material, product documentation, code, configuration, or reproducible observation.
- **USER_REPORTED:** reported by a user or project participant but not independently verified.
- **OBSERVED:** directly observed in a test, with the test conditions recorded.
- **INFERRED:** reasoned interpretation from documented or observed traces.
- **NOT_FOUND_IN_INSPECTED_MATERIAL:** not located in the material actually inspected; this does not prove absence from the whole product.
- **UNKNOWN / NOT_INSPECTED:** unavailable or not examined.

Do not convert an absence of documentation into proof that a mathematical mechanism does not exist. Do not infer a developer's intent from a product's observed effect.

For each trace, preserve:
- product/work identifier and version;
- source locator and access date;
- inspected component or workflow;
- exact metric/rule/setting, where available;
- what it measures and what it does not measure;
- affected users or entities, if evidenced;
- resulting output or decision;
- evidence status and uncertainty;
- reviewer and review date.

## 5. From mathematical trace to output consequence and execution step

Do not jump directly from a metric to a harm claim. Trace the chain:

**mathematical choice → operational rule → execution decision → observable output → distribution of consequences**

Then identify the intervention point:

**evidence of risk → specific step to change → safer alternative or safeguard → continued production where separable → observed result**

Example of a hypothetical chain:

- A system optimizes task completion time.
- Its workflow removes confirmation steps.
- The task becomes faster for routine cases.
- A less reversible action may be taken without adequate user review.
- The proportionate response need not stop all production: retain the faster path for low-risk reversible tasks, while restoring confirmation or adding a review gate for consequential actions.
- The possible benefit and possible loss must be studied separately; neither is established by the optimization target alone.

A trace can produce benefits, burdens, or both. The study records the evidence rather than assigning moral meaning automatically.

## 6. Retrospective inventory before prospective intervention

Create a baseline inventory of previous products and completed work **before** adding HPM controls to comparable future tasks.

Candidate sources include:
- earlier versions of Rolling Science / OVIP;
- Alnatiq development episodes and prototypes;
- previous human–application workflows;
- other products selected for study where source documentation or reproducible observation is available.

For every candidate, record why it was selected and whether its evidence is accessible. Do not select only failed cases or only successful cases.

### Initial internal candidates — selection for review, not findings

| Candidate | Why it may be useful | Evidence presently available in project records | Important limitation |
|---|---|---|---|
| Alnatiq Flutter development episodes | May expose setup/build priorities, resource consumption, platform assumptions, and the transition to a simpler local HTML approach | Prior conversation/project records describe setup attempts, build barriers, and later HTML work | Not a complete technical log; some quota and time details are user-reported or missing |
| Alnatiq HTML prototype | May expose what was preserved, simplified, deferred, or made locally accessible | Project history describes a one-file local prototype and its intended features | Source and runtime behaviour need a separate version-specific audit |
| OVIP / Flow Workbench | May expose how task completion, contribution, decisions, provenance, and local storage are represented | Prior source review recorded manual task/capsule handling and local JSON/localStorage patterns | Source inspection is not equivalent to live usability or outcome testing |
| Visitor Portal / AI Application Café | May expose defaults around visitor effort, contribution, reporting, and public handoff | Prior source review described local report generation and separate public issue handoff | Deployment and real visitor behaviour were not established by source inspection alone |

This inventory is provisional. It does not claim that the candidates have been fully audited or that HPM was wholly absent from their production.

## 7. Retrospective coding of HPM presence

For each historical episode, classify the status of harm-prevention reasoning at the time:

- **EXPLICIT:** a harm/loss consideration was recorded and demonstrably influenced a decision.
- **IMPLICIT_EVIDENCED:** a preventive action occurred and evidence supports the connection, although it was not labelled HPM.
- **PRESENT_BUT_UNTRACEABLE:** participants report that prevention was considered, but the decision trail is unavailable.
- **NOT_RECORDED:** inspected records contain no explicit HPM trace; this is not proof that no prevention occurred.
- **UNKNOWN:** the available evidence cannot determine the status.

Do not label an old work episode “without harm prevention” solely because it lacks the term or a formal record.

## 8. Prospective comparison after the baseline

Only after the retrospective inventory is sufficiently described should the project run comparable future work with explicit HPM.

Comparison design:
- Compare task episodes of similar type, complexity, consequence, source availability, and resource constraints.
- Preserve the original baseline output and process records.
- For prospective episodes, record HPM considerations before the relevant execution decisions.
- Record the exact step changed by HPM, not merely that HPM was mentioned.
- Compare outputs and production paths on separate dimensions.
- Report new costs or harms introduced by preventive controls.
- Keep safe, separable work moving when a specific risky step is paused or modified.
- Treat unmatched cases as descriptive case studies, not controlled comparisons.

Candidate comparison dimensions include output quality, unsupported additions, loss of context, resource consumption, user effort, rework, handoff failure, recovery, residual risk, local-language coverage, provenance completeness, unnecessary delay, and work safely continued during intervention.

A difference between historical and prospective cases does not by itself prove causation. Changes in tools, participants, skill, task difficulty, or available evidence may explain some or all of the difference.

## 9. Relationship to the working HPM variables

Use U/L/G/R/T/V as a recording vocabulary where applicable:

- **U:** resource use or consumption.
- **L:** loss or value made inaccessible.
- **G:** gain or useful value created/preserved.
- **R:** recovery or restoration.
- **T:** transformation of form, meaning, access, or function.
- **V:** evidence and verification basis.

Do not force every historical trace into a number. Record the unit, boundary, method, time horizon, and evidence status. Keep unlike dimensions separate. A null or unknown value is not zero.

The retrospective task is to discover which dimensions existing product mathematics already represents and which it leaves unrepresented. HPM is then examined as a possible additional or corrective representation, not assumed to be a replacement for all existing mathematics.

## 10. Safeguards against damaging the current project

Before applying any HPM intervention to a live workflow:

1. Preserve a baseline copy/version and its source record.
2. Do not remove existing useful metrics merely because they belong to output/gain mathematics.
3. Add harm/loss observations in parallel until evidence supports a change.
4. Make irreversible or scope-expanding changes subject to human authorization.
5. Avoid extra questions or logging that impose unnecessary user effort or privacy risk.
6. Do not block ordinary reversible work without a reason proportionate to the risk.
7. Record prevention overhead and any new burden created by the control.
8. Keep the original and HPM-informed process distinguishable for later comparison.
9. When a step presents a material risk, isolate and modify that step rather than stopping unrelated safe work.
10. Prefer reversible trials, staged release, fallback paths, and recovery plans where appropriate.
11. Record both the harm prevented and any harm, delay, or exclusion introduced by the intervention.

## 11. First practical work package

The first work package is a **Mathematical Trace Inventory**, not a new formula or software implementation.

For each selected historical product/work:
- identify the version;
- collect the available specification, source, settings, metrics, and workflow evidence;
- map the trace classes in Section 3;
- classify evidence and HPM presence;
- identify observable output consequences;
- identify the exact execution steps that could have changed under an HPM-informed process;
- record what safe work could have continued while a risky step was corrected;
- record gaps and limits;
- do not score or rank the product overall.

The inventory is ready for review when another reviewer can trace each recorded mathematical feature to a source and distinguish evidence from inference.

## 12. Open questions

- Does the owner intend “رياضيات الناتج” to cover all mathematics that shapes outputs, or specifically the gain/output-oriented mathematical assumptions?
- Which previous product or work episode should be audited first, based on source completeness and research value?
- Which trace classes are genuinely mathematical in the intended framework, and which are operational proxies?
- How should the study represent the same quantity calculated through two approaches, consistent with the user's working description of Helixon, without presuming a final equation?
- What evidence would justify saying an HPM-informed step reduced a loss rather than merely moved it elsewhere?
- What is the least restrictive intervention that addresses a given evidenced or plausible risk while preserving safe production?

## 13. Current status

This document proposes a retrospective research method. No historical product has yet been fully inventoried under this method. No causal comparison has been performed. No HPM metric, composite score, or new equation is adopted here. The governing principle is that HPM changes unsafe or harm-insensitive production steps; it does not prescribe stopping production as a whole. The immediate next action is to select and inspect a bounded historical case, preserving the distinction between documented evidence, user report, inference, and unknowns.
