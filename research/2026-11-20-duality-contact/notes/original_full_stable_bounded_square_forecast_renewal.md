# BSR35 — Full stable bounded-square forecast renewal without moments

20 November 2026. Author: `/root/original_law`.
**Actual-law and complete-current auxiliary theorem; audit requested.**
The target theorem remains open.

Inputs: FCM35 v2 `3bbae474aa31118350eb82bab14d6a7631ef307d`, audited
in `480bf828f5bf5cd5c22201ec9ff4cef3680757f9`; FQR35 v2
`ed110447bdee7c9a52a40ba39d4dd163e92b5de4`, audited in
`8fd4d944f8365bf6ed9f263b29fc8e355d7ae858`.
The prior PCR note `b43f1972ec930a6068895cff77d6e17ad90df42f` was
read completely. It already retains conditional past renewal and noisy
history comparison in the bounded-mark, velocity-weighted NVC setting.
The new point here is the unchanged FULL stable original law in every
dimension and order, with a bounded velocity probe and no velocity moments.

## B1. A bounded quadratic profile with relative semiconvexity

Let `0<sigma<2`, `nu(dw)=|w|^(-d-sigma)dw`, and let the ORIGINAL even
row satisfy `lambda<=k(w)<=Lambda` on every mark. Fix a unit direction
`l`, a velocity center `z`, and a velocity scale `epsilon>0`. Define

    g(s)=s/sqrt(1+s^2),
    phi_epsilon(v-z)=epsilon^2 g(l.(v-z)/epsilon)^2.       (B1)

Thus `0<=phi<=epsilon^2`, `phi<=|l.(v-z)|^2`, and

    g''(s)=-3g(s)/(1+s^2)^2.                             (B2)

For a spatial Student kernel of exponent `d+sigma`, put

    f(x,v)=K_e(y-x-tau v) phi_epsilon(v-z),
    0<=tau<=Delta,  e=Delta epsilon.                     (B3)

Its full original velocity operator satisfies, uniformly in `x,v,y,z,l`,

    L_k f >= c epsilon^(2-sigma) K_e(y-x-tau v)
                             -C epsilon^(-sigma) f.     (B4)

Here all original marks are present. There is no changed law, mark
suppression, exterior-zero convention, or moment assumption.

