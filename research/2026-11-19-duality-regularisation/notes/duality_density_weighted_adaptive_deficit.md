# Density-weighted adaptive deficits: original collision and a moving-focus ledger

Date: 2026-11-19. Author: `/root/adjoint_duality`.

Status: new auxiliary collision theorem and conservative-law lower ledger;
independent audit requested. The exact density derivative is retained.
This is a relative, density-weighted version of the earlier unweighted
posterior-normal gap. It does not assert an unsmoothed spatial density.

Inputs read in full:

- `challenge_adaptive_normal_forecast_collision.md`, blob
  `6131e5f1148e904ea850258aa46e565b4fc030ab` (ANC);
- `duality_actual_adaptive_envelope_chain_rule.md`, blob
  `2c16ebffa3b13144ac117bfb19867b119ac20687` (AEC), independently
  audited in `../audits/challenge_audit_actual_adaptive_envelope_chain_rule.md`,
  blob `1f541b939da56b29b99e1a5879171717c7746285`;
- `root_directional_deficit_and_posterior_spread.md`, blob
  `077a7a8085ac5b6ba6514fa86e40f015aefa9e65`.

The moving-terminal-focus cancellation in Section 8 was suggested by
`/root`. The separate absolute collision estimate for the density power
is being recorded independently by `/root`; Section 9 states exactly
how it combines with this note, rather than treating it as proved here.

## 1. The weighted functional and its exact first variation

Use original phase dimension d, `0<sigma<2`, `b=1-sigma/2`,
scalar Bessel J of shape b and rate m, `q=1+a in (1,2]`, and
`m epsilon^2<=1`. Let `p>=1` be a SPATIAL DENSITY exponent,
distinct from q. For `|c|<=2h`, set

    delta_x=L h epsilon,
    A_z(y)=G_(delta_x^2 I_d)(y-X-cV), z=(X,V),
    rho(y)=int A_z(y)mu(dz),
    f(y,s)=int A_z(y)phi_epsilon(s-eta(y).V)mu(dz),
    g=J_s f, r=f/g,
    e(y)=W int f(y,s)^q g(y,s)^(1-q)ds,
    theta(y)=e(y)/rho(y), ell(y)=F_delta-theta(y).     (W1)

The unit field eta is arbitrary Borel. All original priors are finite
positive measures of mass M>0. The quantities W,r0,C0,F_delta retain
ANC's SCALAR definitions, so

    0<r<=r0, C0=W r0^a,
    q^(-1/2) C0<=F_delta<=C0,
    0<=ell<=F_delta.                                 (W2)

Define the density power and weighted deficit

    R_p=int rho(y)^p dy,
    D_(p,c,eta)=int rho(y)^p ell(y)dy
               =F_delta R_p-int rho^(p-1)e.           (W3)

The Gaussian makes R_p finite, positive, and at most
`C delta_x^(-d(p-1))M^p`. The weight rho^(p-1) suppresses low-density
outputs rather than merely selecting a fixed positive fraction of
ordinary output mass.

At each y, let the scalar first-variation test of the conditional
perspective be

    u_y(V)=W int phi_epsilon(s-eta(y).V)
                               [q r(y,s)^a-a J(r^q)(y,s)]ds,
    d_y(V)=F_delta-u_y(V).                            (W4)

Convexity of the scalar perspective, compared with any point prior,
gives `d_y(V)>=0` for EVERY V. Euler's identity on each conditional
fiber gives `int d_y(V)pi_y(dX,dV)=ell(y)`.

Differentiate BOTH the density weight and the perspective in (W3).
The exact first variation is

    d_p[mu](z)=int A_z(y)rho(y)^(p-1)
                         [d_y(V)+(p-1)ell(y)]dy.       (W5)

In particular

    d_p>=0,        int d_p dmu=p D_(p,c,eta).          (W6)

The term `(p-1)ell` is essential. Dropping it would differentiate a
frozen weight instead of the stated functional. Neither D_p nor the
weighted perspective is asserted convex for p>1. The later chain
rule uses the exact positive-segment formula, not that assertion.

