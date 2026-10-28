# Independent audit: subcritical velocity-flow Fourier smoothing

Date: 2026-10-28. Auditor: /root/general_closure.
Reviewed: conditional_rank_subcritical_smooth_drift_fourier.md,
SDF1--5; audit saved before the observed clock 21:49:48 UTC.
Verdict: NO_GAP_FOUND in the stated auxiliary theorem. Its bounded
rescaled-curvature restriction remains substantive.

## A1. Maximal bound and original finite receivers

For sigma<1 the sum of the absolute small jumps is integrable, with
conditional expectation at most C h a^(1-sigma) below size a/2.
The larger-jump count has conditional expectation at most C h a^-sigma.
Markov's inequality yields the claimed maximal estimate without any
increment evenness. The hypothesis of zero continuous finite-variation
part is essential; it is expressly retained. Freezing after an exit
jump preserves the upper estimate. The NDF/VCF receiver and tube
arguments use precisely this maximal estimate and the original lower
jump density. Their uses of symmetry are thus replaced here by a
valid finite-variation estimate, not silently omitted.

## A2. Time-dependent transport phase

The center perturbation alpha satisfies theta.D_eG(a,e)alpha=1 and
has uniformly bounded norm. In a block of length r^sigma with center
separation r alpha, Taylor's spatial remainder contributes
|xi| r^(sigma+2)=O(r). Variation of D_eG over the block contributes
|xi| r^(1+2sigma)=O(r^sigma). Thus the phase error stated in SDF2.3
is correct. An additive term depending only on y contributes the same
phase to both alternatives and cancels. The bounded first derivative
pays tube and common-reset errors. Killing in a fixed E-ball allows
the already audited boundary-shell receiver loss and killed Markov
composition. No velocity-coefficient derivative enters.

## A3. Flow change and jump measure

The ordinary BV chain rule applies at sigma<1. Its continuous part
cancels exactly under E=phi_y^-1(V), and its jump part is the exact
finite increment of the inverse map. There is no compensator drift
correction in this pathwise finite-variation representation.
Changing variables w=phi_y(e+z)-phi_y(e) gives exactly the displayed
Jacobian at e+z. Global biLipschitz control and positive upper/lower
Jacobian bounds preserve stable comparability, including receiver
jumps leaving the retained domain. Loss of increment evenness is
allowed by A1. Deterministic changes of an already constructed Markov
family preserve the required consistency; no new rough-SDE uniqueness
claim is being used.

## A4. Positive quadratic clock

On the retained interval, h'(W)=W, so E=h(W)-q y has zero continuous
drift under dW/dy=q/W. The global increasing extension of h is
necessary and sufficient to exclude a spurious negative-W receiver
branch. On the fixed E-domain, G=1/h^-1(E+q y) has derivative
-1/[W^2 h'(W)], bounded away from zero and with bounded higher
derivatives on the compact positive region. Its time derivative bounds
are uniform when |q| is bounded.

The killed construction needs a global transformed jump density only
for the exit jump from an alive point. This is supplied by the global
biLipschitz h and the original full receiver kernel; no uncontrolled
drift outside the positive retained region is used.

## A5. Limit interfaces and scope

For convergent bounded a_n,q_n, the displayed E_t is a continuous
function of the cadlag velocity, continuous position, time and those
parameters; hence it passes under the stated J1/uniform convergence.
Generic fixed E-boundaries are the appropriate boundaries. A fixed
physical W-box must not be substituted. Positive clock speed and
original velocity tubes pay the stated local arrival support.

In the large-|a| case, on compact U sets b_a(U)=q a/(a+U) and its
first two velocity derivatives have uniform bounds. A uniformly
controlled smooth extension has a uniformly controlled deterministic
flow. With flow origin zero, b_a->q, z->t and U=V+qt yield E->V.
For a different origin the harmless fixed translation must be retained.

The auxiliary result does not handle q_n tending to infinity under
subcritical kinetic blowup. It is therefore not by itself the full
quadratic-phase Holder theorem at sigma<1, and gives no assertion for
arbitrary bounded measurable velocity drifts.

## A6. Multidimensional implementation available to the assembly

Although SDF4 is written in dimension one, its local clock change has
a direct d-dimensional form for the already stated QPH coefficient
class. Put E_1=h(W)-qy and E_perp=U_perp. The arrival transport is

    G(y,E)=(1/W, E_perp/W),   W=h^-1(E_1+qy).

Its derivative determinant equals -1/[h'(W) W^(d+1)], so it is
uniformly nondegenerate on every retained positive compact W region
and bounded transverse velocity region. The global coordinate map is
biLipschitz after the same monotone extension, and SDF2 applies with
m=d. This pays the same bounded-q Fourier mechanism in all dimensions;
it does not remove the unbounded-q alternative.
