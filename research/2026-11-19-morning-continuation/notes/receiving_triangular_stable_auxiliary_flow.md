# A triangular stable observer with its own amplitude dissipation

Date: 2026-11-19 UTC. Author: /root/receiving.
Identifier: **TAF32**, version 1.
Status: written auxiliary identities and entropy inequality; independent audit requested.
The physical same-mark coefficient energy remains unpaid. No target regularity
or absolute continuity of an actual rough kinetic occupation law is claimed.

## 1. Scope and precise relation to existing work

TSA version 2 already established a stable observer with a positive physical
transport commutator and domination of its positive auxiliary-age generator:
../../2026-11-09-signed-current/notes/two_slope_stable_auxiliary_flow_and_energy_interface.md
(blob 8fb435cafe4fab800edaa3892540d08d269b0fa7, read completely here).
Its Section 4 identified both the shifted prior in a two-step directional
comparison and the infinite physical-mark coefficient problem.

The additional identity proved here is C_h-A_h=(m/h)M_h, where M_h is
the observer's OWN Levy measure, A_h its age derivative, and C_h its
favorable transport term. Thus the physical common generator pays
auxiliary-age dissipation and own-observer amplitude dissipation
simultaneously. The positive-commutator idea itself is not new here.

The common human motivation is the Gaussian observer with negative
position-velocity covariance in *An Aleksandrov estimate for kinetic equations
with rough coefficients*, arXiv:2610.13921v1, Section 7. That paper's local
coefficient estimate and ABP conclusions are not imported. Primary source,
inspected again on 19 November 2026:
https://arxiv.org/html/2610.13921v1 , Section 7, equations (42)--(43) and
the two-solution auxiliary-flow calculation.

All coordinates are the original inertial phase coordinates z=(x,v) in
R^(2d). The observer age h is independent of physical time t. In particular,
there is no silent replacement of D_u by a physical-time anchored D_(u-t).

Fix d>=1, 0<sigma<2, and

    nu(dw)=|w|^(-d-sigma)dw,
    D_u w=(u w,w),
    L_u f(z)=(1/2) int delta_(D_u w)^2 f(z) nu(dw).       (TAF1)

Thus L_u has Fourier symbol -psi_u, where
psi_u(xi,eta)=c_(d,sigma)|eta+u xi|^sigma.
The physical mark row k(t,z,w) below is even in w and lies in
[lambda,Lambda]; no source-receiver symmetry is assumed.

## 2. Genuine observer and its positive age derivative

Choose a>0 and an integer m>=1. For every h>0 define the symmetric stable
Levy measure and generator

    M_h = a int_(-h)^0 (1+u/h)^m (D_u)_*nu du,
    scriptM_h = a int_(-h)^0 (1+u/h)^m L_u du.            (TAF2)

Let K_h be the probability law with Fourier transform

    Khat_h(xi,eta)=exp(-Psi_h(xi,eta)),
    Psi_h=a int_(-h)^0 (1+u/h)^m psi_u du.               (TAF3)

The integrals are genuine Levy measures: for u in the finite interval
[-h,0], int (1 wedge |D_u w|^2)nu(dw) is finite uniformly in u.
The stable exponent is nonzero at every nonzero phase frequency.
Indeed, eta+u xi cannot vanish for almost every u in an interval
unless xi=eta=0. Homogeneity and compactness consequently imply a positive
lower bound by a fixed positive multiple of
(|xi|^2+|eta|^2)^(sigma/2) for each fixed h. Hence K_h has a smooth
density. This assertion is about the independent observer only.

Differentiation under the full Levy integral gives

    A_h := partial_h M_h
       = (am/h) int_(-h)^0 (-u/h)(1+u/h)^(m-1)
                                      (D_u)_*nu du >=0. (TAF4)

There is no moving-left-endpoint atom because the weight at u=-h is zero.
Write scriptA_h for the generator with Levy measure A_h. Fourier
differentiation gives the exact auxiliary evolution

    partial_h K_h = scriptA_h K_h.                     (TAF5)

For h2>h1, M_(h2)-M_(h1)=int_(h1)^(h2)A_h dh is a positive Levy
measure. Thus K_(h2)=K_(h1)*R_(h1,h2) for a genuine probability law R.
This is plain age ordering, not amplified earlier-horizon ordering.

## 3. Exact transport commutator and its sign

Let T=partial_t+v.grad_x. With Fourier convention exp(-i z.freq),
T is partial_t-xi.grad_eta. At fixed age h, for a Schwartz field F,

    T(K_h*F)=K_h*(TF)+(xi.grad_eta Psi_h)(D)(K_h*F).
                                                               (TAF6)

