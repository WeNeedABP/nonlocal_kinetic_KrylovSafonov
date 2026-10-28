# Ballistic positive weights retain a quantitative conditional quadratic source

Date: 2026-10-28. Author: `/root/reset_trace`.
Status: new exact actual-law lemma; independent reconstruction requested.
This retains the conditional parent matrix rather than only its averaged
covariance. It gives no communication theorem. The source NVC1--7 was read in
full; the proof below is a separate generator/Feynman--Kac reconstruction and
an interpolation of its conditional production mechanism.

## BQP1. Setting and two precise regimes

Let d=1 and let an actual conservative kinetic law have X'=V, no continuous
velocity martingale, zero symmetric-truncation drift, and predictable even
jump density

    lambda |w|^(-1-sigma)1_(|w|<=R)
        <=K_u(w)<=Lambda |w|^(-1-sigma)1_(|w|<=R),
    0<sigma<2,   0<R<infinity.

The coefficient may read the whole past, including an initial tag. Fix m>=1,
W(v)=(1+v^2)^(-m), and the positive spatial probability density

    phi_r(z)=c_p r^(-1)[1+(z/r)^2]^(-p/2),    p>1.

For deterministic s<t, delta=t-s, y in R and 0<=h<=delta set

    g_h(x,v)=W(v)phi_r(y-x-hv),
    a(v)=(1,v)^T,   E_22=[[0,0],[0,1]].

All weighted zeroth, first, and second moments below are finite even without
an initial velocity moment, because W(v)(1+v^2) is bounded and phi_r is bounded.

There are structural constants C,c>0 with the following conditional inequality.
In the SHORT-WINDOW regime delta<=r, for EVERY 0<sigma<2 and p>1,

    E[g_0(X_t,V_t) a(V_t)a(V_t)^T |F_s]
      >= exp(-Cdelta) g_delta(X_s,V_s)
                         [a(V_s)a(V_s)^T+c delta E_22].      (BQP1.1)

Also

    exp(-Cdelta)g_delta(X_s,V_s)
      <=E[g_0(X_t,V_t)|F_s]
      <=exp(Cdelta)g_delta(X_s,V_s).                        (BQP1.2)

In the INTERPOLATING regime 1<sigma<2 and 1<p<sigma, no restriction delta<=r
is required. Define

    A(h)=1+(h/r)^sigma,
    B(h)=(1+h/r)^(sigma-2),
    F(delta,r)=int_0^delta A(h)dh
              =delta+delta^(sigma+1)/[(sigma+1)r^sigma],
    Psi(delta,r)=int_0^delta B(h)dh
       =r[(1+delta/r)^(sigma-1)-1]/(sigma-1).

Then (BQP1.1) holds with exp(-Cdelta), cdelta replaced by
exp(-C F(delta,r)), cPsi(delta,r), respectively; (BQP1.2) has the corresponding
exponents +/-C F(delta,r). Constants are independent of s,t,y,r, the past
coefficient, and the initial state; they may depend on the fixed physical
bounds, R,p,m. The inequalities are in the Loewner order, conditionally on
the actual past. No selected channel or change of law is used in this proof.

## BQP2. Three pointwise velocity-generator quantities

Fix h,x,v and abbreviate

    R_h(w)=g_h(x,v+w)/g_h(x,v)>0,
    ell_h=(L_K g_h)(x,v)/g_h(x,v),
    beta_h=int w[R_h(w)-1]K(w)dw,
    a_h=int w^2 R_h(w)K(w)dw,
    H_h=int [R_h(w)-1]^2/R_h(w) K(w)dw.

These integrals are finite. The subtraction in beta_h removes the odd
principal-value linear term. The lower stable bound gives a_h>0.
Cauchy--Schwarz with factors w sqrt(R_h) and (R_h-1)/sqrt(R_h) gives the exact
inequality

    beta_h^2 <= a_h H_h.                                   (BQP2.1)

In the short-window regime h/r<=1, logarithmic first derivatives of g_h in v
and ordinary second derivatives divided by g_h are uniformly bounded. Ratios
R_h(w) and their reciprocals are uniformly bounded on |w|<=R. Taylor expansion
near zero and the finite stable second moment therefore give

    |ell_h|+H_h<=C,        a_h>=c.                         (BQP2.2)

This argument works for all 0<sigma<2. It uses bounded marks, not a third
spatial moment or an independence statement about future coefficients.

For the interpolating regime, put kappa=h/r. Uniformly in the spatial center,

    R_h(w)+R_h(w)^(-1)<=C_R(1+kappa|w|)^p,
    |partial_v log g_h|<=C(1+kappa),
    |partial_vv g_h|/g_h<=C(1+kappa)^2.

