# Intermediate Gaussian focusing evades a single-scale conditional-spread alternative

Date: 2026-11-19. Author: `/root/regularisation_challenge`.

Status: exact smooth-prior diagnostic and asymptotic obstruction to one
pointwise entropy-rectangle closure; independent audit requested. It is
not a counterexample to the target Hölder theorem or to an estimate using
physical-time integration, changing kinetic observations, or additional
multiscale information.

The parent asked whether conditional spread pays spatial production
outside the thin-fiber regime. The following Gaussian family shows why
an intermediate focusing width must be accounted for. At one auxiliary
scale it has little mass in every declared thin tube and a vanishing
sharp perspective, but produces positive spatial compression of order
1/h while its bounded conditional entropy sees only o(1/h).

## 1. A smooth original prior with bounded velocity variance

Fix `d>=1`, `0<sigma<2`, `p=2/sigma`, `0<b=1-sigma/2<1`, and m>0.
Let h decrease to zero and choose

    0<gamma<min{p/2, 1/(2d+sigma), p/(2d+2)},
    epsilon=h^(p/2)/sqrt(2),       tau=h^gamma.

Let X and Y be independent centered d-dimensional Gaussians with
covariances `h^2 I` and `tau^2 I`, and define the ORIGINAL velocity by

    V=Y-X/(2h).                                             (G1)

Denote the joint law of (X,V) by mu^[h]. It is a smooth positive probability
with covariance

    [[h^2 I,-h I/2],[-h I/2,(1/4+tau^2)I]].                 (G2)

Its velocity second moment is `d(1/4+tau^2)`, uniformly bounded. No
singular-prior or absent-moment issue is involved in this diagnostic.
The family depends on the scale being tested. Every auxiliary derivative
below is taken by HOLDING that chosen prior fixed while varying the
auxiliary parameter through h; no derivative of mu^[h] is inserted.

Add the standard Q_p(h) Gaussian and the fixed Bessel observation J.
In coordinates `y=v+x/(2h)`, direct covariance algebra gives

    A=h^2+2h^(p+2),        delta^2=tau^2+epsilon^2,
    f_h(x,v)=G_(A I)(x) phi_delta(y),
    g_h(x,v)=G_(A I)(x) k_delta(y),
    phi_delta=G_(delta^2 I),        k_delta=J phi_delta.     (G3)

Write rho_h=G_(A I). The conditional density is k_delta translated
by `-x/(2h)`. In particular epsilon/delta tends to zero while delta
itself tends to zero.

## 2. It is far from every fixed thin tube, and its sharp power vanishes

For every fixed L<infinity and every center u0,

    mu^[h]{|V+X/(2h)-u0|<=L epsilon}
       <=C_d L^d(epsilon/tau)^d ->0.                      (G4)

Thus neither the pure thin-tube theorem nor its small-contamination
extension applies at this scale. Almost all the mass lies outside
every fixed-width L epsilon tube, despite the absolute width tau of
the diagonal coordinate tending to zero.

Fix `q=1+a` with `0<a<=1`, and use the SHARP normalization

    F_h(mu)=M(epsilon)^a integral f_h^(1+a)g_h^(-a),
    M(r)=integral_(|w|<=r)Psi_m(w)dw.

The x density cancels from the perspective. The audited all-dimensional
Gaussian/Bessel comparison yields

    F_h(mu^[h]) is comparable to [M(epsilon)/M(delta)]^a.  (G5)

The small-ball exponent is `min(2b,d)>0`, with the logarithmic correction
at `2b=d`. Since epsilon/delta tends to zero, (G5) tends to zero in every
dimensional regime. The constants can depend on the fixed q but not on h.

## 3. Exact physical free-transport entropy production

Use the source-safe spatial/conditional functional from
`challenge_bounded_conditional_entropy_budget.md`, frozen current blob
`096c0f5904c76ccc7a8250ef7087f7cff63ceb4f`:

    E_h(mu)=H_eta(rho_h)+C_eta(g_h),
    eta(s)=(1+s)log(1+s)-s,
    H_eta(rho)=integral eta(rho),
    C_eta(g)=integral rho integral eta(g/rho)dv dx.

