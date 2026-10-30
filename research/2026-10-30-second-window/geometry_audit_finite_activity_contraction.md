# Independent audit: finite-activity contraction diagnostic

Date: 2026-10-30. Auditor: `/root/matrix_source_trace`.
Source: `clock_finite_activity_contraction_diagnostic.md`, blob
`5e7ee35f3a0b303d41a81c46001b3cb5530dc201`.
Outcome: **NO GAP FOUND in the actual diagnostic or its quantitative
entropy lower bound.** The process is outside the exact target.

## FAC1. Actual singular source and exact escape

The centered Gaussian compound-Poisson process has X'=V and finite
physical jump activity. Before its first jump, its whole weight is
G=1 and X=V=0. Thus the old spacetime measure has the stated positive
no-jump atom exp(-lambda t)dt delta_0(dx). The accepted first-jump
weight is precisely 1/2, giving the positive source mass displayed in
FAD2. Its position remains zero at the receiving instant and its
accepted velocity has magnitude in (1,2).

After an accepted birth, every subsequent partial sum of velocity
increments is nonzero almost surely. The first accepted increment has
a continuous truncated Gaussian law; convolution with later independent
Gaussian marks preserves continuity. Countably many such partial sums
still have no zero with probability one. Between jumps, X therefore
has a nonzero affine slope and only isolated zeros; the jump times
themselves form a null time set. Tonelli with the nonnegative discounted
weight proves N_h(E)=0 for every h. This is exact occupation escape,
not merely a bound at one deterministic time.

## FAC2. The quantitative FAD2a estimate

For t in the smaller fixed band, a first jump at r=t-lag with
lag in [h,2h], positive mark w in (1,2), and no further jump by t has
joint time factor

    lambda exp(-lambda r)exp(-lambda(t-r))dr
                                      =lambda exp(-lambda t)dr.

Its position lies in [h,4h], and its recent weight equals
exp(-lag/h)/(2h). Thus integrating lag gives the strictly positive
constant (exp(-1)-exp(-2))/2 times the fixed rate, no-jump factor,
and mark probability. Integrating t yields N_h(A_h)>=c_0>0 uniformly
in small h.

For the OLD law, condition on all its jump times before t. With at
least one jump,

    X_t=sum_j(t-t_j)w_j

is centered Gaussian of variance sum_j(t-t_j)^2, at least
(t-t_1)^2. Its probability in an interval of length 3h is therefore
at most C min(1,h/(t-t_1)). The no-jump atom does not belong to
[h,4h]. Integrate the first-jump density lambda exp(-lambda r), and
use G<=2, to obtain

    mu_t([h,4h])<=C integral_0^t min(1,h/(t-r))dr
                    <=C h[1+log(T/h)].

These bounds are uniform on the smaller fixed time band. Later jumps
do not invalidate the variance lower bound. Any common velocity
observation preserves the base-event masses.

The exact-base recent measure is dominated by the old measure through
h n_h<=mu. Log-sum on A_h gives

    integral_(A_h) n log(n/m)>=N_h(A_h)log(N_h(A_h)/mu(A_h)).

For small h the denominator tends to zero; N_h(A_h)>=c_0 and the
uniform total recent mass bound yield the stated lower bound
c_0 log(1/[h(1+log(T/h))])-C. On the complement use
n log(n/m)>=-m/euler. The finite old spacetime mass pays this constant.
Thus the asserted logarithmic divergence is a genuine evolving-law
calculation, not a frozen-prior or count-only entropy comparison.

## FAC3. Scope relative to the original problem and the remaining gate

The Gaussian finite-rate row is even, has all the moment bounds used
in the rational-score estimates, admits its ordinary Gaussian bridge,
and has finite total operational clock length. Actual physical time
between jumps is explicitly retained. No continuous inverse of an
infinite-activity clock is attributed to this example.

The physical accepted source, its bounded-increment observation
domination, source/death balance, and exact recent escape support the
same logarithmic gate. They coexist with the divergence just proved.
Thus the paid upper-activity, bounded-score, finite-channel and
finite-clock-size facts alone cannot imply the missing strict current
contraction. The next estimate must invoke further structure absent
here; within the already clock-truncated research route, the stable
small-mark lower intensity is the proposed such structure.

The example's kernel has finite total mass and Gaussian tails. It
fails the authoritative stable lower bound, in particular at small
increments, and is NOT an admissible counterexample to the Holder
target. Its methodological conclusion and that limitation are both
stated explicitly and preserved by this audit.

The contemporaneous `root_final_continuation_obligations.md` was also
reviewed against repaired ABV and RDG. It correctly retains fixed-box
inward adjoint directions, the unpaid normalized source-cost/value
obligations, the same static clock label, and the missing strict
finite-strip/physical-diagonal improvement. No material overclaim
was found in that navigation summary.
