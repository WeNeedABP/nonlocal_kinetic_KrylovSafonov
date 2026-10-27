# A physical-bin mass-box minimax for the whole unequal remainder

Date: 2026-10-26. Authors/provenance: `/root` proposed the worst-mass
transport dual, corrected null padding, and the finite positive-part
MILP. `/root/assignment_coupling` reconstructs the actual coupling,
exterior budget, bounded-dual argument, and uniform annulus approximation.
Status: auxiliary exact control and finite minimax reduction; no numeric
sign or global kinetic barrier is asserted.

## MBT0. What changes from UBA and rank rectangles

UBA assigns a separately reserved common stable floor. Its two marginal
mass vectors are identical and its same-bin channel can synchronize
exactly. Here we assign the ENTIRE two unequal even remainder measures
on a fixed physical annulus. Both marginal mass vectors vary independently
over their full ellipticity boxes. Same-bin shapes need not agree, so
their costs are honestly enclosed; a zero diagonal must not be assumed.

Unlike RPA's independent quantile-rank rectangles, physical bins permit
an exact finite description of every possible marginal mass vector.
Their remaining shape uncertainty has a uniform vanishing mesh error.
The finite transport algebra itself is elementary and shared with UBA.

## MBT1. Exact finite-band coupling with null marks

Let k_i(w)=kappa_i(w)|w|^(-1-sigma) be even, with a<=kappa_i<=A.
Fix 0<epsilon<R<infinity and partition E=[epsilon,R] into intervals
B_1,...,B_N. Write

    mu_i=integral_(B_i) w^(-1-sigma)dw,
    m_i=integral_(B_i)k_0(w)dw,
    n_i=integral_(B_i)k_1(w)dw.

Then independently

    a mu_i<=m_i,n_i<=A mu_i.                       (MBT1.1)

Every point of this product box is attained by measurable coefficients
constant on each positive bin, extended evenly. No radial continuity
or quantile approximation is imposed on the actual kernels.

For a fixed receiving slice g and point W define

    c(x,y)=min{Delta_(x-y)g(W),Delta_(x+y)g(W)},
    c(x,0)=Delta_x g(W),  c(0,y)=Delta_y g(W).

A partial transport plan consists of nonnegative P_ij, P_i0, P_0j
(1<=i,j<=N), with

    sum_j P_ij+P_i0=m_i,
    sum_i P_ij+P_0j=n_j.                           (MBT1.2)

There is no prescribed null-row or null-column mass. For each positive
bin pair use product conditional laws k_0 1_Bi/m_i and k_1 1_Bj/n_j,
weighted by P_ij. At each sampled pair choose the relative sign that
minimizes the centered cost, and include its common central negative.
For P_i0 or P_0j use the corresponding one-coordinate pair of opposite
marks. Both original even annulus marginals are exact. Total nonnull
positive-pair mass is at most sum_i m_i+sum_j n_j; the actual symmetric
joint proposal mass is twice this number. Compensation cancels centrally.

Choose verified upper costs

    C_ij>=sup_(x in B_i,y in B_j)c(x,y),
    C_i0>=sup_(x in B_i)Delta_x g(W),
    C_0j>=sup_(y in B_j)Delta_y g(W).               (MBT1.3)

The exact action of the resulting coupling is at most

    sum_ij C_ij P_ij + sum_i C_i0 P_i0 + sum_j C_0j P_0j.

Minimizing this finite expression subject to MBT1.2 defines V_C(m,n).
An exactly feasible primal plan suffices to give its cost as an upper
bound on an implementable actual control. Negative entries cause no
difficulty. The pointwise sign selector remains exact even for arbitrary
unknown shapes inside the bins.

## MBT2. Partial-transport dual and correct padding

The feasible primal set is compact and nonempty (use only null pairs).
Finite linear-program duality gives

    V_C(m,n)=max_(phi,psi in D)
                         sum_i m_i phi_i+sum_j n_j psi_j,  (MBT2.1)

where

    phi_i+psi_j<=C_ij,
    phi_i<=C_i0,  psi_j<=C_0j.                     (MBT2.2)

Here null potentials equal zero by the definition of the unpadded
partial-transport primal; no unsupported gauge normalization is needed.

Equivalently, choose a fixed

    M>sum_i A mu_i+sum_j A mu_j.

Add null marginal masses m_0=M-sum_i m_i and n_0=M-sum_j n_j, use
ordinary transport of common total M, and set C_00=0. Every partial
plan extends by

    P_00=M-sum_i m_i-sum_j n_j+sum_ij P_ij>0.

Conversely every padded plan restricts to a partial plan, with the
same nonnull cost. Positive P_00 forces phi_0+psi_0=0 at a dual optimum;
the usual opposite gauge shifts then set both to zero. Padding only
to the larger individual total could exclude independent one-coordinate
plans and is NOT sufficient. The fixed extra 00 proposals are harmless
self loops in a literal finite-clock implementation.

## MBT3. Exact worst-mass objective and finite potential bounds

Taking a supremum over the box in MBT1.1 and using MBT2.1 gives

    U_C:=max_(m,n in box)V_C(m,n)
       =max_(phi,psi in D) sum_i mu_i[a phi_i+(A-a)(phi_i)_+]
                         +sum_j mu_j[a psi_j+(A-a)(psi_j)_+]. (MBT3.1)

Only two SUPREMA have been interchanged. There is no unjustified
minimax exchange. Equivalently, V_C is convex in (m,n), as a supremum
of affine functions, so its maximum on the mass box is attained at
a box vertex. Thus complete vertex enumeration with certified feasible
primal upper costs is one finite upper-bound route.

