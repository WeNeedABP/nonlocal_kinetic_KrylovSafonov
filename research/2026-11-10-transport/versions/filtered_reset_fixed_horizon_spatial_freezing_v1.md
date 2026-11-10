# Fast field-filtered resets can freeze the actual spatial motion

Date: 2026-11-10 UTC. Author: /root/transport_alternative.
Abbreviation: **FZL**.
Status: actual fixed-horizon auxiliary-law diagnostic; independent audit
requested. This does not refute the authoritative Holder problem.

PFA constructs finite high-rate reset laws whose literal field jumps
are paid by the original folded comparison. Its cosine calibration
shows pointwise collapse of the normalized receiver. The result below
strengthens that calibration to the WHOLE actual continuation:
despite all the original stable jumps, the spatial trajectory converges
to its initial position on a fixed physical horizon.

The original PDE is exact for the entire interval. The example has
one near-zero native bit. It does not have the two-anchor oscillation
required for the target contradiction sequence.

## 1. Exact original field and actual common dynamics

Fix d=1, 0<sigma<2, a physical horizon T>0, and a strictly larger
fixed T_*>T. Write nu(dw)=c_sigma |w|^(-1-sigma)dw and

\[
 L_1\cos v=-\kappa\cos v,\qquad
 \kappa=\int(1-\cos w)\nu(dw)>0.
\]

Set, for 0<=t<=T_*,

\[
 \epsilon_\alpha(t)=\alpha^2e^{\kappa(t-T_*)},\qquad
 W_\alpha(t,x,v)=2\alpha^2-\epsilon_\alpha(t)\cos v .
 \tag{FZL1}
\]

Then, globally in phase and throughout the fixed interval,

\[
 TW_\alpha+L_1W_\alpha=0,\qquad
 \alpha^2\le W_\alpha\le3\alpha^2,\qquad
 {\cal A}_{W_\alpha}+|TW_\alpha|\le C_{T_*}\alpha^2.
 \tag{FZL2}
\]

For small alpha, H=min(W,1-W)=W and the immutable native bit is I=0.
The original admissible row k*=1 lies, for example, in [lambda,Lambda]
=[1,3]. Use CPB's actual folded even selector q^fold for this field,
with its prescribed smoothing alpha^2/(1+t)^2. Any actually realized
RRP perturbation q^b=q^fold+b, |b|<=1/4, may be used as the base.
Thus

\[
 1/4\le q^b(t,x,v,w)\le15/4,\qquad q^b(t,x,v,w)=q^b(t,x,v,-w).
 \tag{FZL3}
\]

Every estimate below is uniform over these base controls. More generally
it uses only a fixed upper stable bound and increment evenness. No
derivative of q^b is estimated.

Let rho be the uniform probability density on [-1,1]. Add PFA's
NORMALIZED same-branch relative-height reset with

\[
 M=\alpha^{-2},\qquad \delta=\alpha^3.
 \tag{FZL4}
\]

At a rate-M Poisson clock ring, accept a receiver y distributed
uniformly on those y in [-1,1] for which W_alpha(t,y)<=W_alpha(t,v)+delta.
There is only one fold branch in this example. Put

\[
 r(t)=\delta/\epsilon_\alpha(t)
           =\alpha e^{\kappa(T_*-t)},\qquad
 r_*=\sup_{0\le t\le T}r(t)\le C_{T_*}\alpha.
 \tag{FZL5}
\]

For alpha sufficiently small, the accepted set is exactly [-a_t(v),a_t(v)],
where

\[
 a_t(v)=
 \begin{cases}
 1,& \cos v-r(t)\le\cos1,\\
 \arccos(\cos v-r(t)),& \cos v-r(t)>\cos1 .
 \end{cases}
 \tag{FZL6}
\]

In particular a_t(v)>0 at EVERY v, so the normalized accepted clock has
rate exactly M on the whole line. It does not merely have a positive
rate on a compact subset. The receiving law is uniform on this actual
interval, with its actual normalization.

Construct the process by interlacing the common base family with an
independent rate-M Poisson clock and independent reset randomizers.
For each alpha, M is finite; there are almost surely finitely many
resets on [0,T_*]. All base small and large jumps continue before
and after every reset. Write

\[
 X_t=X_0+\int_0^t V_s\,ds .
 \tag{FZL7}
\]

A common state-dependent base control may be included whenever its
actual realization is supplied as in RRP/PFA. No control uses an
unobserved initial tag.

## 2. The actual velocity occupation is confined near zero

