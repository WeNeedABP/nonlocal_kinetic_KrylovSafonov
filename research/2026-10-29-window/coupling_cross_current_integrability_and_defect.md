# Two velocity-strip currents: the paid cross product and the unpaid defect

Date: 2026-10-29. Author: `/root/coupling`.
Status: complete scoped calculation and diagnostic; independent review requested.
The unrestricted kinetic Holder problem remains unresolved.

The positive-tensor interaction bound below is an explicit corollary of the
inherited MI calculation, not a new compensated-integrability theorem. The
new diagnostic tests whether its cross product, finite current sources, and
the new phase power estimate suffice to justify the cross-CDF limit. They
do not suffice by themselves. The example has no stable jump source and
does not meet the actual sharp-law hypotheses.

## CCD1. Exact sources and interfaces

Complete sources read:

- MI, `../../moment_interaction.md`,
  `eac872ed9584705971170a3f79db6be08550a871`, MI1--2.
- RCD, `../2026-10-28-continuation/rank_cross_tag_density_criterion.md`,
  `90033a4b303c54c1bbe57402d87ad03a014d4812`, RCD2--3.
- RLD, `../2026-10-28-continuation/rank_local_density_exclusion.md`,
  `b73a9df44e28a7ab6fe24439c0e070482d0aeb7b`.
- PEA, `root_factorized_power_occupation.md`,
  `6b070a27abe74cc07f319026ce1036ddfd7f0b54`, and its complete audit
  `coupling_audit_factorized_power_occupation.md`,
  `4008fd383d09be5fe7eb1c1e0b1fe9f29bb7a79f`.

The question is whether actual bounded-velocity currents can replace the
dual mass-density premise of RCD without requiring a positive terminal
weight whose entire projected occupation is L2. The latter generic premise
has already been disproved by NPW for actual scalar stable laws.

## CCD2. Full stable kernels give a two-strip interaction budget

Let an actual conservative d=1 kinetic law on [0,T] have X'=V and the
original even stable-comparable jump compensator. No initial moment is
required here. Let 0<=zeta be a smooth compact velocity test, supported
on [-R,R], and define the positive moment matrix of measures

    M_zeta = integral zeta(v) [[1,v],[v,v^2]] mu(dt dx dv),
    mu(dt dx dv)=dt Law(X_t,V_t)(dx dv).

Its first row divergence is the signed measure
`g0=int L_k zeta dmu`, and its second row divergence is
`g1=int L_k(v zeta) dmu`. Both total variations are finite and bounded
by a structural test constant times T: the centered second-difference
formula bounds L_k psi uniformly for each smooth compact psi. All
receiving velocities are retained; no jump suppression or velocity
overshoot moment has been inserted. Also

    |j|<=R m,   E<=R^2 m,   sup_t m_t(R)<=||zeta||_infinity.

Extend the matrix by zero in time, paying its finite endpoint measures,
and convolve in (t,x) with a nonnegative approximate identity. MI1's
interaction identity applies to this convolution and gives

    sup_epsilon integral [m_epsilon E_epsilon-j_epsilon^2]dt dx
        <= C_(T,R,zeta,lambda,Lambda,sigma).             (CCD2.1)

This is exactly the MI mechanism, now applied to compact velocity
weights of the original full stable law. Finite-measure sources suffice.

Choose two nonnegative smooth compact tests psi_1,psi_2 with separated
velocity supports S_1,S_2 contained in [-R,R], and let
`g=dist(S_1,S_2)>0`. Take zeta=psi_1+psi_2. Let p_j be their projected
occupation measures and p_(j,epsilon) their nonnegative spacetime
convolutions. At every convolution point the matrix is the moment
matrix of one positive velocity measure eta_epsilon. The exact identity

    det M_epsilon
       =(1/2) integral integral (v-w)^2
                       zeta(v)zeta(w) eta_epsilon(dv)eta_epsilon(dw)

therefore implies

    det M_epsilon >= g^2 p_(1,epsilon)p_(2,epsilon).

