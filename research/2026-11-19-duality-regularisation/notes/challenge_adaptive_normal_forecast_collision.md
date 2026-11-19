# Forecast collision coercivity with an arbitrary measurable posterior normal

Date: 2026-11-19. Author: `/root/regularisation_challenge`.

Status: proved instantaneous auxiliary theorem; independent audit
requested. An actual-law envelope chain rule is being written separately.
No exact-fiber spread, spatial density, or target Hölder estimate is
claimed here.

The new observation retains the full spatial forecast but observes only
one velocity component. Its unit normal can be an arbitrary measurable
function of the observed forecast position. A sufficiently wide spatial
Gaussian makes the original point-prior collision coercive uniformly
over all such normal fields. This permits a supremum over normals to
detect conditional hyperplane concentration, rather than concentration
around a single velocity point.

Inputs reconstructed earlier in this window are:

- the point-prior calculation
  `duality_sharp_power_point_prior_collision_test.md`, blob
  `67cec2e7f8a88c7f4d733191304df49202d98bbf`, applied in scalar
  observed velocity;
- the forecast alpha-transfer and source-beta proof
  `duality_forecast_average_collision_coercivity.md`, blob
  `df6f90459f90f53b60cf6a6196f881cbc84b9445`;
- the bounded fixed-scale and logarithmic common-source arguments
  in `root_forecast_averaged_power_ledger.md`, blob
  `f485af1d3c1f12a6527050c579c8d96b3b69d46f`.

## 1. The observation and its point maximum

Fix `d>=1`, `0<sigma<2`, `b=1-sigma/2`, `m>0`, and
`q=1+a in (1,2]`. Let `J` be the **one-dimensional** probability
Bessel convolution with Fourier multiplier
`(1+xi^2/(2m))^(-b)`. Let `h,epsilon>0`, with
`m epsilon^2<=1`, and choose a dimensionless width `L>=1` below.
For `|c|<=h` and a Borel unit field

    eta:R^d_y -> S^(d-1),

observe an original finite positive phase measure `mu` by

    f_(c,eta)(y,s)
      =int G_((Lh epsilon)^2 I_d)(y-X-cV)
                         phi_epsilon(s-eta(y).V) mu(dX,dV),
    g_(c,eta)=J_s f_(c,eta),
    F_(c,eta)(mu)=W int f_(c,eta)^q g_(c,eta)^(1-q) dy ds,
    W=M_Psi(epsilon)^a,
    M_Psi(epsilon)=int_(-epsilon)^epsilon Psi_m(s)ds.    (N1)

Here `phi_epsilon=G_(epsilon^2)` is a scalar Gaussian. The original
velocity remains `d` dimensional. The normal is evaluated at the
OBSERVED `y`, and no derivative of `eta` is ever taken.

Write `S_(c,eta)` for this Markov observation, and put

    k_epsilon=J phi_epsilon,
    r0=phi_epsilon(0)/k_epsilon(0),
    r=f/g, C0=W r0^a,
    alpha=S_(c,eta)^*(r^a),
    beta=S_(c,eta)^*J(r^q),
    U_(c,eta)=W[q alpha-a beta].                       (N2)

At every fixed `y`, the observed scalar velocity is a Gaussian
convolution of a positive measure. Hence `0<r<=r0`. For every
original point `z0=(X0,V0)`, the point ratio is

    r_*(y,s)=phi_epsilon(s-eta(y).V0)
                         /k_epsilon(s-eta(y).V0).

The spatial Gaussian integrates to one and the scalar translation
integrates out. Thus the common point maximum is

    F_delta=W int phi_epsilon(s)
                           [phi_epsilon(s)/k_epsilon(s)]^a ds,
    C0 q^(-1/2)<=F_delta<=C0,
    c_b<=C0<=C_b.                                     (N3)

It is independent of `c,L,eta,z0`. Convexity and positive homogeneity
of the perspective consequently give, for total mass `M>0`,

    D_(c,eta)=M F_delta-F_(c,eta)>=0,
    d_(c,eta)(z)=F_delta-U_(c,eta)(z)>=0,
    int d_(c,eta) dmu=D_(c,eta).                       (N4)

The exact component representation is still

    d_(c,eta)(z0)=W int g0 B_q(r_*,r),
    B_q(u,v)=u^q-q v^(q-1)u+a v^q.                   (N5)

No spatial regularity of the normal is needed for any of these facts.

## 2. Statement

