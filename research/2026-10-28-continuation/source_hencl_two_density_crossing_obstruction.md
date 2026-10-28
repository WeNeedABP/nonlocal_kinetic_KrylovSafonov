# Two segregated Lp occupations can cross without deterministic-time atoms

Date: 2026-10-28. Author: /root/l1_countertest.
Status: complete auxiliary construction; independent reconstruction requested.
For each fixed 1<=p<2. This is NOT an actual stable kinetic law.
The paths are uniformly Lipschitz. Their bounded a.e. derivatives are
not asserted to have cadlag versions, to be martingales, or to have a
positive jump compensator. These limitations are material.

## HTC1. Precise conclusion

There are two probability laws Q_0,Q_1 on uniformly Lipschitz real paths
on a compact interval [-T_0,T_0], with uniformly compact spatial support,
such that:

1. Every deterministic-time marginal is nonatomic.
2. Both spacetime occupations have ordinary Lp densities rho_i, and
   rho_0 rho_1=0 almost everywhere. Thus a single Borel binary spatial
   label distinguishes the two path laws for dt times Q_i almost every
   point.
3. Their currents j_i are ordinary Lp functions, satisfy
   partial_t rho_i+partial_x j_i=0, and obey |j_i|<=B rho_i.
4. The paths can be chosen with uniformly opposite speed intervals:
   for s<t,
       c(t-s)<=X^0_t-X^0_s<=B(t-s),
       -B(t-s)<=X^1_t-X^1_s<=-c(t-s),
   where 0<c<B<infinity.
5. Every independent opposite pair crosses exactly once. Along every
   selected tag-zero path the tag-one CDF is continuous and changes
   from zero to one between the two endpoints. In particular it is
   not constant.

The exponent p is prescribed before constructing the example; this note
does not assert one example simultaneously in every Lp with p<2.
An affine rescaling puts the construction on [0,1] if desired.

Thus ordinary subcritical densities, bounded currents, absence of atoms
at every deterministic time, spatial segregation, and uniformly bounded
path speeds do not imply cross-rank constancy. This goes beyond CFO's
atomic focus and DLT's singular occupations. It does not settle the
corresponding statement with cadlag martingale velocity and actual
stable production.

## HTC2. Primary construction being modified

The source is Stanislav Hencl, "Sobolev homeomorphism with zero Jacobian
almost everywhere", Journal de Mathematiques Pures et Appliquees 95
(2011), 444--458, DOI 10.1016/j.matpur.2010.10.012. The author's preprint
was inspected directly at

https://www.karlin.mff.cuni.cz/kma-preprints/2010-pap/2010-322.pdf

The required ingredients are its Sections 2--7: diamond compressions,
alternating horizontal and vertical stages, exact area fractions,
piecewise affine active regions, and the paired-matrix Lp estimate.
The modification below makes the nonzero rows remain in two fixed
direction cones. The published theorem JH=0 alone would NOT imply
that cone property, and is not silently used in its place.

We construct a boundary-fixed homeomorphism H of the unit square Q,
with H in W^{1,p}(Q;R^2), satisfying the following stronger properties
almost everywhere:

    DH has exactly one zero row;
    if row 1=(a,b) is nonzero, a>0 and |b|<=kappa a;
    if row 2=(c,d) is nonzero, d>0 and |c|<=kappa d,       (HTC2.1)

where kappa<1/8. In particular the two nonzero row types are distinct.
The square boundary is fixed pointwise. This is an adaptation of the
diamond construction, not an extra conclusion assumed from its title.

## HTC3. The adaptive-width compression lemma

Choose a large number L>2, to be increased for the Lp estimate, and set

    s_k=1-1/(L k^2),
    s'_k=s_k k/(k+1),
    d_k=(L k^2+k)/(k(k+1)).                           (HTC3.1)

Thus L/2<=d_k<=L+1. Let delta_j>0 be summable, with
sum_j arctan(delta_j)<arctan(1/8).

