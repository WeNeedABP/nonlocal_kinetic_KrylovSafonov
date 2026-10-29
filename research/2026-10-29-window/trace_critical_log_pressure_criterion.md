# A critical logarithmic pressure budget gives the actual rank trace

Date: 2026-10-29. Author: /root/receiver_trace.
Status: written auxiliary proof; independent audit requested. The budget below is
not established from unrestricted stable ellipticity. No resolution of the exact
Holder target is asserted.

## TLP1. Actual-law interface and the improved sufficient estimate

Use the one-dimensional bounded-jump actual kinetic law of IPR/RDM, with
compact initial phase support. Write X'=V; V is a square-integrable
martingale with predictable quadratic jump-production a_2 satisfying
0<c<=a_2<=C. Initial tags may be retained. On a compact time interval
J=[t_0,t_1], let p_s,j_s,P_s,Q_s denote Gaussian spatial convolutions
of the unweighted moments of degrees zero through three. Define

    u_s=j_s/p_s,       theta_s=P_s/p_s-u_s^2,
    r_s=p_s^2/theta_s, C3_s=Q_s-3u_s P_s+2u_s^3 p_s.

All formulas below are first used where p_s,theta_s>0; the Gaussian
and the positive-time full velocity support in the saved actual-law
interface ensure this. Alternatively one can localize away from zero.

The already established pair-curvature estimate gives

    A_s=integral_J integral p_s^2 theta_s dx dt <= A < infinity. (TLP1.1)

It suffices to prove the much more critical logarithmic estimate

    D_s=integral_J integral_{r_s>=2}
           p_s^2 theta_s^(-3/2) log(e+r_s) dx dt <= D.          (TLP1.2)

Indeed, for the ACTUAL smoothed rank derivative

    q_r(t)=p_r(t,X_t)V_t-j_r(t,X_t),

the conclusion is

    sup_{0<r<r_0} E integral_J
       |q_r| [log(e+|q_r|)]^(1/5) dt < infinity.               (TLP1.3)

The constant depends only on |J|,A,D and fixed numerical constants.
Thus the family is uniformly integrable on the actual product space
P(domega) dt. This is the conditional/product-space trace needed by
the saved CPT/RTB passage, rather than only a bound on an averaged Rice
density.

The old IPR dissipation integral p_s^3/theta_s^2 implies (TLP1.2),
since on r_s>=2 their integrand ratio is

    [p_s^2 theta_s^(-3/2) log(e+r_s)] /
       [p_s^3 theta_s^(-2)] = log(e+r_s)/sqrt(r_s) <= C.

The new criterion uses no control in r_s<2 and gains only a logarithm
above the critical inverse pressure. This comparison concerns the
dissipation premises, not an asserted ordering of the corresponding
third-moment flux assumptions.

## TLP2. A deterministic weighted interpolation

Suppress the smoothing and time indices. Put

    B=p^2 sqrt(theta),       a=p sqrt(theta)=sqrt(r) theta,
    E=p^2 theta^(-3/2) log(e+r) 1_{r>=2},
    kappa=1/5.

On r>=2, the exact factorization is

    B [log(e+r)]^kappa
        = (p^2 theta)^(4/5) E^(1/5).                         (TLP2.1)

Holder's inequality on time and space therefore bounds its integral
by A^(4/5) D^(1/5). Also

    log(e+a) <= C + log(e+r) + log(e+theta),

and 0<kappa<1 permits subadditivity up to a numerical constant.
For theta>=1,

    B [log(e+theta)]^kappa
      =p^2 theta * theta^(-1/2)[log(e+theta)]^kappa
      <= C p^2 theta.                                        (TLP2.2)

For theta<1, the same logarithmic factor is bounded and is paid
by (TLP2.1) on r>=2. On r<2,theta>=1, one has
a<=sqrt(2)theta, so the same bound (TLP2.2) applies with
log(e+a) in place of log(e+theta). On r<2,theta<1,

    a<=sqrt(2),       B=p a<=sqrt(2)p.

Because integral p(t,x)dx=1, these cases prove

    integral_J integral B [log(e+a)]^kappa dx dt
       <= C[|J|+A+A^(4/5)D^(1/5)].                            (TLP2.3)

This estimate also controls integral B because the logarithm is at
least one. No bound on conditional kurtosis or on a conditional
velocity density was used.

## TLP3. Conditional fluctuation and the actual evaluation point

Let Y=X+G_s, with independent centered Gaussian G_s of variance
s^2. The law of Y has density p_s. At a fixed Y=y, put

    Z=p_s(y)(V-u_s(y)),       a_s(y)=p_s(y)sqrt(theta_s(y)).

The normalized random variable T=|Z|/a_s(y) has conditional second
moment one (the zero-variance case contributes zero). The elementary
inequality

    log(e+a t) <= log(e+a)+log(e+t),       a,t>=0,

