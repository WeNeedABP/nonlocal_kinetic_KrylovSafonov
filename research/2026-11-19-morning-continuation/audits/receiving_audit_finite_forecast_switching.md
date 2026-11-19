# Independent audit of finite temporal forecast switching

Date: 19 November 2026 UTC. Auditor: `/root/receiving`.

Source: `../notes/native_finite_forecast_switching_holder.md`,
FSW32 version 1, exact Git blob
`76ec3f849eb91a536934fba015a04d6d635d4979`.

Verdict: **NO_GAP_FOUND**, using AFC32 and the same inherited XIH
sharp-failure and actual-law inputs at their stated scope. The complete
FSW32 source was read. The complete AFC32, UFC32, NDF and XIH sources
were previously read at the exact hashes cited by FSW, and the present
auditor independently checked the UFC and AFC original-source interfaces
in audits `6361ed992a332e785748f3d7547740cf85124b93` and
`e243b04851b800921dc5c5979ddaf5aa50c3210c`.

## 1. The additional class and constants are precise

The number N is fixed before applying the failure reduction. Each
individual coefficient has at most N temporal switches, with no lower
bound on the lengths of its deterministic segments. The forecast pair
and arbitrary Borel multiplier may change at a switch. The estimate
depends on N as well as the original structural tuple. This is strictly
different from simultaneous dependence on several forecast coordinates
or from an arbitrary state-dependent switching rule.

A Galilean kinetic change is monotone and affine in physical time.
It cannot increase the number of switches on the original time range
being used, and AFC3 preserves the exact forecast form on every
remaining segment. Reversing to research time also preserves the count.
The ancient-strip reduction supplies any fixed horizon H_N before the
classical limit; eventually the needed original source strip lies
inside the original time interval. No extension across the original
terminal edge, and no new temporal coefficient segment inside that
strip, is needed.

## 2. The finite interval argument is sufficient

There are N+1 pairwise disjoint open six-unit blocks and at most N
switching times. At least one block has no switching time in its
interior. A switch at its endpoint does not affect either closed
interval `[a+1,a+2]` or `[a+4,a+5]`, which lie strictly inside it.
The coefficient consequently uses one forecast pair throughout those
candidate intervals.

The normalization at the chosen block start is exact:
`L=|b|+|c+b a|>0`, and
`b X+(c+bt)V=L[b_hat X+(c_hat+b_hat(t-a))V]`.
The arbitrary multiplier absorbs L. The normalized pair has absolute
sum one, so UFC applies with its same lower bound 1/8, upper bound
five, and positive elapsed-clock constants. None of these local
constants depends on a, a segment length, or a particular forecast
pair.

There are exactly 2(N+1) candidate good intervals. Choosing a fixed
one on an inner subsequence and again on an outer subsequence is
legitimate and preserves all already converging source and marked-law
identities. No convergence of switch locations, no limiting partition,
and no continuity of the coefficients in their forecast arguments are
assumed.

## 3. Actual source and channel interfaces survive the switches

Within each segment the extension and coefficient repair are in its
own forecast/time/mark variables. The small-mark additive replacement
is the same one as in AFC. Finite interlacing allows Borel temporal
dependence, including the finitely many discontinuities here. Values
at switching times have zero ordinary-time occupation, and no velocity
jump is prescribed at a switch. The fixed-stage phase-density argument
continues to pay all original joint equation/source null sets.

The original classical martingale, literal exits, all receiving values,
and the original growth/uniform-integrability bounds are retained.
The one fixed finite receiving channel J is removed before taking a
limit, independently of the segment index. Its subtraction preserves
each segment's forecast form and residual ellipticity. Thus the
count-augmented likelihood still identifies the exact residual law
required by LSP, rather than a newly chosen law with a convenient
one-time marginal.

On the selected good interval, all earlier switching affects only the
entrance distribution. Conditional on that entrance and its full past,
the future Y family is the already fixed common Markov velocity
family, independent of transformed A and of the immutable tag. NDF
is uniform over the initial state, so no control of the previous
partition is needed for its Fourier bound on that interval.

## 4. Both limits and the final contradiction

The Fourier majorant on the later half of the chosen interval is
uniform in every classical stage and native parameter and integrable
against every polynomial. Original positions are continuous, so the
tagged Fourier transforms pass at each deterministic time in both
limits. Continuous spatial densities follow without a Markov claim
for the limiting law or a velocity/phase-density claim.

Upper-row moments up to the finite horizon H_N retain a positive
fraction of each tag in a compact entrance set. Their constants may
depend on N, exactly as allowed by the theorem. The same uniform
finite-reset tube argument used in AFC gives full spatial support
on the chosen observation interval, and continuous bump functions
pass this lower bound through both limits.

LSP provides the immutable spatial tag for almost every time on that
same finite horizon. Selecting one such time in the positive-length
observation interval gives mutually singular tagged spatial laws,
contradicting their continuous densities and full support. The
inherited STF/STE conclusion is therefore the target's exact
Euclidean estimate with constants depending on the stated tuple and N.

The proof gives no estimate uniform as N tends to infinity and does
not cover infinitely many temporal switches, even between a finite
list of forecast pairs. It makes no inference about FCF's unresolved
source defect for general kernels. The unrestricted target remains open.
