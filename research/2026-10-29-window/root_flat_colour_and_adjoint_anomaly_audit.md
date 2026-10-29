# Independent checks of flat-colour action and the adjoint anomaly

Date: 2026-10-29. Reviewer: `/root`.

Candidate versions:

- FCR, `binary_flat_colour_action_reduction.md`,
  `3b373c391ae9df04b915687de6cb85dfba05c268`.
- SEA, `coupling_small_energy_adjoint_anomaly.md`,
  `c25d677f7c590faa12a5b9ecc414ffd1de3b6a3d`.

**Verdict: NO_GAP_FOUND** in their stated auxiliary claims. Both files
were read in full. Neither candidate supplies the remaining transition
action estimate or a full small-source counterexample.

FCR retains the original true square-integrable martingale M and
initial tag I. A fixed C2 bounded clip has a Taylor remainder bounded
by C|Delta M|^2; the continuous Ito term is paid by the continuous
quadratic variation. Hence the expected total variation of its actual
drift is O(alpha), with all receiving marks retained.

On a flat classical colour state, every receiving increment of the
clipped field has the same sign. This gives the scalar comparison
lambda|L_1 F|<=|L_k F|<=Lambda|L_1 F| and the original-law O(alpha)
replacement debit for every bounded positive scalar reference there.
The Rayleigh quotient preserves only this one field's action.
It does not preserve the generator on all tests, the original path
law, or a source estimate under a hypothetical different law.

The active-mark estimate uses |w|^sigma<=R^sigma to compare its
critical logarithmic weight with the full original Levy weight.
Its field-increment weight and original-law average remain explicit.
It is not CWH's unweighted uniform row hypothesis.

For each intermediate level a, the positive-part martingale
compensator is nonnegative and its expectation is the difference of
the two endpoint positive-part expectations. Comparing both to the
same unchanged initial I gives O(alpha). These are genuine convex
level-crossing budgets, including continuous local time; they do not
bound an arbitrary linear generator action on a rare transition set.
The clip also need not retain the original sharp Holder prefactor,
and FCR correctly leaves the trace limits attached to the original U.

SEA's calculation was checked directly. The oscillation amplitude
n^-sigma makes the full squared jump energy O(n^-sigma), whereas
multiplication of L_sigma cos(nv) by 1+epsilon cos(nv) leaves a
nonzero mean through cos^2(nv). The explicit source has only cos(nv)
and cos(2nv) modes, so every fixed smooth velocity test misses it in
the limit. At cos(nv)=0 the full source equals m'(t); its supremum
therefore does not tend to zero.

For the v-only scalar coefficient, psi_n=phi/(Z_n a_n) has a paid
transpose Z_n^-1 L_sigma phi and detects that source. Common compact
supports, bounded test heights and separated means suffice for the
ECR argument even if those means depend on n. A spacetime-dependent
version would introduce the uncontrolled transport derivative of the
test, exactly as SEA states.

These two notes locate the useful extra structure precisely: the
original full source and unclipped martingale remain stronger than
fixed tested-source convergence, while flat-colour action is already
cheap. The unresolved contribution lies on intermediate colours and
cannot be deleted by rarity or velocity energy alone.