gives, uniformly in the conditional distribution,

    E[|Z| log(e+|Z|)^kappa | Y=y]
      <= C a_s(y) log(e+a_s(y))^kappa.                        (TLP3.1)

To verify the last step explicitly, E T<=1 and
t log(e+t)^kappa<=C(1+t^2) for all t>=0. Thus the conditional
expectation of the second logarithmic term is bounded independently
of the distribution of T. Integrating (TLP3.1) against p_s(y)dy dt
and using (TLP2.3) bounds the full triple-law Orlicz moment.

For r=sqrt(2)s, Gaussian convolution gives exactly

    q_r(t,X_t,V_t)
      =E_G[p_s(t,X_t+G_s)V_t-j_s(t,X_t+G_s) | X_t,V_t].        (TLP3.2)

The function Psi(z)=|z| log(e+|z|)^kappa is convex. For z>0,
direct differentiation yields

    Psi''(z)=kappa [log(e+z)]^(kappa-2)/(e+z)^2
       * [(2e+z)log(e+z)+(kappa-1)z] >=0,

because log(e+z)>=1 and kappa>0. Evenness and the one-sided
derivatives at zero give convexity on the real line. Conditional
Jensen applied to (TLP3.2) now proves (TLP1.3).

This is the essential interface: the first path is evaluated at its
actual position, and the additional Gaussian is introduced only
inside an exact conditional expectation. It is not legitimate simply
to replace the actual first-path measure by p_s dx without this step.

## TLP4. Exact compression-free entropy with the logarithmic production

Let chi be a fixed smooth nondecreasing function on [0,infinity),
equal to zero on [0,1] and one on [2,infinity), with 0<=chi<=1.
Define the nonnegative increasing function

    Phi(r)=integral_0^r chi(z) z^(-1/2) log(e+z) dz,

where the integrand is zero near zero. Set

    H=p Phi(r),          r=p^2/theta,
    b=(r/theta)Phi'(r).

For large r, Phi(r) is comparable to sqrt(r)log(e+r).
The actual moment equations are

    p_t+j_x=0,  j_t+P_x=0,  P_t+Q_x=a_s,
    c p<=a_s<=C p.

They give the exact material identities

    D_t p=-p u_x,
    D_t theta=a_s/p-2theta u_x-(C3)_x/p,
    D_t r=(r/(p theta))[(C3)_x-a_s].

The mean-compression terms therefore cancel for EVERY Phi:

    partial_t H+partial_x(uH)=b[(C3)_x-a_s].                  (TLP4.1)

Where justified by finite integrals or a spatial cutoff passage,

    d/dt integral H + integral b a_s
          = -integral b_x C3.                               (TLP4.2)

On r>=2, Phi'(r)=r^(-1/2)log(e+r), hence

    b a_s >= c p^2 theta^(-3/2)log(e+r).                      (TLP4.3)

Consequently a sufficient concrete entropy/flux premise for (TLP1.2)
is

    sup_s { integral H_s(t_0,x)dx
             + integral_J [-integral (b_s)_x C3_s dx]_+ dt }
         < infinity,                                       (TLP4.4)

together with a legitimate boundary passage for (TLP4.2). The
nonnegative terminal entropy can be discarded. This uses the actual
quadratic stable production, and no hypothetical replacement law.

## TLP5. Scope, unresolved obligation, and next test

The source budget (TLP1.2), or the stronger sufficient entropy/flux
budget (TLP4.4), is NOT derived here from the original kernel bounds.
The initial entropy at a positive restart and the third centered
moment flux still require proof. The logarithmic gain is essential
to the argument: retaining only integral p^2 theta^(-3/2) gives an
L1 rank-derivative bound and need not give uniform integrability.

This note narrows the actual source estimate that would close the
one-dimensional conditional rank trace. It does not assert that
positive quadratic production alone pays the third-moment flux.
The immediate next test is the sign/positive part of the flux in
(TLP4.4) for the exact two-tag LSP failure family, with the original
actual coefficient and all path limits retained.

Dependencies inspected for this argument:

- research/2026-10-28-window/inverse_pressure_rank_trace_criterion.md
  (Git blob 1bef2bc4c52807268a3714e3459bfad669186ad8).
- research/2026-10-28-window/label_rigidity_rank_derivative_martingale_identity.md
  (44de08565167a9b9ad3ebf804bc8cf0089fb15b7).
- research/2026-10-28-window/pair_crossing_rank_trace_budget.md
  (4496347fca0cc83cc55134fe1ed5e38ebd7a7ae0).

The further trace-to-label consequence is the separately stated
CPT/RTB interface in label_rigidity_rank_trace_bridge.md
(fe7c3353ff0e29d41a612aa72d75c77709972f00). This note's new proof is
the actual-product-space estimate and its exact entropy identity.

