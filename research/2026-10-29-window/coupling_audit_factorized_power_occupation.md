# Independent audit of the factorized power occupation theorem

Date: 2026-10-29. Reviewer: `/root/coupling`.
Status: **NO_GAP_FOUND in the stated actual-law, bounded-Hilbert-factor scope.**
The unrestricted kinetic Holder target is not resolved by this theorem.

## PAP1. Exact frozen sources and scope

The complete following sources were read, and the new proof was reconstructed:

- PEA: `root_factorized_power_occupation.md`,
  `6b070a27abe74cc07f319026ce1036ddfd7f0b54`.
- FRA: `../../finite_rank_nonlocal_adjoint_entropy_20261027a.md`,
  `2f510031b18ab0f23d485fe1b806a6c45185c454`.
- HFA: `../../hilbert_factorization_adjoint_entropy_20261027a.md`,
  `c925537ab77f4b2a0c4c42ca44f89dcf37324e93`.

PEA concerns an EXISTING conservative actual kinetic semimartingale with
the stated drift convention and multiplier
`k(t,z,w)=<b(t,z),c(t,w)>`, with a finite uniform Hilbert norm product.
It proves a structural phase L^(1+delta) occupation bound for some
delta>0. No initial positive moment is needed for that phase conclusion.
The full spatial L^q assertion additionally assumes the displayed initial
beta moment. No arbitrary-Borel law existence or unrestricted-kernel
factorization bound is supplied or inferred.

This audit accepts FRA's explicitly proved kernel estimates as analytic
inputs; their relevant proof and exact commutator were reread. It does
not rely on a merely formal smooth-law calculation.

## PAP2. Hessian and finite-jump coercivity

Write r=1+delta in (1,3/2], q=pB. For a tangent variation, set
`s=dp` and `t=(dq-B dp)/p`. Direct differentiation gives

    Hess Phi_r = 2 p^r ||t||^2
                 +4 delta p^(r-1)<B,t>s
                 +r delta p^(r-2)||B||^2 s^2.

Minimizing in s, and then bounding the projection of t onto B, leaves
at least `2(2-r)/r p^r ||t||^2`. For B=0 the cross term vanishes.
Thus the constant is uniformly at least 2/3. In particular each scalar
coordinate potential is convex, a fact used again in the Hilbert limit.

Along the affine segment in (p,q),

    B_theta' = p p' (B'-B)/p_theta^2.

Its integral is B'-B, and p_theta is at least min(p,p'). Integrating
the Hessian bound and applying Cauchy--Schwarz in theta proves PEA2.3
with exactly the min-density weight. No upper or lower bound on p'/p
was used. The power Dirichlet comparison follows from

    (a^(r/2)-b^(r/2))^2
       <= r^2/[4(r-1)] (a-b)(a^(r-1)-b^(r-1)).

The factors 1/2 in PEA's three Dirichlet definitions are consistent
with both auxiliary chain rules.

## PAP3. The small factor and the small first leg

Orient p'>=p. In the adverse coefficient cross term, quadratic Young
leaves the scalar factor

    p^2 (p'^(r-1)-p^(r-1))/(p'-p) <= (r-1)p^r.

This gives PEA3.1 with the minimum density and the essential factor
r-1. Taking the physical residual ellipticity ell=lambda/2 gives the
claimed lambda/4 velocity dissipation. Time-dependent c is harmless
here: the pairing bound is pointwise at the fixed physical time, and
no time derivative of either factor occurs.

The three-point comparison PEA4.1 is valid in both cases stated there.
If Q>=P/2, then each of min(P,Q) and min(Q,R) is at least half of
the corresponding needed weight min(P,R). Raising to r costs at most
2^(3/2). If Q<P/2, the complete left side is bounded by 4 B0^2 P^r,
whereas the displayed power difference is at least
`(1-2^(-1/2))^2 P^r`. The constants are uniform in r.

Taking the small leg first puts that sole power-density error on D2.
The base translation in the other leg is performed for each fixed w;
it preserves phase Lebesgue measure. Stable homogeneity then gives
exactly A^sigma and epsilon^sigma. This proves PEA4.2 for Hilbert
labels with no component count and no density-ratio restriction.

Its density error is C delta R_H^2 epsilon^sigma H_D2/lambda.
Since D_D2^r >=4 delta H_D2/r, one fixes epsilon independently of
delta to absorb this error. The remaining oblique dissipation is at
least one half of sum a_i D_Di^r, so the coefficient 2 on the initial
physical power edge in PEA4.3 is legitimate. Its final edge is
nonnegative and can be discarded; there is no negative entropy tail.

## PAP4. Rectangle and the uniform initial edge

At fixed t, both p_h and q_h follow the same auxiliary convolution
equation, even though b and c depend arbitrarily on t. The physical
coefficient label b(t,.) is frozen while h varies. The convex posterior
potential therefore pays the full min-weight label energy:

    integral_(h0)^1 sum a_i M_Di^r dh
       <= [Q_r(h0)-Q_r(1)]/c_r
       <= B0^2 F_r(h0)/c_r.

After the physical inequality is integrated in h, the adverse edge is
at most C delta R_H^2 times the desired integral of F_r(h0). All
constants are uniform for 1<r<=3/2 once the slope has been chosen.
Choosing delta small absorbs this edge.

The probability-kernel bound is independent of the initial measure:

    F_r(P_h rho_0) <= ||K_h||_infinity^delta
                   <= C^delta h^(-d(1+2/sigma)delta).