For compact notation put

    A_p(z)=int A_z rho^(p-1),
    alpha_p(z)=int A_z rho^(p-1)
                      int phi_epsilon(s-eta(y).V)r(y,s)^a ds dy,
    beta_p(z)=int A_z rho^(p-1)
                      int phi_epsilon(s-eta(y).V)J(r^q)(y,s)ds dy,
    H_p(z)=int A_z rho^(p-1)ell(y)dy.

Then

    d_p=F_delta A_p-qW alpha_p+aW beta_p+(p-1)H_p,
    int A_p dmu=R_p,        int H_p dmu=D_p,
    aW int beta_p dmu <=(q C0-F_delta)R_p+D_p,
    q C0-F_delta<=(3/2)a C0.                         (W7)

Here and below D_p abbreviates the current slice deficit.

## 2. Collision theorem

Choose the scalar point-profile mark radius R from ANC (N14), and
take ANY `L>=2R`. There are constants

    nu_(p,a)>0,       B_(p,a)<infinity,

depending only on `d,sigma,lambda,Lambda,p,a`, uniformly in L>=2R,
m,h,epsilon and the original prior, such that

    C_k(D_p):=(1/2)int mu(dz)int delta_w^2 d_p[mu](z)
                                  k(z,w)|w|^(-d-sigma)dw
       >=epsilon^(-sigma)[nu_(p,a) C0 R_p-B_(p,a)D_p] (W8)

for every ORIGINAL increment-even row `lambda<=k(z,w)<=Lambda`.
The full receiving tail is included. No source-receiver symmetry is
used. The proof below also applies directly to history-dependent rows
by integrating their pointwise lower/upper bounds before taking the
phase marginal.

The constants can be small/large. The useful simple choice is q=2
and any fixed p>1. We give explicit threshold choices in Section 6.

## 3. Weighted likelihood estimates from Gaussian widening and Lp contraction

For every spatial translation b and every positive Gaussian convolution
P, Holder and the Lp contraction of P give

    int rho^(p-1)(y)rho(y-b)dy<=R_p,
    int rho^(p-1)(y)(P rho)(y-b)dy<=R_p.              (W9)

At p=1 both assertions just preserve the total mass. These are the
key estimates that fail for an arbitrary fixed rare-set weight.

For a source z, its point-observation scalar ratio is

    r_z(y,s)=phi_epsilon(s-eta(y).V)
                         /k_epsilon(s-eta(y).V), k_epsilon=J phi_epsilon.

Let `f_z=A_z phi_epsilon` and `g_z=A_z k_epsilon`. The component
Bregman identity, multiplied by rho^(p-1) and integrated in sources,
is exactly

    D_p=W int mu(dz)int rho^(p-1)(y)g_z(y,s)
                                      B_q(r_z,r)dy ds,
    B_q(u,v)=u^q-q v^(q-1)u+a v^q.                  (W10)

With `T_z=r_z/r0` and `R_mu=r/r0`, it implies

    int mu(dz)int rho^(p-1) f_z
                         |T_z^(q/2)-R_mu^(q/2)|^2
                                      <=D_p/(a C0). (W11)

An original velocity shift w changes the two Gaussian means by
`(cw,eta(y).w)`. Its precision is at most `2|w|^2/epsilon^2` because
`|c|<=2h` and `L>=2R>=2`. Its scalar conditional Gaussian moment
is bounded independently of eta. The exact spatial likelihood moment
then contains

    int rho^(p-1)(y)rho(y-qcw)dy,

times the usual Gaussian exponential factor. Equation (W9) therefore
gives, writing `Lambda_w=f_(z+(0,w))/f_z`,

    int mu(dz)int rho^(p-1) f_z Lambda_w^q
                      <=R_p exp(q a |w|^2/epsilon^2). (W12)

The same bound, with a fixed larger constant and epsilon^(-jq), holds
for the source derivatives of the shifted kernel through order j=2
when `|w|<=epsilon`. To check the polynomial factors, dominate the
Gaussian Hermite polynomial times the tilted Gaussian by a fixed
wider Gaussian. After the source integral, its spatial density is
a Gaussian widening and translation of rho, paid by (W9). Integrate
the scalar Gaussian conditionally on y first; eta is bounded but never
differentiated. All constants are uniform in L>=2R.

