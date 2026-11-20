# VPR35 — Velocity posterior risk pays every original row covariance

20 November 2026. Author: `/root/duality_alternative`.
**Auxiliary lemma; independent audit requested.** This is a regularization
of the common physical feature from CMF34 on its SAME original source law.
It makes no assertion that an uncoloured kinetic occupation has a density,
and it does not replace the physical source row by a reference law.

## 1. Original source, receiving field, and observer

Let nu(dw)=|w|^(-d-sigma)dw, 0<sigma<2. Let mu be a finite positive
measure of mass M on records (a,v,h), where a=(t,x) is left UNBLURRED,
v is the original velocity, and h may retain the immutable history, birth
time, and current predictable row. The same bounded field 0<=g(a,v)<=1
is defined on every original full receiving velocity fiber. Assume

    lambda<=q(a,v,h,w)<=Lambda,       q(w)=q(-w),
    E_g := integral mu integral |g(a,v+w)-g(a,v)|^2 q(w)nu(dw)<infinity.

The disintegration mu=m(da)mu_a(dv,dh) uses a probability mu_a and a
finite base measure m of mass M. No Lebesgue density for m is assumed.

Fix m0>max(sigma,2) and the positive Student probability kernel

    rho_e(y)=C_(d,m0) e^(m0)(e^2+|y|^2)^(-(d+m0)/2),
    0<e<=1.

Its elementary bounds are

    rho_e(y)<=C e^sigma |y|^(-d-sigma),                    (V1)
    integral |y|^2 rho_e(y)dy=C e^2,
    |D^j rho_e|<=C_j e^(-j)rho_e,   j>=1.                (V2)

V1 follows by dividing by the stable density separately on |y|<=e
and |y|>e. The tail restriction m0>sigma is needed in the latter region;
m0>2 pays the transport covariance below.

Define the velocity-only observation, its feature posterior, and its row:

    P(a,y)=integral rho_e(y-v) mu_a(dv,dh),
    b(a,y)=P^(-1) integral rho_e(y-v)g(a,v)mu_a(dv,dh),
    A(a,y,w)=P^(-1) integral rho_e(y-v)q(a,v,h,w)mu_a(dv,dh).
                                                               (V3)

Thus P>0, 0<=b<=1, and lambda<=A<=Lambda with A(w)=A(-w).
These formulas specify an observed row in an exact identity. They do not
assert that it is the original row at the observed receiver, or that a new
law with this row has been substituted into an existing native identity.

All integrals below in observed variables use m(da)dy.

## 2. Bayes risk is paid by the original source square work

The posterior variance satisfies

    V_e := integral g^2 dmu - integral P b^2
          =integral P Var(g | a,y)
          <=C e^sigma E_g.                               (V4)

Indeed conditional expectation minimizes square prediction error. Use as
a competitor the actual receiving field g(a,y):

    V_e<=integral mu integral rho_e(y-v)
                           |g(a,v)-g(a,y)|^2dy
        <=C e^sigma lambda^(-1) E_g.

This is why this observer can be used at an ordinary fixed velocity scale.
No regularity of g in x, no source-density ratio, and no original PDE at
the receiving point entered the estimate.

For every mark w let

    C_w(a,y)=P Cov(q(a,v,h,w),g(a,v) | a,y).

Uniformly over ALL physical marks,

    integral |C_w|<=C (Lambda-lambda) sqrt(M V_e)
                    <=C e^(sigma/2)sqrt(M E_g),           (V5)

    integral |C_w|^2/P <=C (Lambda-lambda)^2 V_e.           (V6)

Subtract any fixed number in [lambda,Lambda] from q inside the covariance
and apply conditional Cauchy--Schwarz, followed by Cauchy--Schwarz in the
observed measure. The same variance V_e pays every mark; no summation of
separate coefficient-label information budgets occurs.

For any derivative order j>=1, quotient differentiation and V2 give

    |D_y^j b|<=C_j e^(-j) Var(g | a,y)^(1/2),
    integral P |D_y^j b|^2<=C_j e^(sigma-2j) E_g.           (V7)

