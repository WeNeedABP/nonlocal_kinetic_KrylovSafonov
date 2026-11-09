# Audit of the ordinary positive-age last-source square

Date: 2026-11-09 UTC. Reviewer: `/root/receiving_trace`.

CANDIDATE_VERSION: `research/2026-11-08-endpoint-communication/notes/positive_age_receiving_trace_followup.md`, Git blob `d9f2d4d359e0e77030599d850fe99c5595254f7b`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate worker read the frozen note, UBG, HPI and CBRF and reconstructed the mixture identities below. This is a scoped written review, not formal verification or a whole-target review.

SCOPE_CHECKED_AND_NOT_CHECKED: finite-rate strict-prefix one-source and last-source identities, integrated posterior-version independence, and deterministic partition summation are checked. The common physical/residual interlacing family is an input from USC/HPI. No instantaneous posterior trace, receiving absolute continuity, quantitative spatial overlap, or unrestricted Hölder conclusion is checked or asserted.

VERDICT: NO_GAP_FOUND in the stated finite-cell scope. The source explicitly leaves the instantaneous limit open.

## Reconstructed proof

For a finite tagged pair \(\xi=(\xi^0,\xi^1)\), let \(\xi=\xi^0+\xi^1\), \(b_\xi=d\xi^1/d\xi\), and \(r(\xi)=\int b_\xi(1-b_\xi)d\xi\). Suppose \(\bar\xi=\int \xi_c\,\pi(dc)\). Conditional least squares, using a jointly measurable version of \(b_{\xi_c}\), gives

\[
r(\bar\xi)=\int r(\xi_c)\,\pi(dc)
 +\int\!\int (b_{\xi_c}-b_{\bar\xi})^2d\xi_c\,\pi(dc).
\]

This follows by expanding \((i-b_{\bar\xi})=(i-b_{\xi_c})+(b_{\xi_c}-b_{\bar\xi})\) and conditioning on the component endpoint. It applies to probability tagged pairs whose tag masses are unchanged by each common channel.

Write \(F_{a,b}=\int_a^b f\). Independent-clock interlacing gives the actual last-source decomposition, for either tag,

\[
\mu_t^i=e^{-F_{s,t}}\mu_s^iR_{s,t}
 +\int_s^t f(u)e^{-F_{u,t}}\mu_u^iG_uR_{u,t}\,du.
\]

The incoming \(\mu_u\) is ordinary: the past before the last source is unrestricted, while absence of future source events has probability \(e^{-F_{u,t}}\) independently of the past. The deterministic weights sum to one because
\(e^{-F_{s,t}}+\int_s^t f(u)e^{-F_{u,t}}du=1\).

Let \(\nu_u=\mu_uG_uR_{u,t}\), with posterior \(\beta_u\). The common channel \(K_u=G_uR_{u,t}\) satisfies

\[
r(\nu_u)-r(\mu_u)=\int\mu_u(dz)K_u(z,dz'')
 [b_u(z)-\beta_u(z'')]^2.
\]

Its orthogonality with the endpoint refit gives

\[
\int\mu_u(dz)K_u(z,dz'')[b_u(z)-b_t(z'')]^2
=r(\nu_u)-r(\mu_u)+\int(\beta_u-b_t)^2d\nu_u.
\]

Indeed \(E[b_u(Z_u)\mid Z_t=z'',\text{this component}]=\beta_u(z'')\). The full mixture identity, \(r(\mu_u)\ge r(\mu_s)\), and \(r(\mu_sR_{s,t})\ge r(\mu_s)\) consequently imply

\[
\int_s^t f(u)e^{-F_{u,t}}
 \int\mu_u(dz)G_u(z,dz')R_{u,t}(z',dz'')
 [b_u(z)-b_t(z'')]^2du
 \le r(\mu_t)-r(\mu_s).
\tag{LST}
\]

Every discarded term is nonnegative. In particular no difference between ordinary and clock-conditioned incoming populations is estimated by an unbounded source-rate factor.

The earlier exactly-one-source identity follows from the same mixture formula applied to the entire clock history on \([s,t]\), retaining the component density \(e^{-F_{s,t}}f(u)du\). The incoming law is then correctly \(\mu_sR_{s,u}\), not \(\mu_u\).

## Version and partition checks

The correct domination is

\[
\int_s^t f(u)e^{-F_{u,t}}\nu_u\,du\le\mu_t.
\]

It makes the integrated refit independent of the chosen \(\mu_t\)-almost-everywhere posterior version. It does not imply \(\nu_u\ll\mu_t\) for every fixed \(u\); continuous mixtures can have singular components. The original note retains exactly this distinction.

Summing LST over any deterministic partition telescopes its right side. On a strict prefix the clock is integrable, so the partition can be refined to make both its maximum duration and maximum clock mass \(m\) tend to zero. Removing \(e^{-F_{u,t}}\) on a cell costs at most \(e^m\). Thus the unweighted sum remains bounded by \(e^m[r(\mu_T)-r(\mu_0)]\). No continuity of \(b_t\) on another measure is used.

## Most fragile step and remaining obligation

MOST_FRAGILE_STEP_RECONSTRUCTED: the two squares combine by orthogonality under the single joint component \(\mu_u(dz)G_u(z,dz')R_{u,t}(z',dz'')\), and the ordinary law \(\mu_u\) appears only in the exact last-source decomposition. This is not a substitution into the exactly-one-source formula.

SOURCE_AND_HYPOTHESIS_CHECKS: USC/HPI exact common interlacing and deterministic source rates are retained as inputs. UBG's own-measure Bayes identity is directly reconstructed. No density, uniqueness of a martingale problem, or coefficient regularity is added.

ISSUES: no defect in the stated finite-cell claim. The open limiting step remains substantive: as the terminal age tends to zero, neither weak phase continuity nor LST alone identifies \(b_t\) on the instantaneous receiving Palm measure. A future result must define and identify that receiving trace, or formulate a closed estimate entirely in terms of the positive-age squares.
