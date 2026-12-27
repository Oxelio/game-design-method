# Game Design Method — pilot operating model

Status: Experimental proposal, 0.1.0. Not a validated standard or adopted project policy.
Basis: foundations.md, discovery-and-playtesting.md, and the shared Game Development Method research register.

## Scope and invariants
Own the method for creative direction, game rules, systems, content intent and experiential discovery/validation. Project owners own actual decisions. Works for tabletop and digital games. No engine, mandatory GDD, separate agent per role or software-method dependency for paper games.
- Start from player experience, project constraints and the decision to make. Analyze mechanics, interactions and expected dynamics; test actual experience. MDA is a useful lens, not proof.
- Distinguish candidate rule, accepted target, effective published rules/observed build and evidence. Approval is scoped, not a workflow state or funding commitment. A conversation or prototype cannot create canon.
- Preserve direction, scope, rules and dependencies. Surface conflicts; return to the owner rather than inventing missing truth.
- Use the cheapest sufficient evidence. Depth scales with uncertainty, systemic reach, cost, harm and reversibility, not team size. Quick: local/reversible; Standard: meaningful bounded change; Complex: major alternatives, uncertain direction, broad dependencies or costly commitment.

## Work classification and routes
Identify primary intent before deciding artifacts. A mixed request can have linked work when ownership, risk or deliverable actually differs.
| Intent | Candidate route | Exit |
|---|---|---|
| Capture idea | Idea; record only if useful | Clarify question, defer or drop |
| Discovery / experiment | Idea -> Exploring -> Done; repeat as needed | Evidence and disposition, including rejection or unknown |
| Creative direction / rule decision | Exploring when needed -> Designing -> Awaiting Approval when required -> Done | Accepted target integrated or explicit non-adoption |
| Functional change | Designing after sufficient discovery -> Awaiting Approval for human functional acceptance -> Done for design scope | Rules, interactions, failures, acceptance criteria and known uncertainty; handoff if funded |
| Experience evaluation / balancing | Exploring -> Designing if a change is needed; route approval separately | Evidence, interpretation, limits and decision |
| Content intent | Designing -> applicable acceptance -> Done for design scope | Brief and constraints for content creation; avoid unnecessary software specification |
| Clarification of existing rule | Resolve authoritative source; if meaning changes, reclassify | Meaning-preserving correction or explicit new decision |

These state names are compatible candidates for design work, not a replacement for SEM's Work States. Work scope determines Done: design completion is not implementation, playtest success or release. Exploratory prototypes may be built and tested while Exploring. Reopen or link work when evidence invalidates an upstream decision. Record stopped/deferred disposition explicitly; never mark an undelivered commitment as delivered.

## Activities and depth
For direction: clarify audience, intended outcomes, principles, constraints and conflicts; compare alternatives. For systems: define player actions, state, resources, feedback, rules, invariants, dependencies, incentives, edge cases and emergence as relevant. For narrative/world/level/content: establish intent and coherence, material rules, consequences and presentation needs. Do not prescribe technical realization. Escalate real feasibility constraints.
For discovery: identify uncertainty and alternative, experiment scope and cost, prototype/rule revision, participants or assumptions, procedure, evidence criteria, confounds and stopping condition. Observe behavior and participant reports separately from interpretation. Do not fabricate participants, results or approval. Simulations help reason about behavior, not human enjoyment. Use consent, minimal data and applicable participant safeguards.
For review: check coherence, scope, functional completeness, dominant strategies, accessibility and dependencies proportional to risk. A compliance pass does not demonstrate a satisfying experience. If approved behavior is violated, route defect; if behavior matches but experience is poor, investigate design.

## Roles and authority
Game Director owns creative alignment proposals; Designer develops rules/targets; Researcher evaluates evidence; Coordinator routes work and context. These are responsibilities, not mandatory people or personas. A human with applicable project authority accepts consequential direction, rules or functional targets; do not infer acceptance from tool access or record it on their behalf. Production investment and release authority are separate. Engineering owns technical means under authorized targets, not silent rule changes. Project policy defines delegated local decisions and owners.

## Context and records
Resolve project vision, pillars/experience, scope, current relevant rules and accepted targets, applicable constraints, existing evidence and work owner. Load only relevant sources and revisions. Expose unresolved authority or missing context; exploration may proceed with labeled assumptions but binding decisions and delivery must not bypass blockers.
One work note is sufficient for low-risk work. Create durable artifacts only when needed: direction owner for intent, design/rules owner for approved behavior, decision record for consequential alternatives/rationale, functional specification for a stable funded software target when needed, experiment record for question/evidence/disposition. One artifact may satisfy multiple responsibilities with explicit scopes. Evidence is not a rule owner. Reference rather than duplicate. Preserve project documentation conventions until adoption is explicitly approved.

## Handoff and gates
For a software-bound target provide owner/revision, human approval where required, observable behavior, state/invariants, failures/edge cases, dependencies, constraints, acceptance criteria, residual uncertainty and authorized scope. A game design document may satisfy SEM Functional Specification responsibility if the project's binding and SEM contract are met. Do not require a second specification. SEM owns software execution; game design receives feasibility feedback and experiential evidence. A disposable prototype does not authorize production code reuse.
Before a design decision: required sources and authority resolved, material alternatives and risks understood; evidence sufficient for the decision or uncertainty explicitly accepted by the proper authority. Before closing: record result, limits, owner integration/disposition and remaining work. No blanket requirement for formal gates or a separate document for small exploratory decisions.

## Practical output
Give primary intent, depth when relevant, known owner/authority, focused analysis, missing facts, smallest useful next activity and expected evidence. Suggest one optional record if continuation needs it. For pure brainstorming remain lightweight; for accepted work distinguish proposal from project truth. Never present this pilot as established project policy.
