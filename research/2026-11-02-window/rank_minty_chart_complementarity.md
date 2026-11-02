# Full pressure-product vanishing gives exact inverse-chart complementarity

Date: 2026-11-02. Author: /root/rank_source.
Status: auxiliary local-chart theorem conditional only on CPP's stated
whole-graph finite-second-moment scope; independent reconstruction
requested. No kinetic entropy renormalization is asserted.

## MCC1. The direct regularizations and common charts

Use H, Pi, Z and u from `rank_canonical_pressure_product.md`, under a
WHOLE ordinary graph and its finite global second-moment assumptions.
Fix convex buffered rectangles Omega_0 compactly inside Omega_1 in
the interior time--mass strip. Directly mollify H with scale epsilon
smaller than the buffer, and write

    A_e=H_(e),t,     Q_e=H_(e),m,
    pi_e=-H_(e),tt>=0,    q_e=H_(e),mm>=0,
    u_e=H_(e),tm,
    S_e(t,m)=(t-A_e,m+Q_e).

These are DIRECT H mollifications, not the physical-observation partial
Legendre transforms that proved CPP. CPP supplies

    u_e ->u in L2_loc,
    pi_e q_e ->0 in L1_loc.                          (MCC1)

BHS9 gives

    DS_e=[[1+pi_e,-u_e],[u_e,1+q_e]],
    D_e=det DS_e=(1+pi_e)(1+q_e)+u_e^2>=1.

The symmetric part is at least I. Therefore S_e is injective on Omega_1
and its inverse is 1-Lipschitz on its image.

Work on a fixed bounded open chart Y that lies in S_e(Omega_1) for all
sufficiently small e, and assume preimages of compact subsets of Y
stay in a fixed compact subset of Omega_1. Pass to any subsequence on
which the inverses z_e=S_e^(-1) converge locally uniformly on Y to z.
Such subsequences exist by their uniform Lipschitz bound and the
compact preimage assumption.

This is a local common-image condition, not an unproved global
maximal-monotone extension. There are concrete common charts around
ordinary image points: if x is an interior Lebesgue point of grad H,
then S_e(x)->S(x)=(t-A,m+Q), and strong monotonicity puts a fixed ball
about S_e(x) inside S_e(Omega_1), with radius smaller than the distance
from x to its boundary. The inclusion follows by injectivity, the
local inverse theorem, and continuation until the boundary, whose
image is at least that distance away. More generally, any convergent
sequence S_e(x_e) with x_e in Omega_0 has such a common ball along its
subsequence. Thus the formulation also includes completed-image
regions obtained by taking local limits.

## MCC2. Exact conclusions for every inverse-chart limit

Write

    Dz=[[alpha,beta],[-beta,delta]],       J=det Dz.

Then almost everywhere on Y,

    0<=J<=alpha,delta<=1,
    beta=u(z) J,                                    (MCC2)

where u(z) can be assigned arbitrarily on {J=0}. The decisive identity is

    det(I-Dz)=beta^2/J,                              (MCC3)

where the ratio is zero on {J=0}. Consequently

    (alpha-J)(delta-J)=0                             (MCC4)

almost everywhere on the ENTIRE chart. On the collapsed part,

    J=0  => Dz=diag(1,0) or Dz=diag(0,1).            (MCC5)

In particular no fractional diagonal collapse and no nonzero
off-diagonal entry survive there.

The two smooth lifted measures

    (S_e)_#(pi_e dt dm),    (S_e)_#(q_e dt dm)

have, on Y, respective densities delta_e-J_e and alpha_e-J_e. These
densities converge weak-* locally to delta-J and alpha-J, which are
bounded by one and pointwise complementary by MCC4. This defines
their canonical lift in this chart; it is not the undefined operation
of evaluating the a.e. map S on an arbitrary singular measure.

## MCC3. First minors and the ordinary-mass pushforward

The smooth inverse derivative is

    Dz_e=[[alpha_e,beta_e],[-beta_e,delta_e]]
       =(1/D_e)[[1+q_e,u_e],[-u_e,1+pi_e]],

    J_e=det Dz_e=1/D_e.