At stage j, previous frozen sets are left fixed. Their complement is,
up to null boundaries, a countable union of affine parent regions for
the previous map F_{j-1}. On one such region write

    A=DF_{j-1}=((a,b),(c,d)),
    a,d>0, |b|<=kappa_{j-1}a, |c|<=kappa_{j-1}d.

The parent map is invertible and affine there. Choose, separately on
each parent, a fixed number

    0<eta<=min(1,delta_j a/d,delta_j d/a).             (HTC3.2)

For a horizontal stage use diamonds of width

    w_k=eta (k+1)/(L k^2-1),                          (HTC3.3)

and inner ratios s_k,s'_k. The basic map fixes the boundary, keeps the
second coordinate fixed, compresses the inner diamond by s'_k/s_k in
the first coordinate, and is affine on each outer half-diamond. Its
outer first-coordinate stretch is (1-s'_k)/(1-s_k). The off-diagonal
entry has magnitude w_k[(1-s'_k)/(1-s_k)-1]=eta.

After k-1 inner compressions and then one outer exit, the derivative
relative to A is exactly

    M^h_k=((d_k, +/-eta),(0,1)).                      (HTC3.4)

At a point staying in all inner diamonds, the limit relative derivative
is diag(0,1). For a vertical stage the corresponding matrices are

    M^v_k=((1,0),(+/-eta,d_k)),
    and the inner limit is diag(1,0).                 (HTC3.5)

The width may depend on the affine parent, but the inner AREA fractions
are always s_k, and the outer-exit fractions are always

    q_k=(product_{l<k}s_l)(1-s_k)<=1/(L k^2).         (HTC3.6)

This remains true in the original domain because A, and each preceding
inner compression on its parent piece, has constant nonzero Jacobian.
Arbitrarily thin diamonds can cover each open affine image region by
disjoint scaled copies up to a null remainder. Restricting their sizes
does not change these fractions. The same eta is used for the internal
levels of a fixed stage-j affine parent.

Cone control is explicit. In a horizontal outer exit the new first row
is d_k(a,b)+epsilon(c,d), |epsilon|<=eta. Its first entry is positive and

    |new second entry|/(new first entry)
      <=(kappa_{j-1}+delta_j)/(1-kappa_{j-1}delta_j).

Here eta d<=delta_j a<=delta_j d_k a was used. The second row is
unchanged. The vertical calculation is identical with the roles
interchanged. Inner compressions only rescale a row positively and
therefore preserve its direction. Set

    kappa_j=tan(sum_{l<=j} arctan(delta_l)).           (HTC3.7)

Then kappa_j<1/8 at every finite stage. The adaptive choice (HTC3.2)
is essential: small off-diagonal entries without accounting for the
current row-size ratio would not control an ill-conditioned product.

## HTC4. Completion and Sobolev estimate

Start F_0=id on Q. A horizontal first stage, followed by alternating
vertical and horizontal stages, is performed on the active complement
of the previously frozen sets. At each stage the points staying in all
inner diamonds form a new frozen set C_j, together with harmless null
packing boundaries. The sets are disjoint modulo null sets and

    |C_j|=theta |Q minus union_{l<j}C_l|,
    theta=product_{k>=1}s_k>0.                       (HTC4.1)

Thus their union has full area. On C_j exactly the active row is killed;
the other row of DF_{j-1} remains nonzero and satisfies its cone bound.
Subsequent stages leave that set and its map values fixed. The active
complement remains open and piecewise affine up to null boundaries.
This is the same freezing and affine-parent partition as in the source.

For completeness, the norm estimate survives the modification without
any inverse bound. Every eta lies in (0,1]. A product of one horizontal
and one vertical outer-exit matrix satisfies

    ||M^v_l M^h_k|| + ||M^h_k M^v_l|| <= C L,        (HTC4.2)

for an absolute C: writing out the products gives entries bounded by
L+2, except for an equally bounded off-diagonal entry eta d_k. No
product d_k d_l occurs on the diagonal. Thus a history of j outer exits
has matrix norm at most (CL)^{ceil(j/2)}, up to an absolute factor.
The area fraction of an outer exit at any stage is

    epsilon=1-theta<=sum_k 1/(L k^2)=C_0/L.

Exact affine-parent fractions imply that the area of all histories of
j outer exits is epsilon^j. Consequently

    integral_active_after_j |DF_j|^p
       <= C (CL)^{p ceil(j/2)} (C_0/L)^j.            (HTC4.3)

Choose L so large that C^p C_0^2 L^{p-2}<1/16. The right side then
decays geometrically in j (with a fixed harmless odd-stage factor).
On C_j the surviving derivative is bounded by |DF_{j-1}|. Splitting
the difference D(F_j-F_{j-1}) into C_j and the new active set gives the
same geometric bound, with an index shift. Therefore

    sum_j ||D(F_j-F_{j-1})||_{Lp(Q)}<infinity.        (HTC4.4)

At each fixed stage, the inner-depth approximation also converges in
W^{1,p}: on the inner survivor the active row tends to zero, while the
outer-depth tail has area at most sum_{k>n}q_k and uniformly bounded
relative derivative (HTC3.4). This verifies rather than assumes the
Sobolev convergence used in (HTC4.4).

Diamond sizes can be chosen arbitrarily small at every packing step.
Choose both their image diameters and their preimage diameters under
the current homeomorphism to tend uniformly to zero at each inner
depth. This gives a homeomorphism at each completed stage, by uniform
convergence of the maps and their inverses. At stage j choose first
diamonds small enough that both the completed map change and inverse
change have sup norm at most 2^{-j}; finer choices give any desired
summable bound. The final maps and inverses converge uniformly, so
H=lim_j F_j is a boundary-fixed homeomorphism. Equation (HTC4.4) gives
H in W^{1,p}. On every C_j it equals F_j; locality of weak derivatives
on measurable sets gives DH=DF_j almost everywhere there. Their
full-area union proves (HTC2.1).

Equivalently, each finite-stage map is Lipschitz, with a constant allowed
to grow with j, just as in the primary construction. Adaptive thinning
does not enlarge the derivative estimates or alter the area identities.
This observation also justifies gluing at the null packing boundaries.

## HTC5. Global extension and finite spatial marginals

Extend H to R^2 by using its translated copy on every integer unit
square. Boundary identity makes this a global homeomorphism. It is
locally W^{1,p}, its displacement from the identity is uniformly bounded
(each square maps to itself), and (HTC2.1) holds almost everywhere.
Write its two components H_0,H_1 and introduce physical coordinates

    F_0(t,x)=H_0(x-t,x+t),
    F_1(t,x)=H_1(x-t,x+t).                            (HTC5.1)

For the nonzero first-row type (a,b),

    (F_0)_x=a+b>0,
    -(F_0)_t/(F_0)_x=(a-b)/(a+b) in [c,B],

where c=(1-kappa)/(1+kappa), B=1/c. For the nonzero second-row type,
the analogous ratio for F_1 belongs to [-B,-c]. The inactive component
has zero gradient. Hence

    (F_i)_x>=0,
    (F_0)_x (F_1)_x=0,
    -B(F_0)_x<=(F_0)_t<=-c(F_0)_x,
     c(F_1)_x<=(F_1)_t<= B(F_1)_x                   (HTC5.2)

almost everywhere. Each continuous F_i is nondecreasing in x. More
generally the directional monotonicities encoded in (HTC5.2) hold on
EVERY corresponding line: first use Sobolev absolute continuity on
almost every parallel line, then approximate any exceptional line and
use continuity. No derivative is evaluated along an exceptional path.

Fix a smooth nonnegative eta_0 supported in (-1,1) with integral one,
and let Psi(r)=integral_{-infinity}^r eta_0(a)da. Put

    G_i(t,x)=Psi(F_i(t,x)).                           (HTC5.3)

Each G_i(t,.) is a continuous probability CDF: the bounded displacement
of H implies F_0(t,x)=x-t+O(1), F_1(t,x)=x+t+O(1), uniformly. Define
the probability measure mu_i(t,.) by this CDF at EVERY time. It has no
atoms, including exceptional times at which its spatial derivative
could have a singular part.

On every finite time interval, the marginals have uniformly compact
support. For almost every t they are absolutely continuous, by Sobolev
slicing, with

    rho_i=eta_0(F_i)(F_i)_x,
    j_i=-eta_0(F_i)(F_i)_t.                           (HTC5.4)

These belong to Lp on the whole finite spacetime strip, satisfy the
continuity equation by commutation of distributional derivatives of
G_i, and obey rho_0 rho_1=0 and |j_i|<=B rho_i. The measure family is
weakly continuous because its CDF is jointly continuous and support
is locally uniformly bounded. The displayed density is the complete
spacetime occupation density; exceptional time slices have zero dt mass.

## HTC6. Explicit Lipschitz path laws and the changing cross-rank

For a in (0,1) take the left probability quantile

    q_i(t,a)=inf{x:G_i(t,x)>=a}.                      (HTC6.1)

The directional monotonicities from (HTC5.2), also valid for G_i, give
for every s<t and every a in (0,1)

    c(t-s)<=q_0(t,a)-q_0(s,a)<=B(t-s),
    -B(t-s)<=q_1(t,a)-q_1(s,a)<=-c(t-s).             (HTC6.2)

For example G_0(t,x+B(t-s))>=G_0(s,x), while
G_0(t,x+c(t-s))<=G_0(s,x); taking infima in their level sets gives
the two bounds. Thus these are actual uniformly Lipschitz paths,
not merely marginal curves represented by an unproved superposition
principle. With A uniform on (0,1), q_i(t,A) has marginal mu_i(t).

Take T_0 sufficiently large compared with the bounded displacement of
H and the support of eta_0. At t=-T_0 the entire tag-zero support lies
strictly to the left of the entire tag-one support; at t=+T_0 the order
is reversed. Therefore for every a,

    G_1(-T_0,q_0(-T_0,a))=0,
    G_1( T_0,q_0( T_0,a))=1.                         (HTC6.3)

The cross-rank is continuous by continuity of G_1 and q_0. It cannot
be constant. Each opposite pair's relative position is strictly
increasing with two-sided increment slopes between 2c and 2B, so it
has exactly one crossing. This is a quantitative crossing, although
an ordinary derivative at the crossing time is not asserted.

Give the two laws equal initial tag probabilities. The Borel function
chi(t,x)=1 on {rho_1(t,x)>0}, and zero elsewhere, realizes the immutable
tag for dt times probability almost every point. Both tagged currents
are genuine currents of the constructed quantile path laws: the CDF
continuity identity fixes the current uniquely among integrable compactly
supported currents. Equivalently, the path-law current and (HTC5.4)
have the same spatial derivative and vanish at spatial infinity.

## HTC7. Exact scope and the remaining actual-law question

The construction meets both ordinary spacetime density and current
requirements. It has no deterministic-time spatial atoms. Its paths
have uniformly bounded and uniformly separated signed speeds, and its
rank change is forced by the endpoint ordering. Thus neither CFO's
atomic focus nor DLT's singular occupation is responsible for this
new failure of the unrestricted deterministic L1 rank argument.

The velocities here are only the bounded almost-everywhere derivatives
of the quantile paths. No cadlag version has been established. No
martingale property, full tagged phase support, or positive stable
jump production is present or claimed. In particular this construction
does NOT disprove the stronger d=1 stable-law L1 rigidity question, the
audited dual-Lp criterion, or the authoritative classical Holder target.
It shows why a successful proof of that stronger statement must use
more than the two L1 currents and continuous nonatomic CDFs.

The cone-adaptive compression and the path/current identification are
the new parts requiring independent audit. The source's generic zero-
Jacobian theorem alone is insufficient to justify them.