The choice d(1+2/sigma)delta<=1/2 pays the complete initial h edge.
The coarse h=1 physical edge has the same uniform bound. Thus the
rectangle yields PEA5.3 uniformly over every initial probability.

## PAP5. Fixed-scale weak-law justification without moments

The following details make the formal manipulations applicable to the
weak forward law in PEA1.

### The physical equation is globally L1 after smoothing

Fix h0>0. FRA6.1a--c give unweighted L1 norms of K_h derivatives,
second differences, and the COMBINED transport commutator, uniformly
for h in [h0,1]. For the Hilbert increment factor one may write the
vector-valued kernel

    K_(h,c)(z) = (1/2) integral delta_(D0 w)^2 K_h(z) c(t,w) nu(dw).

Its Bochner L1 norm is bounded by

    (C0/2) integral ||delta_(D0 w)^2 K_h||_1 nu(dw) < infinity.

Convolution against the bounded vector-labelled actual probability
then has L1 norm at most B0 times this bound. This is independent of
Hilbert dimension. It also proves the assertion when c changes
measurably with physical time. The baseline and oblique operators
have the same estimate. Small-increment truncation errors tend to zero
in L1, with a bound C_(h0) epsilon^(2-sigma).

The exact distributional commutator is used as a combined kernel;
no term requiring an actual first velocity moment is separated from
it. The flowed equation therefore gives Tp_h in global L1. Pulling
back by (x,v)=(y+tv,v) produces a W^(1,1)-in-time L1 function. Since
p_h is bounded and the derivative r p_h^(r-1) is bounded down to
zero, the integrated power chain rule follows. The shear preserves
phase Lebesgue measure.

### Positivity, pair integration and auxiliary chain rules

PEA's positive reference regularization has legitimate O(zeta) errors.
The reference vector is the actual average b_ref(t), so its pairings
with c(t,w) retain ellipticity. Only p has a physical equation; no
physical derivative of b_ref is required. In the auxiliary equation
b_ref is fixed. Rapidly decreasing smooth g has Tg and all the
required even stable operators in L1. The derivatives of Phi_r on
the cone ||q||<=B0 p are bounded at a fixed smoothing scale, including
as p decreases to zero. Therefore these errors cost O_(h0)(zeta),
without a logarithmic weight or a moment of the actual law.

One can avoid assigning a priori finiteness to every fixed-h physical
Dirichlet integral as follows. First use finite increment truncations
in the auxiliary identities. Operator convergence is in L1, and the
pair expressions of the convex potentials are nonnegative. Fatou,
followed by the integrated chain rule, gives their full identities
or lower bounds. On [h0,1] their (h,t)-integrals are finite, because
F_r and Q_r are bounded there. Consequently their time integrals are
finite for almost every h. PEA4.2 then gives finiteness of the adverse
physical min-weight energy for those h as well. Passing the truncated
physical identity uses L1 operator convergence, bounded power tests,
and Fatou after adding this integrable negative-error bound. This
pays the physical inequality for almost every h, which is precisely
what its rectangle integration requires. It does not presume all
untruncated physical pair integrals are finite before proving it.

### Endpoints and the Hilbert limit

The actual law is weakly continuous at each deterministic time:
the characteristics have no deterministic-time jump atoms and X is
continuous. For a fixed L1 probability kernel, convolution maps
narrow probability convergence into strong L1 convergence. Indeed,
tightness first discards a small source tail, while translations of
the kernel over a compact set admit a finite L1 net, approximated
with a continuous partition of unity. The uniform fixed-h density
bound upgrades this to continuity of F_r. Hence both endpoint traces
used in the physical edge are paid without a moment assumption.

Alternatively, kinetic cutoffs have transport derivative O(N^-sigma)
at velocity scale N and position scale N^(1+sigma), and fixed-h
p_h^r is integrable. Such cutoff errors vanish. There is no implicit
use of E|V| in this alternative justification either.

For the Hilbert limit, project only the posterior potential onto
increasing finite-dimensional subspaces. It is a sum of the scalar
coordinate convex potentials, so its nonnegative pair dissipation
increases with the projection. The min-weight squared differences
also increase. Both endpoint potentials converge and are bounded by
B0^2 F_r. Monotone convergence proves the full auxiliary inequality.
The physical multiplier and its ellipticity are never projected.

Finally, weak L^r compactness and convergence of the approximate
identities identify the actual occupation density on the whole
phase spacetime. Lower semicontinuity gives the claimed global bound.

## PAP6. Spatial exponent and limitations

The bounded-velocity projection follows immediately from Holder in v.
With the beta moment, write A=(integral rho^r dv)^(1/r),
B=integral |v|^beta rho dv and a=d(r-1)/r. The splitting

    rho_x <= C A R^a + B R^(-beta)

gives the displayed optimized product. Holder in (t,x) yields

    q=(a+beta)/(beta/r+a)
      =1+delta beta/(beta+d delta),

as stated. The zero cases are harmless because phase absolute
continuity makes a density supported only at v=0 vanish.

The parameter delta may shrink with the Hilbert factorization bound.
HFA's Walsh-matrix obstruction therefore remains fully operative.
PEA is a stronger actual-law conclusion for that proper coefficient
class, including measurable physical-time dependence. It does not
remove the unrestricted diagonal mark-information obligation, supply
a classical backward realization by itself, or settle the repository
target.