Consequently

    sup_epsilon integral p_(1,epsilon)p_(2,epsilon)dt dx <= C/g^2.
                                                               (CCD2.2)

If the two projected measures have ordinary densities p_1,p_2, Fatou
also gives p_1 p_2 in L1 with the same bound. No assertion that either
individual p_j belongs to L2 follows.

Their mass currents `J_j=(p_j,j_j)`, with j_j the psi_j-weighted first
velocity moment, satisfy Div J_j=s_j, where |s_j|<=C_j nu for the full
spatial occupation nu. If an immutable spatial tag chi is available,
its tagged currents and sources satisfy

    Div(1_(chi=i) J_j)=1_(chi=i) s_j.                (CCD2.3)

This is the actual weak moment equation: conditioning on (t,X_t)
makes the already readable tag deterministic. No derivative of a
coefficient or of chi is taken in writing it.

## CCD3. Why the pointwise product is not the RCD limit

RCD needs a weighted spatial-mollification limit of the form

    integral rho_0(t,x) |rho_1*phi_epsilon-rho_1|(t,x)dt dx ->0,
                                                               (CCD3.1)

and the analogous bounded-reference-current term. Segregation makes
rho_0 rho_1=0 almost everywhere. Neither this zero pointwise product
nor a uniform L1 bound on the mollified cross products proves (CCD3.1).
One still needs uniform integrability or another argument excluding
a singular interaction defect.

This distinction remains relevant even if low Lq bounds and finite,
or zero, sources of the strip currents have been established. The
next example also has phase L^(1+delta) occupation for every
delta<1/2, so that a low phase power estimate alone does not justify
the missing limit either.

## CCD4. A focusing kinetic current example with phase power integrability

Work on -1<=t<=1. Let Z and W be independent random variables with
smooth compact densities. The Z density is f=f_0+f_1, with

    supp f_0 contained in (-3,-2),
    supp f_1 contained in (2,3),
    m_i=int f_i>0,   m_0+m_1=1.

Let the density g of W be supported in (-1/4,1/4). Define

    X_t=t Z+(t|t|/2)W,
    V_t=Z+|t|W,
    I=i on {Z in supp f_i}.                         (CCD4.1)

These are continuous adapted paths, and X'=V, including at t=0.
Velocities are uniformly bounded. The velocity is absolutely continuous
with bounded acceleration `dV_t/dt=sign(t)W` almost everywhere.
This acceleration is not a zero-drift stable jump mechanism.

For t!=0 the linear map (Z,W)->(X_t,V_t) has determinant
`t|t|/2`. The phase law therefore has density

    rho_i(t,x,v)=2 |t|^(-2)
       f_i(2x/t-v) g(2(v-x/t)/|t|).                 (CCD4.2)

Its L^(1+delta) norm to that power at time t equals

    2^delta |t|^(-2delta)
                          [int f_i^(1+delta)] [int g^(1+delta)].

Thus the actual phase occupation of these kinematic paths is in
L^(1+delta) for every 0<delta<1/2. A harmless time translation puts
the example on a positive time interval with the focus strictly
inside it. There is no assertion of uniform bounds as delta tends
to 1/2.

The spatial densities are

    p_i(t,x)=|t|^(-1) integral
                  f_i(x/t-(|t|/2)w) g(w)dw.         (CCD4.3)

They belong locally to L^q(dt dx) for every q<2. Upper bounds follow
from bounded compact support of f_i and g and the factor |t|^-1;
the corresponding scaling on an interior interval where f_i>0 also
shows the usual q=2 logarithmic divergence.

For t!=0, X_t/t has the same sign as Z. Hence I is readable from
(t,X_t): choose chi(t,x)=1 when tx>0 and 0 when tx<0, with any
definition on tx=0. The two tagged spatial densities have disjoint
supports almost everywhere, so p_0 p_1=0. At the one focus time,
all positions equal zero; this deterministic atom is essential to
this example and violates the actual stable PTC conclusion.

