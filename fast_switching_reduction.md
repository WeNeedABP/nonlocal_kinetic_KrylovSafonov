# Exact finite-cutoff limits of rapidly switched closed phases

Version FSR1, 2026-10-24. **New auxiliary result, author reconstructed;
independent review not yet performed.** This records an actual-law
reduction for the proposal to remove the packing condition from SFH.
It does not prove such a removal. Even the subclass of coefficients
independent of base velocity already arises as a limit of equally
spaced, rapidly switched closed-focus pieces. Finite convex mixtures
of spatial/velocity ridge coefficients arise as well. The limits below
are justified for each fixed physical cutoff; their constants and
approximation rates need not be uniform as that cutoff vanishes.

Write sigma=2s, let d>=1, and use the raw stable measure
`nu(dw)=|w|^(-d-sigma)dw`. All coefficients in this note are Borel,
increment-even, and lie between lambda and Lambda globally. Work on
a fixed finite time interval [s,T], with T-s<=1. Processes have
`dX=V dt` and zero velocity drift under symmetric compensation.

## FSR1 — A fixed-cutoff occupation bound for the entire coefficient class

For delta>0 set

\[
 k_\delta(t,x,v,w)=\lambda\quad(|w|<\delta),\qquad
 \lambda\le k_\delta\le\Lambda\quad(|w|\ge\delta).
\]

The actual process is full additive lambda-stable kinetic noise plus
accepted residual proposals of intensity
`(Lambda-lambda)1_(|w|>=delta) nu(dw)dt`. Denote its total proposal
rate by

\[
 M_\delta=(\Lambda-\lambda)
                 \int_{|w|\ge\delta}\nu(dw)<\infty.
\]

No base-variable regularity is imposed. For every deterministic start,
every nonnegative Borel F, and every 0<h<=1,

\[
 \mathbb E\int_s^T F(t,X_t,V_t)dt
 \le (1+M_\delta)h\|F\|_\infty
       +C h^{-Q}\|F\|_{L^1(dt\,dx\,dv)},
 \quad Q=d(1+2/\sigma),
 \tag{FSR1.1}
\]

where the norm of F can be infinite, in which case the assertion is
interpreted in the usual extended sense. In particular the full joint
occupation has a uniform absolute-continuity modulus for fixed delta,
uniform over the entire coefficient class and all deterministic starts.
One may first read the infinity norm as a pointwise bound. Applying
the estimate to Lebesgue-null-set indicators and sending h to zero
proves absolute continuity; replacing a Borel function by a bounded
essential representative then gives the same estimate with the
essential infinity norm.
For indicators, optimization gives a bound of the form

\[
 \min\{1,
 C(1+M_\delta)^{Q/(Q+1)}|E|^{1/(Q+1)}\}.
 \tag{FSR1.2}
\]

**Proof.** Remove the first h time units, at cost at most
`h||F||_infinity`. For each remaining observation time t, the chance
of at least one residual proposal in (t-h,t] is at most M_delta h.
On its complement, condition on the state at t-h. Future stable noise
is independent, and the future residual proposal configuration is
independent of that noise and the past. The terminal state is a
deterministic kinetic translation of a stable integrated-noise vector
whose density is bounded by C h^(-Q). The Fourier exponent is, up to
the fixed raw-measure normalization,

\[
 \lambda\int_0^h|\eta+r\xi|^\sigma dr.
\]

Its rescaled value bounds a positive constant times
`|eta|^sigma+|xi|^sigma`: restrict to the unit frequency sphere and
use that an affine function cannot vanish on an interval unless both
coefficients vanish. Fourier inversion and kinetic scaling give the
displayed density bound. Conditioning on an arbitrary state at t-h
preserves it. Thus the no-proposal part of the terminal law has density
at most C h^(-Q), whereas the discarded part has mass at most
M_delta h. Integrating in t proves FSR1.1. The length bound T-s<=1
has only simplified the first coefficient. Optimizing for small sets
and using the trivial bound one gives FSR1.2.

This proof does not assume that accepted proposals are independent of
the state. It discards intervals containing any proposal, accepted or
not. The factor M_delta is unavoidable in this argument and diverges
when delta tends to zero if Lambda>lambda. It therefore supplies no
full-class cutoff-uniform occupation theorem.

## FSR2 — Equal-length closed focuses approximate every x-only kernel

Let a(t,x,w) be any coefficient with no base-velocity dependence.
On (0,1), divide time into N intervals with right endpoints j/N and
put

\[
 h_N(t)=j/N-t\quad((j-1)/N<t<j/N).
\]

Define

\[
 k_N(t,x,v,w)=a(t,x+h_N(t)v,w).
 \tag{FSR2.1}
\]