There is a choice `L=L(d,b,a)>=1`, and constants
`nu_a>0`, `B_a<infinity`, depending only on
`d,b,sigma,a,lambda,Lambda`, such that every admissible original
increment-even row obeys the pointwise estimate

    L_k U_(c,eta)(z)
      <=epsilon^(-sigma)[-nu_a C0+B_a d_(c,eta)(z)]    (N6)

for every source `z`, every finite positive prior, every Borel unit
normal field, and every `|c|<=h`. Here

    L_k U(z)=(1/2)int delta_w^2 U(z) k(z,w)
                                      |w|^(-d-sigma)dw,
    lambda<=k(z,w)=k(z,-w)<=Lambda.

In particular

    Collision_(c,eta)
       <=epsilon^(-sigma)[-nu_a C0 M+B_a D_(c,eta)].  (N7)

One can choose `L<=C_(d,b) a^(-1/2)` and
`nu_a>=c_(d,b,sigma)lambda a^(sigma/2)`.
The deficit coefficient and threshold may be very large and small,
respectively. For the intended fixed-scale actual-law application,
the simple choice `q=2` is sufficient.

## 3. Uniform source likelihood estimates without differentiating eta

Fix a source `z0`, and write `E=d_(c,eta)(z0)/C0`.
Normalize `T=r_*/r0` and `R_mu=r/r0`. The scalar Bregman inequality
and (N5) imply

    int f0 |T^(q/2)-R_mu^(q/2)|^2<=E/a.              (N8)

An original velocity shift `w` changes the observed means by
`(cw,eta(y).w)`. Its squared precision at the fixed output point is

    |cw|^2/(Lh epsilon)^2+|eta(y).w|^2/epsilon^2
                    <=2|w|^2/epsilon^2.              (N9)

For the Gaussian likelihood, integrate first in the scalar observed
velocity conditionally on `y`. Its exponential moment costs at most
the same moment with `|eta(y).w|` replaced by `|w|`. Then integrate
the ordinary spatial Gaussian likelihood. This gives

    ||f_(z0+(0,w))/f0||_(Lq(f0))
                          <=exp(a|w|^2/epsilon^2).    (N10)

Source-velocity derivatives of order one and two add Gaussian
Hermite factors. Their coefficients are `c/(Lh epsilon)` and
the bounded vector `eta(y)/epsilon`. For `|w|<=epsilon`, the same
conditional integration bounds their moments uniformly in the
normal field. Holder with exponents `q,q/a` therefore gives

    qW |alpha(z0+(0,w))-alpha_*(z0+(0,w))|
       <=q C0 exp(a S^2)(E/a)^(a/q),    |w|<=S epsilon,
    qW epsilon^j |D_v^j(alpha-alpha_*)(z0+(0,w))|
       <=C_d C0(E/a)^(a/q),            |w|<=epsilon,
                                                   j=0,1,2.  (N11)

The scalar ratio `T` need not be independent of `y`; (N8) already
uses its correct component carrier. The derivatives in (N11) are
in the ORIGINAL source velocity. They do not differentiate the
measurable field at the output.

## 4. A wide spatial observation defeats adaptive normal alignment

For the scalar point profile define

    A(s)=int phi_epsilon(v-s)
                      [phi_epsilon(v)/k_epsilon(v)]^a dv,
    P_q=A(0)=F_delta/W.

The audited scalar point estimate supplies `C_A=C_b>=1`, uniform
for `1<q<=2`, such that

    A(s)/P_q<=C_A exp[-a s^2/(2(q+1)epsilon^2)].       (N12)

Also `A(s)<=A(0)`: the ratio is radial nonincreasing, and its
convolution with the centered scalar Gaussian is maximal at zero.
For the current measurable normal field, the point alpha is exactly

    alpha_*(z0+(0,w))
       =int G_((Lh epsilon)^2 I_d)(y-Y0-cw)
                                      A(eta(y).w)dy,
    Y0=X0+cV0.                                      (N13)

Choose `R>=1` so

    q C_A [1+a R^2/(2(q+1))]^(-1/2)<=1/16,
    L=R.                                            (N14)

A choice `R<=C_b a^(-1/2)` is possible. Average the source mark
against `W_G~N(0,R^2 epsilon^2 I_d)`, independently of the spatial
observation noise. Under the joint Gaussian experiment

    Y=Y0+c W_G+Lh epsilon N,

the conditional covariance is exactly

    Cov(W_G|Y)=R^2 epsilon^2
                     [1+(c/h)^2 R^2/L^2]^(-1) I_d
                   >=(R^2 epsilon^2/2) I_d.          (N15)

