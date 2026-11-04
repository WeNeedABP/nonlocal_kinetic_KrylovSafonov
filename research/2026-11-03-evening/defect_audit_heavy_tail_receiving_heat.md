# Independent audit of full receiving heat for the heavy-tail posterior

Date: 2026-11-04. Auditor: `/root/defect`.
Verdict: **NO_GAP_FOUND at the stated auxiliary scope.**

Full sources read and reconstructed:

- RHT, `comm_heavy_tail_receiving_heat.md`, final Git blob
  `2a620c39ecd91345ead0f13eb348d7ab7b28df97`.
- WPT, `root_stopping_clock_posterior_transfer.md`, Git blob
  `b6f067e40b3dd2e81150c0072da9d5a4898917eb`.

The initial RHT blob `83478d28e4279ea175fa9a086d058f3b7e9d0f8f`
was reconstructed first. The final version only renames a local Bayes
misclassification variable to m_B so it cannot be confused with Euler's
e in `r log(e/r)`. The final notation repair was verified.

This audit covers delta-uniform full receiving heat, absolute ordinary-
strip work, the unregularized entropy passage, and the weighted
continuous stopping-clock consequence. It does not pay an earlier
buffered excess or an unspecified singular clock's weighted mass.

## 1. Bounds inherited by the bounded convolution

HOC's full-tail absolute centered-generator bound is
`integral |delta_z^2 p(y)|nu(dz)<=Cp(y)`. Convolve it against B and
then against 1-B, using positivity and Tonelli. The result is exactly
RHT1 with `min(U,1-U)`. The relative gradient bound follows from
`|grad p|<=Cp` in the same two ways. The polynomial shift comparison
also passes through either nonnegative convolution. Adding a constant
delta preserves its two-sided ratios with the same enlarged constants.

For the one-sided receiving tail, let `R=(1+|y|^2)^(1/2)`. On
`1<|z|<=R/2` the translated density is comparable to p(y); the stable
mass outside the unit ball is finite. On `|z|>R/2` its entire translated
probability mass gives `C R^(-d-sigma)`, at most `Cp(y)` precisely
because beta<=sigma. The bounded-R case follows directly. Thus RHT2
really includes all receiving marks, including marks taking a distant
source into the high-density core of p.

For RHT4, small increments are bounded by
`C|z|min(U(y),1-U(y))` using the relative gradient along the unit
segment and its local ratios. Their square is integrable against nu
because sigma<2. For large marks use separately
`|U'-U|^2<=U'+U` and its complementary version. The two receiving
tail inequalities then give the displayed minimum. There is no
unproved source-to-receiver occupation comparison in these pointwise
convolution estimates.

## 2. The delta-uniform logarithmic Bregman bound

For correct probabilities c,c', put `q=delta+c`, `q'=delta+c'`.
The exact logarithmic Bregman expression is

\[
             B=\frac{q'}q-1-\log\frac{q'}q.
\]

This includes the sign of the derivative term. On unit marks the
ratio q'/q stays in a fixed positive compact interval. The relative
gradient bounds its difference from one by
`C|z|min(c,w)/(delta+c)`. This ratio is at most 2w for w<=1/2 and
at most one otherwise; squaring bounds the small-mark Bregman cost
by `Cw|z|^2`. No factor depending on delta is introduced.

For large marks with w>=1/4, the integral of q'/q is structural by
the c receiving bound and the finite mass of nu there. Polynomial
moderation gives
`|log(q'/q)|<=C+(d+beta)log(1+|z|)`, whose full stable-tail integral
is finite. This proves a structural bound, hence `C Psi(w)` in this
range.

For w<1/4, the source denominator is at least 3/4. On q'>=q the
Bregman term is at most `(c'-c)_+/q<=Cw`. On q'<q with w'<=1/2,
both denominators are bounded below, so the logarithmic term is paid
by `C(w+w')`; the receiving bound integrates this to Cw. The remaining
set E has stable measure at most Cw because w'>1/2 there and
`integral_(|z|>1) w'nu<=Cw`. For any measurable set of such mass,
the logarithmic tail layer formula gives

\[
 \int_E[1+\log(1+|z|)]\nu(dz)
       \le C w\log(\mathrm e/w).
\]

Indeed each layer has measure at most the minimum of Cw and
`C exp(-sigma s)`, whose integral has exactly this order. Applying
the polynomial log-ratio bound proves RHT6. This is the step that
pays rare receivers near the wrong endpoint without a delta cutoff.

The elementary inequality
`min(c,w)/(delta+c)<=2w` and RHT1 prove RHT7. The centered chain
identity has two positive Bregman terms, one at each sign of the mark;
taking an absolute value and using RHT6--7 proves RHT8. Correct
convolution positivity is retained at delta=0, as explicitly required.
In the nondegenerate posterior application it follows from the strictly
positive observation kernel and the positive masses of both tags.

## 3. Scaling and separately paid absolute work and positive heat

For the additive continuation, convolution commutes with its spatial
terminal noise. Thus
`u^a(t,x,v)=(p_(beta,ell)*B_t)(x+(tau-t)v)` with `0<=B_t<=1`.
Changing physical mark w to `(tau-t)w/ell` multiplies every stable
receiving integral by

\[
                       \gamma(t)=((\tau-t)/\ell)^\sigma.
\]

