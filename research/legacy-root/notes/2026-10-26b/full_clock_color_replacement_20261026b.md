# All current clock sizes: an energy times logarithm color-replacement bound

Date: 2026-10-26. Author: `/root/clock_hessian`.
Status: auxiliary theorem with complete written proof, self-checked; separate audit requested.

SCB's finite-q color replacement extends to ALL current clock sizes when
the auxiliary physical horizon is finite. Its sharp general cost is
energy times one logarithm. No current or prior location is changed.
The coefficient/prior-color Hessian covariance remains a different term.

Complete inputs read: `solution_color_clock_bridge_20261026.md` (SCB,
f1644c66d1232169415e58be1322de02b0316580),
`solution_color_interpolation_current_20261026.md` (SIC,
957a5aada3964f428f389fce9cee75af0ec5a645), and
`two_clock_gaussian_smoothing_20261025b.md` (TCG,
861db9db54b33cb30c83610f8904eae8525c6709).

## FCR1. Statement with the original kernel and both legitimate colors

Use scalar velocity, sigma=2alpha in (0,2), and the actual stable clock
measure nu(dq)=c_alpha q^(-1-alpha)dq. Fix an actual prestate (t,x,v),
a bounded observable 0<=f<=1, and write f_0=f(t,x,v). The frozen odd
maps T_q obey 0<l<=T_q'<=L uniformly, allowing the q-dependent maps of
SCB. Their exact Gaussian-mixture marginal is the SAME original jump
kernel K, whose stable lower constant is lambda_0>0.

For 0<rho<q and s=q-rho define

    M_s^q=P_rho T_q(B_s),
    F_s^q=f(t,x,v+M_s^q),
    zeta_s^q=E[f(t,x,v+T_q(B_q)) | B_s].

Let A_h be the independent full stable future-clock vertical Schur
complement from TCG3. In particular A_h =_law h^(1/alpha)A_1 and all
negative moments of A_1 are finite. Fix a finite auxiliary horizon H>0,
and set, for either color C=F or zeta,

    I_H(C)=E integral_0^H dh integral_0^infinity nu(dq)
               integral_0^q |C_(q-rho)^q-f_0|^2/(rho+A_h) d rho.

Let G=Gamma_K(f)(t,x,v), possibly zero. Then

    I_H(F)+I_H(zeta)
       <=C H G [1+log(1+C/(H G))].                           (FCR1.1)

The right side is defined as zero at G=0. If G is infinite the claim
is vacuous. Constants depend only on sigma, the clock normalization,
l,L, and the original lower kernel bound; no current-size cutoff or
individual derivative bound of f occurs. In particular

    I_H(F-zeta)<=C H G [1+log(1+C/(H G))],                     (FCR1.2)

where the reference value in the left side is zero.

## FCR2. Finite-h leverage and its logarithmic current-size weight

Put L_H(rho)=E integral_0^H dh/(rho+A_h). TCG3 scaling and its negative
moments give

    L_H(rho)<=min(C rho^(alpha-1), H/rho).                     (FCR2.1)

For the first bound, extend h to infinity, set
h=rho^alpha A_1^(-alpha)z^alpha, and integrate
alpha z^(alpha-1)/(1+z); this is finite for 0<alpha<1. The second bound
is pointwise.

Integrating first in rho gives

    B_H(q):=integral_0^q L_H(rho)d rho
           =E integral_0^H log(1+q/A_h)dh
           <=C H log(1+q^alpha/H).                           (FCR2.2)

Here is a direct bound that also handles small q. By scaling, put
R=q/H^(1/alpha). Concavity of log and E A_1^-1<infinity reduce the
expression divided by H to

    integral_0^1 log(1+C R t^(-1/alpha))dt.

For R<=1 substitute t=(C R)^alpha u, extend the resulting u integral
to infinity, and use integrability of log(1+u^(-1/alpha)) at both ends.
This costs C R^alpha. For R>=1 use
log(1+C R t^-1/alpha)<=log(1+C R)+|log t|/alpha.
Both bounds imply (FCR2.2), adjusting structural constants.

