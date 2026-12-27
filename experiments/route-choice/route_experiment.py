"""Exact finite-horizon rule experiment. No human players or playtest data."""
from fractions import Fraction as F
from functools import lru_cache
import json

SUCCESS = F(3, 5)
HORIZON = 3


def evaluate(target: int, failure_gain: int, initial: int = 0):
    @lru_cache(None)
    def value(turns: int, supplies: int) -> F:
        if turns == 0:
            return F(supplies >= target)
        return max(actions(turns, supplies).values())

    def actions(turns: int, supplies: int) -> dict[str, F]:
        return {
            'safe': value(turns - 1, supplies + 2),
            'risky': SUCCESS * value(turns - 1, supplies + 4)
            + (1 - SUCCESS) * value(turns - 1, max(0, supplies + failure_gain)),
        }

    # Enumerate reachable states under both choices, not just the optimal policy.
    states = {initial}
    decisions = []
    for turns in range(HORIZON, 0, -1):
        following = set()
        for supplies in sorted(states):
            scores = actions(turns, supplies)
            best = max(scores.values())
            optimal = [name for name, result in scores.items() if result == best]
            decisions.append({'turns_left': turns, 'supplies': supplies,
                              **{k: str(v) for k, v in scores.items()},
                              'optimal': optimal})
            following.update((supplies + 2, supplies + 4, max(0, supplies + failure_gain)))
        states = following
    return {'target': target, 'failure_gain': failure_gain, 'initial_supplies': initial,
            'optimal_win_probability': str(value(HORIZON, initial)),
            'unique_safe_states': sum(d['optimal'] == ['safe'] for d in decisions),
            'unique_risky_states': sum(d['optimal'] == ['risky'] for d in decisions),
            'tie_states': sum(len(d['optimal']) == 2 for d in decisions),
            'decisions': decisions}


def main():
    baseline = evaluate(7, 2)
    alternative = evaluate(7, -1)
    assert baseline['unique_safe_states'] == 0
    assert alternative['unique_safe_states'] > 0 and alternative['unique_risky_states'] > 0
    assert baseline['optimal_win_probability'] == '117/125'
    # At the first risky choice, success permits two safe steps; failure
    # requires two more risky successes: 3/5 + (2/5)*(3/5)**2.
    assert alternative['optimal_win_probability'] == '93/125'
    assert all(F(d['safe']) <= F(d['risky']) for d in baseline['decisions'])
    assert sum(alternative[k] for k in ('unique_safe_states', 'unique_risky_states', 'tie_states')) == len(alternative['decisions'])
    sensitivity = [evaluate(t, f) for t in (6, 7, 8, 9) for f in (2, 0, -1, -2)]
    print(json.dumps({'model': 'three-leg supply route', 'success_probability': str(SUCCESS),
                      'horizon': HORIZON, 'baseline': baseline, 'alternative': alternative,
                      'sensitivity': [{k: v for k, v in case.items() if k != 'decisions'} for case in sensitivity]}, indent=2))


if __name__ == '__main__':
    main()
