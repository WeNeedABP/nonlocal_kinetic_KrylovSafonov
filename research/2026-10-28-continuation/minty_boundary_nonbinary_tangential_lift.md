# A finite tangential lift needs binary multiplicity only on ordinary points

Date: 2026-10-28. Author: /root/minty_boundary.
Status: conditional strengthening of MBF; existence of the lift remains
UNPROVED. The pathwise sufficient premise below is also UNPROVED for
the actual source.

## MTL1. The weaker lifting premise

Use MAR's Minty maps G,P, regular parameter set R and exceptional set
E, and put Htilde=P_1. Let

    Chat=theta (partial_2 Htilde,-partial_1 Htilde)

be a locally integrable vector field. Require only that theta agrees
almost everywhere on R with the canonical multiplicity
1_{DP12>0}. On E, theta may take arbitrary finite real values; it need
not be binary, bounded, or nonnegative, provided Chat is locally L1.
Suppose additionally that div Chat is locally finite Radon.

Under HHE's whole-graph, spatial-occupation-AC and finite actual hinge
source hypotheses, these premises force q=0. Thus this is a WEAKER
sufficient premise than MBF's binary extension. A finite nonnegative
real tangential filling is enough in particular.

## MTL2. Why nonbinary values on E do not affect the argument

The physical current identity remains unchanged: DG=0 almost
everywhere on E, so the added current pushes to zero. MFR therefore
identifies the lifted ordinary source as q(G) det DG. In the actual
C1 setting supplied by ACP, this is the entire lifted boundary on
parameter preimages of interior compact physical sets.

The product test phi(Htilde)psi remains valid for a locally L1
current and finite measure boundary: smooth approximation of the
Lipschitz test gives uniformly bounded gradients converging almost
everywhere, and dominated convergence uses |Chat| in L1. Coarea and
the cancellation Chat dot grad Htilde=0 give the same level
boundary disintegration as MBL.

For almost every active level h, its current on the inverse AC graph
is

    -theta_h(eta) (T_eta(h,eta),1) d eta.

Finite level boundary makes theta_h locally BV on every interior
active interval, exactly by MBL's test zeta(s)f(eta). A real BV
function need not have purely jump derivative. Nevertheless its
ordinary derivative is zero almost everywhere on each level set
{theta_h=0} and {theta_h=1}. Indeed at a density point of either set
where the approximate derivative exists, a nonzero derivative would
contradict that density. Consequently the absolutely continuous part
of D theta_h vanishes on their union.

On R the multiplicity belongs to this union. Coarea separates any
ambient-singular boundary part from the ambient ordinary density,
just as in MBL3. Therefore the ordinary density of div Chat vanishes
on R intersect {DP11>0}. MFR locates q(G) det DG in precisely this
noncritical region. It follows that q=0. Possible absolutely
continuous variation of theta_h on E is irrelevant: the actual
ordinary source has zero density there, since det DG=0 there.

This argument uses locality of the derivative of a one-dimensional
BV FUNCTION. It does not use the false general locality assertion
for the divergence of a multidimensional field.

## MTL3. A source-preserving path criterion that would supply the lift

Here is a precise sufficient premise for MTL1 in ACP's C1 setting.
Localize a physical hinge current C with a nonnegative smooth cutoff
chi supported in a compact physical rectangle K, with chi=1 on a
smaller rectangle. The finite normal current chi C has nonnegative
time component and nonpositive spatial component. It is acyclic,
and admits the usual finite, mass-preserving decomposition into
oriented rectifiable curves; discard zero-length curves. Assume the
EXTRA assertion

    H=U_t is constant on almost every curve of such a decomposition.
                                                        (MTL3.1)

One only needs this on a local exhaustion of interior physical
rectangles. The decomposition is the normal-current superposition;
it is not asserted that arbitrary original stochastic paths satisfy
(MTL3.1).

Then a finite locally L1 tangential Minty lift exists, with canonical
multiplicity on the smaller rectangle and nonnegative real
multiplicity on E. Thus (MTL3.1), together with the actual HHE source,
would yield the whole-graph contradiction by MTL1.

## MTL4. Rectifiability and finite boundary of the lifted curves

Write a nontrivial curve as gamma=(t,y), with t nondecreasing and y
nonincreasing. On C's nonzero set, H_t>0 and H_y>0, so y is strictly
decreasing along every nontrivial oriented subarc. Let H=h along the
curve, and lift it by the continuous map

    S=Id+grad U,    Gamma=S composed with gamma.

The first lifted coordinate is t+h. Convex monotonicity at two points
z_1,z_2 of the curve gives

    (U_y(z_2)-U_y(z_1))(y_2-y_1)>=0,

because the U_t difference is zero. Thus U_y, like y, is
nonincreasing along the oriented curve. Both coordinates of Gamma
are monotone, in opposite directions. In particular

    length(Gamma) <= width_t(K)+width_y(K)+osc_K U_y.

The finite curve measure therefore gives a finite lifted current.
Its boundary is obtained by pushing each pair of endpoints through
S, and has total variation no greater than twice the curve measure.
Since G composed with Gamma=gamma and G is Lipschitz, its physical
pushforward is exactly chi C. Since P_1 composed with Gamma=h, the
lift is tangent to the Lipschitz Minty Hamiltonian.

## MTL5. The curve lift has an ordinary multiplicity

The constant level h of each curve has an absolutely continuous
marginal under the curve measure. Indeed, for any Lebesgue-null set
N of levels, the mass-preserving physical decomposition and Sobolev
coarea give

    integral_{h in N} length(gamma) d(curve measure)
       = integral_{H in N} chi |C| dz = 0.

Every retained curve has positive length, so its level marginal
itself gives N zero mass. Write this marginal as ell(h) dh and
disintegrate the finite curve measure in h. Absorb the marginal density
ell(h) into every level multiplicity below; probability-normalized
conditional curve measures alone would omit this factor.
For almost every h, IHL applied to the Lipschitz Htilde gives its
active inverse level as an AC graph over the second parameter
coordinate eta. The lifted curves lie on this graph, with decreasing
eta orientation, and are subarcs of it. Summing their nonnegative
indicator multiplicities gives a measurable locally integrable
level multiplicity theta_h. The preceding total length bound makes
its weighted arc-length integral finite.

The triangular area formula for (s,eta)->(P_1(s,eta),eta) identifies
this integrated graph current with an ordinary locally L1 field

    theta(s,eta) (DP12,-DP11).

The critical set DP11=0 has zero image area under the triangular
map. Hence it contributes zero eta-length for almost every h;
IHL's AC graph has no remaining singular graph length there.
On R the ordinary physical area formula and injectivity of G
identify theta with chi(G) times the canonical zero/one multiplicity.
On the smaller rectangle chi=1. On E the multiplicity is merely
nonnegative, which is exactly why MTL1 is useful.

## MTL6. The remaining source-sensitive obligation

No proof of (MTL3.1) is supplied. The pointwise relation
C dot grad H=0 does not justify a Sobolev chain rule on the
superposed curves at W1,1 regularity. ACP supplies continuity of H,
so it excludes jumps of H along a continuous curve, but it does not
exclude continuous singular variation. The normal component of a
convex gradient can be highly irregular along a curve; ordinary
pointwise rank-one Hessian information does not itself control that
trace. Generic inverse regularity is also insufficient, as ELB shows.

The improvement here is exact: a prospective path proof need only
produce a finite REAL tangential filling; it need not establish a
binary exceptional-set occupation. The actual source still has to
supply level preservation or another finite tangential-lift estimate.
