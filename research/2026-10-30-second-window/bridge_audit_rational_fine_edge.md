# Independent audit: fixed rational fine edge and matched-band loss

Date: 2026-10-30. Auditor: `/root/bridge_intrinsic_energy`.
Source: `clock_fixed_rational_velocity_fine_edge.md`, frozen Git blob
`68053f7e51c2ddf12f3ea3b7725935711b2f5d1f`.
Status: **NO GAP FOUND in RFV1--11 and the frozen-prior scope.**

## RFVA1. Rational moderation and actual predictable fine edge

The quadratic weight inequality
R^2+|v|^2<=2(R^2+|v-z|^2)(1+|z|^2/R^2), and its reversed version,
give exactly RFV1. The bounded-tilt current Gaussian and its independent
remaining Gaussian have all fixed moments uniformly for q<=q_max.
The upper comparison therefore uses the finite 2k-th moment of Z;
the lower comparison follows from Jensen for the convex function
x^(-k). Both endpoints u=0,1 are included, and the constants do not
blow up as q tends to zero. They may depend on the fixed R.

For predictable component weights, multiply by the same nonnegative
base observation kernel and integrate the history. The two-sided
comparisons hold for both populations. Raising n to p and m to 1-p
reverses the m inequalities, giving the constants c_*^p C_*^(1-p)
and C_*^p c_*^(1-p) in RFV4. The operational q factor has a finite
stable integral because alpha<1.

This comparison neither averages conditional convex entropy in the
wrong direction nor applies automatically to a varying endpoint Doob
weight inside the current increment. The source records both limits.

## RFVA2. The Gaussian leverage is unchanged

For the displayed two-by-two remaining Gram,

    det C=h^2[a(S_h+R_h-2T_h)+(R_h S_h-T_h^2)].

The second bracket is nonnegative by Cauchy--Schwarz. A middle q-scale
atom makes S_h+R_h-2T_h comparable from below to q, while S_h<=Cq
bounds every entry above. Since a=q(1-u) is comparable to q on the
chosen fraction interval, det C is comparable to h^2 q^2.
For L=(h,1), the inverse numerator is exactly
h^2(S_h+R_h-2T_h). Hence L^T C^(-1)L is comparable to 1/q.

At h comparable to q^alpha the event has uniformly positive probability:
require one chosen q-scale atom in the middle interval, suppress other
marks above a fixed small multiple of q, and use the small-mark first
moment to bound the remaining total. All these scaled Poisson costs
are fixed. A fixed upper cutoff and deletion of one finite band-channel
do not affect the sufficiently small-scale lower bound.

An independent terminal-velocity p_R observation adds no U noise and
does not alter this Gaussian amplitude metric. Any improvement would
need a different signed estimate; the fine comparison alone does not
replace 1/q by a constant.

## RFVA3. Fourier mode and potential expansion

At zero coefficient amplitude, Haar integration in X makes the phase
density independent of U and equal to p_R convolved with the marginal
Gaussian velocity variance. The first coefficient-weighted Fourier
mode is exactly

    Re[e^(inU) E(e^(-in Z_U)p_R(v-Z_V))].

The rational kernel has bounded score and polynomial moderation, so
its shift error is bounded by
C_R |Z_V|(1+|Z_V|/R)^(d+3)p_R(v). On the matched clock event,
Var(Z_V)=O(q); Gaussian moments therefore give a uniform
O(sqrt(q)p_R(v)) error, regardless of the correlation with Z_U.
The leading term is p_R(v)exp(-n^2 Var(Z_U)/2).

For small coefficient amplitude, Gaussian covariance differentiation
has uniform whitened score moments: the perturbed current covariance
q u L L^T is bounded as a quadratic form by the total covariance.
After Haar integration, polynomial moderation of p_R pays the velocity
score moments. Thus the stated density-relative remainders are uniform
on the matched event. Expansion of Q^2/m^(2-p), and the Haar average
of cos^2 equal to one half, give RFV10 with errors
O(epsilon^2 sqrt(q))+O(epsilon^3).

The exponent increase between two fixed positive temperatures is
bounded below because n^2 h^2 q is comparable to one and a>=q/2.
Choosing a fixed sufficiently small epsilon and then small q gives a
fixed positive amplitude loss. The potential is convex under common
Gaussian observation for 1<=p<2, so losses outside the chosen event
are nonnegative. Each matched band contributes a constant after the
h_j, q_j^(-alpha), and q/q_j factors are combined. Disjoint bands
therefore produce the stated divergent nonnegative auxiliary rectangle.

This construction deliberately resets X Haar and V_pre=0 at every
hypothetical time. It is not an evolving actual law or an original-
target counterexample. Its valid role is to exclude a geometry-only
transfer from bounded fine endpoints to this rectangle.

## RFVA4. Terminal direction and scope

In Galilean coordinates the fixed physical terminal-velocity observation
lies on L_t=(-tI,I). Different terminal times give different rank-d
subspaces. Along a large ray in one subspace, its rational-convolved
kernel has a polynomial lower tail, whereas a kernel with the other
subspace must use a transverse Gaussian displacement and has Gaussian
decay there. Thus no universal two-sided pointwise comparison across
terminal times follows from RFV2.

The current bridge tail and predictable fine fraction endpoints are
paid. The off-diagonal leverage, terminal-direction variation, varying
Doob weights, and actual chronological evolution remain separate
obligations. The source keeps those distinctions correctly.
