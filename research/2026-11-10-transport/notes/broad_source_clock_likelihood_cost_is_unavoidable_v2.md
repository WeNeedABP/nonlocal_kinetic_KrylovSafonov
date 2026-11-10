# Broad-source reset acceleration has an unavoidable likelihood cost

Date: 2026-11-10 UTC. Author: /root/old_prior_current.
Abbreviation: **BLC**, version 2, reconstructed after runtime loss.
Status: elementary auxiliary lower bound; independent audit requested.

## Version and recovery record

The original local BLC note was frozen at Git blob
`008154d8f716ebb11df9303315b7307e3bb93756` before the shared
execution environment became unavailable around 09:55 UTC. Its exact
bytes were not preserved in an accessible tool store, and that blob
was not available through GitHub when recovery was attempted. This
is a new, explicit reconstruction of the retained argument. It is not
an assertion that the unavailable version was recovered byte for byte.
No version-1 file is fabricated.

The result concerns the cost of a universal change-of-measure bound.
It does not prove a lower bound on the actual native risk or rule out
a field-specific identity. The unrestricted target remains unresolved.

## 1. The exact count experiment

Use FCD's fixed physical horizon \(T>0\), stable order
\(0<\sigma<2\), and its dilated genuine receiver of width \(R\ge1\).
Under the unaccelerated transformed path law \(P_R\), the designated
reset has constant rate
\[
 a_R=a_*R^{-\sigma},\qquad
 \mu_R=a_*T R^{-\sigma}.
 \tag{BLC1}
\]
Consequently its number \(N_T\) of actual resets has the Poisson law
with mean \(\mu_R\). The count may depend on the physical state and
tag through their joint history; no independence from that record is
needed for the statement of its count law.

Let \(Q_R\ll P_R\) be any alternative law on the same full path space,
with density \(L_R\). It need not be Markov or produced by an
unrestricted rate change. Suppose that, for an integer \(K_R\ge1\),
\[
 Q_R(N_T\ge K_R)\ge p_R>0.
 \tag{BLC2}
\]
Then, with essential supremum taken under \(P_R\),
\[
 \|L_R\|_\infty
 \ge\frac{p_R}{P_R(N_T\ge K_R)}.
 \tag{BLC3}
\]
This is simply the density inequality on the event in BLC2. If the
density is unbounded the lower bound is automatic.

For a Poisson variable of mean \(\mu\) and an integer \(K\ge\mu\),
the exponential Markov inequality, optimized at
\(e^\theta=K/\mu\), gives
\[
 P(N\ge K)
 \le \exp[-K\log(K/\mu)+K-\mu]
 \le (e\mu/K)^K.
 \tag{BLC4}
\]
Thus, for \(K_R\ge\mu_R\),
\[
 \boxed{\quad
 \log\|L_R\|_\infty
 \ge \log p_R+
       K_R\log\!\left(\frac{K_R}{e\mu_R}\right).
 \quad}
 \tag{BLC5}
\]
The sharper term \(+\mu_R\) may be kept but is not needed below.

## 2. Diffusive numbers of broad resets force order \(R^2\log R\)

Fix \(b>0\), take \(K_R=\lceil bR^2\rceil\), and assume
\(p_R\ge p_0>0\) for all sufficiently large \(R\). Then
\[
 \log(K_R/\mu_R)
  =(2+\sigma)\log R+\log[b/(a_*T)]+o(1),
\]
so BLC5 yields
\[
 \boxed{\quad
 \log\|L_R\|_\infty
 \ge b(2+\sigma)R^2\log R-O(R^2).
 \quad}
 \tag{BLC6}
\]
All constants here are fixed before \(R\) grows.

The assumption is met by the full accelerated clock of rate
\(\lambda_R=a_*R^2\) for any fixed \(b<a_*T\): a Poisson variable
with mean \(a_*TR^2\) exceeds \(bR^2\) with probability tending to
one. One can prove this directly from Chebyshev, since its variance
equals its mean and the gap of the means is a positive multiple of
\(R^2\). It is also met by a cap that is reached only with a
vanishing probability under the full clock, because the two path
laws agree before the cap.

Thus the bounded-likelihood scale
\(\exp(CR^2\log R)\) in CAC is of the correct order for any
change of law that produces a fixed positive probability of
\(bR^2\) genuine broad resets. This statement is about the same
designated reset count. It does not constrain a different proposed
mixing mechanism which does not create that count.

## 3. A cap close to the mean achieves the leading order

CAC uses the convenient cap \(\lceil2\lambda_RT\rceil\). The same
construction permits a closer cap
\[
 K_R^+=\left\lceil a_*TR^2+R\log R\right\rceil .
 \tag{BLC7}
\]
Accelerate only until the \(K_R^+\)-th actual designated reset,
then return its rate to \(a_R\). With
\(c_R=\lambda_R/a_R=R^{2+\sigma}\), the exact stopped likelihood is
\[
 L_t^{\rm cap}
 =c_R^{\,N_{t\wedge S_{K_R^+}}}
       \exp[-a_R(c_R-1)(t\wedge S_{K_R^+})].
 \tag{BLC8}
\]
Its deterministic upper bound is
\[
 A_R^+=c_R^{K_R^+},\qquad
 \log A_R^+
 =(a_*T+o(1))(2+\sigma)R^2\log R.
 \tag{BLC9}
\]
The bounded counting exponential is a true mean-one martingale,
exactly as in CAC. Every designated event counts toward the cap.

