# Holder regularity under bounded radial variance on long logarithmic windows

Date: 2026-10-28. Author: `/root/entropy_approximation`; angular control
realization developed with `/root/entropy_approximation/square_dini_audit`.
Status: new theorem candidate; independent full audit requested.
The reference may depend arbitrarily on base point, direction and window.
Only radial oscillation is restricted. The unrestricted target remains open.

## RWV1. Exact statement

Fix d>=1, 0<sigma<2, 0<lambda<=Lambda, and B>0. Write a velocity increment
as w=exp(q)theta, theta in S^(d-1), and let dtheta denote surface measure.
For a measurable increment-even stable multiplier k(z,w), define the
radial mean on a logarithmic window by

    A_(z,a,L)(theta)=(1/L)int_a^(a+L) k(z,exp(q)theta)dq. (RWV1.1)

This is an even angular function between lambda and Lambda. Its values
may depend arbitrarily on z, theta, a and L. Assume that for one window
length L and every admitted base z,

    sup_(a in R) int_(S^(d-1)) int_a^(a+L)
       |k(z,exp(q)theta)-A_(z,a,L)(theta)|^2 dq dtheta<=B. (RWV1.2)

There exist a finite L_*>0, an exponent gamma_*>0 and C_*<infinity,
depending only on d,sigma,lambda,Lambda,B, such that (RWV1.2) with
L=L_* implies the EXACT classical target estimate

    ||f||_(C^(gamma_*)((1/2,1) times B_(1/2) times B_(1/2)))
       <=C_*[||f||_(L_infinity(D))+||h||_(L_infinity(Q))]. (RWV1.3)

The full receiving-velocity strip, Euclidean Holder convention, essential
source norm and local classical derivative hypotheses remain those of the
authoritative problem. No continuity of the kernel in any variable is added.
No common radial support, common increment envelope, fixed scalar mean,
or regularity in direction is required. The sufficient window length and
exponent are qualitative existence conclusions.

The radial mean minimizes the window square error separately at every
direction. Thus (RWV1.2) is equivalent to allowing any even angular
reference for each base/window and taking the infimum of its square cost.
A bound on a longer window implies the same bound on shorter subwindows,
by using the longer mean as a competitor before minimizing. The classes
are nested as required below.

Pure angular kernels k(z,w)=A(z,w/|w|) have zero radial variance. Their
regularity was already established in the inherited angular entropy/Holder
work; it is not claimed as a new special case. The new conclusion permits
radial roughness with a bounded total variance on each sufficiently long
window, even when its total variance over all radii is infinite.

## RWV2. Exact analytic and realization inputs

ARE, `entropy_approximation_angular_remainder_entropy.md`, proves actual
phase-occupation entropy for

    k_t(w)=A_t(theta)+d(t,w)+r_t(w),

where the angular field is predictably bounded, d is a bounded deterministic
increment function, and the actual remainder has the square-Dini budget.
Its ARE6 communication conclusion excludes a nontrivial initial spatial
label whenever

    int |r_t(w)|^2 |w|^(-d)dw<=B                         (RWV2.1)

pathwise almost everywhere. It combines the audited inherited directional
cross-scale posterior estimate AE4 with EAD's posterior second-moment
remainder bound on the SAME angular triangular smoother. The deterministic
d has zero posterior displacement.

The original-classical realization OCM,
`original_classical_row_budget_martingale_realization.md`, supplies the
original classical tests, finite-proposal laws, phase-null-set payment,
vanishing source, actual overshoot control and exact sharp-profile
martingale. The angular-control delta in
`original_classical_angular_row_budget_realization.md` replaces its scalar
reference by an even bounded angular field. RWV3 below reconstructs the
only changed compactness and constraint steps. The original proof of
the test martingale and its clipped near-binary budgets is unchanged.

As in RWL/OWV, the geometric sharp-profile inputs are STF, STE and DSC;
the final information-retaining limit is LSP. All these exact source and
classical interfaces remain explicit. No Bellman Jensen approximation for
a non-product control set is assumed.

## RWV3. Angular controls are compact and preserve the global budget

Let

    H_A={A in L_infinity(S^(d-1)):lambda<=A<=Lambda,
                                                  A(theta)=A(-theta)}

with its weak-star topology. It is compact and metrizable because the
surface-measure L1 space is separable. Retain paired controls (A,k) in
H_A times MRP's compact weak-star multiplier space U. The generator
depends only on k.

For a fixed compact increment annulus E_R={R^(-1)<|w|<R}, the lift
A(theta)->A(w/|w|) is weak-star continuous on that annulus. Indeed for
any L1(dmu_c) test psi, dmu_c=|w|^(-d)dw,

    int_(E_R) A(w/|w|)psi(w)dmu_c(w)
       =int_(S^(d-1)) A(theta)
            [int_(-log R)^(log R) psi(exp(q)theta)dq]dtheta,

