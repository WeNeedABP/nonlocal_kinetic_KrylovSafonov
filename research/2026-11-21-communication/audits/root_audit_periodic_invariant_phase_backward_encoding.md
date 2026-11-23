# Independent audit of PBE36

21 November 2026 UTC. Reviewer: `/root`.

**Verdict: the exact fixed-period subclass theorem, invariant-profile
forcing bound, and backward/adjoint distinction pass. The unrestricted
target is not settled.**

Reviewed complete source:
`../notes/direct_periodic_invariant_phase_backward_encoding_test.md`,
Git blob `987cbc24d569c4fff6a5e119545a13e60a58cd21`.
The reviewer independently opened the primary Chang Lara--Davila paper,
arXiv:1109.3247v2, checked its Section 2.3 and Theorem 5.1, and reconstructed
the source's algebra and localization.

## 1. The transport identity uses the full original equation

For each fixed coordinate period P_j<=1/8, take
m_j=ceil(1/(8P_j)). Then a_j=m_j P_j lies in [1/8,1/4].
Both v and v+a_j e_j lie in B_1 whenever v lies in B_(3/4).
All intermediate translates lie in B_1 as well, so iterating the declared
row periodicity is legitimate. Periodicity of f is global in receiving
velocity; the complete, untruncated receiving increments agree. The
same holds for f_t and its spatial derivatives because the period is
constant in t and x. Subtraction therefore gives exactly

    a_j f_(x_j)(t,x,v)=h(t,x,v+a_j e_j)-h(t,x,v).

There is no term involving a derivative of the measurable row. Since
a_j>=1/8, the stated bound 16||h|| follows. For an essential source norm,
the identity gives this bound almost everywhere and the classical
spatial derivative extends it to the interior. The proof does require
the solution and the row to have the SAME fixed period. Periodicity of
the row alone does not imply that of a backward solution under the
literal real-velocity transport.

## 2. Nonkinetic regularity and the target domain

At fixed x the two ordinary parabolic extremal inequalities have right
side bounded by C_d||h||, since |v|<3/4 and all spatial derivatives are
bounded there. In the primary source, L0 consists of even kernels
between (2-sigma)/Lambda_paper and (2-sigma)Lambda_paper times the stable
kernel. Taking Lambda_paper at least
max(1,Lambda/(2-sigma),(2-sigma)/lambda) contains the present fixed class.
Choose any sigma_0<sigma, for example sigma/2. Theorem 5.1 then gives a
positive parabolic Holder exponent with only the required structural
dependence. It assumes the extremal inequalities, not continuity of this
particular measurable row.

The paper's time-continuous weighted-tail convention is handled by a
velocity cutoff supported strictly inside B_(3/4), equal to one on a
larger neighborhood of B_(1/2). At a source point in that neighborhood,
the modified tail differs by a bounded integral whose receiving distance
is bounded below. Thus the extra source is C||f|| and does not require
exterior time regularity. The cutoff function is classical on its compact
support and hence has the required weighted time continuity.

Use fixed small parabolic cylinders within the positive time buffer and
the velocity buffer. Their constants are structural; pairs farther apart
are bounded by 2||f||. Combining the resulting estimate in (t,v) with
the spatial Lipschitz bound along segments in B_(1/2) yields a Euclidean
exponent min(alpha_0,alpha_0/sigma,1/2)>0 and the full stated target norm
for this subclass. No constant depends on how small the periods are.

## 3. The invariant peak really pays a source cost

For the scalar normalized invariant profile rho_N/M_N at a phase maximum,
the time derivative and the transported spatial derivative vanish,
regardless of the smooth phase theta(t,x). Every receiving difference is
nonpositive. If M_N>=4 and r=4*pi/M_N, the interval [-r,r] has length at
most one period and its normalized-profile integral is at most
2*pi/M_N=r/2. Consequently its deficit integral is at least r. On this
interval the stable weight is at least r^(-1-sigma); the original lower
row gives

    -L_N(rho_N/M_N)(y_*) >= c_sigma lambda M_N^sigma.

Velocity rescaling by ell contributes ell^(-sigma). A sufficiently small
period places a phase maximum at an interior velocity. Smoothness then
makes the lower bound relevant to the essential source norm, not just
one exceptional point. This verifies B11 with the source's declared
finite-N invariant-density premise.

## 4. Fourier direction and scope

Applying the backward operator to exp(ikv) first evaluates each shell
symbol at the INPUT frequency k and only then multiplies by cos(n_jv).
This gives B12 and L_N 1=0. The stationary invariant coefficients instead
arise by integrating that backward identity against the invariant law.
They are not backward eigenfunctions. For |k|<=n_j, the elementary
second-difference estimate gives shell symbol at most
C k^2 n_j^(sigma-2), and division by the fine-mode diagonal damping in
the stated single-mode comparison gives C(k/n_j)^2. No multiscale
spatiotemporal network estimate is inferred from that calculation.

The result eliminates the literal shared-period shifted-profile encoding
as a fixed-tuple all-exponent counterexample. Nonperiodic solutions in a
periodic environment, variable periods, and cutoff corrections remain
outside the theorem. This audit verifies a restricted theorem and a
specific failed construction, not a resolution of the general target.

Primary source checked: H. Chang Lara and G. Davila, *Regularity for
solutions of non local parabolic equations*, arXiv:1109.3247v2,
16 May 2012, Section 2.3 and Theorem 5.1 (printed page 26):
<https://arxiv.org/pdf/1109.3247>.

Fixed authorized window: 2026-11-21 07:31:32--17:31:32 UTC.
