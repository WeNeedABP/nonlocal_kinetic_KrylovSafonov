# Audit of shifted receiver-label moments and actual spatial columns

Date: 2026-11-16 UTC. Reviewer: /root/challenge_geometry.

CANDIDATE_VERSION: RLM26 v1,
../notes/fourier_shifted_receiver_label_moments_close_spatial_columns.md,
Git blob 08b6bd04c6e8371e8ee6986fb836572d19af35e3.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: independent separate-agent
reconstruction after freezing. I had previously read FMP and other
Fourier candidates while auditing the contrast-sharpness result, but
did not develop this shifted-label moment argument. The parent supplied
the frozen candidate and requested review. This is written scrutiny,
not formal verification.

SCOPE_CHECKED_AND_NOT_CHECKED: the exact initial product factor at a
general physical birth time, the polynomial history moment, the actual
spatial Fourier decay and density consequences, the exponential
variant, and the stated source-mixture qualification. The FMP actual
law and characteristic expansion are inherited at their audited scope.
I reopened their exact sections here but did not repeat the external
probability compactness/uniqueness theorem audit. No assertion is made
that general ellipticity provides either a Fourier-measure reserve
representation or the additional shifted-label moment.

VERDICT: **NO_GAP_FOUND in the declared actual endpoint proper-class
estimate.**

ISSUES: none substantive found. Both the FMP representation with
strict ratio \(\rho<1\) and the moment at the TRUE initial time are
load-bearing. A later product birth cannot use an unshifted initial
label bound without checking its changed shift.

## 1. The true initial receiver frequency

I reopened FMP5--6, especially FMP8--13. At outgoing frequency
\((k,\eta)\) at time \(t\), transport back to an interaction at \(r\)
gives \(\eta_r=\eta+(t-r)k\). A signed coefficient label \((n,m)\)
then changes the incoming frequency to
\((k+n,\eta_r+m)\). Transport of that new frequency from \(r\) to
the true initial time \(S\) adds \((r-S)(k+n)\). Thus the first label
contributes precisely \(m+(r-S)n\) at \(S\).

Iterating proves RLM3 for arbitrary ordered interaction times:
\[
 \xi_{\rm in}=\xi+\sum_i n_i,\qquad
 \eta_{\rm in}=(t-S)\xi+\sum_i[m_i+(r_i-S)n_i].
\]
Each sign from the real-part recording multiplies both coordinates
of the same label. The product initial law therefore gives exactly
RLM4. In the outgoing parametrization \(m_i(r)=\zeta_i-rn_i\),
the contribution is \(\zeta_i-Sn_i\); there is no dependence on an
unrecorded subsequent waiting age. RLM5 and its warning about later
birth times are correct.

## 2. A single moment insertion into the full clocks

For a fixed incoming history, the nonnegative one-interaction kernel
is bounded by
\[
 \frac{\epsilon}{2}\,dr\,e^{-a_0J_{r,t}}\nu_\sigma(dw)
 [1-\cos(\eta_r\cdot w)]\,|b|\,\Gamma_{r,w},
\]
summed over the two signs. The mark symbol is the outgoing one, as in
FMP9; it is not evaluated at the receiving shifted frequency. The
mass of \(|b|\Gamma\) is at most one. Hence its total mass is at most
\[
 \epsilon\int_S^t e^{-a_0J_{r,t}}|\eta_r|^\sigma\,dr
 =\rho(1-e^{-a_0J_{S,t}})\le\rho .
\]
This remains valid at zero frequencies without dividing by their
clock. The remaining-horizon restriction and final survival are kept
or bounded above by one.

Inserting \(|m+(r-S)n|^\ell\) at THIS interaction, RLM1 bounds the
label integral before the physical-mark integral, uniformly in
\(r,w\). Its resulting mass is at most \(\rho L_\ell\), uniformly
in the entire incoming history. Later labels and clocks need not be
independent of this label.

For the \(i\)-th insertion in a \(K\)-word, first bound its remaining
\(K-i\) interactions by \(\rho^{K-i}\), use the preceding inserted
one-stage estimate, and integrate the first \(i-1\) stages with their
uniform \(\rho\) mass bound. This proves
\[
 \int |m_i+(r_i-S)n_i|^\ell\,dW_K\le\rho^K L_\ell.
\]
No factor \(L_\ell\) is paid at the other \(K-1\) interactions.
The elementary sum inequality is subadditivity when
\(0<\ell\le1\), and convexity with factor \(K^{\ell-1}\) when
\(\ell>1\). It gives precisely RLM6:
\[
 \int |Z_K|^\ell\,dW_K
 \le \rho^K L_\ell K^{\max(1,\ell)}.
\]
This polynomial in \(K\) is summable for every fixed strict
\(\rho<1\). Its constant can diverge as \(\rho\uparrow1\), which the
candidate permits. There is no smallness condition on \(L_\ell\).

