# Discovery and player-experience evidence
Status: experimental proposal; 2026-12-27.
Basis: [foundations](foundations.md), shared source register S01, S03–S05, S09, S13–S18, and [cross-method contract](https://github.com/Oxelio/game-development-method/blob/main/design/authority-and-work-contract.md).

## 1. Start with a decision, not a document
State the intended experience, the uncertainty and the decision that evidence could change. Identify relevant direction, audience, constraints and existing rules. Consider alternatives (including no change). Separate the hypothesis about a mechanic from the rule that would be approved if the hypothesis were supported.

Example: players should feel that taking a risky shortcut is a deliberate trade-off. Hypothesis: visible but uncertain costs produce deliberation rather than indiscriminate avoidance. Do not equate reported enjoyment with the intended tension.

## 2. Choose the smallest sufficient investigation
| Question | Candidate technique | Limit |
|---|---|---|
| Can players understand the options and consequences? | Observe first encounters; neutral follow-up or think-aloud if appropriate. | Explanation can alter play; distinguish spontaneous behavior from prompted behavior. |
| Do rules create the intended decisions? | Paper prototype or instrumented digital prototype; compare variants. | Prototype fidelity and participant selection affect transfer. |
| Does a system have a structural exploit or dominant strategy? | Analytical model, simulation, repeated human play. | Model assumptions and scripted agents do not establish player experience. |
| Does the pacing or atmosphere work? | Representative integrated sequence, silent observation and retrospective interview. | Isolated graybox may omit essential presentation. |
| Can target players access and control the experience? | Review applicable accessibility guidance, test with relevant participants where feasible. | A checklist is not proof of accessibility or legal compliance. |
| How frequent is a problem? | Defined behavioral metric and suitable sample; segment by relevant player characteristics. | Frequency alone does not explain motivation; small convenience samples are not population estimates. |

Choose fidelity by the question, not by phase. Define a time/cost bound, build or rule revision, participants or model assumptions, procedure, evidence criteria, confounds, and a stopping condition proportionate to risk. A solo developer can record all this in one short work note. Protect participants and recordings: informed consent, appropriate safeguards, minimization, retention, access, and applicable policy. Avoid collecting data that is not needed for the decision.

## 3. Observe, interpret, decide
Keep these separate:
- observation: what occurred and under which conditions;
- participant report: what the participant said or rated;
- interpretation: plausible explanations and competing explanations;
- limitation: sampling, fidelity, intervention, learning, order or measurement effects;
- disposition: continue, revise, retest, defer, reject or propose adoption.

Do not turn every suggestion from a participant into a requirement. Investigate why a problem occurred and whether resolving it advances the intended experience. A negative result can close an experiment successfully. Missing evidence is not positive evidence; simulations and AI-generated participants cannot establish human enjoyment.

## 4. Transition from discovery to delivery
If a result justifies a candidate functional change, specify the behavior and material interactions, edge cases, acceptance criteria and remaining uncertainty in the appropriate project owner. Seek required authority; a project may combine these in one artifact. Reference the same functional owner for engineering delivery rather than duplicate it. Production decides whether and when to commit resources. For retained prototype code, use appropriate engineering preparation and validation.

Review the integrated result for both compliance and experience. A compliant but disappointing result returns to design; noncompliance routes to correction. Re-open product investment when the cost or opportunity changes.

## 5. Compact experiment record (optional shape)
- Identity and question; target decision and intended experience.
- Hypothesis and alternative; relevant owner references.
- Bound, prototype/rules revision, method, participants/assumptions, evidence and stopping condition.
- Observations, reports, interpretation, limits.
- Disposition and next owner/action.

Use this shape only if it helps continuation or evidence traceability. No requirement for a new file per test, a universal participant count, an engagement score or a mandatory sequential phase.

## 6. Proposed pilot
Use one reversible mechanic with a baseline and an alternative. Ask an independent facilitator to run a small formative trial, record observed decisions and interview evidence, measure preparation and analysis effort, then evaluate whether the method improves the decision relative to an informal baseline. Avoid interpreting this pilot as proof of overall game quality. See the [shared evaluation plan](https://github.com/Oxelio/game-development-method/blob/main/research/evaluation-plan.md).