Choose the small mark radius comparable to min(R,(1+kappa)^(-1)). On that
radius the second-order Taylor estimate bounds both the centered generator
integrand and H_h by C(1+kappa)^2w^2. Outside it, use the first ratio bound
and the stable tail. When kappa>=1 the relevant large-mark estimate is

    int_(1/kappa)^R (1+kappa w)^p w^(-1-sigma)dw
                                                     <=C kappa^sigma,

with harmless changes if 1/kappa>R. Its convergence at the upper rescaled
limit uses p<sigma. The kappa<=1 region is covered by BQP2.2. Thus

    |ell_h|+H_h<=C[1+kappa^sigma]=C A(h).                  (BQP2.3)

On the small mark radius the ratio R_h is bounded below. Integrating w^2
against the stable LOWER kernel there gives

    a_h>=c(1+kappa)^(sigma-2)=c B(h).                    (BQP2.4)

All estimates are pointwise at the actual predictable history.

## BQP3. Exact quadratic product identity and cross-drift payment

Fix a real b and write z=v-b. Since the original truncation is even, direct
expansion gives

    L_K[g_h(v-b)^2]/g_h = z^2 ell_h+2z beta_h+a_h.        (BQP3.1)

This notation suppresses the fixed x argument only. No derivative of K has
been taken. Using BQP2.1,

    2z beta_h+a_h >= a_h/2-2H_h z^2.

Therefore BQP2.3--2.4 imply

    L_K[g_h(v-b)^2] >=c B(h)g_h-C A(h)g_h(v-b)^2.        (BQP3.2)

For h/r<=1 the same statement holds with A=B=1, by BQP2.2.
This is the useful retention of the parent square: an arbitrary cross drift
created by the positive observation weight is paid at the SAME deterministic
rate that controls its multiplicative mass error.

## BQP4. Conditional integration and the full matrix inequality

On u in [s,t], use h=t-u. Backward ballistic transport cancels exactly:

    (partial_u+v partial_x)g_(t-u)=0,
    (partial_u+v partial_x)[g_(t-u)(v-b)^2]=0.

The remaining drifts are their original velocity generators. For fixed r,b,
both test functions are bounded; their drift bounds are deterministically
integrable on the finite window. Localization therefore removes the stopped
martingales and gives true conditional expectation identities. No raw first
moment of V is needed for the transport term, which cancels before expectation.

Write m(u)=E[g_(t-u)(X_u,V_u)|F_s] and
f(u)=E[g_(t-u)(X_u,V_u)(V_u-b)^2|F_s]. Their absolutely continuous versions
satisfy

    -C A(t-u)m(u)<=m'(u)<=C A(t-u)m(u),
    f'(u)>=c B(t-u)m(u)-C A(t-u)f(u).

Choose one C covering both inequalities. With
Theta(u)=C int_s^u A(t-v)dv, the first gives
m(u)>=exp(-Theta(u))g_delta(X_s,V_s). Multiplying the second by exp(Theta(u))
and integrating yields

    f(t)>=exp(-C F(delta,r)) g_delta(X_s,V_s)
                          [(V_s-b)^2+c Psi(delta,r)].      (BQP4.1)

The two-sided mass estimate follows in the same way. In the short-window
regime this gives (BQP1.1)--(BQP1.2) with A=B=1.

For a direction (xi,eta) with eta!=0, multiply BQP4.1 by eta^2 and take
b=-xi/eta. The direction eta=0 is exactly the mass lower bound. Intersecting
the null sets for rational directions and using continuity of quadratic forms
proves the simultaneous conditional Loewner inequality. This also permits an
F_s-measurable choice of b in the scalar inequality by the same countable
continuity argument.

## BQP5. Relation to natural-scale NVC and the remaining use of time

Take delta=epsilon^sigma and r=delta epsilon in the interpolating regime.
Then F(delta,r)=epsilon^sigma+1/(sigma+1) is uniformly bounded, while
Psi(delta,r) is comparable to epsilon^2 for sufficiently small epsilon.
Thus BQP4.1 recovers NVC4.5's full conditional parent-square production by a
separate generator argument, including its correct actual observation weights.
Combining with the mass upper bound again gives observed conditional variance
at least c epsilon^2.

At delta<=r the variance floor is only cdelta, weaker than the natural-scale
power when delta=r and sigma>1. Its advantage is instead the near-identity
parent coefficient exp(-Cdelta), uniform at every actual history. Simple
iteration of the natural-scale fixed-constant bound loses that information.

The parent weight still depends on V_s through the transported spatial center
X_s+delta V_s. These formulas do not close as an evolution equation for the
spatial marginal alone, and no replacement by a common coefficient for the two
tags has been made. The SOC free-law construction fails the positive conditional
source, but excluding that construction is not itself a communication theorem.
A successful next step must use this retained temporal/conditional matrix
information together with the exact spatial label or other MRP structure.

