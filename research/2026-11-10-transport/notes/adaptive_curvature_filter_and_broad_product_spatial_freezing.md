# Adaptive curvature tolerance can freeze a broad product source

Date: 2026-11-10 UTC. Author: /root/transport_alternative.
Abbreviation: **AFZ**.
Status: actual fixed-horizon auxiliary-law diagnostic; independent
audit requested. FZL v2 remains unchanged.

This adds two features to FZL's rational Cauchy calibration:
the receiving tolerance is paid POINTWISE by the native curvature,
and the initial velocity itself is drawn from a broad radius-R
product law. The same actual process still freezes in space at
rate M=R^2. No law is replaced at the intermediate time below.

As in FZL, the native bit is I=0 throughout. This is a test of a
proposed fast filtered-source mixing mechanism, not a two-anchor
counterexample to the authoritative target.

## 1. Exact field, full curvature, and adaptive filter

Fix d=sigma=1 with nu(dw)=dw/(pi w^2), physical horizon T, and a
fixed strict buffer T_*>T. Let

\[
 a(t)=1+T_*-t,\quad U(t,v)=\frac{a(t)}{a(t)^2+v^2},\quad
 W_\alpha(t,x,v)=2\alpha^2-\alpha^2U(t,v).
 \tag{AFZ1}
\]

As proved in FZL26--27, this is an exact original classical solution,

\[
 TW_\alpha+L_1W_\alpha=0,\qquad
 \alpha^2\le W_\alpha\le2\alpha^2,
 \tag{AFZ2}
\]

on the entire buffered interval. Write

\[
 A_\alpha(t,v)=\int|\delta_w^2W_\alpha(t,v)|\,\nu(dw).
\]

It has the uniform full-mark estimate

\[
 0<A_\alpha(t,v)\le
                    \frac{C_{T_*}\alpha^2}{1+v^2}.
 \tag{AFZ3}
\]

For completeness, at large |v| split at |w|=|v|/2. On the inner
part, |U''(t,v+theta w)|<=C|v|^-4, so the integrated paired
difference is O(|v|^-3). On the outer part, nu(dw)<=C|v|^-2 dw
and int U(t,z)dz=pi; the receiving gain is O(|v|^-2), while the
outgoing loss is O(|v|^-3). On a fixed compact velocity interval,
the uniform C2 and boundedness estimates suffice. Positivity
follows because U(t,v)>0 but U(t,v+w)+U(t,v-w) tends to zero
as |w| tends to infinity. Thus its paired difference is nonzero
on a set of marks of positive measure.

Use the same actual folded even base selector and any realized
RRP perturbation with fixed structural row bounds. Retain all its
later small and large stable jumps. Let R tend to infinity, set

\[
 M=R^2,\qquad \alpha=R^{-1},\qquad
 \delta(t,v)=\frac{\eta_0 A_\alpha(t,v)}M ,
 \tag{AFZ4}
\]

where eta_0>0 is fixed and small enough to be absorbed into the
base folded coercivity. For example, if that coercivity is
c_lambda A_alpha, take 2 eta_0<c_lambda/2.

At every ring of an independent rate-M clock, draw the receiving
velocity uniformly on those y in [-R,R] satisfying

\[
 W_\alpha(t,y)\le W_\alpha(t,v)+\delta(t,v).
 \tag{AFZ5}
\]

All raw field values lie below 1/2, so the same-branch condition
is automatic. Since A_alpha>0 and U has its strict maximum at
zero, the admitted interval has positive length at every state.
The normalized rate is exactly M on the whole line.

Put r(t,v)=delta(t,v)/alpha^2. Since a stays in a fixed compact
subset of [1,infinity), U(t,v) is comparable to (1+v^2)^(-1).
Equation AFZ3 yields

\[
 r(t,v)\le\frac{C}{M(1+v^2)},\qquad
 \frac{r(t,v)}{U(t,v)}\le C/M.
 \tag{AFZ6}
\]

For large M the exact unrestricted accepted squared radius is

