# Algorithm notes

The game tree enumerates rank triples rather than individual suits, retaining
the exact probability of each physical deal. Both private cards and the
future board are stored in the simulator, but information-set identifiers
include only the acting player's private rank, visible board, and betting
history. No strategy decision has access to the other player's rank.

## Counterfactual updates

For each decision node, the reach of its information set is factored into
the independently accumulated probabilities of the two players and chance.
The policy is held fixed during a regret pass. Terminal values are propagated
backward by taking action-weighted expectations.

For an action a at an information set I owned by player i, instantaneous
regret sums across nodes in I:

    delta(I,a) = sum_h chance(h) * opponent_reach(h) *
                         (action_value_i(h,a) - node_value_i(h))

Vanilla CFR adds this to cumulative regret for both players simultaneously.
CFR+ updates one player at a time, clips cumulative regret at zero, and
weights the average strategy linearly by iteration (with optional delay).
Average policy weights use the acting player's own reach; the chance
factor is constant in aggregate for a fixed information set and cancels
when normalizing. Unvisited sets fall back to a uniform legal policy.

## Exploitability

For each player, calculate an optimal unilateral response to the other
player's fixed strategy, choosing one action per information set rather
than per individual state. Sum weighted action values using opponent
reach and chance, then choose the maximizing action from those totals.
The expected response value is calculated exactly over every chance deal.

Exploitability is half the sum of the two players' best-response payoffs
(the average unilateral improvement in a zero-sum game). Units are virtual
chips per hand. Zero means equilibrium for the specified toy game. It does
not mean the bot can win every hand, or that it solves full Texas Hold'em.

## References

- Zinkevich, Johanson, Bowling, and Piccione (2007), *Regret Minimization
  in Games with Incomplete Information*, NeurIPS.
- Tammelin (2014), *Solving Large Imperfect Information Games Using CFR+*,
  https://arxiv.org/abs/1407.5042.
- Southey et al. (2005), *Bayes' Bluff: Opponent Modelling in Poker*, UAI.

All algorithms in this repository were implemented for this educational
exercise, not copied from an existing solver.