For (G3), `C_eta(g_h)=integral eta(k_delta)`. Let the original prior
evolve initially by free physical transport, `X_t=X+tV`, V_t=V.
Keep h fixed in the observation. At t=0 the observed x variance and
the Gaussian part of its conditional velocity variance have derivatives

    partial_t A=-h,
    partial_t(delta^2)=tau^2/h.                            (G6)

To verify the second identity, the observed cross covariance is
`B=-A/(2h)`, its physical derivative is `1/4+tau^2`, and its velocity
variance derivative is zero. Differentiating `D-B^2/A` gives tau^2/h.

Set `I_eta(k)=integral |grad k|^2/(1+k)`. Gaussian heat differentiation
now gives the exact physical transport contributions

    P_spatial(h)=(h/2) I_eta(rho_h),
    P_cond(h)=-(tau^2/(2h)) I_eta(k_delta).                 (G7)

Equivalently, the conditional posterior-current formula in (C23) gives
the second identity by Gaussian integration by parts in the original Y.
There is no substitution of observed velocity for actual velocity.

For the Gaussian marginal an additional exact identity is

    I_eta(rho_h)=(d/A)[1-integral log(1+rho_h)dx].           (G8)

It follows by integrating `x.grad[rho-log(1+rho)]` and using
`grad rho=-x rho/A`. A split at radius
`C sqrt(A[1+|log A|])` shows that
`integral log(1+G_(A I))dx ->0` as A tends to zero. Since A/h^2 tends
to one, (G7)--(G8) imply

    h P_spatial(h) -> d/2.                                (G9)

On the other hand,

    delta^2 I(k_delta) ->0,
    I(k)=integral |grad k|^2/k.                            (G10)

Here is a self-contained proof sufficient for this Bessel kernel.
Choose a smooth compactly supported nonnegative density j_good<=Psi_m,
supported away from the origin, whose missing mass theta is arbitrarily
small and whose Fisher information is finite. Such minorants exist by
smooth cutoffs because Psi_m is positive and smooth away from zero.
Convexity and positive homogeneity of Fisher information give

    I(Psi_m*G_(delta^2))
       <=I(j_good*G_(delta^2))
                         +I((Psi_m-j_good)*G_(delta^2))
       <=I(j_good)+d theta/delta^2.

First send delta to zero and then theta to zero. This proves (G10).
Since `I_eta<=I` and `tau<=delta`,

    h |P_cond(h)|<=tau^2 I(k_delta)/2 ->0.                 (G11)

Therefore the full source-safe spatial/conditional functional has

    h P_transport E_h(mu^[h]) -> d/2>0.                  (G12)

Conditional spread at a width larger than epsilon has not paid this
positive compression; its contribution is negligible on the 1/h scale.

## 4. The same functional's auxiliary dissipation is only o(1/h)

Hold mu^[h] fixed and differentiate its observation with an auxiliary
parameter s at s=h. Direct differentiation of Q_p(s) and its conditional
Schur complement gives

    partial_s A=2(p+2)h^(p+1),
    partial_s(delta^2)=(p/2)h^(p-1).                      (G13)

Consequently

    -partial_s E_s(mu^[h])|_(s=h)
       =(p+2)h^(p+1)I_eta(rho_h)
                           +(p/4)h^(p-1)I_eta(k_delta).   (G14)

The first term, multiplied by h, is O(h^p). The second is bounded
after multiplication by h by `C h^p/delta^2`, which tends to zero
because tau is much larger than epsilon. Hence

    h |partial_s E_s(mu^[h])|_(s=h) ->0.                  (G15)

This is consistent with the conditional-score budget; it is not a
violation of that integrated budget. It demonstrates that the budget
cannot be converted into the missing instantaneous spatial production
at this intermediate focusing scale.

## 5. Adding the sharp power does not repair this pointwise test

Write

    P_q(delta)=integral phi_delta^(1+a)k_delta^(-a),
    r_delta=phi_delta/k_delta.

The common Gaussian variance derivative gives

    -partial_(delta^2) P_q
       =q a/2 integral phi_delta r_delta^a
                                      |grad log r_delta|^2. (G16)

The Gaussian--Gamma mixture yields

    grad log r_delta(y)
       =-y[delta^(-2)-E((delta^2+Q_Gamma)^(-1)|y)],
    |grad log r_delta(y)|<=|y|/delta^2.