\[
 A(t,v)^2
 =\frac{a(t)^2+v^2}
        {1-r(t,v)(a(t)^2+v^2)/a(t)}-a(t)^2
 \le v^2+\frac{C(1+v^2)}M .
 \tag{AFZ7}
\]

The actual receiver is uniform on
[-min(R,A(t,v)),min(R,A(t,v))]. Thus

\[
 E[Y^2\mid t,v]\le \frac{v^2}{3}
                         +\frac{C(1+v^2)}M .
 \tag{AFZ8}
\]

This is its literal normalized receiving law, not a lower comparison
kernel. The full dynamics are well defined by finite-rate interlacing
for each finite R, with a common kernel depending on state and field,
not on an initial tag.

## 2. Bounded quadratic tests and the actual absorbing estimate

Choose one smooth bounded nonnegative chi with chi(z)=z^2 on
[-2,2], chi(z)>=1 for |z|>=1, and chi(z)<=C z^2 everywhere.
For B>=1 define

\[
 \psi_B(v)=B^2\chi(v/B),\qquad
 \tau_B=\inf\{t:|V_t|\ge B\}.
\]

The actual even base satisfies the full Cauchy scaling bound

\[
 |L_{q^b}\psi_B|\le C B .
 \tag{AFZ9}
\]

There is no tail cutoff in this bound.

If B>=R, every reset receiver is inside the quadratic region.
If B<R, the same is true before tau_B as soon as M is large:
AFZ7 gives A(t,v)<=2B for |v|<B. In either case, before tau_B,

\[
 J\psi_B(v)
 \le-\tfrac23M v^2+C(1+v^2)
 \le-\tfrac12M v^2+C ,
 \tag{AFZ10}
\]

after increasing the fixed lower threshold for M. Thus, with
c=1/2,

\[
 (L_{q^b}+J)\psi_B+cM\psi_B\le C(B+1)
                            \quad\hbox{for }|v|<B .
 \tag{AFZ11}
\]

Both the reset and base jumps causing tau_B are retained. Applying
the exponentially weighted STOPPED Dynkin formula, then dropping
its nonnegative actual exit term, gives

\[
 E[V_t^2\,1_{\{\tau_B>t\}}]
       \le e^{-cMt}E\psi_B(V_0)+C(B+1)/M .
 \tag{AFZ12}
\]

This formula concerns the killed expectation only. It does not
claim that the whole unbounded velocity has a finite second
moment. The positive true exit value is what permits the
inequality. Equivalently, first write the exact expectation of
exp(cM(t cap tau_B)) psi_B(V_(t cap tau_B)) and drop its
tau_B<=t summand.

Every estimate also holds with an event measurable at the starting
time multiplying all expectations. This is the only conditional
use below.

## 3. A genuine broad product initial law and the short initial interval

Let the initial law be

\[
 {\cal L}(X_0,V_0)=m_0(dx)\otimes{\cal L}(RZ),
 \qquad E|Z|^\beta\le C_0,\quad \beta>0,
 \tag{AFZ13}
\]

where the law of Z is fixed as R varies. This includes a scaled
uniform law and a scaled Student law (choose a finite positive
moment in the latter case). The immutable native bit is I=0.
The reset clock is independent of the initial variables.

Put

\[
 K=R^{1/2},\quad B=2KR,\quad
 A_0=\{|V_0|\le KR\},\quad
 t_0=\frac{12\log R}{M}.
 \tag{AFZ14}
\]

For large R, t_0<T. By the initial moment bound,
P(A_0^c)<=C_0 K^(-beta).

The complete even base-jump driver D, accumulated along this
controlled law, obeys the Cauchy maximal bound

\[
 P\left(\sup_{s\le t}|D_s|>b\mid{\cal F}_0\right)
                                      \le C\min(1,t/b).
 \tag{AFZ15}
\]

