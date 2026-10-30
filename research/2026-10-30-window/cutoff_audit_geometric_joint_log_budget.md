# Independent audit of the geometric receiver's joint log budget

Date: 2026-10-30. Reviewer: /root/fixed_cutoff.
Source: `root_geometric_receiver_joint_log_budget.md` (GJL), exact
blob `6a6707730669b4225b9526c097bc0bf1215f659c`.
Result: NO_GAP_FOUND in the stated auxiliary implication, conditional
on the frozen NCF/SSN/STE/GRS inputs. No source-trace communication
conclusion is included.

## GJA1. Joint modulus and the exact finite-alpha cost

At the same receiving velocity in a fixed bounded ball, the velocity
increment in STE's gauge vanishes. For ell=|dt|+|dx|<=1,
|dt|^(1/sigma)<=ell^(1/(1+sigma)) and
|dx-dt v|<=C_B ell. Thus the gauge is bounded by
C_B ell^(1/(1+sigma)). Raising the fixed constant to alpha costs
1+O(alpha), as does the NCF range map. Clipping and averaging use
the SAME receiving velocity; no cross-velocity modulus is inserted.

For arbitrary opposite-color points, 1-d_0-d_1 is the signed
difference of their common receiver mean. Its bound by the absolute
modulus yields GJL2.1 even if that difference is negative. Marginal
domination pays the two deficit integrals. The partial-coupling mass
is at most T/2. The decreasing quotient (1-exp(-u))/u gives precisely
the stated truncated logarithmic bound, including the diagonal.

## GJA2. Lifting all partial couplings is valid

The cemetery augmentation makes each approximating and limiting
marginal have one common finite mass. On the resulting Polish space,
narrow convergence admits couplings with bounded transport distance
tending to zero. Disintegrating over each limiting augmented marginal
and applying the two kernels to a target partial coupling produces
admissible approximating marginals. Their possible cemetery mass
tends to zero because the cemetery is isolated and the target has
none. Discarding it therefore preserves narrow convergence to the
target partial coupling.

This proves the ALL-partial-couplings lift used in GJL3; a choice of
an optimal plan or conditional same-time convergence is unnecessary.
The cost min(log^+(1/ell),L) is bounded and continuous at every point,
including ell=0 and ell=1. The order is fixed L, then alpha to zero,
then L to infinity. It yields the asserted full joint logarithmic
budget with constant (1+sigma)C_*.

## GJA3. Observation and domination interfaces

LPD applies directly on R^(d+1). Equivalence between the sum norm
and Euclidean norm adds only a bounded constant times total mass
to the log budget. Taking independent time Gaussian and spatial
stable noise gives the finite positive-moment hypothesis. Exact
physical time and additional phase/count/birth observations reduce
posterior variance by data processing. The exact change of scale
e=h^((1+sigma)/sigma) is legitimate because the stated observed
spatial coordinate is centered at X.

For a fixed constant A, domination by A nu transfers the coupling
bound by rescaling each admissible plan. Strict positivity of W h
alone transfers null sets and the readable bit, but supplies no
finite uniform A for the full occupation. The source states both
facts distinctly.

Finally a fixed limiting prior has a vanishing microscopic Dini
tail. GJL does not exchange that statement with uniform microscopic
tails over alpha, nor use it to divide a signed current by its
possibly small color risk. The explicit LMC countertest, inherited
LDB/LDN priority, and unresolved limiting common-row/source-age
interfaces are all retained. These qualifications are mathematically
necessary and sufficient for the auxiliary scope claimed here.
