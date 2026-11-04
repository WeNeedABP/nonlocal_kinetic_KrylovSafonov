# Independent audit of the growing-receiver crossing debt

Date: 2026-11-04. Auditor: `/root/communication2`.

Audited GCD: `counter_growing_receiver_complete_crossing_debt.md`,
exact Git blob **`2867182933f15fa13f006ba6c7fcb4619baad6a6`**.
The complete source was read. Its OJD, MCD, WCD, OLU, UCT and AHB
inputs had already been read at the exact frozen versions named in
GCD7 during this same investigation. OLU1--2, the complete UCT note,
and the relevant pointwise AHB3 range formula were reread recently.

Verdict: **NO_GAP_FOUND within the explicit expanding-proxy scope.**

## 1. Linear receiving error with its full radius dependence

For |y|<=R, R>=1, the inequality
1+|y-v|<=2R(1+|v|/R) gives

\[
 J_0(y-v)\ge c R^{-1-\sigma}a_R(v),
       \qquad a_R(v)=(1+|v|/R)^{-1-\sigma}.
\]

Binary linearity makes the integral of the receiving deficit over
[-R,R] equal to 2R times the deficit of the common normalized average.
This proves the exact factor R^(-sigma) in GCD3 at every source
velocity, without a velocity cutoff.

UCT9 on its own actual Q law then gives e_R<=C alpha R^sigma.
OLU1.2 on the original P law gives C R^sigma alpha(n+1), with the
recording tail bounded by T P(N_T>=n). The bounded weight a_R<=1
justifies this tail payment independently of R. The WCD count
choice gives alpha times its log/loglog recording factor; R>=1
absorbs the alpha-squared tail. Thus the stated original-P and
own-Q estimates are distinct and valid.

The positive moment used for the tagged restart is a property of
each actual law at fixed times. It does not concern the growing
receiver interval. One fixed incoming compact and one fixed positive
tag mass therefore work for every R.

## 2. The weighted one-jump floor

On OJD's already paid original event, the monotone crossing segment
has |V|<=3L, L=C_0/h, and unweighted occupation at least |E|/(6L).
The additional factor is exactly

\[
                      a_R(V)\ge(1+3L/R)^{-1-\sigma}.
\]

Multiplication by the successful-event probability c h L^(-sigma)
gives GCD6. All constants depend on the fixed compact restart and
the tested spatial interval, independently of R and h. For fixed
R=1 the power reduces to 3+2sigma; for hR bounded below the weight
is structural and the power is 2+sigma. This interpolation is paid
on the same paths rather than on a normalized new population.

## 3. All cells and the optimizing power

The good/bad-cell argument applies to the resulting finite weighted
measures because their time marginals are bounded by dt. Within each
cell a missing middle-band level supplies a tag with deficit at least
1/4 throughout that cell. Summing the lower floor over bad spatial
sets gives exactly

\[
 K_R\ge N|B|-C e_R N^{2+\sigma}(1+C_2N/R)^{1+\sigma}.
\]

Spatial overlap between sets belonging to different cells is allowed:
their pieces of the weighted deficit are disjoint in time. Each good
cell supplies one ordered full crossing, with the measurable count
already audited in MCD.

Substitution of e_R<=C epsilon_alpha R^sigma and division of the
error by N yield the sufficient expression

\[
 \varepsilon_\alpha R^\sigma N^{1+\sigma}
                                      (1+C_2N/R)^{1+\sigma}.
\]

Its radius-dependent factor equals (R+C_2N)^(1+sigma)/R. The logarithmic
derivative has sign equal to that of sigma R-C_2N. Thus its minimum
is at R=C_2N/sigma, subject to R>=1, and its scale is N^sigma.
The resulting complete cost is epsilon_alpha N^(1+2sigma), as stated.

For the explicitly fixed radius
R_alpha=epsilon_alpha^(-1/(1+2sigma)), take
N=floor(c_Q R_alpha). The condition reduces to
c_Q^(1+sigma)(1+C_2c_Q)^(1+sigma)<=c_*. A sufficiently small constant
c_Q, chosen for each fixed rectangle, ensures at least N|B|/2 good
cell mass. For small alpha, N is comparable to R_alpha. This proves
both the full-crossing count and its truncated-variation consequence
with exponent 1/(1+2sigma). The common radius sequence itself does
not depend on the rectangle; only the lower-bound constants do.

## 4. True expanding-ball range and smooth weights

The ancient sharp field is globally available, so R_alpha is an
admissible true receiver radius. The AHB/STE range bound on that
ball is C alpha[1+log(2+R_alpha)](2+R_alpha)^alpha. Both the Q
and P choices of R_alpha are at most a fixed power of 1/alpha.
Thus alpha log(2+R_alpha) tends to zero, and the actual clipping
error is O(alpha log(2/alpha)), rather than an incorrectly reused
fixed-compact O(alpha) estimate.

The resulting uniform error preserves every original complete
[1/4,3/4] crossing in the narrower band [5/16,11/16] for small
alpha. CTD's same-partition perturbation inequality also transfers
the variation debt to threshold 1/32. For a fixed smooth shape
dilated by R, its supremum norm is O(1/R), giving exactly the same
normalization and R^(-sigma) receiving factor. No hidden additional
radius loss occurs in that variant.

## Scope retained

The proxy and its velocity radius change with alpha. GCD therefore
does not strengthen the fixed-radius statement by silently changing
its observable, and it does not contradict WOT's fixed-weight generic
sharpness. The P and Q populations keep their own receiver budgets.
The averaged transport flux samples velocities of order R_alpha;
its growth must be retained in any proposed upper estimate. None of
the audited arguments supplies that upper estimate or a resolution
of the unrestricted Holder target.
