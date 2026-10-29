# Dini uncertainty and full posterior information do not gain a power of scale

Date: 2026-10-28. Author: `/root/audit_row`.
Status: complete analytic countertest; independent audit requested.
This uses one fixed prior and the SAME triangular convolution as BDC/BSD.
It is not an actual kinetic-law construction and is not a target counterexample.

## NPI1. Statement and precise scope

Fix d=1 and sigma in (0,2), and let S_h, B_h, M_h be SE's triangular
smoother and generators, with any fixed positive coefficient c. There
is one finite probability law of (X,V,I), with binary I determined by X,
compact spatial support and ordinary spatial L1 densities (no atoms),
and a smooth positive Cauchy velocity density
independent of (X,I), such that, writing

    p_h=S_h(mu_0+mu_1), q_h=S_h mu_1, b_h=q_h/p_h,
    D(h)=integral p_h b_h(1-b_h),
    H(h)=integral p_h[-b_h log b_h-(1-b_h)log(1-b_h)],

the following all hold:

    integral_0^1 D(h) dh/h < infinity;                     (NPI1.1)

    integral_0^1 [J_A0(h)+J_(M_h-B_h)(h)] dh < infinity;    (NPI1.2)

    integral_0^1 h^(-gamma) J_(M_h-B_h)(h) dh = infinity
                                      for EVERY gamma>0. (NPI1.3)

Here

    J_J(h)=integral p_h(z)
       KL(Bern(b_h(z)) || Bern(b_h(z+ell))) dz nu_J(dell)

is the ordinary, untilted posterior information energy. The multiplier
in J_A0 may be replaced by any bounded positive multiplier without
altering (NPI1.2). Both unweighted microscopic energy tails vanish.

The spatial tagged measures satisfy the stronger uniform logarithmic
cost bound for EVERY opposite-tag subcoupling. Thus the Dini input is
exactly of the LDB type. The total law has a finite beta moment for
every beta<min(1,sigma), as well as a logarithmic moment.

This disproves a purely analytic interpolation from the proved Dini
and unweighted full-information budgets to ANY additional negative
power of h, even within the exact triangular posterior family.
The velocity prior is not compactly supported. No physical-time kinetic
equation, actual stopping identity, full tagged support, or all-time
spatial label is asserted. Those additional dynamical hypotheses
could still exclude this countertest.

## NPI2. One sparse spatial prior

Put beta=1+1/sigma. For integers n>=2 set

    h_n=exp(-n^2), delta_n=h_n^beta,
    x_n=2^(-n), m_n=C_* n^(-6),

where C_* is chosen so that sum_(n>=2) m_n=1/2. Let beta_n be the
uniform probability density on [-delta_n/200,delta_n/200], whose TOTAL
support width is delta_n/100, and set

    mu_0^x(dx)=sum_n m_n beta_n(x-x_n)dx,
    mu_1^x(dx)=sum_n m_n beta_n(x-x_n-delta_n)dx.

All supporting intervals are disjoint. Since beta>3/2 and n>=2,
delta_n<2^(-n-3). Every point in the n-th tag-zero interval is at
distance at least (99/100)delta_n from the entire opposite support.
The same assertion holds with the two tags interchanged. The only
support accumulation point is zero, which is farther away.

Every subcoupling gamma therefore satisfies

    integral log_+(1/|x-y|) dgamma
       <=sum_n m_n log(100/(99 delta_n))
       =beta sum_n m_n n^2+(1/2)log(100/99)<infinity.       (NPI2.1)

If these measures are constant in a unit physical-time interval,
the same calculation gives the all-same-time-subcouplings bound.
This is only a static device for applying LDB, not a kinetic law.

Independently of this spatial variable and the tag, choose V with density

    rho(v)=1/[pi(1+v^2)].

Thus mu_i=mu_i^x tensor rho(v)dv. Its tag is a Borel function of X
on the support. The triangular spatial noise is exactly isotropic
sigma-stable at scale a_* h^beta; LDB and the logarithmic-noise
extension give (NPI1.1) for spatial-only observations, and additional
velocity information decreases the variance. No Shannon Dini claim
is needed.

## NPI3. Slow uncertainty along an explicit sequence