For j=1 the derivative is the covariance with the score
D rho_e/rho_e. For higher j, differentiate P b and induct: the term with
the highest kernel derivative is the expectation of (g-b)D^j rho_e/rho_e;
every lower quotient term contains a lower derivative of b multiplied by
a relative derivative of P bounded by C e^(-k). This proves V7. The same
argument gives |D_y^j A|<=C_j(Lambda-lambda)e^(-j), though no x regularity
of A follows.

If original velocities lie in a fixed ball, P has a strictly positive lower
bound on each fixed observed velocity ball. V7 then gives ordinary velocity
Sobolev control there, integrated against the ACTUAL unblurred base m.
It does not make m a Lebesgue measure.

## 3. Exact factorization of the full collision operator

For a measure eta let K_e eta denote this velocity convolution. Define
the adjoint of each full even row by its action on smooth tests:

    <L_q^* eta,phi>
       =(1/2) integral eta integral q(w)delta_w^2 phi nu(dw).

Then, as distributions retaining the unblurred base variable,

    K_e L_q^* mu = L_A^*(P m dy),                          (V8)
    K_e L_q^*(g mu) = L_A^*(P b m dy) + E_e,              (V9)
    <E_e,phi>=(1/2) integral nu(dw) integral C_w delta_w^2 phi.
                                                               (V10)

For V8, move the velocity convolution to the test, commute the PHYSICAL
increment with that fixed convolution, and use V3. V9 is the same identity
after subtracting b times the observed uncoloured coefficient. The
source-dependent q is never commuted through a source shift.

Define the full stable test seminorm

    N_sigma(phi)=integral nu(dw) sup_(a,y)|delta_w^2 phi(a,y)|.

Equations V5 and V10 imply

    |<E_e,phi>|<=C e^(sigma/2)sqrt(M E_g) N_sigma(phi).     (V11)

For a bounded C^2 velocity test,

    N_sigma(phi)
       <=C ||phi||_infinity^(1-sigma/2)
                                  ||D_y^2 phi||_infinity^(sigma/2).

The zero-derivative case is understood by continuity. This follows by
splitting at the radius where |w|^2||D_y^2 phi|| and 4||phi|| balance.
All small and large marks are included.

At velocity test scale ell, V11 costs
C e^(sigma/2) ell^(-sigma)sqrt(M E_g). In particular at ell=e the
cost is C e^(-sigma/2)sqrt(M E_g). V9 does NOT say that the uncoloured
term L_A^*(P b) is a small distribution.

## 4. Exact transport covariance and the common drift

Define the finite observed first noise moment and its coloured analogue,

    J(a,y)=integral (v-y)rho_e(y-v)mu_a(dv,dh),
    J_g(a,y)=integral (v-y)rho_e(y-v)g(a,v)mu_a(dv,dh).

They are well-defined even without a finite global first velocity moment:
the noise moment integrated against the observation is finite by V2.
Put a_e=J/P. Then

    J_g=bJ+C_tr,
    C_tr=P Cov(v-y,g | a,y),                              (V12)
    integral |J|^2/P<=C e^2 M,                            (V13)
    integral |C_tr|<=C e sqrt(M V_e)
                      <=C e^(1+sigma/2)sqrt(M E_g).       (V14)

V13 is conditional Jensen. For V14, use conditional Cauchy--Schwarz
between v-y and g-b, then integrate and use the exact second noise moment
integral P E[|v-y|^2 | a,y]=C e^2 M.

Suppose mu is the actual kinetic occupation of an original law, so the
interior uncoloured equation is

    partial_t mu+div_x(v mu)=L_q^* mu.

Its velocity observation obeys, EXACTLY,

    partial_t(P m dy)+div_x((y+a_e)P m dy)
                                    =L_A^*(P m dy).       (V15)

This is a distributional formula for the measures, not a claim that the
base m is smooth. For histories with births or stopping, the actual source,
birth and exit faces must be convolved and retained on both sides.

