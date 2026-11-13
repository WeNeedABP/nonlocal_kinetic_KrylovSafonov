# Independent audit: bounded nonlinear predictors and the receiving defect

Date: 2026-11-13 UTC. Reviewer: /root/current_bound.

Exact source reviewed: BTR v1, Git blob
701e3a868a5ce6d18a5b363f59aeb35094ea7d26,
notes/bounded_nonlinear_polynomial_predictors_and_receiving_defect.md.

Dependencies read in full or at the precise interface:
JBP v1 8435117a14ed78899841d99957ccb64c3d01d5e1;
JPC v1 098631a6c39c051cf603f034cb559b58207c0939;
SPC v1 1e1b06e24fc87de902e1325ee228a517ba72051d, especially SPC6--12.
SPC-G is used only for the previously established global-law context;
the fixed-stage bounded tests below admit a direct global check.

**Verdict: NO_GAP_FOUND in the stated auxiliary scope.** The approximation,
exact envelope, overflow identity, pointwise calibrations, and exact
high-pass residual reconstruct. This audit does not establish a bound
on the integrated native defect BTR12 or a resolution of the target.

## 1. The bounded classes really remove the approximation obstruction

For a finite Borel measure on the finite-dimensional (F,D) space, choose
a compact set with arbitrarily small omitted mass. Regularity/Lusin,
followed by a continuous extension to a compact box, gives an L2
approximation to any [0,1]-valued target by a continuous [0,1]-valued
function there. The ordinary polynomial approximation theorem on the
box and the 1-Lipschitz hard clipping map give the local approximation.
The global error outside the compact set is bounded by its mass.
Uniform convergence of C_delta to hard clipping then gives the stated
density of smooth saturated polynomial classes. No conclusion about
unbounded linear polynomial closure is used.

For the rational class, approximate sqrt(u) and sqrt(1-u) on the same
box. The target denominator is one, so sufficiently good approximation
and then delta tending to zero give uniform approximation there.
The quotients remain in (0,1) everywhere and therefore have the same
bounded-tail argument. Finite vector polynomial blocks cause no issue.

Taking nested finite unions of compact parameter classes, with degrees,
coefficient bounds and saturation resolutions exhausting the desired
classes, makes the minimum risks decrease pointwise to Bayes risk.
On a fixed finite time/output strip the risks are bounded by a fixed
multiple of the finite measure mass, so their integrated limits follow
by dominated convergence (equivalently by applying monotone convergence
to their difference from the constant-predictor risk). This does not
interchange a current bound with an unbounded class limit.

## 2. The fixed-stage global envelope is legal

At fixed degree, compact coefficients and positive smoothing/denominator
parameter, every first and second derivative of the composed predictor
has polynomial growth in (F,D), uniformly over the compact parameter
set. For rational predictors the denominator lower bound 2delta
suffices for these fixed-order estimates.

The original complete test
g(v)h(x+tau v+epsilon Z)
 [i-Phi(x+tau v+epsilon Z,v-Y)]^2
and its required derivatives are bounded uniformly in (x,v,Z) by a
fixed polynomial in Y. Indeed the weights absorb polynomial growth
in v and F separately, while D=v-Y. The Y law has all moments.
The original small even generator is controlled by the second
derivative and its finite truncated second mark moment. The original
full large generator is controlled by the bounded complete test and
its finite large mark mass. The literal source has the same bounds.
These estimates also cover the parameter and explicit-time
derivatives needed in the finite-stage envelope argument.

The identity
(partial_tau-v dot grad_x)F=0
holds before conditioning, with fixed epsilon. D has no explicit
tau or x dependence. The product ground h(F) has the same exact
cancellation. Thus there is no transport or Gaussian-scale term.
Compactness plus uniform time derivative bounds gives the locally
Lipschitz lower envelope. At an almost every differentiability time
one may use an active minimizer in BTR4; the forward and backward
envelope comparisons give the same time derivative there.

The normal equations in BTR5 contain the actual derivatives of the
nonlinear parametrization. In particular saturation does not preserve
the old unweighted polynomial orthogonality. The source remains the
same literal first-source population and its JBP lower bound applies
to every measurable predictor. No receiver replacement is hidden here.

## 3. The clipping overflow has the stated sign and full-mark scope

BTR6 is linearity of the original generator applied to the two complete
ground-weighted squared losses. For hard clipping and a binary label,
the difference d_i is nonnegative. At a sender strictly inside the
unclipped interval, d_i(P) vanishes on a neighborhood of that sender,
so its generator is the full nonnegative receiving integral BTR7.
It is finite at that sender: the near-origin integrand vanishes and
the receiving ground absorbs the polynomial tail.

