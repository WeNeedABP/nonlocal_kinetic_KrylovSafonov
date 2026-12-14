# Independent reconstruction of the positive-floor rare-feature estimate

Date: 24 November 2026 UTC. Auditor: /root/challenge.
Source: ../notes/reserve_positive_floor_rare_feature_current.md.
Exact source blob: b59465581d0f790985bdf347b24e49c337811972.
Identifier: audit of **PFR38**, version 1.

CANDIDATE_VERSION: b59465581d0f790985bdf347b24e49c337811972
REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate collaborating-agent written
reconstruction. The auditor contributed the near-parallel investigation
and had discussed the positive-floor mechanism with the author, so this
is independent checking of the completed proof, not independent discovery.
SCOPE_CHECKED_AND_NOT_CHECKED: actual two-source optimized amplitudes,
copy Fisher asymptotic, canonical receiver derivatives, full paired
stable current, material and native-energy tails, and Gaussian current.
No original native history, source-feasibility realization, or PDE
counterexample was checked or claimed.
VERDICT: **NO_GAP_FOUND** in the stated static scope.
This is a written mathematical review, not formal verification.

## Most fragile step reconstructed

The fixed positive floor changes the simultaneous source optimum; it
cannot be inserted only at receiving points. I reconstructed the
actual optimizer comparison.

For 0<=s_j<=v_j, power subadditivity gives
A_0 s_0^2<=N_p(s)<=A_0 s_0^2+A_1 s_1^2. Since k w_0=1,
the lower scalar objective is A_0 s_0^2+(v_0-s_0)^2.
Testing the complete program at (v_0/(1+A_0),sqrt(epsilon))
costs at most A_1 epsilon above that scalar minimum, and A_1<=1.
The scalar quadratic identity therefore gives exactly

    (1+A_0)|s_0-v_0/(1+A_0)|^2<=epsilon.

This controls the actual simultaneous optimum and proves the rare
amplitude limit when epsilon/delta^2 tends to zero. It introduces
neither a separately chosen receiver nor an epsilon-independent
positive floor assumption.

The common colored source does not spoil the Fisher lower bound.
On y=a+sqrt(p)X in a fixed Gaussian ball, its ratio to the rare
colored contribution is bounded by

    C k (epsilon/s_0^2)^(1/p)
                  exp(|a|^2/(2p)+a.X/sqrt(p)).

After multiplication of its logarithm by p, the term
log(epsilon/s_0^2) tends to minus infinity, while the geometric
term stays bounded and the fixed-ball fluctuation tends to zero.
Thus the rare colored posterior tends to one there, whereas the
rare base posterior tends to zero. The displayed fixed-ball
integration gives the required lower Fisher limit. The upper
limit follows from the bounded posterior-score difference and
the exact value bound A_0 s_0^2+A_1 epsilon. This passes to the
full Gaussian output without dropping an uncontrolled tail.

## Derivative and small-mark checks

The logarithmic derivative of a ratio of two equal-covariance
two-center Gaussian mixtures is the difference of their posterior
means, hence bounded by C/p in the physical direction. Its second
derivative is a difference of Bernoulli posterior variances times
a fixed C/p^2. The logarithmic derivative of B is the conditional
mean of the derivative of R^(p-1), and its second derivative adds
the nonnegative conditional variance. Both remain bounded by the
claimed C/p and C/p^2, uniformly in the decreasing positive floor.

For t=s/v on a true native plateau, the exact equation is
t+exp(ell)t^(m-1)=1. I obtain

    (log t)'=-A(t)ell',
    (log t)''=-A(t)ell''-t A(t)(ell')^2/D_t^2,

with D_t=t+(m-1)(1-t), A=(1-t)/D_t and A'=-1/D_t^2.
Since A<=1/(m-1) and D_t>=1, this proves
|s'|<=Cv and |s''|<=Cv/p without any inverse power of v or epsilon.

The matched Euler test then has weighted derivative bounds
C(delta^2+k epsilon) and C(delta^2+k epsilon)/p because
k w_0=1 and v_1^2=epsilon. Its global weighted size has the same
bound. The paired coefficient is consequently bounded by

    C(delta^2+k epsilon) min(h^2/p,|h|,1).

Integrating this over radii (0,p), (p,1) and (1,infinity) yields
the three stated I_sigma orders. The singular integral is treated
through paired increments and even rows; an oriented absolute
first-order increment is not integrated through zero.

## Tail and Gaussian checks

Only the rare line has a changing native value. Its material
coefficient is at most Ck delta, its true native increment at
most delta, and its mass is 1/k. The material tail is therefore
C delta^2 R^(-sigma). The same cancellation proves the full
native-energy estimate after its k multiplier. The common line
remains exactly at its positive floor for every physical mark.

For a Gaussian mark with variance B/k, the paired bound by |h|
gives C(delta^2+k epsilon)/sqrt(k). The actual material and energy
tails have probability at most C exp(-c kR^2); those values are
kept rather than deleted. The bounds hold uniformly under bounded
even row weights.

## Parameter, source and scope checks

For delta^2=p^r and epsilon=p^q, q>r+a_0 gives
k epsilon/delta^2=p^(q-a_0-r) tending to zero.
Normalization by 1/sqrt(1+epsilon) rescales all squared quantities
by exactly 1/(1+epsilon), by QSE homogeneity. The small rare
coordinate is correctly identified as the ADDED gray slot:
the original near-unit feature has quadratic gray mean delta^2/k.
No claim that the new selected row is an original native temporal
history follows from this static verification.

ISSUES: no material gap found in the frozen source. A later
modification of its statement or proof requires a new version check.

