# Exact finite-annulus assignment couplings

Date: 2026-10-26. Author: `/root`; suggested direction by
`/root/quantitative_coupling`. Status: elementary auxiliary construction,
self-checked; separate review requested. No global contraction is proved.
This extends the finite control search formulation, not the target theorem.
The existing arithmetic cycles remain credited to KP13 in coupling_probe.md.

## FAC1. Exact marginals without arithmetic jump bins

Fix a symmetric annulus E={a<|w|<b}, 0<a<b<infinity, and the finite
common measure mu(dw)=lambda |w|^(-d-sigma) 1_E dw, of mass M.
Suppose E is partitioned, up to mu-null sets, into N measurable bins
B_i of equal mass m=M/N. Let mu_i be the restriction to B_i.
For any nonnegative doubly stochastic matrix P, define

    Pi_P(dw,dz) = sum_(i,j) (P_ij/m) mu_i(dw) mu_j(dz).

Both marginals are exactly mu: summing over j gives mu_i since
mu_j(E)=m and sum_j P_ij=1; column sums give the second marginal.
Each joint jump changes the relative velocity W=V0-V1 to W+w-z.
Synchronize the rest of the common kernel min(K0,K1)-mu and leave the
two nonnegative unmatched marginals independent. Thus the full original
source kernels are preserved exactly, with arbitrary measurable source
dependence. Since mu is an even common removal, all remaining marginal
measures are even. The finite joint proposal has total rate M.

For a test F(Y,W), the integrated coordinate-truncation compensation
of Pi_P is zero: its two identical marginals give
integral [w 1_(|w|<=1)-z 1_(|z|<=1)] Pi_P=0. Consequently its exact
finite-channel generator is

    A_P F = integral [F(Y,W+w-z)-F(Y,W)] Pi_P(dw,dz).

This is a raw finite-channel formula. A separate relative-velocity
truncation convention would require its corresponding drift adjustment.
The residual mismatch contributes exactly
(1/2) integral delta_w^2 F |K0(w)-K1(w)| dw in the scalar even case,
with positive-part upper bound (Lambda-lambda)/2 times the stable integral.
There is no factor-two independent-common-residual penalty.

## FAC2. Assignment reduction and certified within-bin error

Set

    C_ij = m^(-2) integral_(B_i x B_j)
               [F(Y,W+w-z)-F(Y,W)] mu(dw) mu(dz).

Then A_P F=m sum P_ij C_ij. The minimum over doubly stochastic matrices
is attained by a permutation matrix. One proof needs only the elementary
finite decomposition: the positive support of a doubly stochastic matrix
has a perfect matching by the row/column mass inequality; subtract the
smallest matched entry times that permutation, normalize the remainder,
and repeat, reducing the number of positive entries. This expresses P as
a convex combination of permutations, so a linear functional attains its
minimum at one of them. Each chosen permutation still uses the product
measure inside paired bins, not a point mass at their representatives.

Assume all bins have diameter at most h. Let omega be a uniform modulus
of continuity of u -> F(Y,W+u) on the compact closure of E-E.
Replacing w,z in each bin pair by representatives c_i,c_j changes each
cost by at most omega(2h). Therefore the exact assignment optimum and
the representative-matrix optimum differ by at most M omega(2h).
The permutation selected by the representative problem has actual cost
at most that representative optimum plus M omega(2h). In particular an
upper bound can be certified directly with binwise suprema; no floating
quadrature is needed for this implication. If F is L-Lipschitz there,
the bound is 2MLh.

More generally any joint measure Pi with both marginals mu has bin
masses pi_ij. The matrix P_ij=pi_ij/m is doubly stochastic. Replacing
its within-bin conditional couplings by the products above changes its
cost by at most M omega(2h): in the same bin pair each possible w-z
differs from any other by at most 2h. Hence the finite-bin class
approximates the infimum over ALL couplings of this fixed finite mu
to that accuracy. This assertion does not approximate the unmatched
kernel part, unbounded jumps, or an infinite-rate limiting coupling.

In d=1, partition each component (-b,-a) and (a,b) into the same number
of equal-mass intervals. Their common maximal diameter tends to zero,
since the density is positive and bounded above/below on this fixed
annulus. Thus the preceding approximation is an executable convergent
finite search for the annulus-only problem.

## FAC3. Scope and next action

For a finite collection of such partitions and a continuous F, select
the least-cost permutation with deterministic tie breaking. Its costs
are measurable in (Y,W), so it gives a measurable finite-rate proposal.
Within the existing SCI finite-residual interface, synchronizing the
remaining additive floor and interlacing these finite proposals preserves
the admitted marginal generators. This is not an existence theorem for
an arbitrary infinite-rate measurable coupling.

The next concrete calculation is a projective-profile policy iteration
using this full assignment control on a fixed annulus, then certified
bin, angular-grid, increment-tail and positive-exponent errors. A negative
finite result only concerns that annulus, basis and search. A positive
finite result remains a candidate until those errors, all angular tails,
stopping/exits, and the target PDE comparison are proved. The previously
proved VCB cone and the necessary fast-flight/minimum constraints remain
mandatory checks. No such global candidate is asserted here.
