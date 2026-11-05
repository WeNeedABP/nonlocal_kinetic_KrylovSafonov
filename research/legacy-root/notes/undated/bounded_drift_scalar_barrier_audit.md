# Audit of bounded-drift scalar stable barriers

## CANDIDATE_VERSION

Complete `bounded_drift_scalar_barrier.md`, BDS1–BDS5,
Git blob `fe0f26c881efca2d6d490e785de4d57448596153`.
The source was read in full and its identity verified before review.

Load-bearing sources:

| Source | Git blob | Scope read for this review |
|---|---|---|
| `terminal_velocity_barrier.md` | `46ebd30b42b974c06cb65a1b933ec09c62d2e3bf` | TVB1 explicit scalar profile estimates |
| `nonlinear_phase_occupation.md` | `08972a5d854e4b7884cec3529deb61c41c15024b` | Complete file, especially NPO2–NPO3 primitive and conditional interfaces |

## REVIEW_MODE_AND_ACTUAL_PROVENANCE

Separate written whole-source review by `/root/profile_reviewer`,
2026-10-24, of a candidate authored by `/root/proof_route`. Root had
proposed the bounded-drift direction; the reviewer did not develop
the square-completion proof or dry-friction example. The reviewer
has extensive prior scalar-barrier, actual-process, and entropy
context and was supplied the proposed fragile points. This is not
a blinded review.

A child reviewer read and reconstructed the complete frozen BDS1–5,
checked the TVB/NPO interfaces, and reported NO_GAP_FOUND in the
stated finite-window scope. Both workers independently checked the
critical square completion, the normalized phase characteristics,
and the actual BV dry-friction construction. Their shared scope
discussion is disclosed; this is additional written scrutiny, not
formal verification or expert certification.

## SCOPE_CHECKED_AND_NOT_CHECKED

For `1<=sigma<2`, checked the terminal scalar estimate for actual
semimartingales with zero continuous martingale covariance, bounded
predictable drift under symmetric compensation, the full predictable
even stable jump comparison, and the stated bounded-test Dynkin
formula. The projection need not be Markov. The asserted range is
`0<T<=1`, `0<r<=1`; constants have exactly the dependencies in BDS1.
The conditional-start version is included.

Checked also the nonlinear scalar-phase occupation, scalar-image
density, and conditional oscillation consequences on the inherited
BDS/NPO windows of length at most one, for the stated stopped
kinetic processes and C2 phases with nonvanishing spatial gradient.

For `0<sigma<1`, checked an actual scalar full-stable-jump process
with bounded discontinuous feedback drift, positive expected time
at zero, and consequently positive zero atoms at a positive-measure
set of deterministic terminal times. This is not a zero-drift kinetic
velocity example and does not refute NPO or the kinetic target.

No new existence theorem for an arbitrary rough scalar process,
generic long-horizon nonlinear-phase assertion, arbitrary receiving-
set projected occupation, or full Hölder conclusion is made by
this audit.

## VERDICT

**NO_GAP_FOUND** in complete BDS1–BDS5 within the stated scope.

## ISSUES

No material mathematical gap found. BDS4 is read with the inherited
`0<T<=1` window in BDS1 and its NPO dependency. Its scalar-image
`min{1,...}` estimate and the displayed sublinear time power are
not being certified as unrestricted long-horizon statements. The
author explicitly confirmed during review that BDS4 retains this
horizon and the small-radius convention, and that no arbitrary-
horizon assertion is intended. The source remained unchanged.

## MOST_FRAGILE_STEP_RECONSTRUCTED

### 1. Fixed-core square completion, including sigma=1

TVB1 gives a core with all centered second differences nonpositive
and a fixed annulus of strict negativity. Since psi<=1, its constant
negative bound implies the stated relative bound
`M^+psi<=-c0 ell psi`. The absolute global bound follows from
the relative Hessian estimate and truncated-tail convolution.
It bounds the absolute value of the extremal as well as its
positive part, because both coefficients are at most L.

For `q=r^sigma+t`, the drift contribution in the scaled
supersolution bracket is
`-(B/R)q^(1-1/sigma)|psi'|`. When sigma>=1 and r,t<=1,
its coefficient is at most `b=B_*/R`, with
`B_*=2^(1-1/sigma)B`. Since
`psi'/psi=-beta0 z/(1+z^2)`, completing the scalar square gives

