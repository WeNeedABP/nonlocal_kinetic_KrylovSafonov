# Independent complete-chain audit: a common bounded adjoint weight

Date: 2026-11-02. Auditor: `/root`.
Status: NO_GAP_FOUND in the proper-class theorem below and its inspected
construction. The unrestricted target is still unresolved.

## BAA1. Precisely what is proved

In addition to the saved target's even stable-comparable row, assume
its bounds hold on all velocity space and there is one fixed Borel
omega(v), independent of t,x, such that

    0<b0<=omega<=b1,
    L_(t,x)^*omega=g(t,x,v),  |g|<=M omega,

where the second equality is distributional in v and g is an actual
bounded measurable function. Then the requested interior Euclidean
Holder estimate follows, with constants depending on
d,s,lambda,Lambda,b0,b1,M. Invariance g=0 is a particularly useful case.

This is not an assertion that the target supplies such a weight. The
global-velocity condition matters: the symmetric local orbit extension
does not automatically preserve a nonsymmetric bounded adjoint defect.
No priority claim is made for this proper-class theorem.

The fully read frozen inputs are:

| Note | Git blob SHA-1 |
| --- | --- |
| IWS, `current_invariant_weight_dyadic_form.md` | `a0d9b9fb6d8b16c3e723e1af2b45b839e0a61666` |
| BAW, `direct_bounded_adjoint_weight_holder.md` | `3d65a69c0e60e64f82a202d337b833109f00f00a` |
| IWE, `current_invariant_infinite_sector_example.md` | `f45bd91101f826f2b5f1c43dab8a1ee10c118616` |

The earlier RWS/RWE/WRP construction and oscillation arguments were
audited in `root_fixed_weight_holder_audit.md`. BAW records the changes
required for its larger class; this audit checks those changes rather
than presuming reversibility. Direct-contact also independently derived
and audited IWS, and separately audited IWE.

## BAA2. The full form uses two frequency orientations

Set J=omega K and B(f,phi)=<L_J f,phi>. The original even row and the
distributional identity give the exact full product formula

    B(f,phi)+B(phi,f)
      =-integral J delta f delta phi+integral g f phi.

For a frequency-k input, the paired second-difference estimate gives
||L_J f_k||2<=C 2^(2sk)||f_k||2 without differentiating a coefficient.
This pays the input-low/output-high orientation. Reversing the form
with the product formula pays the other orientation: its two first
differences have radial integral

    integral min(2^k r,1)min(2^j r,1)r^(-1-2s)dr.

The three ranges separated by 2^-k and 2^-j give, after H^s weights,
gap decay 2^(-s|k-j|) if 2s<1, a linear factor times
2^(-|k-j|/2) if 2s=1, and 2^(-(1-s)|k-j|) if 2s>1.
All are summable. The bounded-g term is summable by the inhomogeneous
H^s weights since s>0. Thus the full form maps H^s to H^{-s}.

The same product identity gives the exact quadratic energy with
potential g. This proof does not use a pointwise adjoint principal
value, a uniform truncated cancellation, or a receiver first-moment
bound. In particular the high-to-low estimate has a product of two
differences, not an unpaid single adjoint difference.

## BAA3. The actual approximants have a genuinely bounded defect

Simultaneous translation of the two velocity endpoints convolves J
in its source coordinate while holding its increment fixed. It keeps
row evenness and the bounds lambda omega_epsilon nu <=J_epsilon
<=Lambda omega_epsilon nu. It also commutes with the distributional
adjoint identity, giving g_epsilon=eta_epsilon*g and
|g_epsilon|<=M omega_epsilon.

At this stage source-velocity derivatives of J_epsilon are bounded
by C epsilon^-2 nu. Pairing opposite increments in the adjoint defect
therefore bounds the missing cutoff band by
C epsilon^-2 delta^(2-sigma). Choosing a diagonal delta(epsilon) with
this expression tending to zero produces finite-rate ACTUAL rows
with uniformly bounded defect. Truncating the original row would
not have established that property.

Finite-rate positivity, constant-density barriers, and the full
quadratic identity give the original and adjoint Lq bounds in their
correct orientations. Only truncated energy is claimed for each
approximant. Fixing a larger jump band, passing weakly, and then
increasing those bands supplies full limiting H^s energy.

For the function equation, the product identity moves one collision
term onto a smooth test and retains a cross-difference term plus g.
Convolution gives strong coefficient convergence on fixed annuli;
weak solution convergence suffices there. Energy times the smooth
test's small-band difference costs O(delta_0^(1-s)). The g terms
converge strongly locally. Stable tails and the same energy/test
estimate justify the remaining exhaustion. Thus the full nonsymmetric
weak equation, rather than a symmetrized replacement, is obtained.

