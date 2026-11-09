# A paid backward label shift at the upper face of a short history window

Date: 2026-11-09 UTC. Author: `/root/receiving_trace`.
Abbreviation: BWS.
Status: **written auxiliary estimate; independent audit requested**.

Motivation: a short residual-history potential opens a lower physical-time
face and closes an upper face. At that upper face, a label frozen at the
earlier window time must be compared with the live label immediately before
or after the actual upper-face jump. The estimates below pay that precise
replacement. They do not compare coefficients at different times or supply
the complete history-potential derivative.

## 1. Actual event measure and posterior shift

Use OPRT's one common actual family and its càdlàg ordinary posterior \(B\).
Let \(r(t)=\mathbb E(I-B_t)^2\). Fix \(a<b<L\), \(0<h<b-a\), and a genuine
marked subset \(\mathcal J\) of actual jumps whose predictable total rate
is bounded above by a deterministic \(K<\infty\). The marking may be
predictable; the underlying physical law is unchanged. For the stable
cutoff \(|w|>H\), one may take
\(K=C_{d,\sigma}\Lambda H^{-\sigma}\).

Then

\[
\mathbb E\sum_{\substack{S\in\mathcal J\\a+h<S\le b}}
 |B_{S-}-B_{S-h}|^2
\le Kh\,[r(b)-r(a)],
\tag{BWS1}
\]

and

\[
\mathbb E\sum_{\substack{S\in\mathcal J\\a+h<S\le b}}
 |B_S-B_{S-h}|^2
\le2(1+Kh)\,[r(b)-r(a)].
\tag{BWS2}
\]

The first label is evaluated at the same physical upper event, before or
after its true jump as displayed. The other label is the ordinary posterior
of the actual path a deterministic age \(h\) earlier.

### Proof

The process \(u\mapsto B_{u-h}\) is predictable in the forward filtration
when \(h>0\). For example approximate it by left-continuous step processes
whose right grid value is already known at least \(h/2\) before the current
time; càdlàg right continuity gives the limit. Therefore predictable
compensation and the rate bound give

\[
\mathbb E\sum_{\substack{S\in\mathcal J\\a+h<S\le b}}
 |B_{S-}-B_{S-h}|^2
\le K\int_{a+h}^b\mathbb E|B_u-B_{u-h}|^2du.
\tag{BWS3}
\]

Replacing \(B_{u-}\) by \(B_u\) inside this Lebesgue integral is legitimate:
càdlàg paths have at most countably many jumps, followed by Fubini.
OPRT's deterministic-time reverse-martingale identity identifies its
integrand as \(r(u)-r(u-h)\). Since \(r\) is nondecreasing,

\[
\int_{a+h}^b[r(u)-r(u-h)]du
\le h\,[r(b)-r(a)].
\tag{BWS4}
\]

This is a positive Stieltjes-measure calculation: every increment of \(r\)
is counted for at most a time length \(h\). No density or derivative of
\(r\) is presumed. This proves BWS1. OPRT also gives
\(\mathbb E\sum_{a<S\le b}|\Delta B_S|^2\le r(b)-r(a)\).
Apply \(|x+y|^2\le2|x|^2+2|y|^2\) to
\(B_S-B_{S-h}=\Delta B_S+(B_{S-}-B_{S-h})\) to obtain BWS2.

For the source-selected endpoint value, OPS permits writing
\(B_S=b^{\rm fine}(S,Z_S)\). The incoming and past labels retain their
own actual phases. No posterior is evaluated under an unrelated receiving
prior.

## 2. The analogous native live-field estimate

Let \(F_t\in[0,1]\) be the actual clipped native field on the same law, with

\[
F=F_0+M+A,
\]

where \(M\) is a square-integrable martingale and \(A\) is continuous
predictable finite variation. This continuity is part of the inherited LCV
clipped-field decomposition. Put

\[
\mathcal E_F(a,b)
=\mathbb E([M]_b-[M]_a)
 +2\mathbb E\operatorname{TV}(A;[a,b]).
\tag{BWS5}
\]

For deterministic \(s<t\), the product formula for \((F_t-F_s)^2\) gives

