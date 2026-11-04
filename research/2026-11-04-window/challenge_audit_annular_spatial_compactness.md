# Audit of strong actual spatial compactness for annular clocks

Date: 2026-11-04. Auditor: `/root/core_challenge`.
Result: **NO_GAP_FOUND** in the stated one-dimensional APK scope.

Frozen source: `regularization_annular_clock_spatial_compactness.md`
(ASC), Git blob `956ff12f5791bd8fce32f31b34d015bc9738cc38`.
The source was read in full. Its APK input was independently audited in
`challenge_audit_annular_phase_clock.md`.

The primary paper of Perthame and Souganidis, *A limiting case for
velocity averaging*, Ann. Sci. ENS 31 (1998), 591--598, was independently
opened and checked at
<https://www.numdam.org/item/10.1016/s0012-9593(98)80108-0.pdf>.
Theorem 2 supplies compact velocity averages when the data under the
full spatial derivative are compact in Lp. Remark 4 after Theorem 1
explicitly permits a time derivative in that source. The displayed
proof also permits the finite sum of velocity derivative orders used
by ASC: each summand has its own small-parameter estimate, and the
largest fixed derivative order bounds their finite sum. No measure-data
version of the published theorem is being silently assumed here.

## ASC1: reduction of measures to compact data

For the high-frequency inverse-divergence kernel K_ell, the removed
low-frequency singularity makes all sufficiently high symbol
derivatives integrable. Integration by parts therefore gives arbitrary
polynomial decay away from its origin. Its local order-minus-one
singularity in two y dimensions is bounded by C/|y|. Consequently
K_ell is in Lr for every 1<r<2, exactly as used. The tensor with
`J(v)=exp(-|v|)/2` is in Lr on all three variables.

Convolution of this fixed Lr kernel with uniformly bounded measures
on one compact set is bounded in Lr, has a uniform translation
modulus, and has uniformly small tails. These statements follow from
Minkowski and translation continuity of the kernel. The compactness
criterion therefore applies to every H_(j,ell,n).

The identity

`sum_ell partial_(y_ell) K_ell=P_hi`

and `(1-partial_v^2)J=delta` give ASC5 exactly. In particular P_hi
commutes with `partial_t+v partial_x`, since it acts only on y and
multiplication by v is unchanged. The high-frequency f_n is bounded
in Lr by compact support of the original f_n and its Lp bound. Its
velocity support remains compact after P_hi; the H data are globally
Lr and hence meet the required bounds on any fixed velocity ball.
The two extra velocity derivatives introduced by J are finite and
are allowed by the cited interface.

The low-frequency velocity averages are compact locally by their
uniform y-derivative bounds. Combining the two pieces proves ASC1's
strong local Lr assertion. This reduction does require p>1; it does
not apply to an arbitrary phase measure concentrated on a graph.

## ASC2: exact equation for the regular occupation

The regular population is the adapted flag `1_{N_t>=2}`. At its
second jump the flag changes from zero to one and gives exactly the
POSTjump birth measure J. Its expected total mass is the probability
that the second jump occurs by time one, at most one. At every later
jump the flag remains one and the ordinary test-function increment
has the exact integral second-order representation. The first-order
term integrates to zero against the even actual row. Thus

`T r=partial_v^2 G+J`

is the actual forward equation, with G's total mass bounded by the
integrated second-moment rate. Its chord locations, rather than just
departure locations, are retained. No density is required for G or J.

The stated cutoff formula is also correct: multiplication of
`partial_v^2 G` by psi produces

`partial_v^2(psi G)-2partial_v(psi' G)+psi'' G`.

The cutoff transport term is a finite measure of bounded variation
on its compact support. These are precisely the hypotheses of the
measure reduction. This verification depends on the adapted literal
after-second-jump population. A different regular-part decomposition
obtained by selecting future success layers would need its own forward
equation and is not covered by this receipt.

## ASC3--4: norm convergence and the decoder consequence

For fixed compact spacetime cutoff and fixed velocity cutoff, ASC1
gives strong Lr, hence L1, compactness of the projected regular
population. The uniform velocity second moment removes the velocity
cutoff with an O(R^(-2)) L1 cost. The true exceptional pre-second-jump
measure has mass O(epsilon^2), so it vanishes in total variation as
epsilon tends to zero. Time strips are bounded by their width, and
the uniform position second moment controls spatial tails. The
diagonal passage therefore gives global total-variation convergence
of the actual projected occupation to an L1 density.

For two tagged families, total-variation convergence controls their
risks against every common measurable decoder valued in [0,1], even
when the decoder changes with n. The elementary lower bound of that
risk by the integral of the pointwise minimum of the two limiting
densities proves ASC11. Weak convergence by itself would not permit
this step; ASC supplies the norm convergence it actually uses.

The diffusion-limit identification and a positive overlap result for
that limit remain separate obligations. The finite-annulus assumption
and absence of uncounted inter-flight velocity noise are also retained.
This audit does not remove the original stable core or establish the
unrestricted Holder target.