Choose a fixed smooth bounded nonnegative function psi on R such that
psi(v)=v^2 for |v|<=1 and psi(v)>=1 for |v|>=1. Its first two
derivatives are bounded.

The squared radius in FZL6 obeys

\[
 a_t(v)^2\le\min(v^2,1)+C r(t)\le\psi(v)+C r_* .
 \tag{FZL8}
\]

For |v|>=1 this is immediate. For |v|<=1, the function
s -> [arccos(1-s)]^2 has bounded derivative on
0<=s<=1-cos1; truncation at a=1 preserves the same estimate.
Subtract the values at 1-cos v and 1-cos v+r.

If Y denotes a literal receiving velocity at a reset, then

\[
 E[Y^2\mid t,v]=a_t(v)^2/3,\qquad
 J\psi(t,v)
   =M\{a_t(v)^2/3-\psi(v)\}
   \le-\tfrac23M\psi(v)+CMr_* .
 \tag{FZL9}
\]

For the base, the full paired formula gives
|L_(q^b)psi|<=C: small marks use its bounded second derivative, and
large marks use boundedness of psi and the full finite large-mark
mass. No receiving tail is replaced by a finite second moment of V.

Dynkin's formula and the integrating factor consequently yield, with
c=2/3,

\[
 E\psi(V_t)\le e^{-cMt}E\psi(V_0)
                     +C(r_*+M^{-1}),\qquad 0\le t\le T .
 \tag{FZL10}
\]

The formula is rigorous for bounded psi using finite-rate interlacing
and the usual base small-mark cutoff, then dominated convergence.
It does not use stationarity or a pointwise bound on |V|^2.

In particular, from V_0=0, the actual expected squared velocity
inside [-1,1], and the probability of lying outside this interval,
are O(alpha), uniformly in physical time. The original heavy
large-jump tails are still present; FZL10 is a bounded Lyapunov
estimate, not a global velocity second-moment claim.

## 3. Complete decomposition at the actual last reset

Write the base-jump driver as its full small-jump compensated
martingale A_t (|w|<=1) plus its finite large-jump sum. Increment
evenness makes the symmetric-truncation drift zero. The small
martingale satisfies

\[
 d\langle A\rangle_t
     =\int_{|w|\le1}w^2q^b_t(w)\nu(dw)\,dt\le C\,dt .
 \tag{FZL11}
\]

This formula holds under the new law: it is the compensator of
the base marks which actually occur there.

Let N be the independent rate-M reset count and let S_t be its last
ring before t. Set S_t=0 when no reset has yet occurred.
Let Ybar_t be zero before the first reset, and the most recent
actual receiving velocity afterward. Then exactly

\[
 V_t=
 V_0\,1_{\{N_t=0\}}+\overline Y_t+B_t+C_t,
 \tag{FZL12}
\]

where

\[
 B_t=A_t-A_{S_t},\qquad
 C_t=\sum_{\substack{S_t<u\le t\\\text{base }|w_u|>1}}w_u .
 \tag{FZL13}
\]

No base jump is discarded. At a reset, the complete old velocity is
replaced by the new Y, so both B and C restart from zero. There are
almost surely no simultaneous base and reset jumps, using the
independent reset clock and the continuous base compensators.

### 3.1 The most recent receiving velocity

The reset compensation formula is

\[
 {d\over dt}E\overline Y_t^2
   =M E\{a_t(V_{t-})^2/3-\overline Y_{t-}^2\}.
\]

Use FZL8--10 and solve this linear inequality. Since c=2/3<1,

\[
 E\overline Y_t^2
 \le C e^{-cMt}E\psi(V_0)+C(r_*+M^{-1}).
 \tag{FZL14}
\]

This is a calculation with the actual postreset value; the reset
receiver is not assumed independent of its incoming state.

Consequently

\[
 E\int_0^T|\overline Y_t|\,dt
 \le {C\sqrt{E\psi(V_0)}\over M}
                       +C_T\sqrt{r_*+M^{-1}} .
 \tag{FZL15}
\]

### 3.2 The small base jumps since the last reset

The process B obeys dB=dA-B_- dN. Its square formula, including the
reset jump -B_-, gives

\[
 {d\over dt}E|B_t|^2
       \le C-M E|B_t|^2 .
\]

Therefore

\[
 E|B_t|^2\le C/M,\qquad
 E\int_0^T|B_t|\,dt\le C_T M^{-1/2}.
 \tag{FZL16}
\]