For each source z, compare alpha_p near z with the same weighted test
whose ratio is r_z, denoted `alpha_(p,*,z)`. Holder with exponents
q and q/a, (W11)--(W12), and the power inequality used in ANC give

    qW int |alpha_p(z+(0,w))-alpha_(p,*,z)(z+(0,w))|mu(dz)
       <=q C0 R_p exp(a S^2)(E/a)^(a/q), |w|<=S epsilon,
    qW epsilon^j int |D_v^j(alpha_p-alpha_(p,*,z))(z+(0,w))|mu(dz)
       <=C_d C0 R_p(E/a)^(a/q), |w|<=epsilon, j=0,1,2,
    E=D_p/(C0 R_p).                                  (W13)

The comparison point and its ratio are held fixed at z when taking
these receiver derivatives. The estimate is global in the original
source measure; no pointwise weighted Gaussian likelihood assertion
is being made for each source.

## 4. Positive Gaussian-mark work near the weighted maximum

Write the scalar point alpha profile as

    A(s)=int phi_epsilon(v-s)[phi_epsilon(v)/k_epsilon(v)]^a dv,
    A(0)=F_delta/W,
    A(s)<=A(0),
    A(s)/A(0)<=C_A exp[-a s^2/(2(q+1)epsilon^2)].       (W14)

Let `G_R` be the d-dimensional Gaussian mark density with covariance
`R^2 epsilon^2 I`, where R is chosen as in ANC. For each source z,
the point alpha is

    alpha_(p,*,z)(z+(0,w))
       =int rho^(p-1)(y)G_(delta_x^2)(y-X-cV-cw)
                                                  A(eta(y).w)dy.

Conditioning the Gaussian mark on its noisy spatial output gives
covariance at least `R^2 epsilon^2 I/2`, because L>=2R and |c|<=2h.
The point estimate (W14), with ANC's choice of R, therefore yields

    qW int mu(dz)int G_R(w)alpha_(p,*,z)(z+(0,w))dw
                                      <=(F_delta/16) R_wide,
    R_wide=int rho^(p-1)(G_(c^2 R^2 epsilon^2)*rho).    (W15)

The output weight stays fixed during this conditional Gaussian
calculation, so an arbitrary normal eta(y) remains permitted.
Pointwise comparison of a Gaussian with a widening by at most a
factor two, followed by (W9), gives

    c_L R_p<=R_wide<=R_p,       c_L=2^(-d/2).          (W16)

Choose S so the Gaussian-mark tail probability is at most
`c_F c_L/(16q)`, where `c_F=2^(-1/2)`, and put
`A_S=q exp(a S^2)`. On the tail, alpha_p is bounded by `r0^a A_p`,
and its SOURCE-INTEGRATED shifted value is at most `r0^a R_p` by
(W9). On the retained marks, use (W13). Thus

    qW int mu int G_R alpha_p(z+(0,w))
       <=(F_delta/8)R_wide+A_S C0 R_p(E/a)^(a/q).      (W17)

If

    (E/a)^(a/q)<=c_F c_L/(8A_S),
    E<=c_F c_L/(4p),                                  (W18)

the first expression is at most `(F_delta/4)R_wide`.
In d_p at receiving points, beta_p and `(p-1)H_p` are nonnegative.
At sending points their combined value is already included in
`int d_p dmu=pD_p`. Therefore

    int mu(dz)int G_R(w)[d_p(z+(0,w))-d_p(z)]dw
       >=(3F_delta/4)R_wide-pD_p
       >=(c_F c_L/2) C0 R_p.                         (W19)

This is positive work for the deficit. The Gaussian is even, so twice
the left side is its integrated paired second difference.

## 5. Adverse paired parts at every original mark

We must control the NEGATIVE PART before applying the variable original
row. A merely signed source-integrated comparison would be insufficient.

First, d_p is pointwise nonnegative. Consequently, for every w,

    int (delta_w^2 d_p)_- dmu<=2 int d_p dmu=2pD_p.    (W20)

