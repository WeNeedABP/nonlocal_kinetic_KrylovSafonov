# Independent audit of the critical-grid sparse-cover obstruction

Date: 2026-10-30. Auditor: `/root/sharp_current`.
Status: **NO_GAP_FOUND** in the stated free-law auxiliary countermodel.

Source inspected in full:
`scalar_critical_grid_sparse_cover_obstruction.md`, frozen blob
`fbfc025e5497cd76c383c6cd87bbebb146c95fe3` (CGS).
The author and root developed this critical two-grid argument. I
independently reconstructed it after the complete written source was
provided; I did not contribute to the two-grid matching proof.

I also fetched and read the full inherited PSH source,
`projected_singular_velocity_hyperplane_20261027a.md`, blob
`cbaf64d3d6e6802eb2ecc393ba7c44533eaeee07`, and independently reopened
the primary source T. Tao, *A quantitative version of the Besicovitch
projection theorem via multiscale analysis*, arXiv:0706.2646v2,
15 May 2008, https://arxiv.org/pdf/0706.2646 . Theorem 1.6 on printed
page 2 and Proposition 1.16 on printed page 6 have exactly the finite
length/pure-unrectifiability and two-null-projection hypotheses used
here. Spherical measure is comparable to Hausdorff measure as stated
on printed page 1.

## ACG1. Critical measure and the graph interface

The identity Delta_n=(M_n+1)R_n follows exactly from R_n=R_parent/M_n^2.
The interval counting argument gives the uniform one-half Frostman
bound for nu. Its product gives lambda(B(z,r))<=Cr. The mass
distribution inequality therefore gives positive H^1 measure, while
the P_n^2 squares of diameter sqrt(2)R_n give finite H^1 measure.
Both coordinate projections have zero length.

The source's direct pure-unrectifiability proof is valid: for each
Lipschitz parametrized curve, the scalar area formula forces each
coordinate derivative to vanish almost everywhere on its preimage
of C. The vector derivative consequently vanishes almost everywhere
on the preimage of K; the curve area formula then gives zero H^1
intersection. This also verifies the hypothesis of the independently
checked primary projection theorem.

The slope-to-angle map on [1,6/5] is nondegenerate, so null almost
every orthogonal projection becomes null P_t(K) for almost every t.
The joint carrier is compact, and Fubini makes its spacetime measure
zero. The free law has zero jump kernel and constant velocity, hence
satisfies PSH's stated UPPER-bound-only assumptions, including absence
of a continuous velocity martingale part. PSH therefore yields the
Dirac conditional velocity on the full singular occupation. No
H^1-null radial argument from the earlier NHC construction has been
used at this critical dimension.

The zero divergences of all bounded velocity-test currents follow
directly by integration along complete free paths. Only finite-valued
Borel functions of the initial phase are claimed readable; an
independent extra initial coin is correctly excluded by the final
wording correction.

## ACG2. The first grid creates overlap without losing the velocity gap

For a slope satisfying the countable all-q Diophantine estimates,
Dirichlet at N=floor(3M/5) gives

    c_(t,epsilon) M^(1/(1+epsilon))<=q<=0.6M,
    |p|<=0.73M,  |qt-p|<=1/N.

Thus the fixed index shift (-p,q) has at least
(M-|p|)(M-q)>=0.1M^2 valid directed pairs for sufficiently large M.
Each child is the endpoint of at most two such pairs. Their projected
left endpoints differ by at most 1.8R_n, while each full projected
child interval has length at least 2R_n. A common interval of a fixed
positive fraction of R_n, with a fixed interior margin in BOTH child
projections, exists uniformly over every selected pair and slope.

Subtracting the two possible velocity offsets within the children
costs at most R_n. The remaining gap is bounded below by
c_(t,epsilon)R_parent M^(-epsilon/(1+epsilon)). This is the required
coarse gap; multiplying the Dirichlet vector would destroy the useful
overlap and is correctly avoided.

## ACG3. Uniform next-grid bin count and positive-mass matching

Consider a bin of length 10Delta' in the fixed interior interval of
a projected square of side L. For a velocity grid index j, the whole
shifted bin lies in [0,L-R'] precisely when jDelta' belongs to the
intersection of [0,L-R'] with an interval determined by the two bin
endpoints, after division by t. The fixed distance from both ends of
the full projection gives this intersection length at least cL,
uniformly for 1<=t<=6/5. Hence at least cM' velocity indices are
admissible for large M'. For each of them the spatial interval of
length 10Delta' contains at least nine spatial grid indices.

There are at least c_2M' disjoint half-open bins in the common
interior interval. Each contains at least c_1M' grandchildren from
each child. If no bin has an occupied grandchild from both children,
each bin consumes at least c_1M' missing grandchildren from one of
the two lists. Half-open disjointness prevents double counting.
The total missing count would then exceed c_1c_2(M')^2, contradicting
the bound 2delta_0(M')^2. Thus a paired bin exists.

Selecting F-points in these grandchildren adds at most
2(1+t)R' to their projected left-endpoint gap, so the distance is at
most 20Delta'. The original level-n velocity gap survives unchanged.
This count uses only the next grid at its COARSE spacing Delta', not
a false spacing estimate of order R'.

## ACG4. All positive pieces and every intermediate radius

For any positive lambda-measure F, cylinder martingale convergence
gives parent cylinders whose relative F-mass tends to one. The number
of children with relative F-mass at most 1-delta_0 is o(M_n^2).
Deleting bad endpoints from the at least 0.1M_n^2 valid shifted pairs
leaves a good pair. Each good child's unoccupied grandchildren have
fraction at most delta_0, because all grandchildren have equal mass.
ACG3 thus applies at EVERY sufficiently large level.

It yields Omega_F(r_n)>=A_n with r_n=20Delta_(n+1). For every
r in [r_n,r_(n-1)],

    Omega_F(r)/r^gamma
      >=c R_(n-1)^(1-gamma) M_n^(gamma-kappa).

Choose the countable epsilon with kappa=epsilon/(1+epsilon)<gamma.
The prescribed M_n>=R_(n-1)^(-n^2) makes the right side tend to
infinity. Successive intervals cover all sufficiently small radii.
The conclusion is therefore a full limit to infinity, not a bad
subsequence. The full-measure slope set is chosen independently of
F and gamma; every positive graph restriction can subsequently be
lifted to the full lambda-measure PSH graph set.

Finally, any increasing modulus on a positive piece dominates its
oscillation. With gamma=1/(2p), the full-radius lower bound makes
the integral of omega^(-p) finite near zero. This proves the stated
all-finite-p Osgood obstruction without concavity.

## ACG5. Scope

The construction defeats a graph-cover deduction from finite weighted
normal currents, one-half concentration, bounded martingale velocity
and singular projected occupation alone. It is stronger in that
precise respect than NHC/NGO/NDO, which left sparse good scales.
Its kernel is zero. It has no stable lower bound, diffuse receiving
source or actual postbirth production. No actual-law graph exclusion,
same-clock communication theorem, or classical Holder target is
contradicted. Those missing actual-law inputs remain necessary in
any proposed application of SPG or OGE to the unrestricted target.