Since `r_delta<=r_delta(0)` and
`P_q>=c_q r_delta(0)^a`, it follows that

    |delta^2 partial_(delta^2)P_q|<=C_q P_q.               (G17)

Using (G6), the physical free-transport derivative of F_h has magnitude
at most `C_q F_h/h=o(1/h)`. Using (G13) and the sharp-weight estimate
`h W'/W<=pd a/2`, its auxiliary derivative likewise satisfies

    h |partial_s F_s(mu^[h])|_(s=h)
       <=C_q F_h[1+h^p/delta^2] ->0.                      (G18)

Thus neither its critical reaction nor its transport derivative can
offset (G12) at this single scale.

## 6. Even the complete original collision is lower order in this family

This last check retains arbitrary original increment-even rows bounded
above by Lambda. It concerns the instantaneous collision contribution
at the displayed prior, without assuming that a chosen family of priors
is an entire solution trajectory.

For C_eta, its original-measure test is a probability convolution of
`log(1+k_delta(y))`, plus a constant. The spatial marginal term in E_h
has a test independent of v and contributes zero to a velocity jump.
Gaussian derivative bounds give

    ||k_delta||_infinity<=C delta^(-d),
    ||grad^j k_delta||_infinity<=C_j delta^(-d-j), j=1,2,
    ||D^2 log(1+k_delta)||_infinity<=C delta^(-2d-2).

The logarithm's supremum is `O(1+|log delta|)`. Splitting the full stable
mark integral at delta, with its centered second difference on the inner
ball, therefore bounds the absolute collision contribution by

    C Lambda delta^(-2d-sigma).                            (G19)

For the sharp power test, use (R2) with the ratio r_delta. For each fixed
c>0, direct differentiation of the Gamma mixture gives

    ||r_delta^c||_infinity<=r_delta(0)^c,
    ||D^2 r_delta^c||_infinity
                              <=C_c r_delta(0)^c delta^(-2). (G20)

For clarity, the Hessian of log k_delta is
`-E(a_G|y)I+y tensor y Var(a_G|y)`, where
`0<a_G=(delta^2+Q_Gamma)^(-1)<=delta^(-2)`. Combine this formula with
the inherited Gaussian upper envelope for r_delta to absorb the resulting
quadratic and quartic polynomials. This proves (G20) for c=a and c=1+a.
Also `1<=r_delta(0)<=C_m delta^(-d)` for small delta, since k_delta(0)
has a positive lower bound obtained by retaining a fixed Gamma interval.
The outer probability convolutions cannot increase the supremum norms.
Using W<=1 and `1+a<=2`, the same full-mark split gives

    |collision contribution to F_h|
       <=C_q Lambda delta^(-2d-sigma).                     (G21)

Our choice `gamma(2d+sigma)<1` makes h times (G19)--(G21) tend to zero.
These are upper bounds on absolute values; no receiving symmetry or
unproved favorable collision sign is used.

For every fixed coefficient c>=0, the functional

    E_h+c F_h

therefore has instantaneous ORIGINAL kinetic generator derivative
`[d/2+o(1)]/h`, while its auxiliary derivative is o(1/h). This holds
even if the original row is constant, and remains true for any bounded
original row in the absolute collision estimate just given. In particular
a pointwise rectangle estimate with only a fixed multiple of this
auxiliary derivative and a bounded mass error cannot hold for all priors.

## 7. Interpretation and the next useful action

The original prior is almost focused toward a spatial collapse over
physical time of order h, but its diagonal uncertainty tau lies strictly
between the Gaussian velocity scale epsilon and the fixed Bessel scale.
Its thin-tube mass and its sharp fine perspective are small, whereas
conditional-score production at the fixed observation scale is too weak.

This does not refute a physical-time occupation estimate: the focusing
episode is short, and the initial spatial concentration and later
diffusion remain part of an actual trajectory. It does rule out treating
the complementary regime of the near-thin theorem as automatically
coercive at the same h using only bounded conditional entropy.

A continuation must retain physical-time averaging across that episode,
observe along a kinetic forecast, or use an explicit range of velocity
scales. Any proposed conditional-spread/thin-fiber alternative should be
tested against (G1)--(G3) before its constants are treated as uniform.