Integration by parts in the scalar slope u gives

    xi.grad_eta Psi_h
      =a psi_0-(am/h) int_(-h)^0
                            (1+u/h)^(m-1) psi_u du.    (TAF7)

For sigma<=1 the derivative may be interpreted distributionally.
Alternatively integrate the locally absolutely continuous function
u -> |eta+u xi|^sigma; its derivative is locally integrable for
every sigma>0. The left endpoint term again vanishes.

Define the positive slope generator

    scriptC_h=(am/h) int_(-h)^0(1+u/h)^(m-1)L_u du.      (TAF8)

Since the symbol of L_u is -psi_u, equations (TAF6)--(TAF7) are

    T(K_h*F)=K_h*(TF)-a L_0(K_h*F)+scriptC_h(K_h*F).    (TAF9)

The continuum-slope term is a positive Markov generator. Only the
single physical velocity direction has been subtracted. It can be
absorbed into the physical coefficient when 0<a<lambda.

At the LEVEL OF LEVY MEASURES, not just at the level of Fourier norms,

    C_h-A_h=(m/h) M_h >=0.                             (TAF10)

Indeed the weights differ by
(am/h)(1+u/h)^(m-1)(1+u/h).
Combining (TAF5), (TAF9), and (TAF10) yields

    (T-partial_h)(K_h*F)
       =K_h*(TF)-a L_0(K_h*F)
                         +(m/h)scriptM_h(K_h*F).       (TAF11)

Here partial_h differentiates only the observer; the underlying F
does not depend on h. For the triangular case m=1 the additional
favorable generator is exactly scriptM_h/h.

As a sign diagnostic, for the plane wave exp(i(x.xi+v.eta)) the extra
multiplier in (TAF9) is
a psi_0-(am/h)int(1+u/h)^(m-1)psi_u du.
At eta=0 it is negative whenever xi!=0, giving genuine spatial
dissipation. At xi=0 it is zero, as physical velocity convolution must
commute with T on x-independent fields.

## 4. Exact two-solution convex dissipation

Let Z=(p,q), where p>0 and q takes values in a finite-dimensional real
Hilbert space, and let Phi be C2 and convex on the allowed cone.
The useful example is

    Phi_gamma(p,q)=|q|^2 p^(gamma-2),  1<gamma<=3/2,
    Phi_gamma(0,0)=0.                                 (TAF12)

For a symmetric Levy measure mu in phase space define

    D_mu[Z]
      =(1/2) int dz int
        [gradPhi(Z(z+e))-gradPhi(Z(z))]
                  .[Z(z+e)-Z(z)] mu(de) >=0.          (TAF13)

The same definition applies to a scalar convex Phi. At a fixed physical
time, freeze the SAME original pair Z, put Z_h=K_h*Z, and define
V(t,h)=int Phi(Z_h)dz. Symmetric integration by parts gives

    partial_h V(t,h)=-D_(A_h)[Z_h].                    (TAF14)

The relation (TAF10) gives, without any canonical-path estimate,

    D_(C_h)[Z_h]=D_(A_h)[Z_h]+(m/h)D_(M_h)[Z_h].        (TAF15)

The pair must have the same prior and the same coefficient label at every
age. In particular q=(b p) with a fixed bounded latent feature b is allowed
in (TAF14). Changing b or its mark weight with h introduces another derivative.

Now suppose the ORIGINAL pair satisfies the common marked forward equation

    T Z = (1/2) int delta_(D_0 w)^2 [k_w Z] nu(dw) + F. (TAF16)

This is a genuine assumption: two physical forward solutions or a transported
latent label can satisfy it. An arbitrary instantaneous coefficient label
q=k_(w0)p need not satisfy it.

Set

    R_(h,w)=K_h*[(k_w-a) Z],       F_h=K_h*F.           (TAF17)

Componentwise (TAF9) gives

    T Z_h=scriptC_h Z_h
                 +(1/2)int delta_(D_0 w)^2 R_(h,w)nu(dw)+F_h.
                                                               (TAF18)

Define the signed physical marked current

    P(t,h)=-(1/2)int dz int
       Delta_(D_0 w)gradPhi(Z_h) . Delta_(D_0 w)R_(h,w) nu(dw),
    S(t,h)=int gradPhi(Z_h).F_h dz.                    (TAF19)

Whenever the displayed integrals and the transport boundary operation are
justified, the EXACT balance is

    (partial_t-partial_h)V(t,h)
                +(m/h)D_(M_h)[Z_h]=P(t,h)+S(t,h).      (TAF20)

Equivalently, partial_t V + D_(C_h) = P+S.
There is no claim that P has a favorable sign for a rough variable row.
The common-row assumption in (TAF16), or its failure as an extra source,
cannot be suppressed when using this two-solution formula.

## 5. Scalar small-power entropy: the remaining same-mark term exactly

