# Unequal-mass assignment with quadratic product-cell certificates

Date: 26 October 2026. Author: `/root/assignment_coupling`.
Status: written auxiliary proof, self-checked; separate audit requested.
This refines FAC1--2 in `finite_annulus_assignment_coupling_20261026.md`
(blob `76cf30db3215fea7745df9d76b7876bd8dc1a6c4`). It supplies no global
kinetic barrier and no resolution of the exact target in `launch_message.txt`.

## UBA1. Arbitrary bin masses and an exact synchronous diagonal

Let `mu(dw)=a |w|^(-1-sigma) 1_E dw`, where `0<a<=lambda`,
`0<sigma<2`, and `E` is a finite union of bounded intervals separated
from zero and symmetric under reflection. Partition E into intervals
`B_i`, with masses `m_i>0`. Write `mu_i=mu|B_i` and `M=sum_i m_i`.
Equal masses are not required. Let the nonnegative matrix `pi` satisfy

    sum_j pi_ij=m_i,    sum_i pi_ij=m_j.                  (UBA1.1)

For i different from j put a product measure
`pi_ij mu_i(dw) mu_j(dz)/(m_i m_j)` on `B_i x B_j`.
For i=j put mass `pi_ii mu_i(dw)/m_i` on the exact diagonal z=w.
The resulting joint measure has both marginals exactly mu, by summing
rows and columns. Its mass is M. In particular, diagonal cost is exactly
zero; it is not approximated by an independent product inside a bin.

For a relative-velocity test `g`, its finite-channel action at W is

    A_pi g(W)=sum_(i!=j) pi_ij C_ij(W),
    C_ij(W)=E[g(W+U_i-U_j)-g(W)],                       (UBA1.2)

where U_i and U_j are independent with laws mu_i/m_i and mu_j/m_j.
Set C_ii=0. Removing mu from both original even kernels, synchronizing
their remaining common part, and retaining their unmatched parts preserves
the two full original marginals. The removed marginal compensation terms
cancel exactly under the coordinate truncations, because the two removed
marginals are identical; no relative-jump evenness is assumed.

For fixed costs, minimizing (UBA1.2) over (UBA1.1) is an ordinary finite
transport linear program on a nonempty compact polytope. It attains its
minimum. The diagonal plan pi_ii=m_i is feasible and has cost zero.
Each extreme point gives an exact finite-channel coupling. There are
finitely many extreme points for fixed positive masses, so deterministic
tie breaking between their continuous costs gives a measurable policy.

## UBA2. Barycenters remove the linear quadrature error

Let `c_i=E U_i` and `v_i=E[(U_i-c_i)^2]`. For i different from j let

    I_ij=W+closure(B_i)-closure(B_j),
    h^-_ij <= g''(u) <= h^+_ij  for every u in I_ij.

Assume g is C2 on these compact intervals. Since I_ij is an interval,
Taylor's formula with integral remainder at `q_ij=W+c_i-c_j` gives

    g(q)+g'(q)(u-q)+(h^-_ij/2)(u-q)^2 <= g(u)
      <= g(q)+g'(q)(u-q)+(h^+_ij/2)(u-q)^2.

For u=W+U_i-U_j, independence gives `E(u-q)=0` and
`E[(u-q)^2]=v_i+v_j`. Therefore

    L_ij <= C_ij <= U_ij,                              (UBA2.1)
    L_ij=g(q_ij)-g(W)+(h^-_ij/2)(v_i+v_j),
    U_ij=g(q_ij)-g(W)+(h^+_ij/2)(v_i+v_j).

Set `L_ii=U_ii=0`. Negative curvature upper bounds are permitted and
give a favorable correction. In particular, a uniform absolute bound
`|g''|<=H` yields a quadratic cell error, not FAC2's linear Lipschitz error.
The representatives must be barycenters for this argument. Mass medians
do not in general cancel the linear term.

Let T(A)=min_pi sum pi_ij A_ij over (UBA1.1). Then

    T(L) <= min_pi A_pi g(W) <= T(U).                   (UBA2.2)

If pi^U minimizes the upper matrix, its actual cost is at most T(U).
One need not certify optimality to prove an upper bound: any exactly
feasible plan with `sum pi_ij U_ij<0` gives a strictly negative actual
finite-channel action. For a lower certificate of T(L), any dual numbers
`r_i+s_j<=L_ij` give `sum_i m_i(r_i+s_i)<=T(L)` by (UBA1.1).
These are finite exact certificates once the numerical inequalities are
enclosed; floating-point LP status alone supplies neither certificate.

The quadratic statement concerns the specified independent product-cell
class with a synchronous diagonal. It is NOT an O(h^2) approximation
theorem for all couplings of mu. An arbitrary coupling can distribute
different conditional first moments within a bin pair; those first moments
need not equal c_i and c_j. FAC2's modulus argument, rather than the
quadratic cancellation above, applies to approximation of that larger class.

## UBA3. Explicit stable moments and convergence

For a positive interval `[l,r]`, with 0<l<r, put

    m=a(l^(-sigma)-r^(-sigma))/sigma,
    J1=a(r^(1-sigma)-l^(1-sigma))/(1-sigma) if sigma!=1,
    J1=a log(r/l) if sigma=1,
    J2=a(r^(2-sigma)-l^(2-sigma))/(2-sigma).

Then `c=J1/m`, `v=J2/m-c^2`. A reflected negative interval has the
opposite barycenter and the same mass and variance. These formulas follow
by direct integration of 1,w,w^2 against a w^(-1-sigma)dw. No moment
of the untruncated stable law is being asserted.

If every bin diameter is at most h, then `v_i<=h^2/4`. One proof is
`(U-l)(r-U)>=0`, which implies
`E U^2<= (l+r)c-lr`, and thus `v<= (c-l)(r-c)<=h^2/4`.
With `|g''|<=H`, every feasible plan therefore satisfies

    |A_pi g - sum_(i!=j) pi_ij[g(W+c_i-c_j)-g(W)]|
      <= (H/2) sum_(i!=j) pi_ij(v_i+v_j)
      <= H sum_i m_i v_i <= H M h^2/4.                 (UBA3.1)

The middle bound uses both exact mass constraints. Retaining the individual
variances and local h^+_ij is sharper when a distant low-mass bin is wide.
For a fixed finite annulus and compact angular set, mesh refinement makes
this bound uniform, provided g'' is bounded on the corresponding compact
set. It does not control omitted increment tails, changing source kernels,
the physical stopping boundary, the alpha-to-zero expansion, or angular
points outside that compact set.

## UBA4. Use in the current research

The previous equal-mass annulus had a largest bin of width about 30.84,
and the FAC2 global error exceeded 3.9e5. Unequal-mass spatially adapted
bins avoid forcing the remote tail into one enormous cell. UBA2 allows
each actual candidate plan to be certified using local curvature and its
actual allocated masses. It also exposes a genuine failure in the new
representative diagnostic: a positive sampled representative margin was
reversed by product-bin quadrature. The computational account is separate
in `unequal_mass_assignment_diagnostics_20261026b.md`.

The next mathematical obligation is a plan and profile whose strict upper
bound survives cell, angular, residual-kernel, increment-tail and positive
exponent errors. UBA supplies only the first of these interfaces.
