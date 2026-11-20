# Critical little-Hölder exclusion for actual adjoint velocity hyperplanes

Date: 19 November 2026 UTC. Author: `/root/adjoint_duality`.
Identifier: **CLH33**, version 1.
Status: complete auxiliary proof, self-reconstructed; independent audit requested.
The unrestricted classical Hölder theorem remains open.

## 1. Scope and exact historical boundary

The earlier TNG theorem excludes velocity graphs with spatial Hölder exponent
strictly above `1/(1+sigma)`. NPO extends its last-window freezing to variable
velocity covectors. This note reaches the critical exponent with a *little*
modulus and gives an explicit logarithmic tube estimate. It neither asserts
such regularity for the actual singular normal nor derives a joint occupation
density.

Let `0<sigma<2`. Let `(X,V)` be an existing càdlàg kinetic law with
`dX_t=V_t dt`, no continuous velocity martingale part, zero
symmetric-truncation velocity drift, and predictable even jump compensator

\[
q_t(w)|w|^{-d-\sigma}\,dw\,dt,\qquad
\lambda\le q_t(w)=q_t(-w)\le\Lambda.
\]

The row may depend on all retained history. No Markov property, initial
density, or initial moment is imposed. Fix a genuine stopping time `tau<=H`
such that `|V_t|<=R` before `tau`. The stopped endpoint is not clipped;
all estimates concern `t<tau`. If the law is specified only until `tau`,
attach an independent admissible stable continuation after its actual exit
solely when applying an upper estimate.

Let `a(t,x)` and `c(t,x)` be deterministic Borel fields with
`|a(t,x)|>=a_*>0`. Assume a nondecreasing modulus `omega`, `omega(0)=0`,
such that, for `|x-y|<=1`,

\[
R|a(t,x)-a(t,y)|+|c(t,x)-c(t,y)|\le\omega(|x-y|).       \tag{CLH1}
\]

There is no time-regularity hypothesis, no upper bound on `a` itself,
and no bound on `c` itself. A local formulation requires these hypotheses
on a neighborhood containing the actual stopped positions and their sufficiently
short ballistic centers; no global extension is otherwise used.

Let `beta in (0,sigma)` be any structural scalar velocity concentration
exponent supplied by PTC, so the conditional original-law estimate is

\[
\sup_b\mathbb P\bigl(|e\cdot V_{s+\delta}-b|\le u
       \mid\mathcal F_s\bigr)
\le \min\{1,C(u/\delta^{1/\sigma})^\beta\}.          \tag{CLH2}
\]

The direction `e` and center `b` may be `F_s` measurable: condition
on them first, using the uniform deterministic estimate. The original future
row remains unchanged. PTC's exact source and matching audit are listed below.

## 2. The modulus-sensitive last-window inequality

For `0<delta<=t<=H`, `0<ell<=1`, and `r>=0`,

\[
\begin{split}
&\mathbb P\{t<\tau, |a(t,X_t)\cdot V_t+c(t,X_t)|\le r\}\\
&\qquad\le
 C\min\left\{1,
 \left({r+\omega(\ell)\over a_*\delta^{1/\sigma}}\right)^\beta
 \right\}
 +C\min\{1,\delta^{1+\sigma}\ell^{-\sigma}\}.       \tag{CLH3}
\end{split}
\]

**Proof.** Put `s=t-delta` and `x_c=X_s+delta V_s`.
A conditional upper-row maximal estimate gives

\[
\mathbb P\{|X_t-x_c|>\ell\mid\mathcal F_s\}
\le C\min\{1,\delta^{1+\sigma}\ell^{-\sigma}\}.     \tag{CLH4}
\]

For completeness, split velocity jumps at a fixed multiple of
`ell/delta`. The large-jump probability is at most
`C delta (ell/delta)^(-sigma)`. The remaining compensated martingale has
conditional second moment at most
`C delta (ell/delta)^(2-sigma)`; Doob's inequality gives the same
probability for its maximal velocity displacement. Every annular
compensating drift is zero by increment evenness. Finally

\[
|X_t-X_s-\delta V_s|
\le\delta\sup_{s\le u\le t}|V_u-V_s|.
\]

This proves (CLH4) with no first moment of the full stable tail.

