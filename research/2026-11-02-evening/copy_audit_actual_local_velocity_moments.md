# Independent audit of actual local superlinear velocity moments

Date: 2026-11-02. Auditor: `/root/copy_current`.
Verdict: **NO_GAP_FOUND** in the stated auxiliary estimates and signed
un-killed balance.

Read `trace_actual_local_velocity_moments.md` in full, frozen Git blob
`48a07781a46209de2e88237f7ed6ebb6e9072e5c` (LVM). Its premises are the
actual even upper row with bounded initial velocity, the previously
audited maximal weak-sigma tail, and the additive-copy CVM profile. No
phase density or spatial-spacetime occupation density is assumed.

## Unbounded test and the actual collapsed occupation measure

For 0<beta<min(1,sigma), the chosen odd function has
psi_beta'(v)=(1+beta v^2)(1+v^2)^((beta-3)/2)>0. Splitting the even
second-difference generator at (1+|v|)/2 gives respectively
C(1+|v|)^(beta-2) times the quadratic small-mark integral and the
integrable large-mark beta-growth integral. Both have size at most
C(1+|v|)^(beta-sigma). Thus the generator is uniformly bounded.

The weak-sigma maximal tail makes sup_t |psi_beta(V_t)| integrable.
The localized product formula with the bounded spatial antiderivative
of a nonnegative compact test therefore has a uniformly integrable
terminal term and a bounded expected generator term. Its transport
integrand V psi_beta(V) phi(X) is nonnegative. Fatou legitimately
produces the occupation bound before any superlinear velocity moment
is known. Afterward its integrability justifies the unstopped formula.
No global q-th velocity moment has been inserted.

Coordinate projection preserves the actual even upper row. The full-ball
versus coordinate truncation correction is an absolutely convergent odd
annular integral, hence zero. The resulting scalar bounds pay the full
local transport moment by |V|^q<=C sum_j |V_j|^q and spatial projection.
They remain time-collapsed; the note correctly excludes arbitrary
current-time Borel tests from this estimate.

## Uniform observation-local moment

The interval max(1,sigma)<q<min(2,1+sigma) is nonempty for every permitted
sigma. Then beta=q-1 is allowed above, while 0<q-sigma<1<=d. CVM and the
stable marginal give the radial majorant in LVM3.2. A translated ball
has no larger integral than a centered ball. Its dimensionless radial
integral is bounded by C L^(q-sigma) both below and above L=1. The exact
scale calculation is

    a_h^q (Q/(h a_h))^(q-sigma)
       = A h^(1+sigma-q) Q^(q-sigma).

The exponent of h is strictly positive. For the original velocity term,
the observation probability is bounded by the corresponding one-coordinate
stable convolution. Convolving the already collapsed weighted coordinate
measure uses one fixed h kernel, and its bounded density pays 2 C Q.
This establishes the claimed local observed q moment uniformly for
0<h<=H, with no velocity killing and no initial-position moment.

## Perspective chain rule and the genuine boundary

The preceding estimates pay both convolved physical flux and observed
first-moment flux locally in physical time and spatial output. On compact
positive-h sets, the relative spatial score pays the local time derivatives
of p_X and q_X. Positivity and continuity of the copied density give a
positive lower bound for p_X there, so the perspective chain rule is legal.
The signs in

    (partial_t-partial_h)(b^2 p_X)
      + div(2b N^1-b^2 N) = 2 grad b dot (N^1-b N)

are correct. The flux cutoff has derivative C/Q and local q moment O(Q);
Holder therefore gives O(Q^(1/q-1)), tending to zero uniformly in h.
Its physical-time factor is finite and independent of h. Integrating
over a bounded horizon interval preserves that uniformity.

The resulting whole-space current is a SIGNED spatial-cutoff limit, with
all four actual time/copy faces. The note does not infer global absolute
current integrability. The weighted formula has bulk term
-integral ((partial_t-partial_h)w) E_X; hence it vanishes for w(t+h).
The addition E_Z=E_X+J gives exactly the stated complete original-row
current identity, without an exit error. The local J interpolation uses
q'=q/(q-1)>2 and |b_Z-b_X|<=1 correctly. Its unresolved spatial-score
loss remains A^(-1/sigma) h^(-1-1/sigma); the audit makes no claim that
PST's logarithmic trace absorbs this loss or completes the target.

## Supplement: LVM6 and the full moment range

Read the append-only LVM6 at final Git blob
`392218b671a000b76293d4c4ff4bb8128d121443`. Verdict remains
**NO_GAP_FOUND**. Sections LVM1--5 are unchanged from the first audit.

The earlier beta<1 restriction is indeed unnecessary. For every
0<beta<sigma<2, the derivative is positive, the second derivative
decays as (1+|v|)^(beta-2), and the large-mark beta growth is integrable.
The same localized product and maximal-beta-moment argument therefore
gives every 1<q<1+sigma. The uniform copied local moment extends to this
range when q>sigma, since 0<q-sigma<1 still holds. The information exponent
correctly saturates at one half for q>2; the note does not confuse the
stronger velocity tail with a stronger binary L2 interpolation exponent.

For sigma>1, the full even row gives L v_j=0 and the maximal weak-sigma
tail gives E sup|V|<infinity. Hence the original velocity is a true
integrable martingale. The q=2 collapsed estimate pays the local pressure
tensor. Applying the localized product formula to V_j phi(t,X_t) and
passing to the limit uses precisely that pressure integrability and the
integrable terminal sup|V|, giving the zero-source momentum equation.
Multiplication by the initial label preserves the martingale formula.

In the scalar case the extra initial first position moment pays the full
hinge potential. Spatial smoothing has bounded first derivative and a
nonnegative second derivative; the martingale part of V contributes no
drift, and the local pressure estimate pays the second derivative in
time. Its Hessian is exactly [[P,-j],[-j,rho]], a positive semidefinite
measure. Locally uniform removal of the spatial smoothing proves joint
convexity and the stated distributional Hessian. This extends the older
bounded-jump momentum/hinge scope, without paying the separate signed
tag-difference or pressure-lifting obligations.

## Provenance reconciliation

The append-only provenance correction at LVM blob
`40797f3c3ec8a4a9f71d73bba2a8ce2d14f80878` leaves all mathematical
sections unchanged. I read `trace_pressure_scope_reconciliation.md`
(blob `9db278611f5002ba104dcfdf5dfb31d3fd4c08f1`) and acknowledge its
exact recovery of MAP8 and WCP: the full-tail sigma>1 momentum, local
second moment and convex-hinge interfaces were already proved there.
Accordingly the wording above about extending an older bounded-jump
scope is superseded as a novelty statement. LVM6 is a valid reconstruction
of that inherited interface. The all-order substable-test moments,
uniform observed local moments and their un-killed information/capped-
source applications remain the relevant refinements audited here.