The adjoint equation is tested with the original even generator and
has the simpler uniform small-band estimate. Fixed-weight energy
uniqueness and weak-initial-trace adjoint duality apply through the
bounded form, as in the already checked RWE proof. They identify the
limiting evolution and its conditional transitions from ordinary
absolutely continuous initial laws.

## BAA4. Borel rows and localization are paid in the correct norms

For a fixed bounded compact physical initial density, the finite-rate
adjoint Linfinity bound gives uniform occupation domination by
dt dx dv. The regularized smooth-test generators converge in local L1
to the original measurable generator, using finite annuli first and
the original even small-band estimate afterwards. Continuous L1
approximations, paid by occupation domination, identify the limiting
actual martingale law. Weak path convergence alone is not used for
this identification.

The same norm payment passes a fixed classical solution's comparison:
its own compact velocity Hessian pays small marks, bounded exterior
values pay tails, and coefficient convergence pays the middle annuli.
This is done for each bounded initial density before concentration
at a classical evaluation point. It introduces no source-Palm restart.

Original and adjoint Lq bounds, full energy, and RWS give positive-age
L1-to-Linfinity smoothing in both orientations. Killed densities are
dominated by the full laws. The explicit cutoff identity

    [L_J,chi]phi=phi L_Jchi+integral delta chi delta phi J

maps H^s to L2: row evenness bounds L_Jchi and Cauchy--Schwarz pays
the product of differences. Its adjoint maps L2 to H^{-s}, which is
the direction needed to localize an adjoint density. Testing the
localized equation absorbs this source by the energy inequality.
Thus the interior energy bound is uniform in a concentrating initial
density. A global killed restart or boundary uniqueness is unnecessary.

## BAA5. The positivity cone keeps the adjoint potential until cancellation

For a concave beta the adjoint renormalization has the term
(p beta'(p)-beta(p))g as well as the positive reversed jump defect.
The fixed-weight energy chain rule justifies this identity; bounded
derivatives at each fixed regularization parameter and the collision
energy justify the jump remainder.

For beta_delta=delta log(1+p/delta), both the tested transport/collision
term and the bounded-g term vanish. At p=0 the nonnegative defect tends
to integral p' J(v',v). Fatou therefore makes the positivity indicator
constant in velocity on the connected interior ball.

The normalized logarithm then tends to that indicator q, and its
potential factor tends to -q. Bounded g pays this passage directly.
The resulting adjoint term L_J^*(q1_V)-qg is exactly the negative
killing tail, which is bounded on a velocity buffer. Nonnegative
smooth velocity localization and continuity in the fixed velocity
parameter yield T_v q>=-Cq. This is the genuine straight-characteristic
positivity cone needed for a common target box.

Strong local density compactness follows from the earlier weighted
averaging reconstruction. For a varying fixed weight, each velocity
cell denominator remains independent of t,x. The defect identity and
its bound are weakly closed, since the smooth original-row generator
has a uniform small-band estimate. Surviving mass is retained with a
smooth cutoff. The positivity cone and strong compactness give uniform
overlap of the actual surviving densities, and the earlier stopped
comparison, exterior clipping, and tail iteration give the claimed
Holder estimate. Its defect budget scales to r^sigma M.

## BAA6. The explicit example really lies beyond all bounded square-sector weights

IWE chooses a smooth even angular a with
integral a(1-cos theta_1)=0 but integral a theta_1 sin theta_1>0.
The orthogonal-projection formula is nonzero in d>=2 because
q cot(q/2) is nonconstant on the angular interval. For

    K=nu(w)[1+epsilon b(t,x)a(w/|w|)sin(v_1/|w|)]

at small marks, the angular adjoint defect vanishes at each radius.
Thus omega=1 is invariant even at every radial cutoff, while b can
be arbitrary Borel spacetime data in [1/2,1]. This satisfies the BAW
premises with M=0 and structural constants only.

The angular squared source/receiver mismatch is bounded below uniformly
in its radial phase: the sine and cosine terms have vanishing cross
term and both diagonal angular integrals are positive. At every
Lebesgue point of any bounded positive weight, its squared translation
error has vanishing annular mean and cannot cancel this mismatch.
The weighted sector integral on a shrinking annulus is at least
c epsilon^2 r^(-sigma), hence infinite. Fubini gives the same result
for dynamic weights. Exact detailed balance is excluded as well.

For sigma>=1 the displayed dual first moment has radial integral
integral r^(-sigma)cos(v_1/r)dr. Substitution and an integration by
parts give logarithmic blowup at sigma=1 and a positive constant
times |v_1|^(1-sigma) for 1<sigma<2. The positivity follows by pairing
positive and negative sine half-periods with the decreasing weight.
This is an essential bound failure near the hyperplane, not merely
a null-set exceptional value.

The example establishes a strict comparison of the two proved
proper-class methods. It supplies no irregular classical solution.
The general measurable target still requires a mechanism that either
constructs a usable weight under its exact assumptions or avoids
this extra structure altogether.