`-(z/sigma)psi'-b|psi'|
 >=-(beta0 sigma b^2/4)psi`.

The denominator `1+z^2` does not spoil this lower bound:
a numerator bounded below by a negative constant remains above
that constant after division by a number at least one.

The choice
`R^(2-sigma)>=beta0 sigma B_*^2/(c0 ell)` makes this
loss at most one quarter of the core gain
`c0 ell R^(-sigma)psi`. Choosing alpha at most another
quarter leaves at least half that gain. Outside the core,
the positive dilation term is at least d0 psi; the drift,
positive collision term, and alpha are each at most d0 psi/4.
Thus the bracket is nonnegative everywhere. All choices are
possible because sigma<2. In particular sigma=1 requires no
smallness of B.

The terminal normalization `C_*=1/psi(1/R)<=2` dominates
the radius-r interval. The bounded nonnegative test at remaining
time T-t has nonpositive combined drift under the actual
predictable characteristics. Compact stopping and Fatou remove
localization without a first moment; retaining only survival
discards a nonnegative exit value. No closed scalar process is
introduced. Conditional versions follow from the same stopped
martingale inequality with the future characteristic bounds.

### 2. The original exponent above order one

For the fixed drift-free barrier,
`|U_y^0|/U^0<=C(r^sigma+t)^(-1/sigma)`. Multiplication by
`exp(F_r(t))`, with F_r as in BDS3, produces the additional
positive derivative `F_r' U^0` and pays the drift term.
Positive homogeneity of M^+ justifies factoring this multiplier
through the extremal.

For sigma>1,
`integral_0^t(r^sigma+s)^(-1/sigma)ds
 <=[sigma/(sigma-1)]t^(1-1/sigma)`.
Thus the extra factor is bounded independently of r for t<=1,
and the original exponent alpha_0 is retained. The prefactor
need not stay bounded as sigma decreases to one. At sigma=1
the logarithmic divergence in r explains why this alternative
does not replace the fixed-core construction.

### 3. Normalized nonlinear resonance has bounded predictable drift

Let `e=grad psi/|grad psi|` and `c=psi_t/|grad psi|`.
The C2 assumptions and positive lower gradient bound make e,c
C1 with bounded first derivatives on the relevant stopped
region. Along the absolutely continuous position path, these
coefficients have finite variation. The semimartingale product
rule for `Y=e(t,X) dot V+c(t,X)` therefore gives exactly

`e_t dot V+(D_xe V) dot V+c_t+grad c dot V`

as its predictable drift. There is no quadratic-covariation
term because the multiplying coefficient is continuous and of
finite variation. Before exit V is bounded, so this drift has
the stated bound B. Only second derivatives of psi are used;
no third derivative is needed.

The jump of Y is `e dot w`. Transverse integration of the
stable comparison measure gives scalar bounds
`c_(d,sigma)lambda` and `c_(d,sigma)Lambda`, because
|e|=1. Increment-evenness is preserved by reversal of all
increment coordinates. Any correction between symmetric
truncation conventions is an integrable odd integral and
vanishes. The original full state and past can still enter
the projected density, as allowed by BDS1.

The original resonance is `D psi=|grad psi|Y`, so its
radius-r event is contained in the radius-r/a_* event for Y.
Apply the survival-restricted terminal bound and integrate
elapsed time. Since alpha<1, this gives
`C min{T,r^(sigma alpha)T^(1-alpha)}` on the standing
finite window. Radii enlarged by the fixed a_* factor are
handled by the trivial bound when outside BDS1's small-radius
range.

### 4. The full primitive and conditional NPO interface

The NPO2 corrector is
`H(psi)b_delta(D psi)`, where H is the bounded primitive
of a smooth scalar receiving test g and
`||H||_infinity<=||g||_1`. Its transport error is bounded by
`C||g||_1 delta^(-2)` using the displayed second derivatives
of psi and bounded pre-exit velocity. The collision term is
bounded by `C||g||_1 delta^(-1-sigma)` after projection onto
grad psi. Endpoint values, including velocity overshoots, are
bounded by `C||g||_1 delta^(-1)`. These arguments require
only C1 transport derivatives and C2 velocity derivatives of
the test, which C2 regularity of psi supplies.

