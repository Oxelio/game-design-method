# Example: functional target without duplicate specification

Status: fictional worked example; no real approval, implementation or playtest.

A small abstract puzzle game has a project-owned rule: a player spends one energy to activate a gate. The rulebook currently authorizes one activation per turn. The design proposal introduces a repeat activation at a higher cost.

## One candidate functional owner

Subject: gate activation. Revision: illustrative A -> B. Authority: Proposed, not accepted.
- Actor: the active player during their turn.
- Initial state: gate inactive; activation count zero; integer energy cannot be negative.
- Proposed B: first activation costs one energy, second costs two, maximum two per turn. Activation succeeds only with sufficient energy and unused allowance.
- Successful activation consumes the cost and increments count exactly once; failed attempt changes neither energy nor count. Turn boundary resets count. Communicate next cost and remaining activations before commitment.
- Non-goals: changing regeneration, gate presentation assets or persistence format.
- Dependencies: turn boundary, energy ownership and gate effect defined by their rule owners.
- Acceptance criteria: at energy 3, two activations leave zero energy and count 2; third fails without mutation. At energy 2, first succeeds, second fails; next turn restores allowance, not energy. Invalid attempts do not consume energy. The player can determine the cost before acting.
- Experiential hypothesis: a more expensive second activation creates a choice about spending limited resources. Unverified; consider a paper comparison against the current rule. Energy economy interactions and final acceptance remain open.

These are candidate rules, not a technical design or approved target. Review the dependency rule owners before functional acceptance. If accepted by the relevant human authority, this same functional owner can be referenced by a software work item, provided it fulfills the adopted SEM contract. A paper game can publish the rule without SEM. A software delivery still requires committed scope, applicable engineering preparation and validation. No duplicate functional spec is needed.

## Boundary checks

A data edit changing second cost to zero is a rule change unless explicitly within authorized tuning bounds. Replacing a decorative icon without changing legibility, semantics or feedback can be content delivery; hiding remaining energy changes the player's information and needs design review. If the build consumes energy twice, that is a conformity issue; if the build conforms but players find the decision uninteresting, investigate design. An observed desirable exploit can motivate a separate candidate change while the accepted rule still governs.

The example is intentionally compact. Complex systems would require additional interaction and acceptance detail; the contract does not impose a universal artifact length.