The negative term is the LITERAL reset of the accumulated small-jump
increment. No independence of B from the incoming state is used.

### 3.3 Every large base jump is retained

Fix 0<beta<min(1,sigma). For an actual large base jump at u, let

\[
 D_u=\bigl(\text{first reset time after }u\bigr)\wedge T-u .
\]

The following parentheses convention is intended:
D_u=min(S_next(u),T)-u. Thus D_u is its actual remaining lifetime
before the next reset or the end of the horizon. From FZL13,

\[
 \int_0^T|C_t|\,dt
       \le\sum_{\substack{u\le T\\\text{base }|w_u|>1}}|w_u|D_u .
 \tag{FZL17}
\]

The future reset clock is still rate M, independently of the past
at this stopping time in the interlaced construction. Hence

\[
 E[D_u^\beta\mid{\cal F}_u]\le\Gamma(1+\beta)M^{-\beta}.
\]

Condition FIRST at the actual large jump, including its actual mark.
Then apply the incoming base compensator. Since beta<=1 and beta<sigma,

\[
 \begin{split}
 E\left(\int_0^T|C_t|\,dt\right)^\beta
 &\le E\sum_{u\le T,\ |w_u|>1}|w_u|^\beta D_u^\beta\\
 &\le C M^{-\beta}
       E\int_0^T\int_{|w|>1}|w|^\beta q^b_t(w)\nu(dw)\,dt\\
 &\le C_T M^{-\beta}.
 \end{split}
 \tag{FZL18}
\]

This is the complete stable large tail. It never invokes a nonexistent
large-jump first moment when sigma<=1, never suppresses later jumps,
and never conditions the base dynamics on a no-reset future.

## 4. A fixed-horizon spatial freezing theorem

Assume merely E|V_0|^beta<infinity. Before the first reset, the
initial-velocity contribution satisfies

\[
 E\left(|V_0|\min(S_1,T)\right)^\beta
       \le C M^{-\beta}E|V_0|^\beta ,
 \tag{FZL19}
\]

because the proposal clock is independent of the initial state.
This permits a genuine fixed product initial velocity law, such
as a Student receiver with a finite beta moment; V_0=0 is not
essential.

Use FZL7,12, the subadditivity of the beta power, and Jensen for
the two terms whose first moments were bounded in FZL15--16.
Since psi is bounded,

\[
 E\sup_{0\le t\le T}|X_t-X_0|^\beta
 \le C_T\left\{
       (r_*+M^{-1})^{\beta/2}
       +M^{-\beta}(1+E|V_0|^\beta)\right\}.
 \tag{FZL20}
\]

For the choices FZL4--5 and a fixed initial beta-moment bound,

\[
 E\sup_{0\le t\le T}|X_t-X_0|^\beta
                                  \le C_T\alpha^{\beta/2}
                                  \longrightarrow0 .
 \tag{FZL21}
\]

This is uniform over the base RRP controls in FZL3, whenever
their actual common realizations are retained. The constants do
not depend on a classical derivative norm or on the reset rate.
The horizon T stays fixed, and T_*-T remains a strict future buffer.

## 5. The field's full native work is paid on this actual law

For this explicit field no abstract transfer is needed.
It is globally in [alpha^2,3alpha^2], so raw and clipped fields
coincide and true overshooting receivers obey the same bound.

Every accepted reset satisfies Delta W<=delta. Dynkin's formula,
the bound |(T+L_(q^b))W|<=C alpha^2, and nonnegativity of W give

\[
 \begin{split}
 E\int_0^T\int J_t(dy)|W_y-W_{V_t}|\,dt
 &=2E\int_0^T\int J_t(dy)(W_y-W_{V_t})_+\,dt
                           -E\int_0^T JW\,dt\\
 &\le2\delta MT+E W_0-E W_T
                       +E\int_0^T(T+L_{q^b})W\,dt\\
 &\le C_T(\delta M+\alpha^2)=O_T(\alpha).
 \end{split}
 \tag{FZL22}
\]

Thus it is not merely the folded height which is small.
The LITERAL absolute field change at every filtered reset is
summed and paid.

The full field drift variation is bounded by the same right-hand
side. The base raw/clipped curvature and absolute transport/base
collision work are O(alpha^2) pointwise-integrated by FZL2.
The base field bracket is O(alpha^4). Since
|Delta W|<=2alpha^2 at a reset, its actual filtered bracket is
at most 2alpha^2 times FZL22, hence O(alpha^3). In particular,

