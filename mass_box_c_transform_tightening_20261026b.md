# Exact c-transform difference bounds for the mass-box dual

Date: 2026-10-26. Provenance: `/root/entropy_flux` proposed the
row/column-difference tightening; `/root/assignment_coupling` independently
reconstructed the simultaneous-optimum argument and null-node scope.
Status: exact finite-dual refinement, not a numerical sign certificate.

Consider SWT/SCP/MCC's dual with finite costs C, null potentials fixed
to zero, and constraints

    phi_i+psi_j<=C_ij, phi_i<=C_i0, psi_j<=C_0j,

where i,j are NONNULL signed bins. Its reduced objective after removing
auxiliary positive-part variables is coordinatewise nondecreasing.
For the no-capacity support this is immediate; for fixed capacities
it follows from capacity<=lower marginal mass; for MCC it follows
from c(m,n)<=min(m,n), or directly from MCC2.

Define psi_0=phi_0=0. Starting from any feasible pair, first replace
all nonnull row potentials by

    phi_i'=min_(j including0)(C_ij-psi_j).          (CRT1)

Each increases or stays fixed; the pair remains feasible, and the
objective cannot decrease. Now replace all nonnull column potentials by

    psi_j'=min_(i including0)(C_ij-phi_i').         (CRT2)

Again each increases or stays fixed. The final pair (phi',psi') is
feasible, and the row potentials are unchanged from CRT1. Both
transforms stay within the previously proved potential boxes: their
upper bounds are the null costs, and their lower bounds follow from
the opposite potentials' upper bounds.

For two NONNULL rows i,k, CRT1 implies

    phi_i'-phi_k'<=max_(j including0)(C_ij-C_kj).   (CRT3)

Indeed the difference of two minima of arrays that subtract the same
psi_j is at most the largest entrywise difference. The final column
transform does not alter this numerical inequality. CRT2 likewise gives

    psi_j'-psi_l'<=max_(i including0)(C_ij-C_il)    (CRT4)

for any two NONNULL columns j,l. Starting from a global maximizer thus
produces a global maximizer satisfying BOTH families simultaneously.
No assumption that all row and column potentials are simultaneously
fixed points of both transforms is needed.

Consequently one may add all these linear inequalities, or any subset
such as both orientations of adjacent-bin pairs, without changing the
exact maximization value. They may reduce a MILP's continuous relaxation
or branching burden. This does not guarantee a speed improvement on
every matrix. The inequalities preserve a global optimum; they need
not preserve the optimum of every fixed binary branch separately.

The null COLUMN/ROW must be included inside each maximum. The compared
rows/columns themselves remain nonnull: phi_0=psi_0=0 need not be
saturated under CRT1--2. Treating the null potential as another fully
c-transformed node would require an additional argument and is not
asserted here.

For certified numerical work the constants are formed from the SAME
fixed upper-cost matrix being optimized, with their arithmetic enclosed.
These bounds do not certify a point-sampled cost matrix as a physical
cell envelope and do not turn a maximizing incumbent into a global
upper bound.
