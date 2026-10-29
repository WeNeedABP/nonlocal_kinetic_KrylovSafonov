# Original-law coefficient contrast must pay a divergent finite-alpha clock

Date: 2026-10-29. Author: `/root/binary_current`.

**Status:** written auxiliary theorem, author reconstructed; independent
review requested. The exact unrestricted target is unresolved.

This refines SAC/NAD in two ways. It retains the branchwise coefficient
contrast at every receiving mark instead of replacing it by the ellipticity
contrast, and it proves a quantitative necessary budget directly on the
ORIGINAL finite-alpha sharp-profile martingale law. No finite testing
channel is removed, no physical law is replaced, and no exchange of the
alpha and observation-scale limits is used.

## OCC1. The original sharp family and its observation

Put sigma=2s in (0,2), p=1+sigma, and
0<beta<min(1,sigma). Let alpha tend to zero along a sharp failure
family to which MRP applies on one fixed positive interval [0,T].
Retain its original immutable initial tag I, with both probabilities
at least p_*>0, and its ORIGINAL predictable jump multiplier

    lambda <= k_t(w) <= Lambda,       k_t(-w)=k_t(w).

MRP realizes the original unclipped profile as a true square-integrable
martingale. Its globally clipped field b_alpha is used below solely as
a static classifier. The paid conclusions of that realization are

    0<=b_alpha<=1,
    |b_alpha(t,x,v)-b_alpha(t,y,v)|
          <=exp(C1 alpha)|x-y|^(alpha/p),
    sup_(t<=T) E|b_alpha(t,Z_t)-I| <=C0 alpha,
    E integral_0^T integral
       |b_alpha(t,X_t,V_t+w)-b_alpha(t,Z_t)|^2
                         k_t(w)nu(dw)dt <=C0 alpha,
    E sup_(t<=T)|Z_t|^beta <=C0.                    (OCC1.1)

Here nu(dw)=|w|^(-d-sigma)dw. If MRP is written with X'=-V,
reflect X once so that X'=V; none of (OCC1.1) changes. The exact
unclipped martingale, its two-anchor construction and its full bracket
estimate are inherited from MRP. We do not assert that the clipped
field has zero source or that its continuous martingale part vanishes.

Use SFC's standard UNREVEALED future copy with intensity
0<A<=lambda/2, independent of the actual law. At physical t and
auxiliary h>0 let

    O_h=Z_t+Y_h,
    p_h(t,o)=density of O_h,
    b_h(t,o)=E[I|O_h=o],       v_h=b_h(1-b_h),
    D(t,h)=integral p_h v_h,   A2(t,h)=integral p_h v_h^2.

The notation b_h refers to the posterior of the immutable tag, not
to a smoothing of the clipped field b_alpha. Let

    a_h(t,o,w)=E[k_t(w)-A|O_h=o],
    delta k_h(t,o,w)=E[k_t(w)|O_h=o,I=1]
                         -E[k_t(w)|O_h=o,I=0].       (OCC1.2)

Both tag posterior probabilities are positive because the copy density
is positive. Thus these conditional means can be chosen measurably.
They retain the actual past dependence of k. In particular
a_h>=lambda/2 and |delta k_h|<=Lambda-lambda.

## OCC2. A mark-resolved positive-current estimate

Let rho=h^(1/sigma). The posterior score calculation SAC2 supplies a
structural C_s>=1 such that, for |w|<=rho,

    |b_h(o+w)+b_h(o-w)-2b_h(o)|
                    <=C_s v_h(o)|w|^2/rho^2.         (OCC2.1)

All observation shifts here and below are vertical. Define the
nonnegative, mark-resolved quantity

    Q_h(o,w)=min(C_s |delta k_h(o,w)| |w|^2/rho^2,
                         |delta k_h(o,w)|^2/a_h(o,w)),
                                                |w|<=rho;
    Q_h(o,w)=|delta k_h(o,w)|^2/a_h(o,w),
                                                |w|>rho,

    Gamma_h(t,o)=h integral Q_h(t,o,w)nu(dw),
    N(t,h)=D(t,h)^(-1) integral p_h v_h^2 Gamma_h.    (OCC2.2)

Then the full signed passive current of the original residual k-A obeys

    T_res(t,h) <= h^(-1) integral p_h v_h^2 Gamma_h
                         =D(t,h)N(t,h)/h.            (OCC2.3)