\[
 \sup_{t\le T}E|W_t-I|
 +E\,{\rm TV}(B^W;[0,T])+E[M^W]_T
 +E\int_0^T{\cal A}_{W_t}\,dt
 +E\int_0^T\int J_t|\Delta W|
                                      \le C_T\alpha .
 \tag{FZL23}
\]

The actual martingale brackets in this display include every base
and filtered mark. The immutable native bit is I=0, throughout.

The original genuine product source can remain reserved inside
the even base. Its receiving deficit is at most 3alpha^2 times
its bounded intensity, because the field is at most 3alpha^2 at
EVERY velocity. For any fixed such base-source count N^0, its
moments are uniformly bounded under the enlarged law. Multiplying
the W equation by N^0 keeps the true source postjump value and
gives, in the same way as FZL22,

\[
 E\int_0^T N^0_{t-}\int J_t(dy)|\Delta W|\,dt
                                     \le C_T(\alpha^2+\delta M).
 \tag{FZL24}
\]

Indeed the extra count product source is bounded by 3alpha^2
times the old bounded count intensity; the terminal N^0_T W_T
has a favorable sign after solving for -int N^0 JW. All other
counted work follows directly from the pointwise O(alpha^2)
base bounds and these fixed count moments. This statement does
not replace N^0 by the high-rate filtered count N.

One can stop at the original growing boxes and then remove the
stop. PFA's bounded-receiver maximal estimate is uniform in M,
and this field is already globally bounded. The true exit jump
is kept. No boundary trace is substituted for its receiving value.
No ground-state change of the enlarged generator is being claimed.

## 6. What spatial mixing claim the example disproves

For fixed separated starting positions x_- and x_+, take the same
fixed product initial velocity law with finite beta moment.
Let mu_t^- and mu_t^+ be the actual spatial endpoint laws of this
filtered dynamics. Apply FZL21 to each. For any disjoint small
neighborhoods of x_- and x_+,

\[
 \sup_{0\le t\le T}
       \|\mu_t^-\wedge\mu_t^+\|
                     \le C_{T,x_-,x_+}\alpha^{\beta/2}\to0.
 \tag{FZL25}
\]

Here mu wedge nu denotes their common positive submeasure.
For example, testing one neighborhood of x_- bounds its total
mass by mu_t^-(outside that neighborhood) plus mu_t^+(inside it).
Markov's inequality and FZL21 give FZL25.

By contrast, an additive unfiltered stable kinetic reference from
these same initial product states has a strictly positive common
endpoint mass at every fixed positive time: its position increment
contains the full symmetric stable variable
int_0^t(t-s)dS_s, whose density is positive everywhere. Therefore
a uniform reference minorization, or a vanishing TV comparison
to such a broad reference, fails for this class of fast filtered
laws despite the exact original PDE and the paid full field work.

The two starting positions in FZL25 are a test of spatial mixing,
NOT opposite native bits. Both have I=0 for this W. This is why the
example does not satisfy the target's two-anchor oscillation and
does not refute a native argument which uses that additional
condition. It also does not refute RRP's small-even-row construction:
the added rate-M reset operator is a separate non-even finite
control, and its receiver is field-filtered rather than product.

The conclusion is narrower and dynamical: the paid high-rate
filtered clock alone does not force velocity variance, broad
spatial motion, or common spatial overlap. It may instead quench
the actual velocity and freeze the whole spatial path. Any use
of this control to close the original communication problem needs
a receiver geometry premise which rules out this behavior, or
an argument using the nontrivial two-color native structure.

## Evidence and provenance

- PFA v2, pointwise_filtered_reset_acceleration_and_receiver_collapse.md,
  36da1038718b26d65ff5dad1977973196bf6fbf5: actual normalized finite
  interlacing, literal field-jump payment, uniform true-exit control,
  and the exact original cosine PDE calibration.
- RRP v2, pointwise_folded_comparison_uniform_row_perturbations.md,
  af4902ae2fb3a7182a5275638cf8fa503bb8298c, matching audit
  2bc2ff726f8528f99720c5a74737627548100c76: the common even base
  family and its actual realization scope.
- CPB, classical_prelimit_common_folded_transport_bridge.md,
  9c264371414cff9e6206dfe9c9abb6c36147c00d: exact folded selector
  and original pointwise comparison.

The normalized-reset freezing mechanism was proposed by /root;
the complete small/large-mark decomposition and fixed-horizon
proof were independently reconstructed here. Written through the
functioning GitHub connector during the local executor outage.
No local numerical execution is claimed.