Choose smooth velocity tests psi_i which equal one on the entire
velocity range of tag i and zero on that of the other tag. Their
weighted mass currents are precisely J_i=(p_i,j_i) and obey

    Div J_i=0.                                      (CCD4.4)

For any other smooth compact velocity test psi, the exact source is

    s_psi(t,dx)=E[psi'(V_t)sign(t)W delta_(X_t)(dx)],
    |s_psi| <=(1/4)||psi'||_infinity (p_0+p_1)dt dx.  (CCD4.5)

The same formula holds after multiplying by the immutable tag.
Thus all such current sources are finite L1 densities with the same
type of absolute domination by the full spatial density as in
CCD2.3. In fact these sources are in every local L^q with q<2.

## CCD5. Exact nonzero mollified cross-current defect

Take independent copies (Z_0,W_0) in tag 0 and (Z_1,W_1) in tag 1,
with their UNNORMALIZED laws f_i(z)g(w)dz dw. Put

    D_t=X_t^1-X_t^0
       =t (Z_1-Z_0)+(t|t|/2)(W_1-W_0).

On [-1,1],

    D'_t=(Z_1-Z_0)+|t|(W_1-W_0) >= 7/2.

Also D_t has the sign of t and its only zero is t=0. Let phi be a
nonnegative smooth compactly supported even probability density,
phi_epsilon(x)=epsilon^-1 phi(x/epsilon), and let h_epsilon be the
smoothed step with derivative phi_epsilon. Define the cross rank

    C_epsilon(t)=E_[unnormalized pair] h_epsilon(D_t).

Differentiation under the bounded path integral gives

    C'_epsilon(t)=E_[pair] D'_t phi_epsilon(D_t) >=0. (CCD5.1)

Equivalently this is the full cross-current expression with only
the reference current spatially mollified:

    C'_epsilon(t)=integral
          [(p_0*phi_epsilon)j_1-(j_0*phi_epsilon)p_1](t,x)dx.

For sufficiently small epsilon, its integral on [-1,1] equals
m_0 m_1, since each relative path passes once from below the whole
smoothed step to above it. The integrand vanishes outside a time
interval of size C epsilon, because |D_t|>=7|t|/2. Therefore

    C'_epsilon(t)dt converges weakly to m_0 m_1 delta_0. (CCD5.2)

This is a nonzero singular interaction defect despite the exact
zero current sources in CCD4.4 and the zero pointwise product.

More directly,

    integral p_1(t,x)(p_0*phi_epsilon)(t,x)dt dx
       =E_[pair] integral phi_epsilon(D_t)dt.

The relative speed D'_t lies in one fixed positive bounded interval
[7/2,13/2]. Changing variables s=D_t, for all small epsilon the
last display lies between

    (2/13)m_0m_1 and (2/7)m_0m_1.                   (CCD5.3)

Since p_0 p_1=0, this is exactly a nonvanishing error in CCD3.1.
The uniform cross-product bound is fully compatible with concentration
at the focus. No cancellation of the source terms repairs it, since
the two relevant mass-current sources are identically zero.

## CCD6. Exact scope and next obligation

This diagnostic is not an admissible target law. It has bounded
velocity acceleration and no jumps, a deterministic spatial atom at
the interior focus, and no full support for the individual tagged
spatial laws. Its initial phase law is not the common fresh product
birth required by FSR. It supplies neither a sharp classical failure
field nor a near-binary full stable energy family.

What it rigorously excludes is the intermediate inference that low
spatial Lq, low phase L^(1+delta), finite controlled moment sources,
and the integrable cross product in CCD2 suffice by themselves to
perform the RCD mollification limit. The missing datum is exclusion
of the singular cross-current defect, not another estimate of its
total mass.

An actual-law continuation must use an additional paid interface:
for example the stable terminal nonconcentration/PTC property and
the fresh receiver source, or a tag-specific estimate from the full
sharp martingale equation. The single deterministic focus above
cannot serve as such an actual obstruction. Conversely, PTC cannot
be treated as automatically giving uniform integrability of all
cross-current products; that implication remains to be proved.