On `t<tau` and `|X_t-x_c|<=ell`, (CLH1) gives

\[
|a(t,x_c)\cdot V_t+c(t,x_c)|
\le r+\omega(\ell).
\]

Both frozen fields are known at time `s`; normalize the covector
by `|a(t,x_c)|>=a_*` and apply (CLH2). Histories already stopped at
`s` contribute nothing to the desired event. Do not condition the
future law on survival. Add (CLH4) to obtain (CLH3). □

## 3. Exclusion at the critical little modulus

Put

\[
p_c={1\over1+\sigma}.
\]

If

\[
\lim_{r\downarrow0}{\omega(r)\over r^{p_c}}=0,       \tag{CLH5}
\]

then for every deterministic `t>0`,

\[
\mathbb P\{t<\tau,        a(t,X_t)\cdot V_t+c(t,X_t)=0\}=0.             \tag{CLH6}
\]

Consequently the same hyperplane has zero actual stopped occupation:

\[
\mathbb E\int_0^\tau
1_{\{a(t,X_t)\cdot V_t+c(t,X_t)=0\}}dt=0.            \tag{CLH7}
\]

**Proof with the limiting order explicit.** Write
`epsilon(r)=omega(r)/r^(p_c)`. Fix first `L>=1` and use (CLH3)
with tube width zero and

\[
\ell=L\delta^{(1+\sigma)/\sigma}.
\]

For sufficiently small `delta<t`, this is at most one, and the bound is

\[
C a_*^{-\beta} L^{p_c\beta}
       \epsilon(L\delta^{(1+\sigma)/\sigma})^\beta
       +C L^{-\sigma}.                              \tag{CLH8}
\]

At the fixed `L`, send `delta down to zero`. Then send
`L to infinity`. This proves (CLH6); joint Borel measurability and
Tonelli prove (CLH7). There is no simultaneous unproved choice of
`L` and `delta`, and no temporal modulus enters. □

In particular, every vector graph `V=b(t,X)` with a uniform spatial
little-`C^(p_c)` modulus has zero occupation: use one coordinate of
`b`, `a=e_j`, and `c=-b_j`. The assertion also applies to a
nonzero spacetime normal `n=(c,a)` annihilating `(1,V)`, after
localizing to sets on which `|a|>=a_*` and retaining the stated
spatial modulus on those sets/neighborhoods. A purely temporal normal
with `a=0,c!=0` cannot annihilate `(1,V)` in the first place.

## 4. An explicit logarithmic tube estimate

Suppose, for some `q>0` and `M<infinity`,

\[
\omega(\ell)\le
M\ell^{p_c}[\log(e/\ell)]^{-q},\qquad0<\ell\le1.  \tag{CLH9}
\]

Define

\[
A={\beta q\over\sigma+\beta p_c},\qquad
\kappa={\sigma\beta q\over\sigma+\beta p_c}>0.
                                                               \tag{CLH10}
\]

For every `t0>0` there is a constant depending only on
`d,sigma,lambda,Lambda,R,a_*,M,q,H,t0` and the chosen PTC exponent
such that

\[
\sup_{t_0\le t\le H}
\mathbb P\{t<\tau, |a(t,X_t)\cdot V_t+c(t,X_t)|\le r\}
\le C[\log(e/r)]^{-\kappa},\qquad0<r\le1.           \tag{CLH11}
\]

The corresponding all-age occupation estimate, without `t0`, is

\[
\mathbb E\int_0^\tau
1_{\{|a(t,X_t)\cdot V_t+c(t,X_t)|\le r\}}dt
\le C[\log(e/r)]^{-\kappa}.                         \tag{CLH12}
\]

**Proof.** For small `r`, set

\[
\delta=r^{\sigma/2},\qquad L=\log(e/\delta),\qquad
\ell=\delta^{(1+\sigma)/\sigma}L^A.
\]

Then `ell<=1` and `log(e/ell)>=c_sigma L` for sufficiently small
`r`. The two terms in (CLH3) are bounded by

\[
C r^{\beta/2}
+C M^\beta L^{-\beta(q-Ap_c)}
+C L^{-A\sigma}.                                    \tag{CLH13}
\]