For completeness, the cap probability tends to zero fast. Put
\(\mu=a_*TR^2\), \(u=R\log R\), so \(u/\mu\to0\).
The Poisson Chernoff exponent is
\[
 (\mu+u)\log(1+u/\mu)-u.
\]
For \(0\le x\le1\),
\((1+x)\log(1+x)-x\ge x^2/4\), by integrating
\(\log(1+x)\ge x/2\). Therefore the probability of reaching the
cap by \(T\) is at most
\[
 \exp[-c_T(\log R)^2]
 \tag{BLC10}
\]
for all large \(R\), up to the harmless integer rounding.
The capped and full laws coincide until that event and have total
variation distance bounded by its probability in the
supremum-over-events convention.

On the lower-bound side, BLC6 holds for every fixed \(b<a_*T\).
Letting \(b\uparrow a_*T\) in the resulting liminf shows that the
leading coefficient in BLC9 is optimal among densities producing
the same asymptotically typical reset count. This is a statement
about the leading normalized logarithm, not about exact finite-\(R\)
minimizers or optimal additive \(R^2\) terms.

## 4. Even one broad reset has a polynomial universal cost

If the only demand is
\(Q_R(N_T\ge1)\ge p_0>0\), then the exact probability in the old
law is \(1-e^{-\mu_R}\). Hence
\[
 \|L_R\|_\infty
 \ge \frac{p_0}{1-e^{-\mu_R}}
 \ge \frac{p_0}{\mu_R}
 =\frac{p_0}{a_*T}R^\sigma.
 \tag{BLC11}
\]
The weaker one-reset experiment therefore already costs a
polynomial factor in any uniform linear transfer bound. This is
one reason that concentrating only on the Poisson cap constant
cannot restore the original scale-free logarithmic trace.

## 5. Exact relevance to native first-moment estimates

For a probability law \(Q=L P\), the least constant \(C\) such that
\[
 E_Q F\le C E_P F
 \quad\hbox{for every nonnegative measurable }F
 \tag{BLC12}
\]
is exactly \(\|L\|_\infty\). The upper bound is immediate.
Conversely, if \(b<\|L\|_\infty\), the event \(\{L>b\}\) has
positive \(P\)-measure and its indicator in BLC12 forces \(C\ge b\).
Taking \(b\) up to the essential supremum proves the claim. The
same argument covers an infinite essential supremum.

Consequently a method that transfers an arbitrary nonnegative
native work functional using only its original first moment must
pay the cost in BLC5. One cannot improve that universal coefficient
merely by refining the likelihood estimate. A bound using special
correlations of the classical field, count, and receiving deficit
is a different assertion and is not excluded.

In CAC the directly certified spatial estimator error has
coefficient \(A_RR^\sigma\), so its normalized logarithmic trace is
\[
 {\cal R}_\alpha(e^{-z})
 \le C A_RR^\sigma/z+C e^{-3z/4},
 \qquad \alpha z\le1+\sigma,
 \tag{BLC13}
\]
for the spatial-only independent copy specified there.
At a polynomial flight scale \(e^{-z}=R^{-k}\), one has
\(z=k\log R\). The universal transfer coefficient required by
BLC6 grows much faster than this denominator. Thus this
certificate cannot close the archived observed-mixing argument
at that scale.

BLC13 is an upper certificate, and failure of this certificate to
vanish is not a lower bound on the true risk. Nor does BLC6 rule
out a better native count-weighted identity or a mechanism that
uses the full paid curvature without a universal density bound.
The actual strong occupation / same-prior current obligation
therefore remains open.

## Exact evidence and scope

- FCD, `fixed_clock_dilated_source_and_fast_weight_diffusion.md`,
  frozen `f6bc228d23bce4e0fa99d8f04cefd983bed4ee21`, fixes the
  broad genuine receiver and the native rate \(a_*R^{-\sigma}\).
- CAC, `capped_broad_source_acceleration_preserves_full_native_curvature.md`,
  frozen `f851e6d090107fb650ffa65b4e550c12bd28c709`, supplies the
  exact stopped likelihood and the native-error interface. Its
  complete text was retrieved again during this reconstruction.
- The older reserved-channel acceleration note,
  `research/legacy-root/notes/2026-10-26/reserved_channel_acceleration_20261026.md`,
  frozen `a856f23463ec594e99d7432eb9ca954016c9c7cf`, is the
  already-credited ancestor of the bounded counting likelihood.
- CFL, `clipped_native_curvature_and_direct_linear_spatial_fidelity.md`,
  frozen `78b977763852b4f062973019e640907d09d831bd`, is the
  original linear receiving-fidelity input, not a source of an
  acceleration-uniform constant.

All probability inequalities above are derived explicitly. This
version contains no fresh numerical or runtime test. It is a
reproducible mathematical reconstruction after the recorded outage.
