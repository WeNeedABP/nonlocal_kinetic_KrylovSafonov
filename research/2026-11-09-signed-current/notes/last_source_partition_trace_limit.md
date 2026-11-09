# The last-source positive-age square has an actual jump-trace limit

Date: 2026-11-09 UTC. Author: `/root/receiving_trace`.
Abbreviation: LSTL.
Status: **written auxiliary proof; independent audit requested**.

This note resolves the instantaneous limit left open in
`research/2026-11-08-endpoint-communication/notes/positive_age_receiving_trace_followup.md`
in the stated common-law setting. The proof uses the càdlàg ordinary posterior
and receiving trace of OPRT, not componentwise absolute continuity or a
uniform continuity modulus of a Borel score. Copied transfer and spatial
communication are not conclusions.

## 1. Fixed law, source, and partition

Use one common actual Hunt family \(Q\), with immutable tag \(I\), ordinary
tagged laws \(\mu_t^i\), posterior \(b_t\), and risk \(r(t)\), as in OPRT.
Fix one genuine deterministic source \(f(t)G_t\), its exact independent-clock
interlacing with residual family \(R\), and a strict prefix \([0,T]\) on which
\(F_T=\int_0^T f(t)dt<\infty\). The actual source events \(S_k\) therefore
have finite expected number. The physical law, source protocol, tag, and
posterior remain fixed throughout the partition limit.

Let \(\pi_n\) be deterministic finite partitions of \([0,T]\) whose maximum
cell length tends to zero. For a cell \((a,b]\), put
\(F_{u,b}=\int_u^bf\), and let

\[
\nu_{u,b}^i=\mu_u^iG_uR_{u,b},\qquad
\beta_{u,b}=d\nu_{u,b}^1/d\nu_{u,b}.
\]

Define the weighted combined positive-age square

\[
J_n=\sum_{(a,b]\in\pi_n}\int_a^b f(u)e^{-F_{u,b}}
 \int\mu_u(dz)G_u(z,dz')R_{u,b}(z',dz'')
 [b_u(z)-b_b(z'')]^2du.
\tag{LSTL1}
\]

The audited last-source identity gives
\(J_n\le r(T)-r(0)\). The following result identifies its limit:

