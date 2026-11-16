# Minimum-weight endpoint energy and averaged kinetic directions

Date: 2026-11-16 UTC. Author: `/root`.
Identifier: **MWE**, version 1.
Status: written auxiliary lemma; independent review requested.

This note supplies a positive full-tail counterpart to FEP26's failed
outgoing-weight posterior comparison. It does not remove the arbitrary
mark-label diagonal obstruction and does not prove the target. The
minimum of the two endpoint density weights is essential. The proof
extends PEA4's two-direction calculation to the actual continuum of
kinetic directions, with a freely small density-error coefficient.

## 1. Exact setting and statement

Fix d>=1, 0<sigma<2, and the raw symmetric measure
nu(dw)=|w|^(-d-sigma)dw on R^d. Put b_a w=(a w,w) in R^(2d),
0<=a<=1. Let rho be a nonnegative measurable density with
rho^p integrable, 1<=p<=3/2. Let U take values in a real Hilbert
space, be strongly measurable, and satisfy ||U||<=B everywhere.
Values on the zero set of rho may be chosen arbitrarily in that ball.

Write, allowing nonnegative integrals to be infinite,

    M_a(rho,U)=int dz int nu(dw)
       min(rho(z),rho(z+b_a w))^p
                         ||U(z+b_a w)-U(z)||^2,
    H_a(rho)=int dz int nu(dw)
       |rho(z+b_a w)^(p/2)-rho(z)^(p/2)|^2,
    M_kin=int_0^1 M_a da,       H_kin=int_0^1 H_a da.   (MWE1)

There is C=C(d,sigma), uniform in p in [1,3/2], such that for every
0<epsilon<=1/16,

    M_0 <= C epsilon^(-1) M_kin
                         + C B^2 epsilon^sigma H_kin.          (MWE2)

No local translation comparison for rho, density-ratio restriction,
smoothness of U, finite prior, or physical mark cutoff is assumed.
Every receiving tail remains in the integrals. The constant is also
independent of the Hilbert dimension.

## 2. A three-point estimate with the density error on the first leg

For P,Q,R>=0 and vectors A,B_1,C_1 of norm at most B, the elementary
estimate used in PEA4 is

    min(P,R)^p ||C_1-A||^2
      <= C min(P,Q)^p ||B_1-A||^2
       + C min(Q,R)^p ||C_1-B_1||^2
       + C B^2 |P^(p/2)-Q^(p/2)|^2.                (MWE3)

Here and below a zero density gives zero in its minimum-weight term.
For clarity, if Q>=P/2 then both intermediate minimum weights are
at least 2^(-p)min(P,R)^p; split the vector increment at B_1.
If Q<P/2, the entire left side is at most 4B^2 P^p, whereas the
last squared difference is at least
(1-2^(-1/2))^2 P^p. These two cases prove MWE3 with one constant
for the stated power interval, including zero densities.

Choose a in [epsilon,2epsilon] and c in [1/2,3/4], and set

    beta=a/(c-a),       A_0=c/(c-a)=1+beta.

Then

    b_0 w = -beta b_c w + A_0 b_a w,               (MWE4)
    C_1 epsilon <= beta <= C_2 epsilon,
    1<=A_0<=C_2,

with fixed positive constants. Use the SMALL first leg from z to
y=z-beta b_c w, followed by the main leg to z+b_0 w. Applying
MWE3 pointwise, integrating, translating the base point on the
second leg, and changing physical marks by the scalar beta or A_0
gives exactly

    M_0 <= C beta^sigma M_c + C A_0^sigma M_a
                                  + C B^2 beta^sigma H_c.     (MWE5)

The changes of variables use homogeneity of the full nu; negative
mark signs cause no problem because nu is even. There is no
source-receiver symmetry premise on any original kinetic row.
Indeed this is a reference integral estimate, independent of a row.

Average a uniformly over [epsilon,2epsilon], and c uniformly over
[1/2,3/4]. The M_a term costs at most C epsilon^(-1) M_kin;
the other two terms cost C epsilon^sigma M_kin and
C B^2 epsilon^sigma H_kin. Absorb the first of these into
C epsilon^(-1) M_kin. This proves MWE2 by Tonelli, also when
an energy is infinite.

## 3. An outgoing-weight version needs an extra density cost

