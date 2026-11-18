# SC-RSE30-A2 — Independent audit of range entropy and low-risk age payment

**18 November 2026.** Source RSE30 version 2,
`4ca0de1988aad792de38da0a1d82f4e17e2cfc2b`,
`communication_range_semiconvex_native_entropy_low_risk_ages.md`.
Version 1 `d9d89e626ee43231f2849e34f79695d2c80f86f6` had the same age integration with a weaker valid \(p^{-1}\) entropy factor.

**Verdict: NO_GAP_FOUND in the complete native negative-part bound, endpoint entropy improvement, low-risk age integration, actual age-channel copy payment, and weighted-ledger sign.** The moderate-risk native comparison remains open.

## 1. Range and semiconvexity are applied to the same full current

The actual \(u_\pm\le U\) gives the paired lower bound \(-(1+U)\).
The exact scalar logarithmic minimum, combined with Gaussian-mixture
log-semiconvexity, gives \(-C\theta^{-1}r^{-2/\sigma}|w|^2\).
Taking their better lower bound before integration is valid and
retains the original even row. The full stable radial integral has
the stated exponents \(\sigma/2\) and \(1-\sigma/2\). Its negative
part is integrable without a surviving-mark restriction. A positive
actual height clock is not consumed.

This range estimate was independently reconstructed in RCG30
`66a010624f69a32bda49b54b3affccc564a20843`; it agrees with RSE's
normalization up to the explicitly structural pairing constant.

## 2. The endpoint entropy and its uniform-p simplification

RHC at exponent \(\omega_i\) gives
\[
 \int e^{\omega_iU_i}\,dW_i
 \le(g_*M_i)^{\omega_i}V_{1-i}^{\omega_{1-i}},
 \qquad W_i(1)=E.
\]
Jensen gives the exact mean-height bound with
\(\omega_i^{-1}\log(M_{\rm geom}/E)\).
The two concavity steps, including the color weights, turn its sum
into
\[
 E[1+H_{\rm mass}+2\log(M_{\rm geom}/E)]^\eta.
\]
No \(1/p\) remains. The v2 simplification is also correct:
\[
 H_{\rm mass}+2\log(M_{\rm geom}/E)
 =\log g_*+\sum_i\omega_i\log M_i+\log M_{\rm geom}-2\log E
 \le2\log(g_*/E),
\]
using \(M_i\le1\) and \(M_{\rm geom}\le g_*\).

## 3. Cap, small-age power, and seed remainder

For \(0<\eta<1\),
\[
 h_\eta(x)=x[1+\log(M_0/x)]^\eta
\]
is increasing and concave on \((0,M_0]\), extends continuously by
zero at zero, and is subadditive on sums within that interval.
Indeed, writing \(L=1+\log(M_0/x)\ge1\), its first derivative is
\(L^{\eta-1}(L-\eta)>0\), and its second derivative is negative.

On low-risk ages,
\[
 E_r/M_0\le\min(e^{-X},r^s)+\zeta^p
\]
in the OAC age range. The argument of \(h_\eta\) stays within its
domain because \(e^{-X}+\zeta^p\le1\). Thus the source's separation
of the seed contribution is legitimate.

At \(r_X=e^{-X/s}\), the small-age part is exactly the substitution
\[
 \int_0^{r_X}r^s[1+s\log(1/r)]^\eta{dr\over r}
 ={1\over s}\int_X^\infty e^{-t}(1+t)^\eta dt,
\]
bounded by \(C_\eta s^{-1}e^{-X}(1+X)^\eta\).
The remaining capped logarithmic length below age one is at most
\(X/s\), and the portion above \(r_0\) contributes
\(\log_+(R/r_0)\). Extending the nonnegative comparison functions below
the actual \(r_f\) does not invoke the actual OAC theorem there.
The seed factor and its complete logarithmic age length in (15) are
correct. The same proof applies when a displayed piece of the
interval is empty.

## 4. The copy uses the true common age channel

For fixed physical time, the weighted priors are independent of the
prospective age. The genuine RPG/GMA channel therefore makes \(E_r\)
nondecreasing. Its low-risk ages form an initial interval. The
nonnegative Gaussian/fresh-Poisson production is at most
\(C_\sigma E_r'\) in the measure sense, so its integral on that
interval is bounded by \(C_\sigma M_0e^{-X}\).
This remains true if the actual age interval starts after zero.

The accumulated-seed transport is a separate signed term. RSD's
\(\zeta^p/r\) bound is kept and integrated, rather than being
misidentified with positive Markov production. Combining it with
the native negative-part integral gives exactly (17).

The selection of low-risk ages is a split of an already defined
deterministic expectation/current integral. It neither changes a
physical path law nor assigns a new intensity to a selected
trajectory. Positive clock measures may be retained or dropped on
either part.

## 5. Weighted sign and limits

Because \(r=T-t\),
\(d_t r^{-\gamma}=+\gamma r^{-\gamma-1}dt\).
Thus the \(\gamma E/r\) term in (18) has the favorable sign for the
fine-minus-coarse contradiction. The source does not claim that its
nonlinear entropy clock is a fixed coefficient, nor that a
\(c\)-dependent OAC exclusion age can be held fixed in a later
small-\(c\) comparison.

At fixed declared \(s,r_0,\theta,c,p,T_*\), the seed remainder
vanishes under the stated exponential seed/floor schedule. Any
further parameter changes must retain those dependencies. The
proved low-risk payment supplies no sign on the moderate-risk
complement and does not resolve the target.
