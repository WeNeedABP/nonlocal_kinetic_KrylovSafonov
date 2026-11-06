# Mass-conditioned common overlap and a three-choice worst adversary

Date: 2026-10-26. Provenance: `/root/assignment_coupling` derived the
sharp mass-conditioned overlap and its four-vertex dual reduction;
`/root` observed that the both-high vertex is dominated, including
independent signed capacities. The resulting three-choice formula was
independently reconstructed by `/root/assignment_coupling` below.
Status: exact strengthening of SWT/SCP's finite control; no numeric
cell or global generator certificate is claimed.

## MCC1. A larger guaranteed common measure

On a positive physical bin B of stable mass mu, let the two actual
densities have masses m,n in [a mu,A mu]. Pointwise min(k_0,k_1)
is at least a times the stable density and at least k_0+k_1 minus
A times that density. Therefore its bin mass is at least

    c(m,n)=max(a mu,m+n-A mu).                     (MCC1)

This is sharp for every pair of masses. For A>a, write
k_i=[a+(A-a)1_(E_i)]nu on B and choose the two sets with the required
stable masses and the smallest possible intersection. The atomless
stable measure permits intersection mass max(0,nu(E_0)+nu(E_1)-mu).
The resulting common mass is exactly MCC1. For A=a the statement is
immediate.

For each signed bin choose any synchronous amount z_alpha<=c(m,n),
extracting that amount as a fraction of the ACTUAL common minimum
measure in the bin. Remove it from both marginals and couple it exactly
on the diagonal. This generalizes SCP's fixed a mu capacity. Positive
and negative signed amounts may be chosen independently; the same
measure is removed from the two coordinates, so their residual first
moments still agree. All compensation and finite-proposal arguments
of SCP remain valid. The remaining product-cell cost matrix must bound
arbitrary residual within-bin shapes, as its rectangle bounds do.

## MCC2. Exact worst-mass reduction

For a reflected bin pair put

    Phi=phi_+ +phi_-,  Psi=psi_+ +psi_-,  S=Phi+Psi,
    H=(phi_+ +psi_+)_+ +(phi_- +psi_-)_+.

Using independent signed synchronous capacities, its contribution to
the fixed-mass dual is m Phi+n Psi-c(m,n) H. The global dual feasible
set D is unchanged. For fixed potentials this expression is affine
on each of the two triangles into which
m+n=(a+A)mu divides the mass square [a mu,A mu]^2. The triangles
have only the four original square vertices. Its maximum is therefore
attained at one of those four vertices; no interior mass optimizer
has been silently discarded.

After dividing by mu, the four values are

    aa: a(S-H),
    Aa: a(S-H)+(A-a)Phi,
    aA: a(S-H)+(A-a)Psi,
    AA: A(S-H).

Since H>=S, the AA value is no larger than aa. Consequently the exact
worst support at this bin is

    mu [a(S-H)+(A-a)max(Phi,Psi,0)].               (MCC2)

Summing this expression over positive bins and maximizing over D
gives the exact robust upper value for the chosen signed cell-cost
matrix and adaptive synchronous capacities. Supremum over masses and
dual variables commute; no min/max interchange is used.

Equivalently, exhaustive primal enumeration needs only the THREE
paired mass choices (a,a),(A,a),(a,A) per positive bin, with synchronous
capacity min(m,n) at each such vertex. The both-high choice is never
needed. Thus 3^N cases suffice instead of 4^N. This conclusion concerns
the finite upper-cost formulation, including its residual-shape bounds.

For reflection-paired extraction z_+=z_-, replace H by S_+. The
worst support becomes

    mu [a min(S,0)+(A-a)max(Phi,Psi,0)].            (MCC3)

Independent signed extraction gives a no larger upper value because
its H is at least S_+. It need not preserve evenness of each residual
separately; equality of their first moments is the required property.

## MCC3. Old potential bounds and an economical exact MILP

The individual feasible potential bounds from SWT/SCP remain exact.
For fixed actual masses, increasing one potential increases its linear
mass term with slope m or n, and can increase its penalty with slope
at most c(m,n). Since c(m,n)<=min(m,n), the fixed-mass dual objective
is coordinatewise nondecreasing. Its mass supremum has the same
property. Thus feasible upward clipping to the old lower potential
bounds cannot decrease the objective. The direct formula MCC2 gives
the same conclusion: aS-aH is nondecreasing in each individual
potential, and so is max(Phi,Psi,0).

Represent each summand of H by a continuous epigraph variable
h_+>=phi_+ +psi_+, h_+>=0, and similarly h_-. Because its coefficient
is -a mu<0, a maximizing solution can take these at the exact positive
parts. Their explicit finite upper bounds come from the potential box.

To represent t=max(Phi,Psi,0), let L_Phi,U_Phi,L_Psi,U_Psi be the
valid sums of the corresponding individual bounds and put
U_t=max(U_Phi,U_Psi,0). Use binary b_L,b_R with b_L+b_R<=1 and

    t>=Phi, t>=Psi, t>=0,
    t<=Phi+(U_t-L_Phi)(1-b_L),
    t<=Psi+(U_t-L_Psi)(1-b_R),
    t<=U_t(b_L+b_R),  t<=U_t.                     (MCC4)

If both binaries vanish, t=0 and both potentials sums are nonpositive.
If b_L=1, then t=Phi>=max(Psi,0); the b_R case is analogous. Conversely
every triple (Phi,Psi,t=max(Phi,Psi,0)) admits one of these choices.
The inactive upper inequalities are harmless because t<=U_t and the
relevant potential sum is at least its lower bound. Thus MCC4 is exact.

There are only TWO binary variables per positive bin, the same count
as the original SWT grouped-positive-part formulation. The new negative
capacity terms introduce none. As before, a maximizing incumbent is
a lower bound on this worst upper model; a generator certificate needs
a global maximization upper bound or complete primal vertex upper
certificates, together with validated physical-cell costs and tails.

## MCC4. Comparison and limits

Adaptive common capacity is at least the old a mu capacity at every
mass vector. Therefore its implementable control class is larger and
its robust upper value cannot increase for the same shape-bound matrix.
In the dual formula it replaces the previous
(Phi)_+ +(Psi)_+ by max(Phi,Psi,0), while retaining the appropriate H.
This captures the fact that simultaneously large marginal masses force
additional exactly synchronizable common measure.

No same-bin unknown shape is falsely set equal to another. The extra
zero-cost resource is an actual shared submeasure of the two original
kernels. All remaining shapes are still covered by the verified cost
matrix. The annulus approximation and exterior obligations of SWT
remain in force; no whole-target sign follows from this reduction alone.
