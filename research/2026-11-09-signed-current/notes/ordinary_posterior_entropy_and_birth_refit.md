# Ordinary posterior entropy dissipation and the true birth refit

Date: 2026-11-09 UTC. Author: `/root/receiving_trace`.
Abbreviation: OPE.
Status: **written auxiliary corollary; independent audit requested**.

Use OPRT's common actual Hunt family, immutable binary tag, ordinary posterior
\(b\), càdlàg modification \(B_t\), canonical receiving trace \(b^{\rm tr}\),
and actual full jump row \(q\nu\). The physical law is unchanged. This note
pays a posterior relative-entropy receiving refit; it does not identify two
different phase priors after a mixed spatial observation.

## 1. Finite smooth convex functions

For a convex \(C^2\) function \(\Psi\) on a neighborhood of \([0,1]\), define

\[
D_\Psi(a,c)=\Psi(a)-\Psi(c)-\Psi'(c)(a-c)\ge0.
\]

The order is **incoming first, receiving second**. At deterministic
\(s<t\), the reverse conditional expectation
\(\mathbb E[B_s\mid\mathcal G_t]=B_t\) gives

\[
\mathbb E D_\Psi(B_s,B_t)
=\mathbb E\Psi(B_s)-\mathbb E\Psi(B_t).
\tag{OPE1}
\]

Summing over a deterministic partition telescopes exactly. As its mesh tends
to zero, retain a finite set of physical jump times and use the càdlàg limits
at the endpoints of their containing cells. Continuity of \(D_\Psi\), followed
by the supremum over finite jump sets and Fatou, gives

\[
\mathbb E\sum_{0<s\le T}D_\Psi(B_{s-},B_s)
\le\mathbb E\Psi(B_0)-\mathbb E\Psi(B_T).
\tag{OPE2}
\]

No forward semimartingale chain rule for \(B\) is required. OPRT's incoming
and receiving identifications at actual cutoff jumps and monotone cutoff
removal now prove

\[
\int_0^T\!\int\mu_t(dz)\!\int q(t,z,w)
 D_\Psi\bigl(b(t,z),b^{\rm tr}(t,z+(0,w))\bigr)\nu(dw)dt
\le\mathbb E\Psi(B_0)-\mathbb E\Psi(B_T).
\tag{OPE3}
\]

The inequality retains all physical jumps and their true post states.
Any continuous posterior dissipation is simply not part of this nonnegative
jump subbudget.

## 2. Binary relative entropy, including boundary values

Let

\[
\Psi(a)=a\log a+(1-a)\log(1-a),\qquad 0\log0=0,
\]

and \(H_t=\mathbb E[-\Psi(B_t)]=H(I\mid Z_t)\). Its Bregman divergence is

\[
\operatorname{kl}(a\Vert c)
=a\log\frac a c+(1-a)\log\frac{1-a}{1-c},
\tag{OPE4}
\]

with the standard extended values: a positive numerator over zero gives
infinity, and matching zero terms contribute zero. To justify endpoints,
use

\[
\Psi_\varepsilon(a)
=(a+\varepsilon)\log(a+\varepsilon)
 +(1-a+\varepsilon)\log(1-a+\varepsilon).
\]

For fixed \(\varepsilon>0\), OPE3 applies. Moreover
\(\Psi_\varepsilon''(a)=(a+\varepsilon)^{-1}
+(1-a+\varepsilon)^{-1}\) increases as \(\varepsilon\downarrow0\).
The integral representation of the Bregman remainder therefore shows
\(D_{\Psi_\varepsilon}(a,c)\uparrow\operatorname{kl}(a\Vert c)\), including
the extended boundary values. The bounded continuous functions
\(\Psi_\varepsilon\) converge uniformly on \([0,1]\) to \(\Psi\). Monotone
convergence on the left and bounded convergence on the right give

\[
\int_0^T\!\int\mu_t(dz)\!\int q(t,z,w)
 \operatorname{kl}\bigl(b(t,z)\Vert b^{\rm tr}(t,z+(0,w))\bigr)
 \nu(dw)dt
\le H_T-H_0.
\tag{OPE5}
\]

Thus the inequality itself rules out positive marked mass on incompatible
zero/one receiving traces. This is a posterior support statement on the
actual receiving measure, not absolute continuity of that phase measure
relative to ordinary occupation.

For the native near-bit law, suppose \(r(T)=\mathbb E B_T(1-B_T)\le D\).
Put \(e_T=\mathbb E\min(B_T,1-B_T)\le2D\). The binary entropy
\(h(a)=-\Psi(a)\) is symmetric and concave; hence
\(H_T\le h(e_T)\). For \(D\le1/8\), this is at most
\(C D\log(e/D)\). Enlarging \(C\) covers the remaining bounded range.
Consequently

