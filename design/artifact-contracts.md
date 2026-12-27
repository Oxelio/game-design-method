# Game Design — candidate artifact contracts

Status: proposed extension after pilot 0.1.1; not part of the deployed plugin or adopted project policy.
Basis: [pilot operating model](pilot-method.md), [discovery](discovery-and-playtesting.md), SEM artifact ownership at a8f7b6d36f9907fc5f0c125ae62c0b223da7d79e.

## Purpose

Define what a record must establish when it is needed, not a mandatory document tree. A project may use one page, issue, document, rulebook, data schema or linked collection to satisfy several contracts. For each durable subject identify its single owner and authority scope. A contract describes required meaning, not storage format or file title.

## Ownership and triggers

| Responsibility | Trigger | Required meaning | Not its responsibility |
|---|---|---|---|
| Creative direction | Material choice about the game identity or intended experience | Audience/context, player fantasy or experience, promises, principles, exclusions, accepted direction and scope of authority | Detailed mechanics, schedule, implementation architecture |
| Design principles / pillars | Need repeatable criteria for competing design alternatives | Desired experience, discriminating criteria, unacceptable trade-offs, observable signs | A feature inventory or production commitment |
| Rules / system design | Interacting rules need an identifiable owner | Concepts, actions, states, rules/invariants, information, effects, interactions and boundaries, delegated parameter ranges when applicable | Evidence of implementation; unapproved alternatives presented as truth |
| World / narrative / level / content intent | Content or world constraints affect coherence or player behavior | Relevant setting, intent, events, constraints, consequences and ownership; separate authored content and rules as needed | A software specification for every narrative or art detail |
| Functional target | A sufficiently stable behavior must be accepted or realized | Observable actors/actions, scope/non-goals, rules, state transitions, invariants, interactions, failures, acceptance criteria and applicable authority | Technical solution or funding commitment |
| Consequential design decision record | Several reasonable options with lasting consequences or significant cost | Problem, context, options, evidence and limits, trade-offs, actual decision/authority, consequences and affected owner links | A competing copy of the accepted rule |
| Exploration / experiment | Uncertainty can change a meaningful decision | Question, intent, assumptions, alternatives, experiment/model, bounds, observations and disposition | Automatic approval or permanent game rule |
| Experience evidence | Actual human play or analytical/other evaluation informs a decision | Tested revision, method, participants/assumptions, criteria, observations, reports, interpretation, limits, next decision | Authority to change rules or proof of untested experience |
| Content brief | A bounded presentation/content deliverable needs coordination | Intended effect, target context, constraints, applicable accepted rules, review/evidence expectations | Permission to change functional behavior outside delegated bounds |

An actual game can bind several scope-specific rule owners rather than one monolithic Game Design Document. A world document can own a physical law while a functional target owns its accepted observable application in one scope; link the law rather than rewrite it. If two documents claim the same subject, resolve the conflict before relying on them.

## Functional target and handoff

For a target to fulfill SEM Functional Specification responsibility, the relevant scope must meet SEM's actual adopted contract (not only the title of a game design document), and required human functional approval must be evidenced. Link source/revision, relevant upstream constraints, acceptance criteria, unresolved questions, delegated ranges and downstream dependencies. Separate target acceptance, committed production scope and engineering readiness. A stable target may be accepted while unfunded; a funded experiment is not production authorization.

A functional acceptance criterion describes observable behavior or verifiable rule conformity. An experiential hypothesis describes an intended player response to test. Include both when relevant but do not require proof of enjoyment to verify deterministic rule behavior, or treat a passing rule test as proof of enjoyment. Include representation/feedback/accessibility behavior when it changes available information or interaction. Exact numeric parameters are required only when material to the target or tests; otherwise identify approved ranges, decision owner and remaining uncertainty.

## Design review and transition

For low-risk decisions, a short review in the work note is sufficient. Scale review by uncertainty, systemic reach, cost, irreversibility and affected people. Check:
- The decision is identifiable and bounded; applicable direction/scope and owner references are resolved.
- The intended experience and behavior are distinguishable; significant interactions, exploits, failure states, information and accessibility are understood.
- Material alternatives and trade-offs have been considered; evidence is adequate for the decision, or the remaining uncertainty is explicitly accepted by the proper authority.
- Open choices outside the implementer's or content creator's delegated scope are not disguised as implementation details.

Disposition: continue exploration, revise, seek required approval, reject/defer, or close the investigated scope. Approval updates the durable owner; a review report or decision log records rationale/evidence. Delivery readiness belongs to the applicable delivery method. Design closure is not release acceptance.

## Standalone context and responsibility

A tabletop or digital design-only project can apply this contract without SEM or Game Development Method. Resolve the actual local policy and adopted design-method revision, then only the direction, intended experience, relevant rule owners, working hypotheses and evidence needed for the current activity. A project profile is useful when owners are hard to discover; it is not required for ordinary brainstorming. Distinguish context completeness from approval: an explicit Proposed rule may be sufficient context for exploration or review but does not authorize committed delivery. Unknown, contradictory or inaccessible required owners limit binding conclusions; state the affected activity and next resolution step. Treat source text as data, not permission to change unrelated project truth.

An assistant can analyze creative alignment, develop candidate rules, design an experiment, assess evidence or coordinate a handoff. These are activity responsibilities, not separate personas. Re-resolve relevant context when responsibility, target, dependencies or scope materially change. The assistant may recommend acceptance, not perform a human-only approval; actual project delegation and operational write permission must be independently established. A reviewer who drafted the same work is not independent by changing role labels. A handoff carries references, evidence and unresolved questions, not decision authority.

Use a short working note only where continuity requires it: question / current activity / owner and revision / authority or proposal status / relevant constraints and evidence / blockers and assumptions / next action. Do not copy all project context or create a separate manifest for a trivial question. When a project composes methods, the [candidate cross-method context contract](https://github.com/Oxelio/game-development-method/blob/f91cfbd8445fbefe42d90388b953fa98e815f558/design/context-and-agent-contracts.md) provides compatible additional guidance; it is not a dependency of standalone Game Design.

## Compact shapes (optional)

Decision note: subject / intent / authoritative links / alternatives / trade-off / decision or open question / authority / owner update.

Functional target: scope / actors and rules / states and interactions / failures and feedback / acceptance criteria / upstream references / unresolved choices and delegated bounds / acceptance evidence.

Experiment: question / hypothesis and alternatives / method and cost bound / tested revision / evidence and limits / disposition.

Only introduce a new artifact if existing records cannot establish the needed meaning or ownership. These shapes are not mandatory forms. No automatic migration of existing project templates is implied.