The new resonance estimate substitutes `kappa=sigma alpha`
for NPO's earlier exponent. In the present range
`m=max{2,1+sigma}=1+sigma`. The resulting bound is
`C delta^kappa+C||g||_1 delta^(-m)`. Smooth approximation
inside finite-measure open scalar sets, followed by outer
regularity for Borel sets, requires no pre-existing scalar
density. Optimizing delta proves BDS4.2 with
`eta_B=kappa/(kappa+m)`.

The arbitrary-set bound supplies absolute continuity and weak
`L^(1/(1-eta_B))` density control exactly as in NPO3, with
strong Lp bounds below that exponent. The oscillatory primitive
`exp(iny)/(in)` gives `C n^(-eta_B)`. This estimate is
uniform after deterministic conditional restart. Expanding the
squared random occupation integral into two time-ordered
integrals and conditioning on the earlier past gives the
quadratic bound `C T n^(-eta_B)`. The phase need not be
Markov, and no inference from Fourier decay alone to a density
is used.

### 5. Actual dry friction below order one

For sigma<1, the symmetric stable input J has finite total
variation on each finite sample horizon and no absolutely
continuous part. Its jumps below epsilon have total variation
tending to zero almost surely. For a finite jump truncation,
the deterministic inter-jump map
`y -> sign(y)(|y|-Bt)_+` is a contraction. At common input
jumps the difference of two solutions does not change, and
an extra jump changes its magnitude by at most the jump size.
Consequently the uniform difference of nested truncation
solutions is bounded by the omitted input variation.

Thus the solutions converge uniformly on every finite horizon
to an adapted càdlàg Y, while the inputs converge uniformly
to J. The drift parts converge to `A=Y-J`, which is
Lipschitz with constant B. Off `{Y=0}`, uniform convergence
and bounded convergence identify `A'=-B sign(Y)` almost
everywhere. On `{Y=0}`, a BV function has derivative zero
at almost every point of that level set: this follows at
density points from differentiability almost everywhere.
Since J has zero absolutely continuous derivative, A'=0
there. This proves the exact integral equation BDS5.1.
The predictable version of the drift is
`-B sign(Y_(t-))`, equal in the time integral.

The limit has exactly the jumps of J, full stable jump
compensator, no Brownian covariance, and bounded drift.
For two solutions driven by the same J, their difference is
absolutely continuous and
`d|Y^1-Y^2|^2/dt
 =-2B(Y^1-Y^2)(sign(Y^1)-sign(Y^2))<=0`.
This gives uniqueness and confirms an actual nonanticipative
construction, rather than a formal stationary measure.

The variation measure of |Y| is dominated by that of Y,
so no singular continuous part is created. Its absolutely
continuous derivative is -B off zero and zero at zero;
its jump increment is at most the absolute input jump.
Starting from zero, the BV chain rule therefore gives

`B integral_0^T 1_(Y_t!=0)dt
 =sum_(t<=T)(|Y_t|-|Y_(t-)|)-|Y_T|
 <=Var_[0,T] J`.

Choose r_0 small enough that
`E Var(J_small)=2ell T r_0^(1-sigma)/(1-sigma)<=BT/4`.
Markov's inequality gives small-jump variation at most BT/2
with probability at least one half. Independently, there are
no larger jumps with probability
`exp[-(2ell/sigma)T r_0^(-sigma)]>0`. On the joint event,
at least T/2 time units are spent at zero. In particular
expected zero occupation is strictly positive. Tonelli then
gives a positive-measure set of deterministic positive times
with a positive zero atom. Sending r to zero at any such
time contradicts a generic positive-power terminal estimate
for the sigma<1 bounded-drift class.

This counterexample makes no assertion of atoms at every
time, no kinetic realization of the feedback drift, and no
failure of the separate nonlinear-phase estimates with their
additional kinetic structure.

## SOURCE_AND_HYPOTHESIS_CHECKS

Both main and child reconstructions preserve the actual
characteristic and bounded-test assumptions. The TVB1 profile
estimates were checked directly. Complete NPO was read and
its load-bearing NPO2–NPO3 mechanism was reconstructed above;
the new BDS resonance proof replaces NPO1 and does not depend
on its last-window Taylor estimate. No external existence or
regularity theorem is substituted for the explicit dry-friction
construction. The unrestricted target remains unresolved.
