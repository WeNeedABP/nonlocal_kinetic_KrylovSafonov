# A finite-edge density-score stress test for the concave signed binary power

Date: 2026-11-18 UTC. Author: /root/receiving_exit.
Identifier: **CSE28**, version 1.
Status: exact finite-edge and shared-product stress test. It rules out
specified gradient-only or uniformly weighted quadratic payments; it
does NOT rule out a signed finite-factor rectangle theorem retaining
all density and coefficient terms.

## 1. The actual CSP Hessian on the balanced ray

Let Htilde be CSP28's fixed-density-bound monotone repair, with
r=1+delta, 0<delta<=1/2. Its linear repair has zero Hessian.
At P0=P1=P/2,

    D2 Htilde
      =r 2^{-delta} P^{delta-1}
                         [[-1,1],[1,-1]].           (CSE1)

Thus the common radial direction remains exactly null. This is
true for every delta, not only in the Shannon limit.

Take constant color-conditional scalar coefficients

    a0=a-c, a1=a+c, 0<c<a,

both inside the permitted ellipticity interval. Let a density
direction be

    xi0=P(g/2-d), xi1=P(g/2+d).

Its total log-density direction is g, and its posterior direction
du=d at u=P1/P=1/2.

Define the oriented physical pair current without its harmless
global factor 1/2 by

    J_edge(P,P')=-sum_i [beta_i(P')-beta_i(P)]
                              [a_i P_i'-a_i P_i].   (CSE2)

For P'=P+epsilon xi, Taylor expansion gives

    J_edge/epsilon^2
      ->r 2^{-delta} P^{1+delta}
                             [2c g d+4a d^2].      (CSE3)

In particular d=-c g/(4a) gives the strict negative value

    -r 2^{-delta} P^{1+delta} c^2 g^2/(4a).          (CSE4)

The complete finite edge is therefore negative for every sufficiently
small positive epsilon. All color densities remain positive. If the
physical-current convention includes an additional factor 1/2,
multiply both sides by that same factor.

## 2. Which coefficient gradients vanish, and which do not

The conditional coefficients A_i=a_i are constant at both edge
endpoints. Every within-color coefficient gradient is zero.

The scalar coefficient-bit covariance is

    C_bit=u(1-u)(a1-a0)=2c u(1-u).

Its first derivative also vanishes at u=1/2, even though the
adverse current CSE4 is nonzero. A payment using only these
within-color or C_bit first-gradient squares therefore misses
the density-score term.

The TOTAL posterior coefficient is different:

    A=(1-u)a0+u a1=a+2c(u-1/2),
    dA=2c d.                                        (CSE5)

It does not have zero gradient. The present test must not be
misquoted as setting every possible coefficient gradient to zero.
Nevertheless a square of dA alone cannot uniformly pay
2c g d: with fixed g and d tending to zero through the adverse
sign, the latter is first order in d whereas (dA)^2 is second
order. A density-dependent term is genuinely necessary.

These are local statements about the exact current, not a claim
that its integral over all phase and all marks has the same sign.

## 3. What the superlinear quadratic potentials supply

For the unpolarized potential Phi_r(p,n)=n^2 p^{r-2},
an affine joint direction with conditional coefficient A and
variation dA has Hessian

    2p^r(dA)^2
      +4delta p^r A g dA
      +r delta p^r A^2 g^2.                         (CSE6)

For either color with A_i constant, only the last, delta-sized
density-score term remains. Paying the fixed negative value
CSE4 using only a bounded combination of those two color
quadratic dissipation terms therefore requires a coefficient
of order at least 1/delta.

Even if the total quadratic potential is added, there is no
uniform-delta payment by a fixed bounded linear combination of
these three quadratic Hessians. Set g=1 and d=-sqrt(delta).
Then the exact entropy current CSE3 is

    -2c sqrt(delta)+O(delta)

times the positive structural factor. The two colored
quadratic Hessians are O(delta). In the total potential,
dA=-2c sqrt(delta), so all three terms in CSE6 are also
O(delta). Consequently a coefficient bounded as delta tends
to zero cannot pay this edge; at least a reciprocal
square-root scale is required for this broader specified
quadratic collection.

This latter estimate is only a lower bound for that
collection of absolute quadratic payments. It is NOT a
claim that every signed integrated identity requires
1/delta, and it does not prohibit another nonlinear
coefficient potential or an exact cancellation with other
current terms.

## 4. Actual common-prior realization of the local jet

The edge is not dependent on treating the two conditional
coefficients as independent artificial fields. At one
observed output take two actual colored source atoms on
distinct spatial slices. Give the common latent scalar row
the values a0 and a1 on those respective source locations,
with any bounded smooth interpolation away from them.
The mark factor is the single constant shape c(w)=1, so
this is already a finite-factor common row.

For a Gaussian observation, source centers and positive
masses can be chosen to realize the displayed positive
color values and their velocity log-density derivatives.
For example, the velocity component of a Gaussian center
specifies its log-density derivative at the origin, and
the mass then fixes its value there. Distinct spatial
components keep the two actual source locations distinct.
A common normalization only changes the P factor already
retained in CSE3.

The two-oblique stable smoother also has the necessary
small-jet realization. Its density is positive, smooth and
centrally symmetric, with a strictly negative velocity
second derivative at zero. The latter follows directly
from its integrable positive Fourier multiplier:
the second derivative is minus the integral of the
nonzero squared velocity frequency. The inverse function
theorem therefore permits prescribed sufficiently small
velocity log-density slopes by moving the source centers.
Positive masses adjust the two values. No arbitrary
output-dependent coefficient refit is used.

This realizes a local/finite-edge obstruction on the
actual observed common-prior manifold. It does not assert
a negative whole-space physical integral or a complete
native history.

## 5. Shared-original-bit products do not erase this edge

For k conditionally independent copies GIVEN the same
immutable original bit, write the actual product densities

    P_i^(k)(Y_1,...,Y_k)
       =pi_i product_j p_i(Y_j),

where p_i are normalized conditional observations and
pi_i are the fixed original priors.

At a joint output where the two product colors are
balanced, the derivative in any one physical block
has the same form as CSE1--3, with the joint total P
and that block's log-density and posterior derivatives.
A constant color-conditional coefficient a_i in that
block remains constant as a function of the entire
joint output. Its within-color gradients vanish,
and the derivative of C_bit again vanishes at the
balanced posterior.

Thus a shared conditional product does not turn this
specific coefficient/density cross term into a
coefficient-gradient-only term. It may strengthen a
FINE endpoint sufficiently to pay a polynomially large
corrector; that is a different assertion and is not
contradicted here.

No isotropic kd-dimensional stable generator is used.
The tested edge is one of the genuine d-dimensional
physical block-axis marks.

## 6. The h-masked mark dictionary does not add or remove a sign

EWR28 uses a fixed latent vector b and a mark factor c_h
whose active shells vary with h. This is legitimate when
each physical inequality freezes h and every auxiliary
potential differentiates only P_h(b mu), with the same b.

The present rank-one test has c_h identically one, so any
general finite-factor current must include it as a
special case. A changing shell mask cannot repair its
density-score term. Conversely, the test does not reveal
an error in EWR's fixed-b residual construction.

If a proposed potential is instead built directly from
A_h(w)=<B_h,c_h(w)> or from its w-integrated variance,
its h derivative must retain the mask changes. Such a
potential is different from the declared fixed-vector
Hilbert potential. The same-rank norm bound alone does
not authorize suppressing those changes.

## 7. Relation to the existing obstruction record

This calculation is the balanced-ray CSP version of
the exact BPF density-score term. Its finite edge,
stable-smoother local realization and shared-bit
block scope are recorded explicitly to test the
current EWR/PEA continuation.

FIO concerns a live full-interval risk and does not
by itself refute an original-color CSP rectangle.
AVS rules out full phase absolute continuity for
arbitrary unrestricted rows, but does not refute a
binary overlap estimate. Neither result is
silently relabeled as a counterexample to the
missing signed rectangle.

The admissible next step is an exact signed current
that retains the density-score/covariance cross term
and all of its auxiliary faces. An error estimate
involving only the vanishing gradients identified
in Section 2, or a uniform coefficient on the
specified quadratic collection in Section 3, is
insufficient.

## Sources

CSP28 v2, blob 63c7990674ab58bf8a66cecf64aeb09c3c618a56.
EWR28 v2, blob 387989a2fc5d9c5fca1d5302bcd87f450345bf3a.
PEA, blob 6b070a27abe74cc07f319026ce1036ddfd7f0b54.
BPF, research/2026-11-09-signed-current/notes/
binary_polarization_matrix_potential_fine_face_gate.md,
blob 36bbd00ea2d52419a69c013eb4575ab9efbee323.

All edge formulas are derived directly above.
The authoritative target remains unresolved.
Fixed active deadline: 2026-11-18 04:39:15 UTC.