## BQP6. All dimensions and orders with an integrable heavier tail

There is a second useful regime in ANY d>=1 and 0<sigma<2. Use actual bounded
jumps with lambda|w|^(-d-sigma)<=K(w)<=Lambda|w|^(-d-sigma) on |w|<=R,
W(v)=(1+|v|^2)^(-m), m>=1, and

    phi_r(z)=c_(d,p) r^(-d)(1+|z/r|^2)^(-p/2),
    p>max(d,sigma).

The cutoff R remains essential for the relative-weight estimates below. No
additional p>2-sigma restriction is needed with this finite cutoff.
Define g_h=W(v)phi_r(y-x-hv), a(v)=(1,v)^T in R^(d+1), and
E_vel=diag(0,I_d). Put

    A_p(h)=1+(h/r)^p,
    F_p(delta,r)=delta+delta^(p+1)/[(p+1)r^p].

Then the CONDITIONAL matrix lower and two-sided mass bounds are

    E[g_0(Z_t)a(V_t)a(V_t)^T|F_s]
      >=exp(-C F_p(delta,r))g_delta(Z_s)
                    [a(V_s)a(V_s)^T+c Psi_sigma(delta,r) E_vel],

    exp(-C F_p)g_delta(Z_s)<=E[g_0(Z_t)|F_s]
                                      <=exp(C F_p)g_delta(Z_s),
                                                               (BQP6.1)
where for every order

    Psi_sigma(delta,r)=int_0^delta(1+h/r)^(sigma-2)dh
      = r[(1+delta/r)^(sigma-1)-1]/(sigma-1),  sigma!=1,
      = r log(1+delta/r),                    sigma=1.       (BQP6.2)

Here is the complete change in the proof. Radial integration still gives the
stable measure w^(-1-sigma)dw after angular integration. For kappa=h/r>=1,
the large-mark ratio estimate now costs

    kappa^p int_(1/kappa)^R u^(p-1-sigma)du <=C_R kappa^p,

because p>sigma and R is fixed. The small-mark cost kappa^sigma is no larger.
Consequently |ell_h|+H_h<=C A_p(h). The tilted covariance matrix

    A_h^v=int w tensor w R_h(w)K(w)dw

is at least c(1+kappa)^(sigma-2)I_d by integrating over a small centered ball.
For the vector beta_h=int w(R_h-1)K, directional Cauchy--Schwarz gives

    (zeta.dot beta_h)^2 <=(zeta^T A_h^v zeta) H_h.

Thus, for q(v)=xi+zeta.dot v, the exact product expansion yields

    L_K(g_h q^2)>=c(1+kappa)^(sigma-2)g_h |zeta|^2
                                         -C A_p(h)g_h q^2.

Backward transport cancellation and the SAME conditional integrating-factor
argument prove (BQP6.1). The boundedness of W(v)(1+|v|^2) justifies all the
quadratic tests. In particular this proof handles all directions at once by
the rational-direction continuity argument; it does not use determinant bounds
that would lose a dimension-dependent power.

For sufficiently small r choose delta=r^[p/(p+1)]<=t. Then F_p is uniformly
bounded, and (BQP6.2) gives conditional production comparable to

    r,                                   0<sigma<1,
    r log(1/r),                          sigma=1,
    r^[1-(sigma-1)/(p+1)],                1<sigma<2.       (BQP6.3)

Averaging (BQP6.1), centering at the weighted observed mean, and using its
mass upper bound gives the SAME lower bound times I_d for the observed
conditional velocity covariance. These are actual-law statements, uniform
on a fixed positive-time observation interval once r is small enough.

If the initial phase is bounded, bounded jumps also give exponential velocity
moments in every dimension. On compact spatial observation regions the mass
is at least c r^(p-d), whereas the exponential velocity-tail numerator is at
most C r^(-d)e^(-cL). Their ratio again costs only r^(-p); taking
L=C[1+log(1/r)] bounds the posterior second moment by C[1+log(1/r)]^2.
For a normalized block with mean b and covariance at least kappa_r I_d,

    (xi+zeta.dot b)^2+zeta^T Cov zeta
      >=c kappa_r/[1+|b|^2] (|xi|^2+|zeta|^2),

when 0<kappa_r<=1 (decrease its fixed constant if necessary). Hence the full
normalized block matrix has the BQP6.3 lower scale divided by
[1+log(1/r)]^2. This extends the actual averaged coercivity output to every
dimension; it does not repair the abstract communication implication refuted
by SOC.

For 1<sigma<2 in dimension one, the natural-scale p<sigma estimate in BQP1--5
remains stronger. The all-dimensional p>sigma regime instead trades its
observation tail and time window for the retained conditional production.
For delta<=r, the short-window near-identity bounds also extend to every
dimension with any p>d, by the identical bounded-ratio argument BQP2.2.