This argument neither regularizes hard clipping at threshold senders
nor gives a nonnegative d_i for an arbitrary smooth rounding. The
source correctly makes both restrictions explicit. Uniform approximation
of clipped values does not control their stable generators.

## 4. The degree-two countertests are exact pointwise calibrations

For f_N(v)=C(a-N|v|^2), the support is contained in the ball of radius
sqrt(a/N). With delta_N=N^(-1/2), changing variables w=delta_N z in the
FULL original generator gives BTR8 exactly. Near zero the transformed
numerator is O(|z|^2), uniformly in N, since C agrees with the identity
near a and the centered ground has zero first derivative. Away from
zero it is bounded. These estimates provide an integrable dominating
function for every 0<sigma<2. The limiting integrand is nonnegative
and equals a^2 outside the profile support, so its integral is positive.

For a/(1+N|v|^2), the same argument has profile a/(1+|z|^2).
This family is actually contained in the vector-block rational class:
choose any fixed 0<delta<min(a,1-a), let
P_1=sqrt(a-delta), and let P_0 have components
sqrt(1-a-delta), sqrt(N)v_1,...,sqrt(N)v_n.
Then BTR2 is exactly a/(1+N|v|^2).

Expanding (a-N|w|^2)^2 in the full original generator gives BTR9
with the displayed signs. The second and fourth weighted mark moments
are finite, and the fourth moment restricted to |w|>1 is strictly
positive. Thus the unsaturated current has a negative N^2 leading
term; the exact overflow in BTR6 cancels it and leaves the positive
N^(sigma/2) current. The smooth rounding need not give a pointwise
nonnegative overflow everywhere for this leading-order conclusion.

These examples disprove a structural pointwise SPC extension uniform
over coefficients even at underlying degree two. They are not asserted
to be optimal predictors of a fixed native small-defect population.
Consequently they do not disprove an integrated posterior estimate.

## 5. The Gevrey residual is exact, with the correct reflection and sign

The SPC kernel is
H_v(y)=-b_sm(v) dot grad psi(y)
 + integral_[|w|<=1]
   [psi(y-w)-psi(y)+w dot grad psi(y)] Q(v,w) nu(dw).
For an even reproducer psi, this is precisely the kernel representing
the frozen small generator of psi*f at v. The change of variables is
y to y+w in the receiving term; integration by parts gives the minus
sign in the drift contribution. Thus BTR10 equals the same frozen-row
small generator applied to f-psi*f. No receiving-state refit of Q
occurs. Its integral kernel has zero mass.

For r=i-f(v), the exact small current is
2r L_Q^sm f-Gamma_Q,sm f-V_sm r^2.
The exact large current, after combining the natural reaction and
receiving terms, is
-R_Q,lg(i,f)+r^2 integral_[|w|>1]q nu.
Replace L_Q^sm f by the H_v integral plus D_v f. Applying the two
SPC weighted Cauchy--Schwarz estimates to the H_v integral pays one
half of each negative form and leaves C r^2. The untouched term is
therefore exactly +2r D_v f, as in BTR11.

For the shrinking compact profile, the H_0 contribution is
integral f_N H_0=O(N^(-n/2)); the zero-mass identity removes its
constant part. The true frozen small generator is negative of order
N^(sigma/2). Since r=-a at the calibration sender, the extra residual
has positive sign and the required order. It is not a vanishing
cutoff error.

At a fixed finite nonlinear parameter stage, the global integration
in BTR12 is also legal directly. For the small part, the local
derivative bounds above and the uniform small ground ratios apply.
For the full large receiving form, multiplication by the current
ground cancels its denominator, leaving a bounded receiving ground
times the original finite large mark mass. The H_v integral is
bounded for bounded f, and the remaining weighted small generator
has the already established derivative bound. None of this supplies
a useful uniform upper bound as the class grows.

## Remaining obligation

The enlarged classes simultaneously have a dense bounded fine face,
the literal coarse source lower bound, and exact ballistic cancellation.
They leave the same-law integrated signed term
2 E_N[(I-Phi) D_V Phi_hat]
unpaid. An estimate for this term must use actual posterior/variational
structure, original coefficient correlations, or additional native
work. The pointwise calibrations show why boundedness and fixed
underlying degree alone cannot do so.