\[
0\le H_T-H_0\le C D\log(e/D).
\tag{OPE6}
\]

The conditional entropy is nondecreasing under the common physical family;
this also follows directly from OPE1. OPE5 extends to the genuine terminal
time by increasing strict prefixes and nonnegativity, whenever the native
terminal entropy bound is available.

## 3. Exact decomposition at a genuine source birth

Let \(f(t)G_t\) be a genuine deterministic source dominated by the physical
row, and put \(\nu_t=\mu_tG_t\) and
\(\beta_t=d(\mu_t^1G_t)/d\nu_t\). Conditional on the receiving phase under
the joint source measure, the mean of \(b_t(z)\) is \(\beta_t(z')\). Therefore
the Bregman Pythagorean identity is

\[
\begin{aligned}
&\int\mu_t(dz)G_t(z,dz')
 D_\Psi(b_t(z),b^{\rm tr}(t,z'))\\
&\quad=\int\mu_t(dz)G_t(z,dz')D_\Psi(b_t(z),\beta_t(z'))
 +\int\nu_t(dz')D_\Psi(\beta_t(z'),b^{\rm tr}(t,z')).
\end{aligned}
\tag{OPE7}
\]

For smooth \(\Psi\), expand both sides and use that conditional mean. For
entropy, use the same \(\Psi_\varepsilon\) limit; both right-hand terms are
nonnegative and converge monotonically. The first term is the Shannon
information loss in the true birth channel:

\[
\mathcal D^{\rm ent}_{G_t}(\mu_t)
=H(I\mid Z_t\text{ after }G_t)-H(I\mid Z_t\text{ before }G_t).
\]

Consequently the source-weighted ordinary receiving refit is paid together
with that birth loss:

\[
\int_0^T f(t)\left[
 \mathcal D^{\rm ent}_{G_t}(\mu_t)
 +\int\nu_t(dz')\operatorname{kl}
   (\beta_t(z')\Vert b^{\rm tr}(t,z'))\right]dt
\le H_T-H_0\le C D\log(e/D).
\tag{OPE8}
\]

Disjoint genuine channels sum within the same budget. No term of the form
\(\int f(t)H_tdt\) or \(\int f(t)r(t)dt\) is introduced, so a divergent
terminal source clock is not multiplied by a persistent baseline.

## 4. Precisely what survives a subsequent observation

Fix a source time and let \(C\) be any common probability observation kernel
applied to the receiving phase. Under the SAME receiving prior \(\nu=\mu G\),
define

\[
\beta_C(o)=\mathbb E_\nu[\beta(Z')\mid O=o],\qquad
v_C(o)=\mathbb E_\nu[b^{\rm tr}(Z')\mid O=o].
\]

Joint convexity of binary relative entropy (or the elementary log-sum
inequality) gives

\[
\int\nu C(do)\operatorname{kl}(\beta_C(o)\Vert v_C(o))
\le\int\nu(dz')\operatorname{kl}(\beta(z')\Vert b^{\rm tr}(z')).
\tag{OPE9}
\]

For clarity, this is conditional Jensen under the probability law of the
receiving state given its observation. It requires neither phase densities
nor identical observation kernels at different physical times. An observation
depending on the current time or copy parameter is permissible pointwise,
provided it is the SAME channel for the two labels in this comparison.

Let \(u_C=\mathbb E_\mu[b(Z)\mid O]\) instead denote the ordinary copied
posterior under the incoming prior \(\mu\). OPE9 does **not** replace
\(v_C\) by \(u_C\). The remaining quantity is the refit of the same physical
field \(b^{\rm tr}\) when its phase prior changes from \(\mu\) to \(\mu G\).
Mixed spatial observations can preserve that discrepancy even if the physical
field has zero vertical jump energy. Thus OPE9 pays one exact receiving
trace-to-birth component of copied refitting, not the full copied covariance.

## Exact dependency and next use

The common-family, version and cutoff arguments are those of OPRT version 2,
`ordinary_posterior_cadlag_receiving_trace.md`, blob
`a9dd08ffc0b91c0c3b73cabe93f90fd544fe4547`. The present proof reconstructs
the convex deterministic-partition step, entropy endpoint limit, birth
decomposition and receiving-prior observation contraction.

Next executable use: insert OPE8--9 into a proposed signed coefficient-risk
potential while retaining the separate \(\mu\to\mu G\) prior-refit. A critical
source clock multiplying that remaining refit is not paid by this theorem.
The unrestricted mathematical target is unchanged and unresolved.