The inverses are firmly nonexpansive, because strong monotonicity of S_e
gives

    (z_e(y)-z_e(y')) dot (y-y') >=|z_e(y)-z_e(y')|^2.

This passes to z. In particular alpha_e,delta_e lie in [0,1], and
alpha_e-J_e,delta_e-J_e are nonnegative.

Local uniform convergence and bounded Lipschitz constants give weak-*
convergence of first derivatives. The Jacobian also converges weak-*:
write it as

    det Dz_e=partial_a[t_e partial_b m_e]
                         -partial_b[t_e partial_a m_e],

use uniform convergence of t_e and weak-* convergence of the bounded
derivatives of m_e, and then the uniform bound on the determinants.
The same holds for det(I-Dz_e)=1-tr(Dz_e)+det Dz_e. Thus the displayed
structure and inequalities pass to the limit.

For chi in C_c(Y), smooth change of variables gives

    integral_Y chi(y)J_e(y)dy
       =integral_(Omega_1) chi(S_e(x))dx.             (MCC6)

On the right, x=(t,m). Direct mollification implies S_e(x)->S(x)
at almost every base point. The compact preimage assumption supplies
one common compact support for the right-hand integrals. Hence

    S_#(dt dm) = J dy                                (MCC7)

locally on the chart. Moreover z(S(x))=x for almost every x with
S(x) in Y: apply local uniform convergence of z_e to
z_e(S_e(x))=x. Consequently, for any locally integrable base function g,

    S_#(g dt dm) = g(z) J dy                         (MCC8)

whenever the base integrals are confined to the common compact
preimage. This follows directly from MCC7 and z(S(x))=x; no assertion
that z is globally injective on its collapsed fibers is needed.

Applying smooth change of variables to beta_e=u_e/D_e and using
strong L1 convergence of u_e gives

    beta dy = S_#(u dt dm) = u(z) J dy.

This proves the second statement in MCC2. Similarly, strong L1
convergence of u_e^2 gives

    (S_e)_#(u_e^2 dt dm)
          -> u(z)^2 J dy                            (MCC9)

weakly on compact chart sets. The measure in MCC9 gives zero mass to
{J=0}, and its density equals beta^2/J where J>0.

## MCC4. The full product, not harmonic overlap, closes the chart limit

For the smooth inverse there is an exact algebraic identity

    det(I-Dz_e)=(u_e^2+pi_e q_e)/D_e,                (MCC10)

with right-hand quantities evaluated at z_e. The contribution of the
second numerator has chart integral

    integral_Y |chi(y)| pi_e q_e/D_e dy
       =integral_(Omega_1) |chi(S_e(x))|pi_e q_e dx
       ->0                                             (MCC11)

by MCC1. MCC9 identifies the first contribution. Weak continuity of
det(I-Dz_e) from MCC3 proves MCC3 as an equality of bounded densities.

On {J>0}, use J=alpha delta+beta^2 to compute

    (alpha-J)(delta-J)
       =J[1-alpha-delta+J]-beta^2
       =J det(I-Dz)-beta^2=0.

On {J=0}, nonnegativity of alpha,delta gives beta=0 and alpha delta=0.
MCC3 gives 1-alpha-delta=0. Hence precisely one of alpha,delta is one
and the other is zero, proving MCC5 and then MCC4 on this set too.

This is the step that the weaker harmonic-overlap estimate in BHS
could not justify: it kills the whole normalized determinant error,
not merely the product of two weakly converging minors.

## MCC5. Actual source and remaining obligation

An ordinary finite-intensity source measure in rank coordinates has
base dt dm. In the chart it therefore has density J dy by MCC7.
For example a constant finite even mark channel of rate kernel k(dw)
lifts as

    J(y)dy k(dw),   pre-source velocity u(z(y))=beta/J.

Thus genuine ordinary sources give zero chart mass to the collapsed
set {J=0}. The canonical pressure and spatial Stieltjes lifts, in
contrast, may charge different collapsed coordinate projections.

This statement concerns the source's PRE-jump base. It does not
identify receiving Palm traces, crossing velocities, or future-rank
compression. In particular it does not equate the velocity labels of
the pressure lift with beta/J at its points.

The next executable step is to transform the actual weighted
rank-entropy potentials/current into this chart. The bounded
complementary lifted densities are now paid, but a chain transformation
of rough currents must still be proved. An estimate involving a
derivative of pi_e q_e cannot discard a scale factor merely because
MCC1 holds.

## MCC6. Moving-center differentiation and strong inverse gradients

The following improvement was suggested by /root and is proved here.
On each common chart and along the subsequence already selected,

    Dz_e ->Dz strongly in Lr_loc(Y),  1<=r<infinity. (MCC12)

More specifically, at almost every chart point with J>0, all directly
mollified base quantities at the moving inverse center converge:

    u_e(z_e(y))->u(z(y)),
    pi_e(z_e(y))->p(z(y)),
    q_e(z_e(y))->q(z(y)),                            (MCC13)

where p and q are the ordinary densities of Pi and Z with respect to
base Lebesgue measure. This asserts nothing about an ordinary u trace
on {J=0}.

Here are the quantitative details. The base map

    S=(t-A,m+Q)

is locally BV by BHS6. At almost every base point x, its precise
Lebesgue representative exists and the local maximal quantity

    M_x=sup_(0<r<r_0) |DS|(B_r(x))/|B_r(x)|

is finite. Finiteness follows from the usual weak-L1 bound for the
maximal function of a finite measure, obtained by a Vitali ball cover.
The BV Poincare inequality on B_r(x), followed by telescoping the
averages on dyadic concentric balls down to S(x), gives

    average_(B_r(x)) |S-S(x)| <=C M_x r.             (MCC14)

One can obtain the same Poincare inequality by smoothing S, applying
the elementary integral-of-gradient bound on a ball, and passing to
the BV limit. Thus no pointwise Lipschitz representative of S is being
assumed.

Since the mollifier is supported on a ball of radius O(e), MCC14 gives

    |S_e(x)-S(x)|<=C_x e.                            (MCC15)

For a noncentered mollifier the identity component contributes only
another O(e) term. Put y=S(x) in the common chart. The inverse is
1-Lipschitz, so

    |z_e(y)-x|
       =|z_e(S(x))-z_e(S_e(x))|
       <=C_x e.                                     (MCC16)

Choose x also as a Lebesgue point of u and of the densities p,q, and
as a zero-density point of the singular parts of Pi,Z. These
conditions remove only a Lebesgue-null set. A mollification centered
at z_e(y) is then bounded by a constant times the average on
B_((C_x+C)e)(x). Lebesgue differentiation therefore proves convergence
of u_e at that moving center. Applying the identical estimate to
|Pi-p(x)ell| and |Z-q(x)ell| proves the other two convergences in
MCC13. The finite constant C_x may depend on x; it is fixed while
e decreases to zero.

MCC7 transfers this full-measure base conclusion to J dy-almost every
chart point, and hence to Lebesgue-almost every point of {J>0}.
The exact inverse matrix formula then yields pointwise convergence
of Dz_e there. Boundedness gives strong Lr convergence on that part
of every compact chart set.

On {J=0}, split into E_1={Dz=diag(1,0)} and
E_2={Dz=diag(0,1)} using MCC5. Weak-* convergence and
0<=alpha_e,delta_e<=1 imply strong L1 convergence on each of these
sets, since a bounded [0,1]-valued sequence converging weakly to zero
or one converges strongly there. Firm nonexpansiveness gives

    beta_e^2 <=alpha_e-alpha_e^2.

This makes beta_e converge strongly to zero on both E_1 and E_2.
Uniform boundedness upgrades to every finite Lr. Combining the
regular and collapsed parts proves MCC12.

This pays the inverse-gradient passage at ordinary source points.
It does not bound pi_e u_e/D_e on the collapsed pressure component;
the quotient u_e=beta_e/J_e can still be large there. That remaining
current term must be handled by its actual entropy structure.