It is zero at the terminal time, where the test is independent of
velocity. Using the actual row's upper bound proves the heat estimate
in RHT15. Evenness permits the centered generator formula; its absolute
coefficient work is bounded by the sum of the actual and reference
upper bounds times RHT7. No derivative of either coefficient is used.

HOC supplies `E w_t<=epsilon=min(1,C_0r)` at every original deterministic
time, and in fact at every original stopping birth. The function
`Psi(w)=w log(e/w)` is increasing and concave on `[0,1]`. Jensen and
the pointwise bounds therefore give RHT17, since

\[
 \int_{\tau-h_0}^{\tau}\gamma(t)dt
                  =\frac{h_0^{1+\sigma}}{(1+\sigma)\ell^\sigma}.
\]

At the natural observation width this is `1/(1+sigma)`. Consequently
both the integral of absolute coefficient work and the positive heat
are bounded by `C r log(e/r)`, uniformly in delta. This is stronger
than an absolute value of a signed integral: no cancellation between
those two nonnegative bounds is needed. Every large receiving mark
has already been paid in the preceding full-tail argument.

## 4. Unregularized entropy and the exact limiting ledger

For the original terminal observation, binary posterior log loss has
expectation `H=E h_bin(b)`. If `m_B=E min(b,1-b)`, then
`r<=m_B<=2r`. Concavity of binary entropy gives
`H<=h_bin(m_B)<=C r log(e/r)`. Here e is Euler's number, not m_B.

HOC's tagwise density domination applies to this nonnegative unbounded
log loss by monotone truncation. Jensen through the independent
observation, and then through the attached additive continuation,
therefore gives RHT20 at every original stopping birth. All uses
retain the one old terminal posterior and the original stopped-prefix
law. In particular the endpoint unregularized entropies are integrable.

As delta decreases to zero, the endpoints converge and are dominated
by `phi_i^0+log 2`. The coefficient-work integrand is dominated by
`C gamma w`, already integrable. A direct differentiation of the exact
Bregman expression gives

\[
 \partial_\delta B
       =-\frac{(c'-c)^2}{(\delta+c)^2(\delta+c')}\le0.
\]

Thus its heat increases to the unregularized heat, and the uniform
RHT18 bound pays that limit by monotone convergence. Passing through
the already justified regularized Dynkin identity gives RHT21 with
its stated signs and its full positive receiving heat. No claim of
unregularized integrability on the earlier buffered interval is used.

## 5. Weighted stopping births and the continuous inverse clock

WPT2 follows directly from the conditional two-sided HOC comparison:
multiply by a nonnegative birth-measurable weight and the tag indicator,
integrate against the original posterior's binary loss, then average.
Summing gives the original terminal quantity `E[A L]`, with the full
random total weight A retained. Truncation of weights and finite sums
pays its countable/unbounded extension. Because `0<=L<=1` and
`E L=2r`, Holder gives WPT3 and bounded-loss truncation gives WPT4.
A first-moment bound by itself does not imply this weighted error
vanishes. The source's explicit concentration example makes that
limitation correctly.

In RHT, A is continuous adapted and increasing, and
`B_t=integral gamma dA` is also continuous, adapted and increasing.
Its inverse level rho_s, capped at tau, is an original stopping time.
The indicator that level s is attained is measurable at that capped
stopping time: before tau it is one, and on the cap it is an
F_tau event. The same conditional HOC comparison with this indicator
therefore bounds the expected wrong-label value at rho_s by the
weighted old terminal loss. Integrating over the deterministic level
parameter s gives

\[
 E\int w_t\,dB_t\le C E[B_\tau L].
\]

Tonelli is legal because all functions are nonnegative. The inverse
time-change formula uses continuity of B; flat intervals have zero
dB mass and the last attained level has zero Lebesgue level measure.
The observation noise defining L is absent from every clock filtration,
as required. One does not condition a physical compensator on a future
level or on that noise.

Pointwise receiving bounds can be integrated on this clock using any
chosen bounded even predictable row representatives. They hold for
every such representative; no equality of a singular clock measure
with ordinary dt occupation is asserted. Continuity of A also means
that the countable physical jump times carry no dA mass, so using the
pre-jump source version introduces no additional clock atom.

Jensen for the finite measure `dP dB` gives
`E integral Psi(w)dB<=M Psi(R_B/M)`. Since `R_B<=M` and
`R_B<=C E[B_tau L]`, monotonicity yields exactly RHT24. Its required
weight is B, not the unweighted A. The Holder bound and the uniform-
integrability alternative in RHT25 follow from WPT. If a family of
B_tau is uniformly integrable, M stays bounded and
`E[B_tau L]` tends to zero with the original risk; then
`M Psi(epsilon_B/M)` also tends to zero. This remains true if M itself
tends to zero.

Finally, at the natural observation width `gamma(t)<=h_0^(-1)`,
giving RHT26. Thus an unweighted uniform bound for A_tau does not
automatically pay B_tau on shrinking strips. For dA=dt, B_tau is
deterministic and structural, which recovers the ordinary result.

## Scope left open

The source and this audit establish genuine final-strip absolute work
and receiving heat for the one heavy-tail posterior under the original
law, with the specified extension to paid weighted clocks. They do not
give a rough-profile receiving estimate after an arbitrary population
change, a weighted estimate for an unpaid singular geometric clock,
or the earlier positive buffered signed-excess bound. Incoming
communication and the unrestricted Holder target remain unresolved.