For EVERY measurable unit `eta(Y)`, its conditional scalar
projection is Gaussian with this variance, regardless of its
conditional mean. The Gaussian exponential integral, (N12),
and (N14) therefore give

    qW int G_(R^2 epsilon^2 I_d)(w)
                            alpha_*(z0+(0,w))dw
                          <=F_delta/16.              (N16)

This step is what prevents an output-dependent normal from aligning
against each large receiving mark. With a narrow spatial observation,
the receiver would reveal that mark too accurately. The fixed factor
`L=R` preserves a structural conditional uncertainty in every direction.

## 5. A negative Gaussian-mark average for nearby priors

Let `c_F=2^(-1/2)`. Choose a finite `S=S(d,R)` such that

    P(|N(0,R^2 I_d)|>S)<=c_F/(16q),
    A_S=q exp(a S^2).                                (N17)

The alpha is globally at most `r0^a`. Combining (N11), (N16),
and the Gaussian tail in (N17) gives

    qW int G_(R^2 epsilon^2 I_d)(w)
                                  alpha(z0+(0,w))dw
       <=F_delta/8+A_S C0(E/a)^(a/q).                (N18)

If

    E<=c_F/4,
    (E/a)^(a/q)<=c_F/(8A_S),                          (N19)

the right side is at most `F_delta/4`. Since beta is nonnegative
at every receiver and `U(z0)=F_delta-C0 E`, it follows that

    int G_(R^2 epsilon^2 I_d)(w)[U(z0+(0,w))-U(z0)]dw
                           <=-F_delta/2.             (N20)

The Gaussian is even, so this is half of its averaged paired
second difference. No relative beta likelihood in the spatial
forecast variable has been used.

## 6. Positive paired increments and the full stable measure

At the original source, the exact first variation gives

    aW beta(z0)=qW alpha(z0)-F_delta+C0 E
                       <=C0[(3/2)a+E].               (N21)

The bound `q-q^(-1/2)<=3a/2` was used. Pointwise Gaussian paired
comparison remains valid despite the varying normal, because its
source precision is bounded by (N9). Thus

    delta_w^2 beta(z0)
          >=-2[1-exp(-|w|^2/epsilon^2)]beta(z0).

The point alpha in (N13) is at most its source value for every
mark. Combining this fact, the second-derivative estimate (N11),
and (N21), gives the pointwise positive-part bound

    (delta_w^2 U(z0))_+
       <=C C0[a+E+(E/a)^(a/q)]|w|^2/epsilon^2,
                                                   |w|<=epsilon. (N22)

At all other marks, the global supporting-hyperplane bound gives

                 (delta_w^2 U(z0))_+<=2 C0 E.         (N23)

Consequently, for every `0<r_s<=1`,

    (Lambda/2)int (delta_w^2 U)_+ nu(dw)
      <=C0 epsilon^(-sigma){C_s Lambda r_s^(2-sigma)
                  [a+E+(E/a)^(a/q)]+C_t Lambda E r_s^(-sigma)}.
                                                               (N24)

Here `C_s=C(d,sigma)` can be enlarged, and
`C_t=|S^(d-1)|/sigma`. This is an absolute bound on the adverse
paired part, not just a signed small-mark integral.

The full stable density dominates a Gaussian probability density:

    nu(dw)>=k_R epsilon^(-sigma)
                            G_(R^2 epsilon^2 I_d)(w)dw,
    k_R=c_(d,sigma) R^(-sigma),
    c_(d,sigma)=(2pi)^(d/2)
                  [e/(d+sigma)]^((d+sigma)/2).        (N25)

Indeed minimize `r^(-d-sigma) exp(r^2/2)` at
`r=sqrt(d+sigma)`. Splitting the paired increment into its
positive and negative parts, using the lower row bound only
on the negative part, gives

    L_k U(z0)
      <=(lambda k_R/2)epsilon^(-sigma)
                          int G_(R^2 epsilon^2 I_d)delta_w^2 U
           +(Lambda/2)int(delta_w^2 U)_+nu(dw)
      <=-(lambda k_R F_delta/2)epsilon^(-sigma)
           +(Lambda/2)int(delta_w^2 U)_+nu(dw).        (N26)

The first inequality merely drops an additional nonpositive
Gaussian positive-part term. It is valid for every original
row between the two bounds. No receiving mark is omitted.

## 7. Explicit thresholds and the affine deficit estimate