For the small core we use (W13). The weighted point alpha in (W14)
satisfies, source by source,

    delta_w^2[F_delta A_p-qW alpha_(p,*,z)](z)
                              >=-a F_delta delta_w^2 A_p(z).

This follows by replacing A(eta(y).w) by A(0) at BOTH receivers.
There is no sign assumption on the spatial Gaussian second difference.
Its positive part has the source-integrated bound

    int (delta_w^2 A_p)_+ dmu
                 <=C R_p |w|^2/epsilon^2, |w|<=epsilon. (W21)

Indeed the absolute Gaussian Hessian is bounded by a widened Gaussian
times `C c^2/delta_x^2`; integrating it against rho^(p-1) and the
original sources is paid by (W9), also at intermediate translations.
This is where a possibly adverse spatial-weight curvature is retained
and paid, rather than discarded using its signed integral.

The positive-convolution Gaussian comparison gives, pointwise,

    delta_w^2 beta_p>=-2[1-exp(-|w|^2/epsilon^2)]beta_p,
    delta_w^2 H_p>=-2[1-exp(-|w|^2/epsilon^2)]H_p.

Combine these bounds, (W7), (W13), and (W21). For `|w|<=epsilon`,

    int (delta_w^2 d_p)_- dmu
       <=C C0 R_p [a+pE+(E/a)^(a/q)]|w|^2/epsilon^2. (W22)

Thus for every `0<r_s<=1`,

    (Lambda/2)int mu int (delta_w^2 d_p)_- nu(dw)
       <=C0 R_p epsilon^(-sigma)
           {C_s Lambda r_s^(2-sigma)[a+pE+(E/a)^(a/q)]
                             +C_t Lambda pE r_s^(-sigma)}.    (W23)

All marks beyond r_s epsilon use (W20); no tail is removed.

For an affine extension outside the near-maximum region, note the
exact decomposition

    d_p=qW(r0^a A_p-alpha_p)+aW beta_p+(p-1)H_p-c_a A_p,
    c_a=q C0-F_delta,     0<=c_a<=(3/2)a C0.

The first three terms are positive convolutions of the source Gaussian
kernel. Apply their Gaussian lower second-difference bound. The last
term contributes `c_a(delta_w^2 A_p)_+`. Equation (W21) handles small
w; for all larger w its integrated positive part is at most `4R_p`
by (W9). Integrating the complete stable measure proves

    C_k(D_p)>=-C_g Lambda epsilon^(-sigma)
                                             [a C0 R_p+pD_p]. (W24)

This bound, too, controls negative parts before using the row.

## 6. Explicit near-maximum threshold and affine combination

The full stable measure dominates the Gaussian marks:

    nu(dw)>=k_R epsilon^(-sigma)G_R(w)dw,
    k_R=(2pi)^(d/2)[e/(d+sigma)]^((d+sigma)/2)R^(-sigma).

Use the lower row bound on positive paired parts, the upper bound on
negative parts, and (W19). This gives a positive baseline

    N0 C0 R_p epsilon^(-sigma),
    N0=lambda k_R c_F c_L/2,

minus the adverse bound (W23). Choose

    r_s=min{1,[N0/(4C_s Lambda a)]^(1/(2-sigma))},

and let e_(p,a)>0 be no larger than

    1, a, c_F c_L/(4p),
    a[c_F c_L/(8A_S)]^(q/a),
    a[N0/(8C_s Lambda(p+1)r_s^(2-sigma))]^(q/a),
    N0 r_s^sigma/(8C_t Lambda p).                     (W25)

The baseline a in (W23) then costs at most N0/4. Since E<=a<=1,
`E<=(E/a)^(a/q)`, so the remaining small-core terms cost at most
N0/8, and the exterior cost is at most N0/8. Therefore

    E<=e_(p,a) implies
       C_k(D_p)>=(N0/2)C0 R_p epsilon^(-sigma).         (W26)

Set

    nu_(p,a)=N0/2,
    B_(p,a)=nu_(p,a)/e_(p,a)
                           +C_g Lambda[p+a/e_(p,a)]. (W27)

For E<=e_(p,a), (W26) is stronger than (W8). For E>e_(p,a),
(W24) is at least its right side by (W27). This proves (W8).
Every constant in this proof is uniform as L increases beyond 2R.

