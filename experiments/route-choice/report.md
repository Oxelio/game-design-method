# Experiment GD-EXP-001 — route choice under uncertainty

Status: executed analytical prototype; interpretation and next design remain proposed.
Date: 2026-12-27. Method: [Game Design pilot 0.1.0](../design/pilot-method.md), distributed source commit 64c2b0658deb0095326d52e34e21805ef728a518. This is a generic invented game, not a feature or rule of an adopting project.

## Decision and intended experience

Can a low-cost model eliminate a structurally dominant choice before investing in a human playtest? Intended experience: deliberate risk-taking and meaningful changes of strategy depending on the remaining supplies and time. Structural criterion (defined for this exploratory analysis): among reachable decision states, both actions should be uniquely optimal in at least one state for a rational agent maximizing terminal win probability. This is a necessary screening heuristic for this specific hypothesis, not a general definition of meaningful play. Assess difficulty separately rather than accepting a trade-off merely because dominance disappears.

## Rules and method

A player begins with zero supplies and takes three route decisions. Win if final supplies are at least seven. The safe route adds two supplies. The risky route adds four with independent probability 3/5. Baseline: failure still adds two. Alternative: failure removes one, floored at zero. No other objectives, choices, resources, opponents, early termination or costs are modeled. The agent observes the current state, knows the probabilities, and maximizes probability of victory; it may adapt future actions to earlier outcomes.

Run `python experiments/route-choice/route_experiment.py`. The standard-library program uses exact rational dynamic programming, enumerates every state reachable under either action, and runs six assertions. It sweeps targets 6, 7, 8, 9 and failure gains +2, 0, -1, -2. Reachable-state counts are unweighted and do not represent choice frequencies. Some reachable states have zero chance to win; ties are not evidence of meaningful choices.

The first execution failed an incorrect expected alternative probability (21/25). Inspection and an independent hand derivation established 93/125: after taking the risky first route, success allows two safe steps; failure requires two risky successes, so 3/5 + (2/5)(3/5)^2. The assertion was corrected. Subsequent execution completed successfully. The checked local source Git blob is b46c4cb2b4b33abb2a19961e237884d70a24b14e; the generated stdout JSON SHA-256 is 8c45d858dcb8204cce6e84b14ed3432f1452a575770192d73d49a27e016966c9 (LF text). No random seed is needed.

## Results

| Rules (target 7) | Safe uniquely optimal | Risky uniquely optimal | Tie | Optimal win probability |
|---|---:|---:|---:|---:|
| Baseline (+2 on failure) | 0 | 3 | 3 | 117/125 = 93.6% |
| Alternative (-1 on failure) | 2 | 4 | 5 | 93/125 = 74.4% |

In the baseline, the risky route weakly dominates the safe route: even failure provides the same immediate gain. In the alternative, safe and risky decisions are both uniquely optimal in some reachable states, with a 19.2 percentage point drop in optimal win probability. For instance, with two turns left and four supplies, safe guarantees victory while risky gives 21/25. With one turn left and four supplies, only risky can win (3/5). At the initial state, risky remains optimal (93/125 versus 3/5 if safe is chosen first). The experiment supports state-dependent strategy, not an assertion that the opening offers a balanced choice.

### Sensitivity

| Target | Failure +2 | Failure 0 | Failure -1 | Failure -2 |
|---:|---:|---:|---:|---:|
| 6 | 100% | 100% | 100% | 100% |
| 7 | 93.6% | 74.4% | 74.4% | 74.4% |
| 8 | 93.6% | 74.4% | 74.4% | 74.4% |
| 9 | 64.8% | 36% | 36% | 36% |

A win probability of 100% at target six is achievable with three safe actions, so reducing the target as a difficulty fix risks removing the need for the core choice. Losses of zero, one and two have identical initial optimal probabilities for this small parameter grid but distinct reachable-state structures. Do not select a rule based on initial win rate alone.

## Interpretation and disposition

Reject the baseline for this intended trade-off. Keep alternative loss values as candidates for formative testing, not approved rules. Further analytical work should consider the forced initial choice, probability-weighted visits under plausible non-optimal policies, and whether the consequence is perceived as fair. A more complex model is not justified until the simple paper experience is observed.

Next useful experiment: three route cards per variant, a visible supply track, a ten-sided die or six-out-of-ten draw with replacement for the stated success probability, and an independent facilitator. Show probabilities and identical target; counterbalance variant order, collect choices/reasons and observed understanding without coaching, and note outcome/luck effects and perceived agency separately. Use consent and record only necessary data. A small formative sample cannot estimate population preferences. The model supplies structural evidence only; it cannot establish tension, fun, difficulty perception or method effectiveness.

## Method feedback

A single experiment note and a 60-line executable model were sufficient. The initial mistaken assertion illustrates why executable evidence and independent reasoning are preferable to intuition alone. No Functional Specification, GDR, Technical Design or SEM production workflow was required for this bounded disposable investigation. Record the hypothesis, criterion, model assumptions, evidence and decision. The method should make explicit that passing a model criterion may coexist with a new design risk. No human playtest, field validation, measured productivity comparison or approved functional decision occurred. The [formative playtest kit](playtest-kit.md) provides the participant-facing rules and neutral observation record for the next experiment.