Moreover Gamma_h<=C and 0<=N<=C A2/D<=C/4, with structural
constants independent of alpha, the prior, and the actual control.

Proof. In the symmetric receiving-mark integral the exact integrand is

    j=c delta_w^2 b_h
        -(a_h/2)[(b_h(o+w)-b_h(o))^2
                             +(b_h(o-w)-b_h(o))^2],
    c=v_h delta k_h.                                 (OCC2.4)

For small marks (OCC2.1) gives
j<=C_s v_h^2 |delta k_h||w|^2/rho^2. For every mark,
apply 2c d-a_h d^2<=c^2/a_h separately to both signs of w;
their average gives j<=v_h^2 |delta k_h|^2/a_h.
Taking the smaller upper bound proves (OCC2.3). The scale change
w=rho z shows Gamma_h is uniformly bounded: use the quadratic
bound near zero and the finite stable mass outside the unit ball.
The centered infinite-activity integral itself is finite by SAC3,
so the estimate does not conceal a divergent signed difference.

For reference, if omega_h(t,o)=esssup_w |delta k_h(t,o,w)| and
0<omega_h<=lambda/2, radial integration at the crossover
|w|/rho=sqrt(omega_h/[C_s(lambda/2)]) yields the sharper bound

    Gamma_h(t,o)
       <=C (lambda/2)^(sigma/2-1)
                               omega_h^(2-sigma/2).   (OCC2.5)

Indeed the two integrals are constant multiples of
omega integral_0^r0 r^(1-sigma)dr and
(omega^2/(lambda/2))integral_r0^infinity r^(-1-sigma)dr.
The case omega_h=0 has zero current. This gain is conditional on
small between-tag contrast; it does not assume that such smallness
holds for an unrestricted measurable coefficient.

## OCC3. An explicit tiny-scale tag classifier on the original law

Define one absolute-velocity receiver mean

    m_alpha(t,x)=|B1|^(-1) integral_B1 b_alpha(t,x,a)da.

For every R>=1,

    E integral_0^T 1_{|V_t|<=R}
                   |m_alpha(t,X_t)-I|^2dt
               <=C(1+R)^(d+sigma)alpha.              (OCC3.1)

To prove this, Jensen bounds the square by the receiver average of
|b_alpha(t,X_t,a)-I|^2. Split that difference through the departure
value b_alpha(t,Z_t). The departure contribution is O(alpha), because
|b_alpha-I|^2<=|b_alpha-I|. On |V_t|<=R and a in B1,

    k_t(a-V_t)|a-V_t|^(-d-sigma)
                      >=lambda(1+R)^(-d-sigma).

Thus the receiving contribution is at most C(1+R)^(d+sigma)
times the ORIGINAL jump-energy integral in (OCC1.1). This is the
whole argument: no change of law or compensator has occurred.

The field m_alpha has the same spatial modulus as b_alpha. Fix the
margin epsilon=1/8 and form its level sets m_alpha<=epsilon and
m_alpha>=1-epsilon. Their separation is at least

    delta_alpha=exp(-p C1)(3/4)^(p/alpha).           (OCC3.2)

Use the nearest-level-set classifier, with a constant rule if one
set is empty. Its error on a noisy spatial observation is bounded
by the probability that |m_alpha(t,X_t)-I|>epsilon, plus the
probability that the spatial noise exceeds delta_alpha/3.

For SFC's independent copy,

    E|Y_h^x|^beta <=C h^[beta(1+1/sigma)].

Choose once

    L=sigma[1+log(4/3)],       h_alpha=exp(-L/alpha). (OCC3.3)

Markov's inequality and (OCC3.2) then give a noise error at most
C exp[-beta(1+sigma)/alpha]. Combining (OCC3.1) with the actual
velocity tail from (OCC1.1) and optimizing
R=alpha^(-1/(d+sigma+beta)) gives

    integral_0^T D(t,h_alpha)dt <=C alpha^theta,
    theta=beta/(d+sigma+beta)>0.                    (OCC3.4)

The posterior risk given the full phase observation is no larger
than the risk of this classifier using only its spatial component.
Correlation between the copy's spatial and velocity components is
therefore harmless. The error estimate is for I, not for a replacement
label or merely for m_alpha. It also holds for 0<h<=h_alpha.