## 7. Adaptive normals and fixed-scale chain-rule legitimacy

The density rho is independent of eta. Define

    D_(p,c)^star=inf_(Borel unit eta) D_(p,c,eta).

Since rho^(p-1)>0, the minimizing field is the same pointwise-in-y
maximizer of the conditional scalar perspective as in ANC. The same
countable rational-box family from AEC approximates the infimum.

At fixed observation scale, all tests (W5) are bounded and C2 in the
ORIGINAL source velocity, uniformly over the normal field. The bound
can depend on `M^(p-1)delta_x^(-d(p-1))`, which is finite. Their
paired increments are bounded by `C_h min(|w|^2,1)`. If priors of
bounded mass converge narrowly, rho converges in L1 and locally
uniformly, with a common L-infinity bound; its powers converge in
the required L1 or bounded uniform sense. The ratio and source-test
continuity proof in AEC therefore applies also to (W5), uniformly
over the normal field.

For a finite family, take the MINIMUM of the slice D_p functionals.
On a time partition, choose the index minimizing at the ENDPOINT.
Then

    min_j D_j(mu_1)-min_j D_j(mu_0)
                       >=D_(j_endpoint)(mu_1)-D_(j_endpoint)(mu_0).

For this fixed selected index, use the exact positive-segment first
variation with (W5). No convexity is needed. The continuity above
allows the segment tests to be replaced by current tests in the
same-original-history finite-jump partition proof. At current times
the selected deficit differs from the current minimum by o(1),
uniformly on the partition. The affine lower bound (W8) therefore
passes correctly. The reverse endpoint choice and the absolute
fixed-scale paired bounds give Lipschitz control of the finite
minimum, uniform in the number of fields.

The small-jump truncations, weak signed source insertion, and passage
to the actual full law are exactly AEC's Sections 5--7, with the
inequality reversed and with (W5) in place of its unweighted test.
All truncations retain the ORIGINAL history-dependent compensator;
the omitted core costs `C_h r^(2-sigma)`. Countable approximation
then gives the lower chain inequality for D_p^star. This establishes
the needed nonsmooth-envelope legitimacy; differentiating an active
normal field is not part of the argument.

## 8. Moving terminal focus cancels free transport exactly

Fix a terminal reference T0, a time interval `[T0-h,T0]`, and a
probability weight omega on [-1,1]. At time t use

    c(t,u)=T0-t+hu,       |c(t,u)|<=2h,
    Rbar_p(t)=int omega(u)R_(p,c(t,u))(mu_t)du,
    Dbar_p(t)=int omega(u)D_(p,c(t,u))^star(mu_t)du.     (W28)

The spatial Gaussian width delta_x is fixed throughout this interval.
For free flight `Phi_s(X,V)=(X+sV,V)`, every slice satisfies
`D_(p,c)(Phi_s#mu)=D_(p,c+s)(mu)`, including its adaptive infimum.
Since `partial_t c=-1`, free transport cancels EXACTLY. Equivalently,
in the free frame `Phi_(-t)#mu_t`, the observation parameter is the
constant `T0+hu`. There is no derivative of omega and no moment of V.

For the conservative actual law with the exact characteristics (E1)
in AEC, the chain rule of Section 7 and (W8) give

    Dbar_p'(t)>=epsilon^(-sigma)
                    [nu_(p,a) C0 Rbar_p(t)-B_(p,a)Dbar_p(t)]
                                                    a.e. on [T0-h,T0]. (W29)

At T0 the observation is exactly the symmetric forecast average c=hu.
At the earlier edge it uses c in [0,2h]. All these parameters were
included in the instantaneous proof. The interval can be restarted
at any requested terminal time with an elapsed-history buffer h.

For comparison, a fixed-centered forecast weight would give the extra
term `-h^(-1)int omega' D_(p,hu)^star`. Its direct Cauchy bound contains
the different density mass `int(omega'^2/omega)R_(p,hu)`, which need
not be silently identified with Rbar_p. The moving-focus construction
removes that issue by an exact symmetry, not by assuming a density
doubling property.