\[
\mathbb E|F_t-F_s|^2
\le\mathbb E([M]_t-[M]_s)
 +2\mathbb E\operatorname{TV}(A;[s,t]).
\tag{BWS6}
\]

The martingale integral has mean zero after localization, and
\(|F_{u-}-F_s|\le1\) pays the finite-variation term. Thus no square of
\(\operatorname{TV}(A)\) is required. Integrating the positive bracket and
variation measures over sliding intervals, then compensating exactly as
above, yields

\[
\mathbb E\sum_{\substack{S\in\mathcal J\\a+h<S\le b}}
 |F_{S-}-F_{S-h}|^2\le Kh\,\mathcal E_F(a,b).
\tag{BWS7}
\]

Since \(A\) is continuous, all jumps of \(F\) are jumps of \(M\), so

\[
\mathbb E\sum_{\substack{S\in\mathcal J\\a+h<S\le b}}
 |F_S-F_{S-h}|^2\le2(1+Kh)\,\mathcal E_F(a,b).
\tag{BWS8}
\]

For the native family \(\mathcal E_F\le C D\). Both pre and true post upper
faces therefore have an \(O(D)\) replacement cost when \(Kh\) is bounded.
The immutable tag \(I\) itself of course has no time-shift error.

## 3. Short stable windows and conditional observation

At a copy parameter \(\tau\), choose a mark cutoff \(H(\tau)>0\) and a
window length

\[
h(\tau)=c H(\tau)^\sigma
\]

for fixed \(c>0\), restricted to an available physical strip. The cutoff
event rate obeys \(K(\tau)\le C\Lambda H(\tau)^{-\sigma}\), so
\(K(\tau)h(\tau)\le C\Lambda c\) at every positive parameter. For each
fixed \(\tau\), BWS2 and BWS8 have a constant independent of how small
\(H(\tau)\) is. Integration over a finite \(\tau\) interval gives a bound
by its length times the same native budget. The event selections vary with
\(\tau\), but every expectation is still on the one unchanged physical law.

On the finite marked event measure, apply any common observation kernel,
including an already specified finite history and independent copy. Conditional
Jensen gives

\[
\|\mathbb E[A_1-A_0\mid\mathcal O]\|_{L^2(\text{event output})}^2
\le\|A_1-A_0\|_{L^2(\text{actual event measure})}^2.
\tag{BWS9}
\]

Taking the two labels from BWS1, BWS2, BWS7 or BWS8 pays their conditional
replacement under the **same actual event prior and the same observation**.
For example a signed cross term against an event-output test \(\varphi\)
can be bounded by a chosen multiple of \(\|\varphi\|_2^2\) plus a fixed
multiple of this native label-shift cost. This does not identify posteriors
fitted to different physical or receiving priors.

## 4. Shrinking lags along one native diagonal

A fixed-parameter estimate alone does not justify substituting a
physical-time-dependent lag into its right side. Here is the exact extension
needed for a shrinking native history window.

Let \(\ell(u)>0\) be a deterministic nonincreasing Lipschitz function on the
physical interval, with Lipschitz constant \(L_\ell<\infty\). Restrict to the
upper events for which \(u-\ell(u)\ge a\). Suppose their predictable rate is
bounded by \(K(u)\le C_0/\ell(u)\), locally integrable on strict prefixes.
Then

\[
\int K(u)[r(u)-r(u-\ell(u))]du
\le C_0(1+L_\ell)[r(b)-r(a)].
\tag{BWS10}
\]

Indeed write the left side by nonnegative Fubini against the Stieltjes
measure \(dr(s)\). For a fixed increment at \(s\), its possible event times
satisfy \(s\le u\) and \(u-s\le\ell(u)\). Monotonicity gives
\(u\le s+\ell(s)\); Lipschitz continuity gives
\(\ell(s)\le\ell(u)+L_\ell(u-s)\le(1+L_\ell)\ell(u)\).
Thus their total weight is at most
\(C_0(1+L_\ell)\ell(s)/\ell(s)=C_0(1+L_\ell)\).
This proves BWS10 without differentiating \(r\).