The receiver estimate is quadratic rather than LSP's stronger linear
estimate after removing a testing channel. At the explicit scale
h_alpha the quadratic bound is sufficient, and it has the advantage
of applying to the original MRP law itself.

## OCC4. Finite-alpha divergent coefficient-reveal budget

Fix 0<H<a<b<=T, J=[a,b], independently of alpha. The original
phase moment and tag masses imply the uniform overlap lower bound

    D(t,H)>=c_H>0,           0<=t<=T.              (OCC4.1)

For completeness, take one compact latent ball carrying at least
half of each tag mass at all times. Positivity of the same copy
density gives a uniform lower bound on each convolved tagged density
on one fixed observation ball; the total density is bounded by
the copy's supremum norm. Integrate p0 p1/(p0+p1) over that ball.

Because I is immutable, the exact SFC identity has no live-color
cross term and no clipped-field source:

    (partial_t-partial_h)D=-T_res.                 (OCC4.2)

On almost every physical-age diagonal z(h)=D(t0-h,h),
(OCC2.3) consequently gives z'/z<=N(t0-h,h)/h. The same
positive-h continuity and absolute-continuity argument as NAD2
justifies integrating this identity. For small alpha with h_alpha<H,

    log[D(t0-H,H)/D(t0-h_alpha,h_alpha)]
                <=integral_(h_alpha)^H N(t0-h,h)dh/h.

Integrate over J. Jensen's inequality, (OCC4.1), and (OCC3.4)
prove the quantitative necessary condition

    integral_J integral_(h_alpha)^H
                    N(t0-h,h)dh/h dt0
           >=theta |J| log(1/alpha)-C_J.          (OCC4.3)

In particular, since Gamma_h<=C,

    integral_J integral_(h_alpha)^H
            [A2(t0-h,h)/D(t0-h,h)]dh/h dt0
                     >=c_J log(1/alpha)-C_J.      (OCC4.4)

Every term here belongs to the same original physical law P_alpha.
Both endpoints are explicit, and all receiving marks are integrated.
There is no assertion that h_alpha can be held fixed while alpha
tends to zero, nor any replacement of a signed current by a one-color
budget. The classifier is the only use of the clipped profile; its
actual source is not dropped from an evolution identity.

## OCC5. What this does and does not settle

The result provides a necessary dynamical concentration property of
any original sharp two-anchor failure family. Its posterior coefficient
contrast, sampled with the normalized uncertainty weight p_h v_h/D,
must supply the divergent budget (OCC4.3), all the way down to the
specified exponential scale. A family-uniform bound on this budget,
or even o(log(1/alpha)), would contradict the failure family.

No such upper bound has been proved under the exact target's merely
measurable coefficients. The unconditional risk may be small while
its uncertainty-weighted distribution concentrates near balanced
posteriors; a coefficient can still differ strongly between the two
tags there. Hence raw Dini risk, or pointwise convergence of conditional
coefficient expectations under the unweighted original law, cannot
be substituted for the required normalized estimate.

Equation (OCC4.3) is more informative than an arbitrary frozen-prior
obstruction because it is forced by the original profile's exact
martingale realization and a fixed positive physical interval. It is
still a necessary/conditional criterion, not communication and not
a complete resolution of the unrestricted Holder target.

## Exact dependencies

- `../../sharp_profile_relaxed_martingale_realization_20261027a.md`,
  blob `24bf43568433987c8b6f000bae1ca60d227d8b25`, MRP1, MRP3,
  MRP5--7: original unclipped martingale, clipped classifier bounds,
  jump energy, moments and tag retention.
- `../../standard_unrevealed_future_copy_balance_20261027a.md`,
  blob `e408d5a447d86aa2e26fb8b807dcd2c12fbe1967`, SFC1--3:
  same positive reference kernel, scores and exact actual current.
- `binary_squared_ambiguity_current.md`, blob
  `ec8c7d7969fa34837f96dcd64cad3fe875173d6e`, SAC2--3:
  ambiguity-retaining Hessian and centered full-current passage.
- `binary_actual_diagonal_ambiguity_divergence.md`, blob
  `c7c5f2c1dcb6b3c06000d23d3b17043c039e50ac`, NAD2 and NAD6:
  positive-h diagonal representative and compact-prior overlap.

OCC3 is proved above directly on P_alpha; it does not import LSP's
modified-law classifier conclusion. No new external theorem is used.
