# Independent audit of the normal-current / Lusin-Holder countermodel

Date: 2026-10-30. Auditor: /root/fixed_cutoff.

Reviewed source:
`current_normal_currents_no_lusin_holder_countermodel.md`, final blob
`7427327a8e386a33328ecb2d633ce537feba06f2`.

**Verdict: NO_GAP_FOUND.** The explicit free model rules out the stated
geometric inference from all weighted normal currents to a positive
Holder graph piece. It does not satisfy the full stable actual-law
hypotheses, conditional restart estimates, or a positive receiving
source, and the source keeps those limitations explicit.

## 1. The two distinct scale properties

The construction has exactly R_n=P_n^(-1/theta), so each coordinate
cylinder has mass R_n^theta. Since theta<1/2, the level-n square cover
has total diameter at most sqrt(2)P_n^(2-1/theta), tending to zero.
This proves H^1(K)=0 without a box-dimension assertion.

At the same time the child grid spacing is comparable to R_(n-1)/M_n.
The imposed growth M_n>=R_(n-1)^(-n^2) gives

    Delta_n^gamma/R_(n-1)
        <= 2^gamma R_(n-1)^(n^2 gamma+gamma-1) -> 0

for every fixed gamma>0. These scale properties are compatible because
the children are extremely short relative to their very dense finite
grid. No lower bound on gaps contradicts the dense grid at its parent
scale.

## 2. Uniform concentration

For R_n<=r<R_(n-1), a radius-r interval meets at most two parents of
level n-1: their gaps are much larger than their own lengths. It meets
at most C(1+r/Delta_n) children per parent. The resulting mass bound is

    C [R_n^theta + R_(n-1)^(theta-1)r] <= C' r^theta.

All constants are independent of the rapidly growing integers M_n.
Conditioning on V proves the same concentration estimate for A+tV
uniformly in t. Every projected support P_t(K) nevertheless has zero
Lebesgue measure because it is a Lipschitz image of an H^1-null set.
The compact joint projected support is Borel, so the pure spacetime
singularity follows by Fubini.

## 3. Almost-sure injectivity

For each fixed z, radial projection of K outside a ball of radius 1/m
about z is Lipschitz and has H^1-null image. The two orientations of the
kernel line of P_t are smooth bi-Lipschitz arcs as t ranges over [1,2].
Therefore the collision times for this z have Lebesgue measure zero.
The countable union over m includes every other point z' distinct from
z.

The collision set in (t,z) is a countable union of compact projections,
hence Borel. Fubini supplies a Borel full-measure subset on which the
joint map (t,z)->(t,P_t z) is injective. The injective Borel mapping
theorem gives a Borel inverse on a Borel image. Thus the conditional
velocity is a Borel monokinetic graph for almost every time, and every
finite-valued Borel function of the initial phase is recovered there.
The final wording correctly restricts labels to functions of (A,V);
an independent extra initial coin is not asserted to be recoverable.

## 4. Failure of every positive-mass Holder restriction

Martingale differentiation in the nested square cylinders gives a
parent square whose relative E-mass tends to one along all sufficiently
fine levels. Since all child squares have equal mass, at most an
epsilon fraction of children can be unoccupied.

For k_v=floor(M_n/8) and k_a the nearest integer to -t k_v, the stated
bounds k_v>=M_n/16, |k_a|<=M_n/3 and |k_a+t k_v|<=1/2 hold for M_n>=32
and t in [1,2]. More than half the child indices admit this translated
partner. At most 2epsilon M_n^2 of those pairs have an unoccupied end,
so a pair of occupied children exists.

For arbitrary selected E-points in the pair, the velocity difference
is at least c R_(n-1), whereas the projected difference is at most
Delta_n/2+3R_n<=Delta_n. A finite gamma-Holder constant would require
c R_(n-1)<=L Delta_n^gamma, contradicting the second scale property.
This argument works for every fixed t and every positive-mass E; it
does not depend on an exceptional-time selection. Lifting a positive
spatial piece through the almost-sure inverse therefore gives exactly
the stated failure of countable Holder decomposability.

## 5. Weighted normal currents and scope

Along each free path, f(V) is constant for every bounded Borel f. The
ordinary chain rule for a smooth spacetime test and Fubini show that
div[f(b)(1,b)mu]=0. All currents have finite mass because the phase is
compactly supported. The optional e^(ct) reweighting has the claimed
positive divergence c f(b)e^(ct)mu, with the sign fixed by integration
by parts along the path.

The model already has bounded velocities, positive-power marginal
concentration, a purely singular base, monokinetic disintegration, and
all such divergence identities. Consequently these outputs alone
cannot supply the critical spatial Holder piece required by CEG.
The absent full stable production and conditional restart information
remain substantive additional hypotheses, not technical details that
this countermodel addresses.