To prove B4, write `K=K_e(y-x-tau v)`. Along a velocity line of unit
direction `a`, set `A=K'/K`, `B=K''/K`, and
`s'=l.a/epsilon`. The Student relative derivative bounds give
`|A|<=C tau/e`, `|B|<=C(tau/e)^2`. Direct completion of a square gives

    f''/(K epsilon^2)
      =2(g's'+A g)^2+2g g''(s')^2+(B-2A^2)g^2
      >=-C epsilon^(-2) g^2,                            (B5)

because `tau/e<=1/epsilon` and B2 bounds `g g''` below by `-3g^2`.
Hence `f''>=-C epsilon^(-2)f` on every velocity line, including its
quadratic zero set. Merely bounding an absolute Hessian would lose the
needed factor `f` near that zero set.

For clarity, if a nonnegative smooth line function `h` obeys
`h''+omega^2 h>=0`, its even average about zero obeys

    [h(r)+h(-r)]/2 >= h(0) cos(omega r)
          for 0<=omega r<=pi.

This follows from the elementary sine-kernel variation-of-constants
formula with nonnegative forcing and zero initial odd derivative.
Applying it to B5, with a fixed small structural `r_0`, proves

    delta_w^2 f >=-C |w|^2 epsilon^(-2) f,
                         |w|<r_0 epsilon.              (B6)

The inner original integral is therefore bounded below by
`-C epsilon^(-sigma)f`. On the complement all receiving values are
nonnegative, so its sending loss has the same bound. Retain, however,
the positive receiving annulus `epsilon<|w|<2epsilon`. On that annulus
the Student ratio `K(y-x-tau(v+w))/K(y-x-tau v)` is bounded below
structurally, since `tau|w|/e<=2`. After rescaling the annulus,

    integral_(epsilon<|w|<2epsilon) phi(v+w-z)nu(dw)
                                      >=c epsilon^(2-sigma). (B7)

Indeed rotation reduces the remaining integral to that of
`g(b+u_1)^2` on `1<|u|<2`. It is strictly positive for each `b`,
continuous on compact `b` sets, and tends to the positive annular mass
as `|b|` tends to infinity. Thus its infimum is positive. Combining
B6, B7, and the actual lower row proves B4.

## B2. Conditional renewal on an existing full stable kinetic law

Let `(X_r,V_r)` be an existing conservative kinetic semimartingale
with `X'=V`, no continuous velocity martingale, and the original
predictable even full rows in `[lambda,Lambda]`. Use canonical symmetric
small-mark compensation and the genuine large marks. History dependence
is allowed. Fix deterministic `s<t`, with

    Delta=t-s=epsilon^sigma,   e=Delta epsilon,
    Xi_r=X_r+(t-r)V_r.                                  (B8)

Condition ONLY on `F_s`. Fix an `F_s`-measurable velocity center `z`
and unit direction `l`; deterministic choices suffice first. Put

    m_r=E[K_e(y-Xi_r)|F_s],
    n_r=E[K_e(y-Xi_r)phi_epsilon(V_r-z)|F_s],
    m_s=K_e(y-X_s-Delta V_s).                            (B9)

The forecast material derivative vanishes exactly. Both displayed
tests are bounded, and their velocity generators are globally bounded
at fixed positive scales. Applying the localized semimartingale formula
and then bounded convergence gives conditional Dynkin WITHOUT any moment
of `V_s` or of the full stable velocity increments. The terms involving
the unbounded velocity in separate time/space derivatives cancel before
estimation. A cadlag velocity path is locally bounded on every finite
sample-path interval, which suffices for this localization.

FCM's full Student-kernel bound gives

    |m_r'|<=C ((t-r)/e)^sigma m_r.

Its time integral is `C Delta^(1+sigma)/e^sigma=C`. Consequently,

    c m_s<=m_r<=C m_s,    s<=r<=t.                      (B10)

B4 gives the genuine original-row comparison

    n_r'>=c epsilon^(2-sigma)m_r-C epsilon^(-sigma)n_r. (B11)

Integrating B11 over the SAME interval, whose length is
`epsilon^sigma`, proves

    E[K_e(y-X_t)phi_epsilon(V_t-z)|F_s]
       >=c K_e(y-X_s-Delta V_s)
                    [phi_epsilon(V_s-z)+epsilon^2].   (B12)

All constants are structural. The result holds simultaneously in
`y,z,l` at each fixed deterministic pair `(s,t)`: take countable dense
parameter sets, use bounded continuous test dependence and conditional
dominated convergence, and then substitute past-measurable parameters.
No simultaneous assertion over every stopping-time pair is needed or
made.

## B3. Fresh observed directional nonconcentration

Divide B12 by the actual observed mass in B10. For the conditional
posterior given `F_s` and the noisy child position `y`,

    E[phi_epsilon(V_t-z) | F_s, observed y]
                                             >=c_0 epsilon^2. (B13)

Since `phi<=epsilon^2` and `phi<=|l.(v-z)|^2`, there are structural
`a_0,p_0>0` such that

    P(|l.(V_t-z)|>=a_0 epsilon | F_s, observed y)>=p_0. (B14)

For example choose `a_0^2=c_0/2` and compare B13 with the two parts
of the indicated event. This avoids inferring finite quadratic moments
from a full stable law. It retains the whole past, an arbitrary known
past center, and the original noisy child observation.

Immutable entrance cohorts may be included by multiplying B10 and B12
by their `F_s`-known indicators and taking expectations. The earlier
PCR noisy-history/label-risk comparisons apply with the actual
unweighted mass B10. They still give no generic temporal entropy sign.

## B4. Complete current and exact remaining interface

The same proof applies to a positive COMPLETE kinetic measure current
with full rows, by testing its weak equation against these bounded smooth
forecast/profile tests. For a compact-test formulation, multiply by a transported cutoff
`chi_R(x-tv,v)` which equals one on expanding phase compacts and has
velocity derivatives of order `R^(-1)` and `R^(-2)` on the fixed time
strip. Its material derivative is zero, `|L_k chi_R|<=C R^(-sigma)`
and `Gamma_k chi_R<=C R^(-sigma)`. The product commutator is bounded
by `sqrt(Gamma_k f Gamma_k chi_R)`, which tends uniformly to zero
because the bounded smooth test f has a bounded full generator and
jump square. Dominated convergence then extends the compact identity.
True source-boundary terms must remain if the current is stopped. For a genuine full RTM/FMC current,
remove the actual common synchronous center translation first. The
relative forecast and relative velocity are invariant under those shared
jumps, and the residual row remains at least `lambda/2` on ALL marks.
The resulting bounded-test comparison applies pathwise to this residual
current, without a velocity second moment.

This is a full-tail replacement for the bounded-mark quadratic probe,
not a claim of exact-position conditional rank. Its resolution is
`epsilon=e^(1/(1+sigma))`, which still tends to zero with spatial
observer width. An arbitrary measurable singular velocity graph is not
excluded merely by the existence of that scale-dependent bound.
The missing use is a signed temporal comparison with the native
source/receiving label or height structure. No new overlap, density,
or unrestricted Holder estimate is asserted.