Only its actual predictable even compensator and upper stable
bound are used. A direct proof separates marks larger than b/4,
whose count has probability O(t/b), from the remaining compensated
martingale, whose quadratic variation is O(tb); the L2 maximal
inequality gives the same tail. No full first moment is used.

Every reset velocity lies in [-R,R]. The actual last-reset identity
therefore implies on A_0

\[
 \sup_{s\le t_0}|V_s|
        \le KR+2\sup_{s\le t_0}|D_s| .
\]

In particular,

\[
 P(A_0\cap\{\tau_B\le t_0\})
                 \le C t_0/(KR).
 \tag{AFZ16}
\]

This estimate for the true exit is obtained separately from
AFZ12. The initial O((KR)^2) quadratic value in a plain stopped
identity would not itself give a small exit probability.

Define the PAST event A=A_0 cap {tau_B>t_0}. Multiplying AFZ12
by 1_(A_0) before taking expectations yields

\[
 \begin{split}
 E[1_A V_{t_0}^2]
 &\le C(KR)^2e^{-cMt_0}+C(KR+1)/M\\
 &\le C R^{-1/2}.
 \end{split}
 \tag{AFZ17}
\]

Here c=1/2 and t_0=12 log R/M, so the first term is O(R^-3).
Also,

\[
 P(A^c)\le C_0R^{-\beta/2}
                          +C t_0/(KR)\longrightarrow0 .
 \tag{AFZ18}
\]

On A the spatial motion during this first interval is bounded
pathwise by

\[
 \sup_{s\le t_0}|X_s-X_0|
       \le B t_0
       =O\!\left(\frac{\log R}{\sqrt R}\right)\to0 .
 \tag{AFZ19}
\]

No field or generator has been changed at t_0. The initial
product is genuinely broad; the same actual filtered law has
contracted its velocity in a vanishing physical time.

## 4. Continue the same law after the past event

Set L=sqrt R and

\[
 \sigma_L=\inf\{t\ge t_0:|V_t|\ge L\}.
\]

The event A is already measurable at t_0. Use the bounded test
psi_L on the actual continuation, multiplied by 1_A, and stop
at T cap sigma_L. Equation AFZ10 and the full base bound give

\[
 \begin{split}
 E[1_A\psi_L(V_{T\wedge\sigma_L})]
 +cM E\left[1_A\int_{t_0}^{T\wedge\sigma_L}V_t^2dt\right]
 \le E[1_A\psi_L(V_{t_0})]+C_T(L+1).
 \end{split}
 \tag{AFZ20}
\]

Since psi_L<=C v^2 everywhere, AFZ17 bounds the initial term by
C R^-1/2. The true terminal value is at least L^2 on sigma_L<=T.
Therefore

\[
 \begin{split}
 P(A\cap\{\sigma_L\le T\})&\le C_T R^{-1/2},\\
 E\left[1_A\int_{t_0}^{T\wedge\sigma_L}V_t^2dt\right]
                                      &\le C_T R^{-3/2}.
 \end{split}
 \tag{AFZ21}
\]

This includes trajectories with |V_(t_0)|>=L, for which sigma_L=t_0.
No favorable velocity event has been imposed for free.

For any fixed eta>0, use AFZ19 and the actual transport integral.
Once B t_0<eta/2,

\[
 \begin{split}
 P\left(\sup_{t\le T}|X_t-X_0|>\eta\right)
 &\le P(A^c)+P(A\cap\{\sigma_L\le T\})\\
 &\quad+\frac{4T}{\eta^2}
      E\left[1_A\int_{t_0}^{T\wedge\sigma_L}V_t^2dt\right]\\
 &\le C_0R^{-\beta/2}
       +C_T R^{-1/2}+C_{T,\eta}R^{-3/2}
       +C t_0/(KR)\longrightarrow0 .
 \end{split}
 \tag{AFZ22}
\]

Every trajectory outside the two past/survival events remains
in the actual law; its probability is explicitly paid. No
conditional future law, new reset, or new generator is inserted
at t_0. All later original stable marks continue without change.

## 5. The adaptive tolerance is paid by the original curvature