Let alpha_* be the overlap between g_1 and its translate by (1,0):

    alpha_*=integral min(g_1(z),g_1(z-(1,0))) dz >0.

Strict positivity and continuity of the reference density imply this
positive overlap. Exact kinetic scaling shows that the overlap of g_h
with its translate by (h^beta,0) is alpha_*. Convolution with the
common velocity probability rho cannot decrease overlap, by concavity
of the pointwise minimum.

At h=h_n, retain just the n-th interval pair inside the two tagged
smoothed measures. Nonnegativity and min(sum a_n,sum b_n)>=sum min(a_n,b_n)
give Bayes overlap at least m_n alpha_*: convolution with their common
beta_n, as well as with rho, cannot decrease that overlap. Since posterior variance is
at least half the Bayes overlap, and binary entropy is at least twice
posterior variance,

    H(h_n)>=m_n alpha_* .                                (NPI3.1)

On the other hand H(h)->0 as h decreases to zero by approximate
identity and phase measurability of the tag. The conclusion is
therefore slow convergence, not a nonzero limiting uncertainty.

## NPI4. Vertical likelihood ratios stay uniformly controlled

Write q_(i,h)=S_h mu_i. Applying a vertical shift u in the convolution
can be transferred to rho. Its elementary bounds are

    |(log rho)'|<=1,
    [2(1+u^2)]^(-1)<=rho(v+u)/rho(v)<=2(1+u^2).

Positive integration preserves these ratio bounds for each q_(i,h),
uniformly in h,x,v and the spatial prior. Consequently the posterior
log-odds difference Delta between b_h(z) and b_h(z+(0,u)) satisfies

    |Delta|<=2|u|,                         |u|<=1,
    |Delta|<=C log(2+|u|),                |u|>1.           (NPI4.1)

The two tagged smoothed densities are positive, so the odds are
well-defined. For Bernoulli parameters with log-odds difference Delta,

    KL(P||Q)<=min(Delta^2/8, |Delta|).

The quadratic bound is Taylor's theorem for log(1+exp(eta)), whose
second derivative is at most 1/4; the linear bound follows directly
from the two likelihood ratios. Define

    psi(u)=u^2 for |u|<=1, and log(2+|u|) otherwise.

It follows that the vertical posterior KL is at most C psi(u),
uniformly in every base and h. Since

    integral psi(w)|w|^(-1-sigma)dw < infinity,

and p_h has mass one,

    J_A0(h)<=C,  0<h<=1.                                (NPI4.2)

This is a full-information estimate, not a quadratic/Pinsker substitute.

## NPI5. A controlled relative-entropy triangle

For strictly positive probability vectors P,R,Q, put f_i=log(R_i/Q_i).
The elementary variational/log-sum inequality gives

    sum_i P_i f_i <= KL(P||R)+log(sum_i R_i exp(f_i)).

Hence

    KL(P||Q)<=2KL(P||R)+log(sum_i R_i^2/Q_i).            (NPI5.1)

For Bernoulli R,Q with log-odds difference Delta, direct algebra gives

    chi_square(R||Q)
       =r(1-r)(exp(Delta)-1)^2/exp(Delta)
       <=sinh^2(Delta/2).

Therefore

    log(sum_i R_i^2/Q_i)
       <=2log cosh(Delta/2)<=C min(Delta^2,|Delta|).

If R and Q are posteriors at vertically separated observations by u,
(NPI4.1) bounds this remainder by C psi(u). This bound is independent
of the departure posterior P. The inequality is not an unrestricted
triangle inequality for relative entropy: its error is explicitly paid
by the vertical likelihood-ratio control.

## NPI6. The two auxiliary energies compare up to a bounded error

Write L_r w=(-rw,w), and J_Ar for its posterior energy at fixed h.
For any 0<=r<=h and h/4<=s<=h/2, put u=(r/s)w. Then

    L_r w=L_s u+(0,w-u),  r/s<=4.

Apply (NPI5.1) with posteriors at z, z+L_s u, and z+L_r w.
The last displacement is vertical, of magnitude at most 3|w|.
Stable change of variables gives

    J_Ar(h)<=2(r/s)^sigma J_As(h)+C
            <=C J_As(h)+C.                            (NPI6.1)

The error is finite because integral psi(3w)nu(dw)<infinity.
At r=0 the first displacement is zero and the same inequality follows
directly from (NPI4.2), without a singular change of variables.

