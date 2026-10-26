# Early-current Hessian integration by parts and its unpaid prior color

Date: 2026-10-26. Author: `/root/fresh_target_attack/parabolic_fiber`.
Status: exact auxiliary identity and counterexample to a Gamma-only early
payment; components separately reconstructed, whole-file review requested.
No full FCE closure or Holder conclusion is asserted.

Complete inputs read: FCE
`finite_clock_colored_entropy_balance_20261026.md`, frozen
`87305722832578d82b6424218b79195bf85bb924`, and SCB
`solution_color_clock_bridge_20261026.md` in its complete current form.
The calculation below does not repeat SCB's energy-paid color replacements.

## EHS1. Exact Brownian integration by parts at a current interval

Fix the FCE pre-prior P, q, amplitude a and positive copied covariance C.
For 0<s<q put rho=q-s and, conditionally on the hidden prestate z,

    H_rho=P_rho T_z,
    A=H_rho'(B_s),   A'=H_rho''(B_s),
    Z_s=(y,v+H_rho(B_s)),
    O=Z_s+G,   G~Normal(0,2a[C+rho E_v]),
    zeta=E[F(z')|z,B_s],   b=partial_B zeta,
    m(O)=E[zeta|O].

The external Gaussian G is independent of the prestate and current Brownian
mark. All expectations below include these variables. The source-state
dependence of T is frozen; no derivative of that dependence is taken.
Write p for the law density of O and

    kappa=A^2/2,
    K=p Cov(kappa,zeta|O).

The exact Hessian pairing is

    H_s:=2 integral K m_vv
       =E[A^2(zeta-m)m_vv].                       (EHS1.1)

Gaussian integration by parts in B_s, holding the prestate and G fixed,
gives

    H_s=E[(A B_s/s-A')(zeta-m)m_v]
                  -E[A b m_v]+E[A^2 m_v^2].      (EHS1.2)

Indeed `partial_B m_v=A m_vv` and
`partial_B[A(zeta-m)]=A'(zeta-m)+A b-A^2m_v`.
Apply `E[u(B_s)partial_B w(B_s)]=
E[(B_s u/s-partial_B u)w]` to `u=A(zeta-m)`, `w=m_v`.
For fixed s,rho>0 and positive Gaussian covariance, localization followed
by Gaussian moment bounds justifies this identity for the bounded FCE
color; one may first use finite smooth priors and then its usual Gaussian
posterior approximation.

The full instantaneous interpolation current in FCE4.3 is

    -E[(A^2-2a)m_v^2]+H_s+2E[A b m_v].

After EHS1.2 it is exactly

    2a E[m_v^2]+E[A b m_v]
                   +E[(A B_s/s-A')(zeta-m)m_v].   (EHS1.3)

Thus this integration by parts consumes the favorable A^2 diffusion term
exactly. It does not leave that coercivity available a second time.
The last term is a latent-variable Stein covariance. Its factor
`A B_s/s-A'` is not a function of O alone, so posterior centering of
zeta-m does not make it zero.

After the legitimate SCB replacement of zeta by the attached start color,
the remaining `F_pre-m` fluctuation still compares different hidden
prestates. The following example isolates that fluctuation when the
current-jump color changes vanish identically.

## EHS2. An explicit Gamma-zero initial prior with positive Hessian pairing

Take two phase points `z_0=(y_0,0)`, `z_1=(y_1,0)`, with y_0!=y_1, and
pre-prior

    P=(1-pi)delta_(z_0)+pi delta_(z_1),  0<pi<1/2.

Choose a smooth bounded function `0<=g<=1` with g(y_0)=0 and g(y_1)=1,
and set `F(r,y,v)=g(y)`. Choose smooth positive bounded c(y), with
`c(y_0)=c_0<c_1=c(y_1)`, and use the linear frozen tail maps
`T_(r,z,q)(b)=c(y)b`. They satisfy the FCE derivative bounds uniformly.

Velocity jumps do not change F. Therefore, exactly,

    Gamma_(K_A)(F)=0,   J_q=0,
    zeta_s=F_pre in {0,1},   b_s=0.               (EHS2.1)

Let `kappa_i=c_i^2/2`, `Delta kappa=kappa_1-kappa_0>0`.
At s=0 the observation covariance is common to both components:

    Sigma=2a(C+q E_v).

Put d=z_1-z_0, `beta_v=(Sigma^(-1)d)_v`, and

    W=log[pi/(1-pi)]+d^T Sigma^(-1)(O-(z_0+z_1)/2).

The posterior color is `m=(1+exp(-W))^(-1)`, so

    m_v=beta_v m(1-m),
    m_vv=beta_v^2 m(1-m)(1-2m),
    Cov(kappa,F_pre|O)=Delta kappa m(1-m).

Consequently the continuous s=0 limit of the Hessian pairing is

    H_0=2 Delta kappa beta_v^2
                    E[m^2(1-m)^2(1-2m)].         (EHS2.2)

The expectation in EHS2.2 is strictly positive. To check its sign exactly,
write `k=log[pi/(1-pi)]<0` and `D=d^T Sigma^(-1)d>0`.
Conditionally on color 0 or 1, W is normal with mean k-D/2 or k+D/2,
respectively, and variance D. Its unconditional density is a positive
constant times

    cosh(w/2) exp[-(w-k)^2/(2D)].

Multiplication by `m^2(1-m)^2(1-2m)` leaves the factor

    -tanh(w/2)/[16 cosh^3(w/2)]

against that shifted Gaussian. This factor is odd and negative for w>0.
For k<0 the Gaussian weight at -w is strictly larger than at w. Pairing
w and -w therefore gives a strictly positive integral.

It follows that H_0>0 whenever beta_v!=0. If C_xy!=0 this holds because
d has a nonzero spatial component and zero velocity component. For the
copied stable covariance C_h in FCE, C_xy<0 almost surely for every h>0.
Thus the strict sign holds for almost every copied clock, not only on a
selected favorable covariance event.

## EHS3. Positive early interval after the actual averages

For this example, at s>0 the two Gaussian observation components have
covariances

    Sigma_i(s)=2a[C+(q-s)E_v]+c_i^2 s E_v.

Their mixture, posterior, and Hessian pairing are continuous at s=0
for fixed positive C. On a fixed current annulus `q in [epsilon,Q]`,
amplitude interval `a in [a_0,a_1]`, and `0<=s<=epsilon/2`, the vertical
Schur complement of the external observation covariance is at least
`a_0 epsilon`.

The usual one-direction Gaussian posterior differentiation consequently
gives, uniformly over C and the prior,

    integral p |m_vv| <= C/(a_0 epsilon).          (EHS3.1)

For example use `p m_vv=q_vv-m p_vv-2p_v m_v`, the Gaussian L1 second
derivative bound, and Cauchy--Schwarz with the Gaussian Fisher bounds for
the last term. Here q denotes the colored observation density in that
identity, not the clock size. Bounded kappa and color then give the same
uniform bound for |H_s|, up to structural constants.

Since the current annulus has finite intensity, dominated convergence
justifies all finite h and logarithmic-amplitude averages. In particular,
for any fixed `0<h_0<H<infinity`,

    (1/theta) E_copy integral_(h_0)^H dh
      integral_(a_0)^(a_1) da/a integral_[epsilon,Q] nu(dq)
                            integral_0^(theta q) H_s ds

converges as theta decreases to zero to the same integral of q H_0,
which is strictly positive and finite. Choose theta>0 sufficiently small,
also with theta Q<=epsilon/2. The averaged early-current Hessian pairing
is then strictly positive, while the outgoing Gamma budget remains zero.

This can also be placed on a positive physical-time interval of an ACTUAL
FCE process. Start the finite-clock dynamics from P above and use the
stated smooth scalar maps. Before its first clock event, velocity remains
zero and position is unchanged, so its conditional pre-prior is exactly P.
The probability of a previous event is O(r) as physical age r decreases
to zero. The uniform early bound EHS3.1 controls the other clock histories.
Hence the fully averaged early-current Hessian expression converges to
its positive initial value and stays positive for all sufficiently small r.
Its integral over such an r interval is positive although
`E integral Gamma_(K_A)(F)dr=0` exactly.

## EHS4. Actual PDE source and exact limitation

The observable in EHS2 is an actual FCE color: since L_A F=0,

    partial_r F+v partial_y F+L_A F=v g'(y)=-h,
    h=-v g'(y).

The finite-clock bounded-size Gaussian construction has finite second
velocity moments on bounded horizons. Thus the source's expected absolute
integral is finite, as required by FCE. The source is generally NOT bounded
on the entire velocity line. It is bounded on fixed velocity cylinders;
no unrestricted target counterexample is claimed.

The example rules out a bound of the absolute value or positive part of
this early Hessian contribution by the actual Gamma budget ALONE, even
before sending clock cutoffs to zero. Current-color replacement errors,
the martingale-color current, and first-order disclosure corrections are
already zero here. It does not rule out a signed cancellation with the
other FCE terms, a bound using the original source or the retained entropy
edges, or a solution-specific estimate with additional hypotheses.
Nor is positivity of H_s a claim that the full interpolation current in
EHS1.3 is positive. The conclusion is precisely that early-current Brownian
integration by parts is an identity exposing the prior-color Stein term,
not a new Gamma payment.

## Verification provenance

The agent `/root/fresh_target_attack/parabolic_fiber/actual_time_variation`
separately reconstructed EHS1's signs and cancellation, EHS2's exact binary
Gaussian sign, and EHS3's early Gaussian derivative domination. It found no
gap in these component calculations and clarified the global-source scope.
The author supplied the identity and counterexample; the separate review
did not originate them. A complete frozen-file review remains requested.
