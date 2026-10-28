# Independent audit of the nonbinary tangential Minty lift

Date: 2026-10-28. Auditor: `/root/final_minty_audit`.
Target: `minty_boundary_nonbinary_tangential_lift.md` (MTL).
Verdict: the conditional theorem and the conditional path criterion pass,
with the measure-identification details below. Neither supplies the
unproved level-preservation premise for an actual normal-current
decomposition. Neither resolves the whole-graph or spatial-label problem.

## 1. A real filling on the exceptional set is sufficient

Use MAR's notation, with `a=DP11`, `b=DP12`, and
`J grad P1=(b,-a)`. On the exceptional set E, MAR proves `DG=0`,
`DP=Id`; on R, the canonical multiplicity is `1_{b>0}`. Therefore an
L1 field `Chat=theta (b,-a)` with this prescribed multiplicity on R
has exactly the same physical current pushforward as the canonical
field, regardless of its real multiplicity on E. The identity is a
vector-measure identity and follows from MAR on R and `DG Chat=0` on E.

If `mu=div Chat` is locally finite, the smooth approximation argument
does extend its distributional identity to compactly supported
Lipschitz tests: the tests converge uniformly, their gradients are
uniformly bounded and converge almost everywhere, and `|Chat|` is
integrable. Consequently the MFR pushforward proof applies verbatim.
In ACP's actual C1 setting, G is injective over the whole interior base
domain, so on parameter preimages of interior compact sets

    mu = q(G) det DG ds deta.

In particular this boundary is absolutely continuous and has zero
density on E. The same conclusion on the ordinary part remains valid
under the weaker differentiability-set formulation of MFR.

The product test `phi(P1) psi` is legitimate for the same L1 reason.
Its tangency cancellation gives an absolutely continuous level
disintegration of the finite boundary. IHL and MBL then identify the
level current as `-theta_h (T_eta,1) d eta`. Localizing the test to an
interior inverse-graph interval shows `theta_h` is a real BV function
there. It need not have purely jump derivative. The required weaker
fact is exact: the absolutely continuous derivative of a real BV
function vanishes almost everywhere on each set where its value equals
a fixed constant. Thus its ordinary derivative vanishes on
`{theta_h=0} union {theta_h=1}`.

The equality with the canonical multiplicity on R transfers to almost
every noncritical level by coarea. Separating the ambient-singular part
of a boundary from its ambient density, exactly as in MBL3, therefore
forces that density to vanish on `R intersect {a>0}`. The HHE ordinary
source is supported there after the area formula; the critical part
has zero source. Hence q=0. This uses one-dimensional BV locality,
not a general locality assertion for multidimensional divergence.

## 2. Geometry of a level-preserving path

Assume the EXTRA MTL3.1 premise for a finite mass-preserving normal
current decomposition of the localized physical current `chi C`.
The direction of C is in the quadrant `dt>=0`, `dy<=0`, and on its
nonzero set `dy/d(length)<0`. Mass preservation implies that almost
every retained curve spends zero arclength on exceptional orientation
sets or on `{C=0}`. Thus y is strictly decreasing on every nontrivial
subarc of almost every curve, while t is nondecreasing.

If H is constant, convexity at two points gives

    (Uy(z2)-Uy(z1)) (y2-y1) >= 0.

Hence Uy is nonincreasing along the oriented curve. For its Minty
lift `Gamma=(t+H,y+Uy)`, the first coordinate is nondecreasing and the
second strictly decreasing. Its length is at most

    width_t(K) + width_y(K) + osc_K Uy.

This yields finite total lifted length for the finite curve measure.
Endpoint pushforward gives a finite boundary, bounded by twice its
total curve measure. Reparameterizing each monotone lifted curve by
arclength produces a rectifiable current. Since G is Lipschitz and
`G composed with Gamma=gamma`, pushing this current by G gives the
original localized current, including its orientation.

## 3. Why the curve current is an ordinary L1 field

This is the potentially delicate step; its proof does not assume that
the nonsmooth inverse S preserves Lebesgue-null sets.

Let pi be the finite measure of nontrivial curves and h their constant
H-value. For every Lebesgue-null set N of values, mass preservation and
Sobolev coarea imply

    integral_{h in N} length(gamma) d pi
       = integral_{H in N} chi |C| dz = 0,

because `|C| <= |grad H|`. Each retained physical curve has positive
length, so its level marginal `h_#pi` is absolutely continuous. Write
this marginal as `ell(h) dh`; its density ell must be included in the
subsequent level multiplicity. A disintegration normalized to
probability curves at each h without this factor would be incorrect.

For almost every such h, IHL makes the active inverse level of the
Lipschitz P1 an AC graph `eta -> (T(h,eta),eta)`. The lifted curves,
whose eta coordinate is strictly decreasing, are oriented subarcs of
that graph. Local rectangles can be chosen so each relevant segment
lies in an active graph; a countable exhaustion suffices. Sum their
nonnegative interval indicators, multiplied by ell(h), to obtain the
level multiplicity theta_h. The finite total lifted length is exactly
the integrability of `theta_h sqrt(1+|T_eta|^2)` in `dh d eta`.

There is no lost critical graph current. For the Lipschitz triangular
map `(s,eta) -> (P1(s,eta),eta)`, the image of `{a=0}` is planar-null
by the area formula. Thus its eta sections are null for almost every h.
Since the inverse graph is AC, these null eta sets have zero graph
arclength. Horizontal plateau segments are likewise absent on these
good AC inverse levels; the strictly decreasing eta of a lifted
nontrivial curve also excludes such segments directly.

The triangular area/coarea formula now identifies the integrated curve
current with

    theta(s,eta) (b,-a) ds deta,

an ordinary locally L1 vector field; its norm integral equals the total
level-current length. No integrability of theta alone is required.
Injectivity of G and the physical area formula on R identify its
multiplicity there as `chi(G) 1_{b>0}` wherever the tangent is nonzero;
one may set it to zero on zero-tangent points. On E it is nonnegative
and otherwise unrestricted. Inside the smaller rectangle where chi=1,
this is precisely the MTL1 premise.

## 4. Exact unresolved obligation

The condition `C dot grad H=0` almost everywhere in the plane does not
prove that H is constant on the superposed curves. At the available
regularity, an unjustified chain rule would involve a product of L1
Hessian factors. ACP gives continuity of H, which excludes jumps but
does not exclude continuous singular variation along those curves.
The audit supplies no such trace estimate. MTL is a useful reduction:
one needs a finite real tangential lift, or a proof of level
preservation yielding it; binary exceptional multiplicity is unnecessary.