## 3. The Fourier bound and actual density identification

A probability receiver has \(|\widehat\eta|\le1\) and
\(A_\ell\ge1\). The triangle and power-sum inequalities give
\[
 (1+|a\xi|)^\ell|\widehat\eta(a\xi+Z)|
 \le C_\ell(A_\ell+|Z|^\ell).
\]
This proves RLM8. The initial spatial factor has modulus at most
the total variation \(M\) independently of its shifted frequency.
The zero-word term pays \(MA_\ell\); summing all higher words using
the preceding two estimates proves RLM9 with exactly the displayed
dependence on \(\rho,L_\ell,A_\ell\).

FMP identifies the absolutely convergent series with the actual
full-activity law. Tonelli applies to its nonnegative majorants.
There is no interchange of a conditional-density assumption with
the word construction.

For \(t-S\ge h>0\), RLM9 gives a uniform bound by
\(C(1+h|\xi|)^{-\ell}\). Its square is integrable on
\(\mathbb R^d\) if \(\ell>d/2\), and after multiplication by
\((1+|\xi|^2)^u\) if \(u<\ell-d/2\). Plancherel, or the elementary
uniqueness of Fourier transforms as distributions, identifies the
finite actual spatial measure with an \(L^2\), respectively \(H^u\),
density. If \(\ell>d\), ordinary Fourier inversion gives a bounded
continuous density. These conclusions are at every strictly positive
age in the asserted moment class, not merely an almost-everywhere
time statement. Signed initial measures are handled by the existing
Markov linear extension and its total-variation contraction.

## 4. Exponential moments

For \(0\le\theta\le a\) and \(x\ge0\), convexity in the parameter gives
\(e^{\theta x}\le1+(\theta/a)(e^{ax}-1)\).
Because \(\Gamma\) is a subprobability,
\[
 \int e^{\theta|\zeta|^\gamma}\,d\Gamma
 \le (1-\theta/a)\Gamma(\mathbb R^{2d})+(\theta/a)B
 \le1+(\theta/a)(B-1).
\]
The argument also remains valid if the chosen bound \(B\) is below
one. For sufficiently small positive \(\theta\le\min(a,b)\),
strict reserve gives \(\rho B_\theta<1\).

When \(0<\gamma\le1\),
\(|Z_K|^\gamma\le\sum_i|\zeta_i|^\gamma\).
Sequential full-clock integration then bounds the exponential
word moment by \((\rho B_\theta)^K\). The inequality
\[
 |(t-S)\xi|^\gamma
 \le |(t-S)\xi+Z_K|^\gamma+|Z_K|^\gamma
\]
and \(\theta\le b\) give RLM11. This separate exponential argument
correctly pays a multiplicative one-stage constant, while choosing
its small exponent preserves the geometric contraction.

For the specified fixed Student receiver, the Fourier representation
has the form
\[
 C\int_0^\infty s^{p-1-d/2}
              e^{-s-|\zeta|^2/(4s)}\,ds,\qquad p>d/2.
\]
Splitting the exponent in half and applying the arithmetic-geometric
mean inequality leaves \(e^{-|\zeta|/2}\) times an integrable gamma
factor. Thus the claimed exponential Fourier decay is valid for this
receiver. Polynomial decay of all orders also follows from its
integrable derivatives.

## 5. Scope of source mixtures and remaining obligations

A mixture over actual birth times may be integrated only with
uniform bounds on the shifted moment
\(m+(r-S)n\), on the receiver Fourier norm, and on the positive-age
buffer used in a uniform density conclusion. Unnormalized birth
masses then enter linearly. Unbounded spatial labels with outgoing
\(\zeta=0\) need not have a finite shifted moment at a later \(S\):
their shift is \(-Sn\). The candidate states this limitation
explicitly.

MOST_FRAGILE_STEP_RECONSTRUCTED: the desired shifted-label moment is
inserted at one specified interaction, while all later and earlier
interactions retain only their uniform full-clock subprobability
bounds. This produces \(\rho^K L_\ell\), followed by a polynomial
sum cost, rather than \((\rho L_\ell)^K\). It uses neither independence
of true waiting times nor bounded spatial-label support.

SOURCE_AND_HYPOTHESIS_CHECKS: the candidate hash was verified; the
FMP exact outgoing-symbol formula, nonzero-start-time clause,
contraction, and actual expansion were reopened. The initial product
factor was reconstructed directly from them, so no unchecked DWG
extension is needed for this audit. All full stable tails and the
true original initial receiver remain in the argument.