## 9. Relative density-weighted gap and its remaining independent input

Suppose the independently derived density-power ledger supplies

    |Rbar_p'(t)|<=C_p Lambda (2/L)^sigma
                                      epsilon^(-sigma)Rbar_p(t). (W30)

The relevant first variation is `p A_p(z)`. Unlike (W29), (W30) is
an absolute spatial Gaussian collision estimate. Root is recording
its complete paired-increment/Lp-contraction proof separately.

Set `epsilon=h^(1/sigma)` and

    z_p=Dbar_p/(F_delta Rbar_p),
    Btilde=B_(p,a)+C_p Lambda(2/L)^sigma.

Combining (W29)--(W30), without dropping the reference-mass derivative,
gives

    z_p'>=[nu_(p,a)-Btilde z_p]/h.                    (W31)

Thus a structural positive gap at time T0 follows after the h-long
focus interval, for example

    z_p(T0)>=gamma_(p,a),
    gamma_(p,a)=nu_(p,a)(1-exp(-Btilde))/Btilde>0,     (W32)

using only z_p>=0 at the earlier edge. This is conditional on the
explicit independent input (W30); (W8) and (W29) are proved here.

For q=2, the scalar point-deficit estimate in the root geometric note
multiplies by rho^(p-1) and yields

    D_(p,c)^star<=C C0 int rho_c(y)^p R_hyp(c,y)dy,
    R_hyp(c,y)=inf_(|eta|=1,b in R)
          E[min(|eta.V-b|^2/epsilon^2,1)|noisy forecast y].

Consequently (W32) forces a structural positive hyperplane-spread
average RELATIVE TO `omega(u)rho_(hu)(y)^p du dy`, normalized by
Rbar_p. The ordinary mass of a rare high-density region is not used
as an absolute error allowance. This differs from a bound with an
unweighted global error M. It still concerns a positive spatial
observation scale and does not directly control arbitrary rare Borel
sets or exact-X conditional fibers.

## 10. Actual signed sources and the normalization cost

For a genuine signed source zeta_t in the physical law, the exact
additional slice contribution is

    <d_p[mu_t],zeta_t>                                (W33)

before the adaptive lower-envelope passage; choose the same endpoint
active tests there. The density-power source is
`<p A_p[mu_t],zeta_t>`. In the normalized relative gap the complete
source expression is therefore

    [<d_p,zeta_t>-z_p F_delta<p A_p,zeta_t>]
                                      /(F_delta Rbar_p),       (W34)

with the forecast averages understood. Although d_p>=0 makes positive
injection favorable for the UNNORMALIZED deficit, the second term in
(W34) prevents asserting the same for the normalized ratio.

At fixed scale the source tests are bounded. A sharper fiberwise use
of the common-source reciprocal-potential estimate gives a bound of
the form

    0<=d_p(z)<=C C0[p+1+log_+(1/(m epsilon^2))]A_p(z),

where the constant depends on b,q. Even this bound carries the actual
density weight A_p. The elementary global replacement
`A_p<=C M^(p-1)delta_x^(-d(p-1))` costs that explicit inverse spatial
scale. True exits and injections cannot be erased, and their source
mass need not be small relative to a localized density power.

## 11. Antecedents and unresolved target interface

NGB, `research/2026-10-30-window/scalar_noisy_position_arbitrary_hyperplane_bound.md`,
blob `4c9f15064d9f5327c4c54b5ef6d42d48163d9508`, and its audit
`ad783134549d53c8547075a473b10928f28cbc21`, were read in full.
They already give arbitrary-observed-hyperplane bounds for the original
predictable even law with Gaussian raw-position observation, arbitrary
initial tails, and the intrinsic velocity scale. KCS/MAL later give
stronger every-output covariance statements for their full natural
law and Student observation, with their exact moment/law premises.

The new assertion here is the explicit density-power derivative and
its original-row weighted-deficit collision inequality, together with
the moving-focus actual-law ledger. It is not a claim that noisy
hyperplane spread itself was previously absent. The target still needs
a legitimate spatial communication or uniform unsmoothing argument,
and the actual native source/exit ledger must survive that use.