## FCR3. A tail rearrangement bound

Suppose a positive measure mu and nonnegative size statistic Z satisfy

    mu{Z>z}<=A/z   for every z>0,

and 0<=e<=1 with integral e dmu=G<infinity. Layer cake yields

    integral e log(1+Z/H)dmu
       <=integral_0^infinity min(G,A/[H(e^t-1)])dt
       <=G [1+log(1+A/(H G))].                              (FCR3.1)

For G>0 split at t_*=log(1+A/(HG)). The first part is G t_*.
The remaining integral is (A/H)log(1+HG/A)<=G. The G=0 case is
immediate. Equality is not asserted, but the logarithmic order is sharp.
The function G -> G[1+log(1+A/(HG))] is increasing and concave.

For the clock measure, Z=q^alpha has exactly this tail with structural A.
For the stable velocity measure lambda_0 |w|^(-1-sigma)dw, Z=|w|^sigma
also has this tail. These are the two uses below.

## FCR4. Terminal-martingale color

Conditional Jensen gives at every s

    E|zeta_s^q-f_0|^2<=e(q)
       :=E|f(t,x,v+T_q(B_q))-f_0|^2<=1.

The exact original-kernel representation gives integral e(q)nu(dq)=G.
Consequently (FCR2.2) and (FCR3.1), with Z=q^alpha, prove

    I_H(zeta)<=C H G [1+log(1+C/(HG))].                       (FCR4.1)

The argument integrates all clock sizes, including arbitrarily large
jumps, rather than deleting their finite-rate tail.

## FCR5. Instantaneous color: the full receiving kernel

The map b -> P_rho T_q(b) is odd, increasing and has derivative in
[l,L]. Its value at B_s therefore has a density at w bounded by

    p_(q,s)(w)<=C s^(-1/2) exp(-c w^2/s).                     (FCR5.1)

This holds uniformly in q=s+rho. Tonelli and (FCR2.1) bound the receiving
kernel in I_H(F) by

    W_H(w)<=C integral_0^infinity s^(-1/2)e^(-c w^2/s)
               integral_0^infinity (s+rho)^(-1-alpha)
                          min(rho^(alpha-1),H/rho)d rho ds.

The exact useful estimate is

    W_H(w)<=C H |w|^(-1-sigma)
                         log(1+|w|^sigma/H),   w!=0.          (FCR5.2)

To verify it, first scale rho,s by H^(1/alpha), and w by H^(1/(2alpha));
both sides gain H^(-1/(2alpha)). It suffices to take H=1. The inner
rho integral J(s) obeys

    J(s)<=C/s,                              0<s<=1,
    J(s)<=C s^(-1-alpha)log(e+s),              s>=1.

The first bound follows by replacing the minimum with rho^(alpha-1)
and scaling rho=s u. For the second split rho into (0,1),(1,s),(s,infinity):
the three contributions are at most C s^(-1-alpha),
C s^(-1-alpha)log s, and C s^(-1-alpha), respectively.

For |w|<=1, the global bound J(s)<=C/s gives W_1(w)<=C/|w|,
which is bounded by the right side of (FCR5.2). For |w|>1, the part
s<=1 is exponentially small. In the remainder set z=w^2/s. It is
bounded by

    C |w|^(-1-2alpha) integral_0^(w^2)
          z^(alpha-1/2)e^(-c z)log(e+w^2/z)dz
       <=C |w|^(-1-2alpha)log(1+|w|^(2alpha)).

The last estimate follows by splitting z at 1; both z^(alpha-1/2)
and its product with |log z| are integrable there, and the exponential
controls infinity. This proves (FCR5.2).

Set e(w)=|f(t,x,v+w)-f_0|^2<=1. The actual stable lower bound yields
integral e(w)lambda_0 |w|^(-1-sigma)dw<=G. Apply (FCR3.1) with
Z=|w|^sigma and use monotonicity in G. Equation (FCR5.2) proves

    I_H(F)<=C H G [1+log(1+C/(HG))].                           (FCR5.3)