For each admitted reset the exact same-branch identity is

\[
 (\Delta H)+|\Delta W|=2(\Delta H)_+
                                      \le2\delta(t,v).
\]

Since the rate is M, AFZ4 gives pointwise

\[
 JH+\int J|\Delta W|
                     \le2M\delta(t,v)=2\eta_0 A_\alpha(t,v).
 \tag{AFZ23}
\]

By the choice of eta_0, the original folded coercivity absorbs
this entire right-hand side and still leaves a positive multiple
of A_alpha plus the literal absolute filtered field-jump clock.
Thus this adaptive tolerance is stronger than merely requiring
a small global value of delta M T.

For the explicit field, its globally bounded range and exact
pointwise O(alpha^2) base work give directly

\[
 E\int_0^T\int J|\Delta W|\,dt\le C_T\alpha^2 .
 \tag{AFZ24}
\]

For example, use |Delta W|=2(Delta W)_+-Delta W and the actual
Dynkin formula. The positive term is bounded by
2E int M delta<=C_T alpha^2; the endpoint W_0-W_T and the full
base-plus-transport term are also O_T(alpha^2).

Consequently the complete actual field drift variation, all
raw/clipped curvature and transport work, and the phase/receiving
deficit for I=0 are O(alpha^2). The actual full bracket is
O(alpha^4), since both base and reset field increments have size
O(alpha^2), and the reset absolute clock is paid by AFZ24.
Any fixed original bounded-intensity product-source count can
be included exactly as in FZL24, retaining its literal postjump
field value. The high-rate filtered count is not substituted
for that original count.

These bounds are uniform in R despite the broad initial law.
They follow from the explicit globally bounded field, not from
a claimed R-uniform maximal-moment estimate for the entire
broad velocity. A ground-state change of this enlarged generator
is not being used.

## 6. Exact interpretation

The original PDE holds globally and on a fixed strictly buffered
time interval. The initial velocity is a genuine broad product,
the proposed receiving ball has radius R, the accepted normalized
clock has rate R^2 everywhere, and its tolerance is absorbed
pointwise by the native curvature. Nevertheless AFZ22 proves
that its whole actual spatial trajectory converges in probability
to its initial position.

For separated initial spatial states, their endpoint laws therefore
have common spatial mass tending to zero, just as in FZL25.
This rules out a uniform broad-source overlap conclusion from
these auxiliary filtered-law premises alone.

The field has only the native bit I=0, so it supplies no
two-anchor oscillation and is not a target counterexample.
The added filtered operator is finite for every R but is not
increment-even; the original even base is retained in full.
The conclusion concerns the proposed auxiliary control mechanism,
not the exact target class of generators.

The remaining geometric input for this control route must exclude
this receiving concentration using additional genuine native
two-color information. A fast normalized clock, a broad proposal,
a broad product birth, and paid actual field work do not exclude it.

## Sources and provenance

- FZL v2, filtered_reset_fixed_horizon_spatial_freezing.md,
  0ae8e9856ab29e6e8f2c60aa0380b34a9184556e, matching root audit
  d371434b8b60bed99551ee62f1be23d36fbe2218: exact rational field,
  full Cauchy bounded tests, fixed-horizon broad-reset freezing.
- PFA v2, pointwise_filtered_reset_acceleration_and_receiver_collapse.md,
  36da1038718b26d65ff5dad1977973196bf6fbf5: relative-height filter,
  actual finite interlacing and complete raw field-jump identity.
- RRP v2, pointwise_folded_comparison_uniform_row_perturbations.md,
  af4902ae2fb3a7182a5275638cf8fa503bb8298c: common even controlled
  bases, exact pointwise coercivity, and realization scope.

The adaptive-curvature choice was proposed by /root. The broad
initial-product contraction was proposed by /root/repository_recovery.
Their exact actual-law combination and full proof were reconstructed
here. Written through the functioning GitHub connector during the
local executor outage. No local numerical execution is claimed.