For the density alone assume

    T p=(1/2)int delta_(D_0 w)^2[k_w p]nu(dw)+f,
    0<a<lambda,       lambda0=lambda-a>0.             (TAF21)

Put P_h=K_h*p and

    b_(h,w) = (K_h*[(k_w-a)p])/P_h in [lambda0,Lambda-a].
                                                               (TAF22)

Use Phi(r)=r^gamma, 1<gamma<=3/2, in (TAF20). Define D_mu[P_h]
by (TAF13) with this scalar Phi. For p0,p1>0, let p_min=min(p0,p1),
and choose b_max to be the coefficient at the endpoint with larger density.
The exact decomposition is

    b1 p1-b0 p0 = b_max(p1-p0)+p_min(b1-b0).            (TAF23)

Moreover

    p_min^2 (Phi'(p1)-Phi'(p0))/(p1-p0)
       <=gamma(gamma-1)p_min^gamma,                  (TAF24)

with the derivative interpretation if the densities agree.
This follows by integrating Phi''(r)=gamma(gamma-1)r^(gamma-2);
gamma-2<0 and every point on the segment is at least p_min.
A scalar Young inequality therefore gives

    P(t,h)
      <=-(lambda0/2)D_(nu0)[P_h]
         + gamma(gamma-1)/(4lambda0) E_diag(t,h),       (TAF25)

where nu0=(D_0)_*nu and the COMPLETE physical diagonal is

    E_diag(t,h)
      =int dz int min(P_h(z),P_h(z+D_0 w))^gamma
              |b_(h,w)(z+D_0 w)-b_(h,w)(z)|^2 nu(dw). (TAF26)

Thus the observer produces the explicit inequality

    (partial_t-partial_h) int P_h^gamma
      +(m/h)D_(M_h)[P_h]
      +(lambda0/2)D_(nu0)[P_h]
       <=gamma(gamma-1)/(4lambda0) E_diag(t,h)
                            +int gamma P_h^(gamma-1) f_h.
                                                               (TAF27)

The coefficient carries the favorable small factor gamma-1 without a
density-ratio assumption. But b_(h,w) is the observed coefficient at
THE SAME physical mark w appearing in the velocity jump. It is not an
independently averaged coefficient feature. Equation (TAF27) alone does not
bound its right side by either displayed dissipation.

## 6. Full tails, spatial domain, and limiting scope

All Levy measures in (TAF1)--(TAF27) retain 0<|w|<infinity. There is
no bounded-jump replacement. A rigorous elementary verification starts
with symmetric mark cutoffs epsilon<|w|<R in the integration-by-parts
identities, followed by epsilon down to zero and R up to infinity.
The nonnegative convex dissipations pass by monotone convergence.
The signed marked current and source pass under absolute integrability,
or with their cutoff limits explicitly retained. Formula (TAF25) then
bounds the physical current by nonnegative full energies; it does not
delete a divergent diagonal energy.

The Fourier construction and transport commutator are full-space statements.
The integrated balances require either:
(a) sufficient decay/integrability to justify the full-space integration
and a vanishing transport boundary term; or
(b) periodic x and integration first over that periodic variable, with
all remaining integrals finite.
One can instead keep a compact spatial cutoff; its exact transport and
nonlocal cutoff currents must then be added to (TAF20) and (TAF27).
No local-cylinder or stopped-law boundary current is asserted to vanish.

For smooth positive input pairs with integrable displayed currents these
are ordinary identities. Extension to finite positive source measures uses
the independent observer and explicit cutoff limits; no absolute continuity
of an unsmoothed physical law follows. In particular, archived admissible
singular occupation examples rule out silently concluding a generic Lp
bound from the favorable observer terms.

## 7. The exact remaining interfaces

The triangular observer refines TSA's positive transport mechanism by the
own-amplitude identity (TAF10). It also avoids the unsupported negative
all-slope copy in SLO32: its negative term lies only in the native velocity
direction and consumes a fixed amount a<lambda of genuine ellipticity.

What remains is mathematically specific:

1. Control E_diag in (TAF26) by a lawful potential drop or physical
   source identity with the same prior, coefficient row, physical mark,
   and full marked chronology.
2. A fixed-feature two-solution potential such as (TAF12) has an exact
   auxiliary derivative (TAF14), but its physical evolution has an extra
   source unless (TAF16) actually holds for that feature.
3. Even a direction-comparison inequality for one fixed observed feature
   does not identify the continuum of SAME-mark b_(h,w) with one finite
   coefficient potential. Moving mark weights have real entry currents.
4. A target application still needs the actual local source, receiving
   tails, entrance and terminal faces, literal exits, and the declared
   native limiting order.

These are interfaces for further work, not premises supplied by TAF32.