There is also a finite bounded dual formulation. Define

    Uphi_i=C_i0,
    Upsi_j=C_0j,
    Lphi_i=min(C_i0, min_j(C_ij-Upsi_j)),
    Lpsi_j=min(C_0j, min_i(C_ij-Uphi_i)).            (MBT3.2)

Restricting D further by Lphi<=phi<=Uphi and Lpsi<=psi<=Upsi does
not change the maximum in MBT3.1. Indeed every feasible psi already
satisfies psi<=Upsi. Raising a phi_i below Lphi_i to Lphi_i preserves
all its constraints, because Lphi_i<=C_ij-Upsi_j<=C_ij-psi_j and
Lphi_i<=C_i0. It increases the objective. After all such changes,
raise the psi variables similarly, using phi<=Uphi. This gives the
claim directly, without assuming simultaneous saturation or a
particular optimal dual representative.

For each potential z in a mixed-sign interval [L,U], L<0<U, introduce
t=z_+ and a binary b with

    t>=z, t>=0,
    t<=z-L(1-b), t<=U b.                          (MBT3.3)

These are exactly equivalent to t=max(z,0). If L>=0 use t=z; if U<=0
use t=0. MBT3.1 therefore becomes a finite MILP with at most 2N binary
variables and explicit finite bounds. This is an exact representation
of the worst MASS value for the chosen upper-cost matrix.

A feasible point of this MAXIMIZATION provides a LOWER bound on U_C.
An upper generator certificate needs a proved GLOBAL upper bound for
the MILP, or exhaustive mass-vertex upper certificates, together with
verified cell costs. Floating solver status or a maximizing incumbent
alone is insufficient. A positive lower bound for U_C obstructs this
particular enclosure, not the original kinetic problem.

## MBT4. Uniform approximation of the actual annulus minimax

For this subsection take C_ij to be the exact rectangle suprema in
MBT1.3. Let I(k_0,k_1) be the infimum annulus action over all centrally
paired couplings of the two positive annulus marginals, allowing null
marks and the optimal relative sign. This infimum is attained on the
compact annulus-plus-null space after fixed padding.

Let omega be the maximum oscillation of c on any bin rectangle and
of its one-null restrictions on any bin. It tends to zero with the
maximal bin diameter for a continuous g on the relevant compact set.
For EVERY actual measurable kernel pair,

    I(k_0,k_1)<=V_C(m,n)
           <=I(k_0,k_1)+omega(sum_i m_i+sum_j n_j). (MBT4.1)

The first inequality follows by implementing the optimal finite plan
with product conditional shapes as in MBT1. For the second, aggregate
an actual optimal coupling into its cell masses P. Its exact cost and
sum P C differ by at most omega times its nonnull mass, which is at
most the sum of the two marginal masses. The finite LP is no larger
than the latter upper cost. The argument does not require actual
conditional barycenters or a density inside any paired rectangle.

Since every mass-box point is realized by some admissible kernel pair,
MBT4.1 implies the uniform minimax approximation

    sup_(k_0,k_1) I(k_0,k_1) <= U_C
      <= sup_(k_0,k_1) I(k_0,k_1)+2A mu(E) omega.   (MBT4.2)

Thus the unknown within-bin shape is a quantified vanishing error on
a FIXED annulus. For bins of diameter at most h, global derivative
bounds H1,H2 on the relevant evaluation region give

    omega<=2h min(2H1,4H2 R).

Additional certified entrywise over-enclosure errors add their maximum
times 2A mu(E). Refining only a cost grid without refining overly wide
physical bins need not remove the actual shape uncertainty.

This proves convergence to the finite-annulus central-coupling minimax.
It does not identify the optimum among arbitrary joint couplings which
move mass across the annulus boundary or break central symmetry.

## MBT5. Whole-remainder exterior and finite implementation

Outside E use independent one-coordinate even jumps for the two actual
remainders. Their exact combined action is

    integral_((0,epsilon) union (R,infinity))
           Delta_w g(W)[k_0(w)+k_1(w)]dw.

A valid uniform upper bound is

    T_ext=2A integral_outside [Delta_w g(W)]_+
                                      w^(-1-sigma)dw.      (MBT5.1)

If |g''|<=H2 near W on the epsilon range, the small part is at most
2A H2 epsilon^(2-sigma)/(2-sigma). Growth beta<sigma gives a large
part tending to zero as R tends to infinity; bounded g gives
8A||g||_infinity R^(-sigma)/sigma. Logarithmic growth also qualifies.
These are costs of exact admissible exterior channels, not deletion
of original jumps.

Consequently U_C+T_ext bounds an implementable control of the WHOLE
two remainder marginals, uniformly at every contrast including A/a=2.
Any separately reserved capture/common floors remain separate and are
counted only once. Every action here uses the existing remainder budget.

For the existing SCI approximation choose its microscopic eta<epsilon.
The physical annulus then has its exact original densities. The padded
clock has rate 2M, uses the actual finite bin masses and conditional
densities, and samples the selected finite plan and central signs.
Above eta the exterior channels have finite rates bounded by the
stable upper bound; below eta retain an appropriate additive stable
coupling, independently if desired. All original marginal components
are thus preserved within the established finite-proposal SCI law.
There is no new arbitrary measurable infinite-rate process assertion.

The outstanding computational action is a small-bin exact formulation
at the saved nonconvex kinetic profile, compared with the rank-permutation
upper matrix. A favorable numerical value would still need cell, tail,
angular, profile-exponent, and implementation errors enclosed before
any global contraction claim.