\[
\lim_{n\to\infty}J_n
=\mathbb E\sum_{S_k\le T}|\Delta B_{S_k}|^2
=\int_0^T f(u)\!\int\mu_u(dz)G_u(z,dz')
 [b_u(z)-b^{\rm tr}(u,z')]^2du.
\tag{LSTL2}
\]

Here \(B\) is the OPRT càdlàg modification of \(b_t(Z_t)\), and
\(b^{\rm tr}\) is its canonical future receiving trace. In particular this
source energy is at most \(r(T)-r(0)\).

## 2. An exact path representation of each partition square

On an actual path, mark the **last** source event in each nonempty cell
\((a,b]\). The independent-clock interlacing representation implies

\[
J_n=\mathbb E\sum_{(a,b]\in\pi_n}
 \sum_{S_k\in(a,b]}
 \mathbf1_{\{\text{no source in }(S_k,b]\}}
 [B_{S_k-}-B_b]^2.
\tag{LSTL3}
\]

To reconstruct this equality, condition at the true source event \(u\).
Its incoming Palm measure is the ordinary \(\mu_u\), its true receiving
kernel is \(G_u\), and absence of a later source before \(b\) has probability
\(e^{-F_{u,b}}\). Conditional on that absence, the continuation is exactly
\(R_{u,b}\). These are the same factors as LSTL1. The equality of the incoming
score with \(B_{S_k-}\) follows from OPRT's predictable compensation argument;
the endpoint \(b_b(Z_b)=B_b\) holds simultaneously at all endpoints of the
countably many deterministic partitions. No arbitrary random-time endpoint
version is substituted.

Because there are finitely many source events on \([0,T]\) almost surely,
every one of them is eventually the only event in its partition cell. Its
right endpoint tends to that event time from the right. Càdlàg right
continuity yields \(B_{b_n(S_k)}\to B_{S_k}\). Hence the random sum in
LSTL3 converges pathwise to \(\sum_{S_k\le T}|\Delta B_{S_k}|^2\). Every
summand is at most one, and the whole sum is bounded by the integrable
source count \(N_T\). Dominated convergence proves the first equality in
LSTL2. Its second equality is OPRT's compensated trace identification.

For locally integrable \(f\), absolute continuity of the integral implies
\(\max_{(a,b]\in\pi_n}\int_a^bf\to0\) whenever the maximum cell duration
tends to zero. Thus the weighted and unweighted versions of LSTL1 have the
same limit: their difference is bounded by
\((e^{m_n}-1)J_n\), with \(m_n=\max\int_a^bf\to0\).

## 3. The endpoint refit converges separately

Let

\[
\beta_u=d(\mu_u^1G_u)/d(\mu_uG_u)
\]

be the genuine instantaneous birth posterior. For a component with birth at
\(u\) and residual continuation to \(b\), define

\[
D_{\rm res}(u,b)=r(\mu_uG_uR_{u,b})-r(\mu_uG_u)\ge0.
\]

The exact common-channel and projection identities split LSTL1 into three
nonnegative terms:

\[
J_n=\sum_{(a,b]\in\pi_n}\int_a^b f(u)e^{-F_{u,b}}
 \left[D_{G_u}(\mu_u)+D_{\rm res}(u,b)
 +\int(\beta_{u,b}-b_b)^2d\nu_{u,b}\right]du.
\tag{LSTL4}
\]

For each fixed birth time \(u<T\),

\[
D_{\rm res}(u,u+h)\longrightarrow0\quad(h\downarrow0).
\tag{LSTL5}
\]

This is right continuity of Bayes risk at the initial time of the residual
family started with the fixed tagged birth law \(\mu_uG_u\). One direct proof
uses its own future sigma-fields: right-continuity of its phase paths recovers
the initial state from all strictly later times, so increasing-filtration
martingale convergence identifies the posterior limit with \(\beta_u\).
Equivalently, approximate \(\beta_u\) in \(L^2(\mu_uG_u)\) by bounded
continuous functions and use stochastic right continuity plus the variational
formula for risk. No rate uniform in the birth law or in \(u\) is required.

Since \(0\le D_{\rm res}\le1/4\), dominated convergence against the finite
measure \(f(u)du\) makes the residual term in LSTL4 tend to zero. The first
term tends to \(\int_0^Tf(u)D_{G_u}(\mu_u)du\). Subtract these limits from
LSTL2 and use OPRT21 to obtain

\[
\begin{aligned}
&\lim_{n\to\infty}
\sum_{(a,b]\in\pi_n}\int_a^bf(u)e^{-F_{u,b}}
 \int(\beta_{u,b}-b_b)^2d\nu_{u,b}\,du\\
&\qquad=\int_0^Tf(u)\int
 [\beta_u(z')-b^{\rm tr}(u,z')]^2(\mu_uG_u)(dz')\,du.
\end{aligned}
\tag{LSTL6}
\]

Again the unweighted endpoint-refit expression has the same limit. Thus the
ordinary endpoint refit in the old note converges to the **birth-to-ordinary
receiving-trace refit**, with no componentwise density claim.

## 4. Limiting order and exclusions

First fix the actual common law (and any native field index), the genuine
source protocol, and a strict finite-clock prefix. Only then refine the
partition. The convergence above has no uniform rate in that law or source.
An infinite terminal clock is handled afterwards by increasing the strict
prefix and using the nonnegative source energy bound. A native-family limit
may be taken only after these identities are established for each actual
law. A partition chosen with a changing law is not automatically covered.

The result identifies the precise instantaneous limit of the old combined
last-source square and its refit term. It does not identify the positive-age
source populations with another copied population, make the trace continuous,
or produce same-time spatial overlap. A copied receiving score still requires
its own exact transfer argument.

Exact dependencies:

- OPRT version 2, `ordinary_posterior_cadlag_receiving_trace.md`, blob `a9dd08ffc0b91c0c3b73cabe93f90fd544fe4547`: càdlàg posterior, incoming compensation, and outgoing trace.
- Finite-cell follow-up, blob `d9f2d4d359e0e77030599d850fe99c5595254f7b`, and its independent scoped reconstruction `../audits/receiving_trace_audit_positive_age_last_source.md`, blob `4a78dab5d52ed502657ffebafa595c1042b875f2`.
- USC/HPI exact independent-clock interlacing and common residual family, retained as hypotheses. No inference from a shared formal generator replaces this identity.
