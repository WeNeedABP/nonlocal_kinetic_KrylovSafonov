# Independent audit: conditional clock powers and temporal Sobolev pairing

Date: 2026-11-02. Auditor: /root/direct_contact.
Sources: `rank_conditional_pressure_clock_power.md` (CCP1--5) and
`rank_temporal_sobolev_pressure_pairing.md` (TSP1--5), frozen respectively
at `696ff621b8c548e45dabe3e0ce880140ca53251b` and
`ec9bddb033f06dea4dfbcf8f1b9ec6e8f39b214d`.

**Verdict: NO_GAP_FOUND in the stated buffered bounded-jump/H6 scope.**
The conclusions concern weighted conditional clocks and temporal values
along actual paths. They do not give an unweighted crossing count or
a velocity/rank derivative.

## 1. The conditional clock bound permits an actual first-path stop

Condition on the first path's stopping-time history and introduce p
independent full partners. Since the stop reads no unreduced partner,
its partners' conditional entrance law is exactly the deterministic
law at that realized time. Conditional on all current states, WSC's
martingale-transform clock moment and future-increment tail estimates
remain uniform for the actual continuations.

A positive crossing clock forces the initial spatial cone on each
future-increment bin. Conditional Cauchy--Schwarz followed by Holder
uses the 2p clock moments and leaves one factor
`1+|V_S|+|V'_S,i|` per partner. It does not require an initial ordinary
2p velocity moment: the initial velocities were fixed before that
conditional estimate and the root of the moment bound reduces their
power to one. Integrating the p independent partner states with the
third-weighted Frostman estimate gives exactly
`h^(eta p)(1+|V_S|)^(p(1+eta))`. Bounded jump/bracket characteristics
pay all moments of future increments. This checks the all-finite-p
statement after first-velocity localization.

Stopping when the first velocity leaves a bounded set permits
Kolmogorov with arbitrarily large p. Every actual cadlag velocity
path is bounded on a compact horizon, so exhaustion gives the local
Holder conclusion for the already continuous weighted clock.

Uniform inverse levels of that same adapted conditional clock are
legal first-path stops. Integrating CCP2 at p=1 over those levels
therefore bounds the two-time clock energy by its velocity-weighted
mean clock. PWM pays that mean because 1+eta<2. The sliding-window
factor is at most h per ordered pair, giving the factor 2h and the
power h^(1+eta). No source/pressure phase overlap is used here.

## 2. Both fractional exponents and their h dependence are correct

The clock increment bound integrated against
`delta^(-1-2s)d delta` is finite for `s<(1+eta)/2`. Its localized
primitive therefore belongs to L2(Omega;H^s), and s can exceed 1/2.

For the reverse projected tag, RTP's coefficient is
`C(1+T/h)(lambda/h+lambda^2)`. Integrating its delta bound for delta<h
produces `(1+T/h)h^(1-2r)(lambda/h+lambda^2)`, bounded by the stated
`C_T h^(-2r)(lambda/h+lambda^2)`. Larger increments use the ordinary
L2 bound, and smooth cutoff increments cause only the same lower-order
term. This proves TSP2 for every r<1/2 without an exponential in T/h.
The chosen r,s satisfy r+s>1 with a strict positive margin.

## 3. The signed-weight dual norm is legitimate

For every bounded measurable g, the signed primitive
`B_g(t)=integral g dA` satisfies the increment bound
`|B_g(t)-B_g(s)|<=||g||infinity(A_t-A_s)`. Thus its local H^s norm is
controlled uniformly over g, even when g is random and nonadapted.
After a cutoff, its distributional derivative is in H^(s-1), and its
pairing with H^(1-s) tests gives TSP4. The cutoff derivative is outside
the retained test support and is explicitly excluded.

For a regulated H^r test, time mollification converges in H^(1-s)
and pointwise at every continuity point. The continuous clock gives
zero mass to the countable discontinuity set; bounded pathwise
suprema supply Stieltjes dominated convergence. Hence the dual pairing
agrees with the ordinary clock integral, including for the subsequently
chosen sign weight. This is not an unjustified multiplication theorem
for arbitrary Sobolev distributions: positivity of dA and its primitive
increment domination are the specific payment.

The Fourier convolution/translation estimate has rate
`epsilon^(r+s-1)`. Choosing g as the sign of the error is allowed by
the preceding uniform norm bound. Cauchy--Schwarz in probability then
proves the strong expected L1(dA) estimate. Nonnegative mollification
and the Lipschitz property of log(1+x) on x>=0 give the log-VALUE
consequence. No spatial derivative appears.

## 4. Marked root freezing retains both its scope and its residual errors

On the bounded nonzero slope set, all linearized Gaussian root kernels
are dominated by one common scaled Gaussian envelope. Integrating the
time-translation estimate against that envelope gives TSP8, with the
stated buffered tail. This extends the temporal freezing scope to
singular pressure, but it does not change the qualitative nonlinear
root-to-tube error or identify a spatial posterior with a temporal
convolution. TSP5 correctly retains those separate gates.