and the bracket is an L1 angular test. Consequently

    F_R(A,k)=int_(E_R)|k(w)-A(w/|w|)|^2 dmu_c(w)          (RWV3.1)

is jointly weak-star lower semicontinuous: on the finite annulus the
difference converges weakly in L2, and the square norm is lower
semicontinuous. Its sublevel set is closed and convex.

Suppose the original normalized classical sequence has lengths L_j->infinity
and budget (RWV1.2). Choose the ONE angular control

    A_j(z,theta)=(1/L_j)int_(-L_j/2)^(L_j/2)
                                      k_j(z,exp(q)theta)dq. (RWV3.2)

This is jointly measurable, even, and lies in H_A. Its central-window
variance is at most B. Thus, for every fixed R and large j, F_R(A_j,k_j)
is at most B at every base, since the fixed annulus lies inside the
central window.

OCM's finite-proposal kernel replaces increments below delta_j->0 by
lambda. It may lose that central-window variance bound. Nevertheless
E_R is eventually ABOVE delta_j, so F_R for the actual paired cutoff
controls is still at most B. No synchronization of delta_j with
exp(-L_j/2) is needed. Extend both kernel and angular field by lambda
outside the growing equation region and on any repaired null base set.

Pass to the relaxed-control/path limit as in OCM7. Each closed sublevel
condition F_R<=B survives, for integer R>=2. Intersect them and exhaust
the annuli. The limiting relaxed controls satisfy global (RWV2.1) with
r=k-A(theta). Predictable barycenters retain it by Jensen:

    bar A_t(theta)=int A(theta) q_t(dA,dk),
    bar k_t(w)=int k(w) q_t(dA,dk),
    int |bar k_t(w)-bar A_t(w/|w|)|^2 dmu_c(w)<=B.        (RWV3.3)

The angular field has a jointly measurable predictable representative
by the same finite-partition/countable-dual construction as the kernel;
its pointwise bounds and antipodal symmetry survive. No state-only
reference or common Markov coefficient is inferred.

## RWV4. Fixed-alpha inner constructions, then the outer label limit

Assume for contradiction that no finite L admits any positive uniform
Holder estimate for the class (RWV1.2). Fix a stable moment exponent
0<beta<min(1,sigma). For EACH fixed 0<alpha<beta/4, STF2 then provides
classical failures with L_j->infinity and divergent same-time alpha
seminorm. Keep alpha fixed throughout this inner sequence.

A kinetic dilation shifts logarithmic radius q by a constant and preserves
dmu_c=dq dtheta, so (RWV1.2) survives the exact STF normalization. The
normalized coefficients therefore admit the central means (RWV3.2).
STF gives the ancient continuous exact sharp profile u_alpha. Apply the
angular OCM realization just described, with the compact tagged initial
law supplied by DSC. It produces an actual law on which u_alpha(-t,Z_t)
is a true martingale and the global bound (RWV3.3) holds.

The stable moments, STE overshoot and martingale identities give the
unchanged OCM/MRP estimates for b_alpha(t,z)=clip_[0,1]u_alpha(-t,z):
initial label discrepancy, clipped-source total variation, full color
energy and subsequent label discrepancy are all O(alpha), uniformly in
the permitted alpha range. Reflect x if needed to use X'=V.

Only after these fixed-alpha constructions are complete choose alpha_n
decreasing to zero and apply LSP. Retain the ORIGINAL angular/kernel
paired controls throughout this additional compactness passage. LSP
removes its fixed finite testing channel J, so the actual residual
generator uses k-j, where j=J/nu_sigma is bounded, deterministic and even.
The full residual bounds are lambda/2 and Lambda.

All original pairs obey the same closed global constraint (RWV3.3); it
therefore survives this outer relaxed-control limit and its barycenter.
LSP produces a nontrivial initial tag visible in current position for
dt times law-almost every point. But the limiting residual law has

    k_t^res(w)=A_t(theta)-j(w)+r_t(w),
    int |r_t(w)|^2 dmu_c(w)<=B.                          (RWV4.1)

ARE6 applies with deterministic correction d=-j and forbids that spatial
label. This is the contradiction. Hence some finite L_* admits a positive
uniform classical Holder estimate, proving (RWV1.3).

## RWV5. What remains outside the theorem

This argument restricts radial variation, while allowing arbitrary
measurable angular and base dependence. It includes all inherited angular
kernels, their global square-Dini radial remainders, and sparse infinite
rough bands with bounded long-window radial variance. In dimension one,
antipodal symmetry identifies the two angular directions, reducing the
condition to the optimized scalar-window theorem OWV.

The theorem still does not cover radial oscillation whose optimized
variance grows proportionally to the logarithmic window length at fixed
contrast. The original target allows precisely such unrestricted radial
activity. No claim that the required variance budget follows from the
original ellipticity bounds is made, and no complete resolution of the
unrestricted target follows from this proper-class result.