Each piece is exactly a closed-focus coefficient with focus j/N:
for h_N(t)>0 take

\[
 b_{j,N}(t,y,z)=a(t,y,z/h_N(t)).
\]

Values at the finitely many endpoints are immaterial. Apply the same
physical cutoff delta to a and k_N, assigning lambda for |w|<delta.
For every fixed delta>0 and deterministic starting point and time,
the complete path laws on a fixed remaining bounded time interval
satisfy

\[
 \|\mathcal L(Z^{N,\delta}_{[s,T]})
       -\mathcal L(Z^{a,\delta}_{[s,T]})\|_{\rm TV}
       \longrightarrow0.
 \tag{FSR2.2}
\]

Here total variation is `sup_A|mu(A)-nu(A)|`. This is a path-law
statement, not merely weak convergence of endpoints.

**Exact coupling bound.** Use the same additive stable driver and the
same upper residual proposals, with an acceptance mark uniform on
`[0,Lambda-lambda]` and acceptance if the mark is below `k-lambda`.
Before the first different acceptance, the states coincide. The
compensator for different acceptance then gives

\[
 \mathbb P\{\text{some different acceptance before }T\}
 \le\mathbb E_a\int_s^T\!\int_{|w|\ge\delta}
 |a(t,X_t+h_N(t)V_t,w)-a(t,X_t,w)|\nu(dw)dt.
 \tag{FSR2.3}
\]

The right side is evaluated along the single fixed a-process. Dropping
the indicator that a first mismatch has not yet occurred can only
increase it. At matched states the lengths of the two acceptance
intervals differ by exactly the coefficient difference; this explains
why no additional normalization factor occurs in FSR2.3.

The right side tends to zero for arbitrary Borel a. Here is a precise
measurability argument. The fixed a-process has a full joint
spacetime occupation density by FSR1. Restrict first to a compact
time-space-velocity set and to delta<=|w|<=L. Against Lebesgue measure
on this set, the bounded integrand in FSR2.3 tends to zero in L1.
To see this, approximate a(t,x,w) in L1 on a slightly enlarged compact
set by continuous functions. The map
`x -> x+h_N(t)v` preserves dx for each t,v,w, so the approximation
errors are bounded by the same L1 error times the finite volume of
the v range. The continuous approximants converge uniformly under
these bounded shears since sup|h_N|<=1/N. This proves the assertion
even though a need not have pointwise translation continuity.

Lebesgue convergence in measure of a uniformly bounded sequence also
implies convergence against any fixed integrable density. Apply this
to the fixed occupation density times the integrable w weight on the
annulus. The tails in x,v are made small by finite mass of that
occupation measure, and the w tail is bounded by
`(Lambda-lambda)(T-s) integral_(|w|>L) nu(dw)`. Thus FSR2.3 tends to
zero, proving FSR2.2 by the coupling inequality. The initial instant
does not require an initial density, because it has zero dt measure.

This proof supplies no modulus uniform over all a, and no convergence
rate uniform in delta. Both distinctions matter for rough coefficients.
It does not infer total-variation stability from a small pathwise
displacement or from a weak diffusion limit.

## FSR3 — Finite convex ridge mixtures are endpoint limits as well

Fix finitely many real numbers a_1,...,a_m, nonnegative weights
pi_1,...,pi_m with sum one, and coefficients b_l(t,y,w). Consider

\[
 \bar k(t,x,v,w)
   =\sum_{l=1}^m\pi_l b_l(t,x+a_lv,w).
 \tag{FSR3.1}
\]

For each fixed physical cutoff delta, the actual evolution of bar k
is a total-variation limit of terminal laws, and of joint spacetime
occupation measures, of kernels having finitely many closed-focus
pieces. Their piece lengths tend uniformly to zero. This assertion
holds from every deterministic start. Path-law total-variation
convergence is not claimed for the temporal averaging in this section.

**Step 1: deterministic time multiplexing.** In every time cell of
length 1/N, assign successive subintervals of relative lengths pi_l
to label l. Let chi_l^N(t) be the corresponding deterministic
indicators, and first use the ridge coefficient

\[
 \widehat k_N(t,x,v,w)
   =\sum_l\chi_l^N(t)b_l(t,x+a_lv,w).
 \tag{FSR3.2}
\]

For fixed delta, split each cutoff generator into the common additive
stable kinetic generator A0 and a bounded residual jump operator
B_l(t). Its norm on bounded measurable functions is at most
2 M_delta. The evolution has the norm-convergent chronological Dyson
series in these bounded perturbations. This follows directly either
from the first-residual-proposal recursion or iteration of its
variation-of-constants equation; the n-th term has total-variation
norm at most `(2 M_delta (t-s))^n/n!`.