Define the outgoing energy

    E_a(rho,U)=int dz int nu(dw) rho(z)^p
                              ||U(z+b_a w)-U(z)||^2.          (MWE6)

For P,R>=0 and ||A||,||C_1||<=B, splitting into P<=2R and
P>2R proves

    P^p ||C_1-A||^2
      <= C min(P,R)^p ||C_1-A||^2
                     + C B^2 |P^(p/2)-R^(p/2)|^2.            (MWE7)

Thus E_0<=C M_0+C B^2 H_0. The unweighted endpoint energy obeys

    H_0 <= C H_kin.                                 (MWE8)

To verify MWE8, put F=rho^(p/2) in L2 and use Plancherel. Apart
from the same positive normalization on both sides, their symbols
are |eta|^sigma and int_0^1|eta+a xi|^sigma da. The latter
dominates c(|xi|+|eta|)^sigma: it is continuous, homogeneous of
degree sigma, and strictly positive on the compact unit sphere.
Its zero set consists only of xi=eta=0, since an affine vector
cannot vanish at almost every a otherwise. Approximation or the
nonnegative Fourier formula handles infinite energies.

Combining MWE2, MWE7 and MWE8 gives

    E_0 <= C epsilon^(-1) M_kin+C B^2 H_kin.          (MWE9)

Unlike MWE2, the density-cost coefficient in MWE9 is not made
arbitrarily small by epsilon. In FEP26's rare-label example, B=1
regardless of its rare label mass. Consequently this density term
cannot be silently replaced by that label's posterior variance.
MWE9 is compatible with every inequality in FEP26.

## 4. The exact role in a power entropy calculation

For positive endpoint densities P,R and elliptic coefficients
a,a'>=ell>0, the power-p calculation has the adverse term

    (R^(p-1)-P^(p-1))(a'R-aP)
      >= (ell/2)(R-P)(R^(p-1)-P^(p-1))
         - C ell^(-1)(p-1)min(P,R)^p |a'-a|^2.      (MWE10)

This is PEA3.1; a direct proof orients R>=P, splits
a'R-aP=a'(R-P)+P(a'-a), applies Young, and uses
P^2(R^(p-1)-P^(p-1))/(R-P)<=(p-1)P^p.
For p=1 the inequality is interpreted as its trivial zero limit.

When the coefficient has a bounded Hilbert factorization
a_w=<U,c_w>, ||c_w||<=C_0, its increment is bounded by
C_0||Delta U||. MWE2 then replaces the endpoint adverse energy
by averaged kinetic coefficient energy plus an arbitrarily small
multiple of averaged kinetic density energy. Since the favorable
power dissipation is at least a fixed multiple of
(p-1)H_kin, epsilon may first be fixed using the structural
factorization bound, and that density error may be absorbed.
The remaining coefficient potential and its boundary still require
their exact smoothing and physical-time identities before any
occupation theorem follows. MWE2 alone is not such a theorem.

For arbitrary mark dependence, the physical increment is instead
Delta U_w evaluated with the SAME mark w. Applying MWE2 separately
to U_w introduces an additional independent mark integration on its
right side; evaluating that result back on a diagonal is not valid.
There is no bounded vector U with bounded evaluation vectors c_w
provided by ellipticity alone. This is the remaining load-bearing
obstruction, not the outgoing-tail counterexample FEP26.

## 5. Relation to existing evidence and next action

Exact sources read:

- `research/2026-10-29-window/root_factorized_power_occupation.md`,
  PEA2--4, especially the minimum-weight three-point bound; source
  identification is by the current repository blob in the source index.
- Its separate review `coupling_audit_factorized_power_occupation.md`.
- `research/2026-11-16-continuation/notes/fractional_endpoint_posterior_energy_and_kinetic_tail_obstruction.md`,
  blob `56770ab6352df8429c2868113c60a2321cec7b04`, and its matching
  audit `106e47fdb70500500b7eeca6516dad85264a90e7`.

MWE2 is the new continuum-direction statement; its proof is complete
above. This note does not enlarge PEA's proper class or infer phase
absolute continuity for arbitrary rows. The next concrete question
is whether a native, solution-selected scalar label supplies the
minimum-weight coefficient control needed in MWE10 without the
unbounded mark-indexed potential. Any proposed application must
retain the same actual native law, source chronology and true faces.