The definition of `A` gives
`beta(q-A p_c)=A sigma=kappa`. Also `L` is comparable to
`log(e/r)`, and the positive power of `r` is bounded by a constant
times the displayed logarithmic modulus. This proves (CLH11) for
`delta<=t0`; enlarge the constant over the remaining compact radius
range. For (CLH12), discard the genuine initial layer
`0<t<delta`, whose duration is `delta`, and apply the same bound
at every other time. Since `delta<=C log(e/r)^(-kappa)`, this
proves (CLH12). All limits concern the original actual law. □

Layer cake also gives finite subcritical logarithmic inverse moments:
for `0<k<kappa`,

\[
\mathbb E\int_0^\tau
\left[\log_+{1\over
 |a(t,X_t)\cdot V_t+c(t,X_t)|}\right]^kdt\le C_k.     \tag{CLH14}
\]

Indeed the tail at logarithmic level `u>=1` is at most
`C u^(-kappa)`; integration against `k u^(k-1)du` converges.
No finite negative *power* moment is asserted from a logarithmic tail.

## 5. Test against the current normal/contact bottleneck

The result gives a precise sufficient regularity target for a regularised
adjoint normal: a spatial modulus little-better than the kinetic critical
power is enough, and arbitrary time oscillation is allowed. It is weaker
than the previously available strictly-supercritical Hölder premise.

It does **not** follow merely from semiconcavity of a contact envelope.
The one-dimensional concave function `U(x)=-|x|` is semiconcave
with semiconcavity constant zero, while its one-sided gradient jumps at
zero and has no continuous, let alone critical-little-Hölder, representative.
A kinetic infimum of quadratic functions is semiconcave but can retain
this type of gradient jump. An Alexandrov almost-everywhere derivative
statement is with respect to Lebesgue measure and cannot be transferred
to an adjoint measure whose phase occupation may be singular.

At a fixed *smooth* regularisation scale, normal fields satisfy (CLH5)
on compact regions where the spatial covector stays nonzero. However,
to pass the scale to zero one must control the normal approximation on
the actual occupation and keep a modulus in (CLH3) that is compatible
with the thickness of the approximate hyperplane. Arbitrary smooth
approximation alone does not provide that compatibility.

For the saved PSH/RMG normal relation, the field `n(t,x)` is only
Borel. RCT30 explicitly distinguishes this normal from the immutable
bit, whose same-path reset trace is already zero. This note does not
supply a càdlàg representative, a normal-source trace, or a critical
modulus for `n`. Those are still the load-bearing obligations.

## 6. Exact provenance and next action

Read and used:

- PTC source:
  `research/2026-10-28-continuation/source_power_terminal_projection_concentration.md`,
  blob `b2e48bd3e2adf15c23fc469d1f9b6860b004ccca`; matching audit
  `source_power_terminal_projection_concentration_audit.md`,
  blob `e186a2682c2534d91c2c9efce5d7206a1a6d5408`.
  The uniform conditional velocity statement is PTC1/PTC4;
  its elementary concentration recursion and maximal tail were read.
- TNG:
  `research/legacy-root/notes/undated/terminal_nonlinear_graph_bound.md`,
  blob `fcf2fc5957e6124e56b687d773763916b551e28f`.
  Its full last-window proof stops at `p>p_c`.
- NPO:
  `research/legacy-root/notes/undated/nonlinear_phase_occupation.md`.
  Its covector-freezing estimate supplies the historical form of CLH3
  for power moduli; no critical-little conclusion is stated there.
- RCT30:
  `research/2026-11-18-afternoon-continuation/notes/communication_reset_trace_cadlag_representative_and_label_scope.md`,
  blob `aa5af821c4becb0a935b30dc90bfc8d924253014`.
- HPS:
  `research/2026-10-28-continuation/row_shell_resonance_pure_phase_singularity.md`.
  Its explicit source-even shell resonance rules out treating full
  phase density as a free regularisation input.

Next executable action: test whether the normal obtained from a *specific*
duality/contact regularisation obeys CLH3 with an actual-occupation
approximation error smaller than its tube width and a controlled modulus.
A positive answer must name that normal, its original law, and the order
of regularisation/native limits. Without it CLH33 is an auxiliary
critical-regularity improvement, not a proof of the target.