Set

    N0=lambda k_R c_F/2,
    r_s=min{1,[N0/(4C_s Lambda a)]^(1/(2-sigma))}.     (N27)

Choose `e_a>0` no larger than

    1, a, c_F/4,
    a[c_F/(8A_S)]^(q/a),
    a[N0/(16C_s Lambda r_s^(2-sigma))]^(q/a),
    N0 r_s^sigma/(8C_t Lambda).                       (N28)

When `E<=e_a`, the baseline `a` in (N24) costs at most `N0/4`.
Since `E<=a<=1`, `E<=(E/a)^(a/q)`, so its two remaining
small-mark terms cost at most `N0/8`. The last threshold pays
the large-mark positive part by `N0/8`. Equations (N19),
(N24), and (N26) therefore prove

    d_(c,eta)(z0)<=e_a C0
       implies L_k U_(c,eta)(z0)
                         <=-(N0/2)C0 epsilon^(-sigma). (N29)

For arbitrary `E`, the positive-convolution semiconvexity argument
applied to `r0^a-alpha` and beta gives

    L_k U_(c,eta)(z0)
       <=C_nu Lambda epsilon^(-sigma)
                                  [(3/2)a C0+d_(c,eta)(z0)],
    C_nu=int[1-exp(-|w|^2)]|w|^(-d-sigma)dw.           (N30)

Define

    nu_a=N0/2,
    B_a=nu_a/e_a+C_nu Lambda[1+(3/2)a/e_a].           (N31)

For `E<=e_a`, (N29) is stronger than (N6). For `E>e_a`,
(N30) is bounded by its right side using (N31). This proves
the pointwise affine estimate (N6), and integration gives (N7).
The choice `R<=C_b a^(-1/2)` in (N14) gives the stated
lower bound on `nu_a`. All constants remain uniform over the
measurable normal field and the forecast interval.

## 8. The intended envelope and its rigorously available algebra

For a fixed finite prior define

    F_c^star(mu)=sup_(Borel unit eta(y)) F_(c,eta)(mu),
    Fbar_h^star(mu)=int omega(u)F_(hu)^star(mu)du,
    Dbar_h^star=M F_delta-Fbar_h^star.                 (N32)

The pointwise-in-y version is equivalent. If `rho_c(y)` is the
forecast density and `pi_(c,y)` the posterior original velocity
law, then

    F_c^star=int rho_c(y)
         max_(eta in S^(d-1))
           {W int (phi_epsilon*(eta#pi_(c,y)))^q
                    (k_epsilon*(eta#pi_(c,y)))^(1-q)}dy.       (N33)

The compact normal parameter has a continuous integrand, so a
measurable maximizing selection exists. Alternatively, finite
families of rational-box piecewise-constant normal fields form
a countable approximation class, by measurable approximation
and dominated convergence.

The envelope is convex, homogeneous, and bounded by `M F_delta`.
Free flight still gives the exact shift identity

    F_c^star((X,V)->(X+tV,V) #mu)=F_(c+t)^star(mu).    (N34)

Thus its compact forecast average has the same free-group
derivative and `sqrt(10)` deficit bound as the root ledger.
For any active normal field, (N7) has exactly the envelope's
slice deficit. A legitimate upper chain rule for the convex
envelope will therefore give the same fixed-scale maximum-gap
comparison, with `epsilon=h^(1/sigma)` and `q=2` allowed.
That upper chain rule is a separate obligation and is not
silently included in this instantaneous proof.

There is a useful uniform continuity fact, suggested by `/root`.
The scalar observation is the Markov projection of the full
`d`-dimensional Gaussian velocity observation under
`(y,v)->(y,eta(y).v)`. The scalar Bessel law is the corresponding
projection of the `d`-dimensional Bessel law with the same `b,m`.
Hence all these measurable normal fields contract the `L1`
changes of the full observed numerator and denominator. The
bounded perspective derivatives then give continuity in the
prior uniformly over all normal fields. This avoids requiring
any continuity of the normal itself.

## 9. Scope of the possible spatial interface

The supremum in (N33) is sensitive to concentration near any
conditional velocity hyperplane, with a different normal and
center at every forecast output. This is stronger than testing
one fixed direction. It still concerns a Gaussian forecast
posterior at a positive observation scale. Passing to the
exact conditional velocity law at `(t,x)` would require a
further limiting or localized source argument. Neither that
passage nor a uniform negative determinant budget follows
from (N6)--(N34) alone.