The elementary squared triangle inequality gives (FCR1.2).

## FCR6. Original physical occupation and near-extremal energy

Sample the prestate from ANY actual original stopped law, with stop
retaining triggering jumps, over physical horizon [0,T]. Let

    E=E_actual integral_0^tau Gamma_K(f)(physical age,Z_r)dr.

Apply FCR1 pointwise and then the clock compensator and Tonelli. Concavity
from FCR3, filling the stopped part with G=0, gives

    total all-q, 0<h<H color-replacement cost
        <=C H E [1+log(1+C T/(H E))].                         (FCR6.1)

Thus a near-extremal original energy budget E<=delta pays ALL current
sizes at cost C delta log(e/delta), for fixed H,T. This strengthens
SCB's C Q^alpha E statement without an artificial current cap. The
same-current-prior two-amplitude seminorm inequality SCB5 can use this
full-q payment wherever its stated leverage-weighted error is the one
being integrated. No comparison of different current locations follows.

## FCR7. The logarithm cannot generally be replaced by a constant

Even smooth bounded-source actual observables can require this loss.
Take the scalar additive unit stable kernel, with tail maps T_q(b)=b,
and choose a smooth even eta with 0<=eta<=1, eta=0 on [-1/4,1/4], and
eta=1 outside [-1,1]. Put f_R(v)=eta(v/R), R>=1. These are bounded
classical stationary kinetic observables with the globally bounded source
h_R=-L f_R, and stable scaling gives

    ||h_R||infinity+||Gamma(f_R)||infinity<=C R^-sigma.

At v=0, for every q in [R^2,2R^2], the terminal expectation
E f_R(B_q) is at least a fixed c>0. Hence at EVERY s in [0,q],

    E|zeta_s^q-f_R(0)|^2>=|E zeta_s^q|^2>=c^2.

The integrated leverage also has the lower bound

    B_H(q)>=c H log(1+q/H^(1/alpha)).                          (FCR7.1)

Indeed for h in [H/2,H], stable scaling supplies a fixed positive
probability that A_h<=C H^(1/alpha); restrict to this event in the
positive logarithm. Thus, for R^sigma/H sufficiently large,

    I_H(zeta;v=0)>=c H R^-sigma log(R^sigma/H).                 (FCR7.2)

Meanwhile Gamma(f_R)(0) is comparable to R^-sigma, since eta vanishes
near zero and equals one outside a fixed scaled interval. No uniform
linear bound I_H<=C H Gamma can therefore replace (FCR1.1).

This lower bound also persists on actual original physical occupation.
Start an additive stable velocity at zero, keep a fixed T>0, and use
f_R throughout. The elementary stable jump split and small-jump Doob
bound give

    P(sup_(r<=T)|V_r|>R/4)<=C T R^-sigma.

On the complementary event, f_R(V_r)=0. Gaussian terminal displacement
with q in [R^2,2R^2] still gives E f_R(V_r+B_q)>=c uniformly for
|V_r|<=R/4. Thus for all sufficiently large R,

    E_actual integral_0^T I_H(zeta;V_r)dr
                     >=c H T R^-sigma log(R^sigma/H),
    E_actual integral_0^T Gamma(f_R)(V_r)dr
                                      is comparable to T R^-sigma.

The upper energy bound follows by scaling, and the lower one follows
from the same event and jumps of magnitude at least 2R. The logarithmic
order is therefore necessary even for the stated actual smooth,
globally bounded-source subclass. This does not give an irregular
solution or a target counterexample; f_R becomes flatter as R grows.

## FCR8. Remaining obligations

FCR pays the error of replacing either legitimate current color by its
attached pre-jump solution color, integrated over ALL q and a finite
auxiliary h horizon. It does not bound coefficient/prior-color Hessian
covariance, identify priors at different noise positions, control the
copy-clock small-q omitted charge uniformly over varying priors, remove
actual exit entropy, or prove same-time spatial overlap. Those remain
explicit in FCE and the repository target is unresolved.