For a fixed ordered sequence of labels, and a time vector strictly
inside the ordered simplex, its terminal signed measure has an L1
density: the final positive-length additive stable interval smooths
every finite signed input measure. That density is a jointly
measurable, Bochner-integrable L1-valued function of the time vector.
The displayed norm bound proves its integrability. The only
N-dependent factors in this labeled term are

\[
 \prod_{i=1}^n\chi_{l_i}^N(t_i).
\]

They converge weak-* on the time cube to `product_i pi_(l_i)`.
Indeed convergence against rectangle indicators factors into the
one-dimensional periodic averaging assertion; bounded simple
rectangle functions approximate every scalar L1 test. Restricting
to the ordered simplex is allowed. Approximation of the
L1-valued density by Bochner simple functions then gives convergence
of each term in terminal total variation. Summing the uniformly
convergent series yields convergence to the actual evolution with
residual generator `sum_l pi_l B_l(t)`, namely the cutoff of bar k.
Dominated convergence in the terminal time gives convergence in total
variation of the spacetime occupation measures as well. This argument
retains the arbitrary measurable state dependence of each b_l.

**Step 2: make each subinterval an exact closed phase.** If a label-l
subinterval starts at r, prescribe its focus `T_{l,r}=r+a_l` and use

\[
 k_N(t,x,v,w)=b_l(t,x+(a_l-(t-r))v,w)
 \quad\text{on that subinterval}.
 \tag{FSR3.3}
\]

Its closed-phase representation is obtained by dividing the increment
argument by `a_l-(t-r)`; the possible zero of that denominator is one
irrelevant time. The phase slope differs from a_l by at most 1/N.

The same common-noise first-mismatch coupling bounds its path-law
distance from the multiplexed law by the latter law's occupation
integral of the coefficient difference. Unlike FSR2, this incoming
law depends on N. Nevertheless FSR1.1 is uniform over all kernels
at fixed delta. On compact sets the coefficient difference tends
to zero in Lebesgue L1 by the same bounded-shear approximation,
now applied to the finitely many b_l and using the volume-preserving
coordinates `y=x+a_l v`. Integrating w first gives a bounded
nonnegative state function whose local L1 norm tends to zero.
FSR1.1, with h first fixed small and then N large, makes its
occupation integral small uniformly in N.

For completeness, spatial/velocity tails can be removed uniformly in
this step. Under the common stable upper bound and evenness, for any
`0<p<min(1,sigma)` the velocity maximal p-moment and the integrated
position p-moment over a bounded horizon are uniformly finite from
a fixed starting point. This follows by splitting jumps at R: the
large-jump probability is at most `C T R^(-sigma)` and the centered
small-jump maximal probability at that scale has the same bound;
integration of that tail gives the p-moment. Position is bounded by
the starting position plus T times the velocity supremum. These
bounds are uniform in N and delta. The w tail is again integrable
above the fixed cutoff. Therefore the first-mismatch probability
between FSR3.2 and FSR3.3 tends to zero. Combined with Step 1 this
proves the asserted terminal and occupation convergence.

## FSR4 — Exact consequence for a packing-free occupation proposal

Suppose a proposed theorem gave a single normalized **unstopped**
projected occupation modulus Omega, as in SFH3, independent of the number, lengths and
locations of closed-focus time pieces and independent of delta.
Applying it to FSR2 and then passing to the path-law limit for each
fixed delta would give that same modulus for every velocity-independent
coefficient a(t,x,w). Applying it to FSR3 would give the same modulus
for every finite convex ridge mixture FSR3.1, without dependence on
the mixture count or slopes. Projected occupation follows from the
joint occupation total-variation convergence by taking marginals.
For FSR3 this statement concerns the unstopped occupation bound;
terminal and occupation convergence alone is not asserted to transfer
arbitrary path-dependent killing. Once the unstopped bound is obtained
for the limiting actual process, its own killed occupation is bounded
by it. FSR2's stronger path-law convergence would also transfer
bounded measurable stopped path functionals directly.

These are exact closure implications, not conclusions that the
postulated uniform modulus exists. The equal-piece packing constant
in SFH grows as `N^(1-theta)` and hence its present estimate cannot
be passed to either limit with a useful uniform modulus.

The one-piece density estimate discards incoming joint information;
FSR1 shows why keeping a fixed physical cutoff makes the limit easy,
but its constants deteriorate like powers of the residual proposal
rate. A genuinely new estimate, uniform in that rate, is required to
remove the packing condition. No independence of successive closed
phases, coefficient-stability estimate uniform over all rough
coefficients, or small-noise-to-total-variation inference is used or
established here. The full target remains open.