If the original feature satisfies b_g=(Y+L_q)g on this same law, the
stopped product formula gives

    partial_t(g mu)+div_x(v g mu)
        =L_q^*(g mu)+b_g mu+C_g,                          (V16)
    <C_g,phi>=integral mu integral q(w)delta_w g delta_w phi nu(dw).

Consequently the two observed colours share the SAME effective drift and
SAME admissible even row:

    partial_t(P b m dy)+div_x((y+a_e)P b m dy)
       =L_A^*(P b m dy)+E_e+K_e(b_g mu)+K_e C_g
                                                -div_x C_tr.   (V17)

No receiver value of g has been set to zero at a stopping face.

For a smooth bounded velocity test, original Cauchy--Schwarz bounds the
current term by

    |<K_e C_g,phi>|
       <=C sqrt(M E_g)
             ||phi||_infinity^(1-sigma/2)
                            ||D_y phi||_infinity^(sigma/2).    (V18)

Convolution cannot increase either displayed test norm. The source term
is at most ||phi||_infinity B_g, where B_g=integral |b_g|dmu.
The transport error in V17 is bounded by the right side of V14 times
||grad_x phi||_infinity.

Thus on kinetic test scales ell_v=e and ell_x=e^(1+sigma), all three
colour covariance/current terms have the common upper bound

    C e^(-sigma/2)sqrt(M E_g),                            (V19)

in addition to B_g and any actual boundary faces. For CMF34,
E_g+B_g=O(alpha)+o_stage. Taking the original classical stage first and
then e=alpha^gamma, 0<gamma<1/sigma, makes V19 vanish.
At any FIXED e>0 all the colour covariance terms already vanish as
alpha->0. This is a stronger statement about the row residual than a
bound on its constant-reference Duhamel image alone.

## 5. Exact remaining obstruction

V17 isolates a small COLOURED correction to a common rough kinetic
equation. It is not yet a fixed-reference equation. In particular the
common velocity correction a_e cannot be discarded from V15 or V17.

Although integral P|a_e|^2<=C e^2 M, using it against a test at spatial
scale e^(1+sigma) costs a structural e^(-sigma), not a quantity paid by
E_g. The effective physical transport is the posterior mean E[v | a,y].
Its derivative in the observed velocity need not be nondegenerate.
For example, for a Gaussian observer on a velocity graph,

    E[v | a,y] is that graph velocity, independent of y.

More generally Gaussian Stein differentiation gives

    D_y E[v | a,y]=Cov(v | a,y)/e^2,

which can vanish. Artificial observer variance is not physical
conditional-velocity dispersion.

V7 therefore does not, by itself, turn the common spatial decoder into a
Sobolev function, produce an absolutely continuous original carrier, or
show communication of the two native cohorts. A further identity that
uses the ORIGINAL kinetic equation and its full source at a controlled
dual test scale is still necessary. This is the interface with SVM35's
weak material trace and with the old Gaussian moment-current obstruction.

## Checked repository inputs

* CMF34, `research/2026-11-20-duality-regularisation/notes/duality_common_bounded_majority_feature_on_original_prefix.md`,
  blob 68cdcecfb61b7f7b55162119993a01a4d071a6c3: the one common field and
  original stopped-law energy and drift used in the application.
* SVM35, `notes/alternative_same_source_velocity_mollification_and_material_trace.md`,
  blob f6765b8143cc9fe80ad058c4c8c5ad2c6f4d543a: a distinct direct
  source-relative mollification and its fixed-test material identity.
* SCT34, `research/2026-11-20-duality-regularisation/notes/mollification_source_paid_carre_current_transfer.md`,
  blob 1d7ef4aedf913034ef121127d760a5788049864f: the original current and
  the surviving unobserved rough row residual.
* FVC, `research/2026-11-14-continuation/notes/conditional_velocity_fiber_dispersion_and_exact_transport_coercivity.md`,
  blob 51672f7ed7c6f88610ddb4c0b660290f45356397: why exact conditional
  fiber spread is different from observer covariance.

All estimates V1–V19 are proved directly above. No external regularization
theorem, full-phase adjoint density estimate, or new path law is assumed.