Average s over [h/4,h/2]. On this interval both B_h's weight
c s/h^2 and (M_h-B_h)'s weight (c/h)(1-s/h) are bounded below by
a fixed positive multiple of 1/h. Their total weights over [0,h]
are both c/2. Integrating (NPI6.1) against either weight yields

    J_Bh(h)<=C J_(M_h-B_h)(h)+C,
    J_(M_h-B_h)(h)<=C J_Bh(h)+C.                      (NPI6.2)

All constants depend only on c,sigma and the chosen velocity density,
not on h or the sparse spatial scales.

## NPI7. Exact auxiliary entropy identity and failure of every power gain

The common triangular auxiliary evolution satisfies the exact integrated
identity, for 0<a<b<=1,

    H(b)-H(a)=integral_a^b J_Bh(h)dh,                 (NPI7.1)

and consequently H'(h)=J_Bh(h) for almost every h>0. This is the
ordinary binary perspective dissipation identity of SE/BSD, with no
physical equation or coefficient posterior involved. Here is a bounded
regularization justification suggested by the independent reviewer.
Use the convex function

    Phi_epsilon(u)=(u+epsilon)log(u+epsilon)
                    +(1-u+epsilon)log(1-u+epsilon).

Its perspective derivatives on 0<=q<=p are bounded for each epsilon>0.
On a<=h<=b, SE's derivative-L1 facts make p_h,q_h L1-absolutely
continuous with their L1 generators. Truncate jumps away from zero,
apply the bounded perspective chain rule, and remove the jump cutoff.
This gives the exact integrated identity with the nonnegative Bregman
divergence of Phi_epsilon replacing Bernoulli KL. As epsilon decreases
to zero, Phi_epsilon''(u)=1/(u+epsilon)+1/(1-u+epsilon) increases;
the integral remainder formula therefore shows that its Bregman
divergence increases to Bernoulli KL, including endpoint limits.
Uniform convergence of Phi_epsilon on [0,1] gives endpoint convergence,
and monotone convergence gives (NPI7.1). No inverse-density bound or
unproved logarithmic differentiation is needed.

Since H(0+)=0 and H(1)<=log2,

    integral_0^1 J_Bh(h)dh=H(1)<=log2.                (NPI7.2)

Together with (NPI4.2) and (NPI6.2), this proves (NPI1.2).

Suppose now that the weighted integral in (NPI1.3) were finite for
some gamma>0. Set gamma_0=min(gamma,1/2). It is finite also with
gamma_0. Integrating the first inequality in (NPI6.2) from zero to h,

    H(h)<=C integral_0^h J_(M_s-B_s)(s)ds+Ch
         <=C h^gamma_0
             integral_0^h s^(-gamma_0)J_(M_s-B_s)(s)ds+Ch
         =o(h^gamma_0).

Here h=o(h^gamma_0) because gamma_0<1, and the weighted integral's
microscopic tail tends to zero. But (NPI3.1) gives

    H(h_n)/h_n^gamma_0
       >=C n^(-6) exp(gamma_0 n^2) ->infinity,

a contradiction. This proves (NPI1.3) for every positive gamma.

## NPI8. What this leaves open

All quantities above come from one fixed prior and one exact triangular
posterior family, not arbitrary unrelated scalar functions of h. Full
vertical KL, the oblique M_h-B_h energy, Dini variance, finite moments,
and vanishing unweighted microscopic tails all coexist with failure of
every additional negative-power weighted energy integral.

The construction deliberately does not satisfy a physical-time stable
kinetic equation. Its static prior is only used to test an analytic
interpolation between posterior estimates. Its velocity support is
unbounded. It therefore does not rule out a new conclusion that
essentially uses the actual kinetic equation, the compact alive support,
the full sharp-failure package, or a distinct crossing-time mechanism.
In particular it is not a counterexample to BDC, BSD, BRC, or the
authoritative Holder problem. It identifies the exact extra obligation:
a power-weight gain cannot be obtained from their displayed scale
budgets plus triangular observation structure alone.

Dependencies: SE triangular scaling and auxiliary perspective identity;
LDB/LDN for the Dini implication; the elementary Bernoulli calculations
in NPI4--NPI5 are proved here.
