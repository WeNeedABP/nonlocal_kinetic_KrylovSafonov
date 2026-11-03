# Independent audit of weighted terminal covariance

Date: 2026-11-03. Auditor: /root/communication.
Verdict: **NO_GAP_FOUND in the stated original-law scope**.

Complete frozen source:
pairing_weighted_terminal_covariance.md (WPC),
ef9838c4db8294f9d8ab31d6b5c99683bf64f41b.
NPE, NPF, BGS and SBG were independently reconstructed earlier in
this window. This receipt checks the terminal-weight extension,
including its normalization and source/current limitations.

## AWP1. The weighted posterior is legitimate without a changed process

The assumptions \(0\le\mathfrak a\le1\),
\(E\mathfrak a>0\), and \(E[\mathfrak a|V_T|^2]<\infty\)
make the selected phase measure finite with finite second moment.
The observation noise is independent of the entire original path
and all auxiliary randomness entering \(\mathfrak a\).

Positive bounded-score convolution therefore gives a positive
selected output density and finite continuous posterior moments.
The likelihood ratio of the selected posteriors at two outputs has
the same bounded-score comparison as for an ordinary probability.
The total selected mass cancels from the posterior mean and
covariance, but is retained in the later probability estimates.

The terminal weight is never revealed to the physical filtration.
The posterior function determined by its joint law is a fixed
function. Evaluating that function at the focal center, which uses
only the left history and independently revealed noise, does not
reveal a future path event. Thus the selected graph used in BGS is
lawfully known at the left endpoint.

## AWP2. The correlated residual is paid in the selected measure

For \(R=V_T-m_{\mathfrak a}(Q)\), the range assertion and pointwise
pseudoinverse Cauchy inequality hold for
\(\mathfrak a\,dP\)-almost every realization. The precise identity is
\[
 E[\mathfrak a\,R^T\Sigma_{\mathfrak a}(Q)^+R
                         \,1_{\{Q\in dy\}}]
 =\rho_{\mathfrak a}(y)
                 \operatorname{rank}\Sigma_{\mathfrak a}(y)\,dy.
\]
It does not assert an unweighted conditional bound for that
Mahalanobis residual.

Combining this identity with the two local Loewner comparisons
gives WPC11 exactly, even though the minimum eigenvector at the
focal center depends on the realized left history. This is the
necessary replacement for an invalid independence argument.

## AWP3. Both sides of the probability argument use the original row

The mass parameter in WPC12 is the UNNORMALIZED selected mass
\(\mathfrak m=E[\mathfrak a1_{\{Q\in E\}}]\).
The original maximal estimates pay the two motion bad events by
\(\mathfrak m/16\) each. Their selected masses are no larger,
because \(\mathfrak a\le1\). No maximal estimate for a terminally
conditioned process is used.

The good event uses the true \(V_T\), whose selected second moment
is finite, and therefore needs no clipping-core event. The graph
and BGS matrix calculation are the NPE calculation with that
event removed. The mixing cancellation
\[
 M c_0^{1+1/\sigma}=M_0c_{00}^{1+1/\sigma}
\]
still holds. Conditional PTC bounds the ORIGINAL probability of
the good event, and hence its selected mass, by
\(\mathfrak m/4\). The lower ledger is
\[
 E[\mathfrak a1_{\mathcal G_E}]
 \ge\frac78\mathfrak m
       -(1+d e^{4A})\eta_E/\epsilon^2.
\]
These inequalities give WPC4 with precisely the selected-mass
power \(1+p_*\).

In the small-floor case, SBG completes the already transformed
velocity with an independent finite tail. The original graph
event, path and terminal weight remain unchanged on the
no-added-tail event. Its bounded multiplicative cost is the same
as in SBG. No source POSTfuture is replaced.

## AWP4. Mass factors and full-tail use are correct

The sublevel mass bound is
\[
 \int_{\{\zeta_{\mathfrak a}\le u\ell^{a_*}\}}
       \rho_{\mathfrak a}
 \le\min(M_{\mathfrak a},Cu^{1/p_*}).
\]
Splitting layer cake at
\(u=(M_{\mathfrak a}/C)^{p_*}\) gives
\[
 \int\rho_{\mathfrak a}\zeta_{\mathfrak a}^{-q}
 \le C_q M_{\mathfrak a}^{1-p_*q}\ell^{-a_*q},
 \qquad 0<q<1/p_*.
\]
The positive exponent of the selected mass and the absence of an
endpoint claim are correct. Local output-mass comparison then
gives the density-weighted pointwise floor WPC20.

For \(\mathfrak a=e^{-|V_T|^2}\), the selected second moment is
finite at every stable order, even if the ordinary second moment
is infinite. This is a weighted statement about the original
future, not a claim that its normalized tilted dynamics retain
the original characteristics.

The conditional increment variant follows after the known
Galilean translation. The original weak stable maximal estimate
gives positive selected mass for the scale-normalized Gaussian
weight. The internal focal interval remains available and only
independent observation noise is revealed.

For a bounded weight \(a\le C\), applying WPC to \(a/C\) gives,
in unnormalized notation,
\[
 \int_E\rho_a\zeta_a
       \ge c C^{-p_*}m_a(E)^{1+p_*}\ell^{a_*},
\]
and the inverse moment bound gains the factor
\(C^{p_*q}\). These are the normalization costs referred to in
WPC5; a count/source-age weight does not escape them.

## AWP5. Current statements do not follow merely from weighting

The Gaussian terminal weight makes velocity moments finite.
It does not make the relative generator \(L_Kw/w\) bounded
throughout velocity space. WPC does not claim that relative
bound. Absolute moment-current sources may instead be estimated
using the bounded \(C^2\) test functions \(w\) and \(vw\), with
their genuine source terms retained.

Likewise, the inverse covariance is allowed to deteriorate with
the observation scale and selected output density. The theorem
does not give a favorable EWR sign, a density for the original
phase law, or a two-color overlap. Its stated contribution is the
actual selected-output covariance estimate and inverse-moment
control under arbitrary bounded terminal weighting.

Supporting frozen versions:

- NPE 9005fc548032506f1174921393f8c27a690c06a6; audit
  8e3b44965eda6d8393d86719648fac0a42eae1cd.
- NPF 2f3fe17c8d1cc49384ed7af5d26b5012b341344f; audit
  3a54b62495cfc40b2fc0c6e32796b98190ec7544.
- BGS a935b84da29d86a1e3d7c55344cef92f1fe33aad; audit
  1c654667c113c3419eb612ed82a242623f896319.
- SBG 0bd2280dd819daf034483a513641f8f91fe6c024 plus correction
  8ca8aa822c4a52996c8dd7b7f9edd231b0f4fec4 and combined audit
  24ac6ea0a75ae8f2fcb5659db9c0fe6f941baaf3.