The delayed process \(B_{u-\ell(u)}\) is predictable: on every strict prefix
its deterministic positive lag is bounded below, and its continuous
nondecreasing time argument stays strictly in the past. Apply predictable
compensation and BWS10, then add the true jump budget, to get

\[
\mathbb E\sum_S|B_{S-}-B_{S-\ell(S)}|^2
\le C_0(1+L_\ell)\,[r(b)-r(a)],
\]
\[
\mathbb E\sum_S|B_S-B_{S-\ell(S)}|^2
\le2[1+C_0(1+L_\ell)]\,[r(b)-r(a)].
\tag{BWS11}
\]

The live-field versions replace the risk increment by \(\mathcal E_F(a,b)\).
These statements hold first on strict prefixes; a nonnegative limit pays
an infinite terminal event count when the lag shrinks to zero. Neither the
ordinary baseline risk nor the ordinary baseline field error is multiplied
by the total clock.

For a window specified by its LOWER endpoint \(t\), write its upper endpoint
as \(u=t+h_{\rm start}(t)\). If \(h_{\rm start}\) is nonincreasing Lipschitz
with constant \(L<1\), this endpoint map is increasing and bi-Lipschitz.
Let \(t=\theta(u)\) be its inverse. The correct upper-face lag is

\[
\ell(u)=u-\theta(u)=h_{\rm start}(\theta(u)),
\tag{BWS12}
\]

which is nonincreasing and Lipschitz with constant at most \(L/(1-L)\).
A cutoff \(H(t)\) fixed for that window, with
\(h_{\rm start}(t)=cH(t)^\sigma\), gives
\(K(u)\le C\Lambda/H(\theta(u))^\sigma=C\Lambda c/\ell(u)\).
Thus BWS11 applies to the actual upper face after the change of variables;
its time Jacobian is bounded by \(1/(1-L)\). No upper endpoint is silently
replaced by the lower endpoint.

The native schedule
\(h_{\rm start}(t)=c\varepsilon_0^\sigma(L_0-t)
\log(e/(L_0-t))^{-p\sigma}\) on its stated copy-scale interval is decreasing
in physical time and has Lipschitz constant less than one for sufficiently
small fixed \(\varepsilon_0\). It therefore meets this version of the lemma.
Its infinite terminal rate remains permissible only by the just stated
strict-prefix limiting order.

## 5. Precisely what is not proved

The backward temporal direction in BWS1 is essential. The superficially
similar forward-birth expression

\[
\mathbb E\sum_{S\in\mathcal J}|B_{S+h}-B_S|^2
\]

has not been bounded here by ordinary deterministic-time risk increments.
Its future observable is not predictable at the source event; its Palm
continuation has a changed incoming prior. It needs its own source-cohort
argument. Likewise no estimate comparing \(q_t\) with \(q_{t+h}\), no
identification of a shifted copy kernel, and no complete cancellation of an
upper-history face follows from BWS.

The next executable action is to write that upper face on its actual event
measure. BWS can replace its frozen earlier native label by the live incoming
or true post label, provided all observation and prior changes are written
separately. The hoped-for current cancellation must be an exact shifted
physical-time flux identity, not an assumption of coefficient continuity.

Exact dependencies:

- OPRT v2, blob `a9dd08ffc0b91c0c3b73cabe93f90fd544fe4547`: deterministic-time posterior increments and actual jump budget.
- OPS v3, blob `7490f296ef82a89051d6499fedfb818e1a974ef1`: full-phase stopping trace; only its version statement is needed here.
- LCV, `research/2026-11-08-endpoint-communication/notes/live_common_field_variance_and_temporal_covariance_reduction.md`, blob `f066d819b4eb1a71c447b6ac84d110b2e2c0553c`: the bounded clipped field and its continuous predictable finite-variation part with full bracket retained.

These are auxiliary label-shift estimates. The original target remains open.

Version note: the fixed-lag version (blob `dc580fab35c38d8239fc907cc6d64edf7edfcda4`) is preserved in `../versions/backward_window_label_shift_at_actual_jumps_v1.md`. Section 4 adds the separately proved shrinking-lag and upper-endpoint inverse-map extension; its hypotheses and proof require review in the present version.
