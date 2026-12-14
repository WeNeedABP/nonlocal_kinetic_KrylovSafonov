# The rare-birth diagnostic has a legal full future buffer

Date: 23 November 2026. Author: `/root/proof_frontier`.
Identifier: **RBF37**.
Status: **auxiliary continuation proof supplement; independent audit requested**.

This note supplements RBD37, [challenge_rare_birth_dynamic_obstruction.md](challenge_rare_birth_dynamic_obstruction.md), exact current blob `d9ab9f132e4dc365cb444a3e6318f76b32475061`, without changing its committed bytes. Root review identified that the future buffer extends to `S>t_e`, whereas the source-feasible field and optimizer history had only been proved through `t_e`. The extension below supplies that missing interval. Its scope remains a finite-state fixed-observer diagnostic, not a native kinetic or RTO construction.

## 1. Continue the literal fields and rows

Retain all choices of RBD through `t_e`. On a short interval `[t_e,t_e+Delta]`, continue exactly the same rare-block ODE

\[
 \dot\delta_+=-k_+(\delta_--\delta_+),\qquad
 \dot\delta_-=k_-(\delta_--\delta_+).
 \tag{F1}
\]

The anchor fields remain zero/H, and their birth edges remain absent after `t_b`. Keep the actual rare-block rows `q_+=a,q_-=b` and the distinct interior reference rows in RBD R9a. The law remains a conservative finite-state Markov law.

Let `d_R=delta_-(t_e)-delta_+(t_e)>0`, `k_sum=k_++k_-`, and let

\[
 m_R=\frac{k_-\delta_+(t_e)+k_+\delta_-(t_e)}{k_{\rm sum}}.
\]

For `t>=t_e` the exact solution is

\[
 \delta_+(t)=m_R-\frac{k_+}{k_{\rm sum}}d_R e^{k_{\rm sum}(t-t_e)},
\]
\[
 \delta_-(t)=m_R+\frac{k_-}{k_{\rm sum}}d_R e^{k_{\rm sum}(t-t_e)}.
 \tag{F2}
\]

RBD's root expansion gives `R delta_+(t_e)->C_+>0` and `R delta_-(t_e)->C_->0`. Hence the scaled values in F2 stay in one fixed positive bounded interval for all sufficiently large R whenever Delta is sufficiently small and fixed. In particular the own heights remain nonnegative, and `delta_s<B` for large R, so the caps stay below H on the rare states. The other cap remains exactly H.

The height difference stays positive. Therefore the same signs proving actual and reference source feasibility persist throughout the extension. The original height-design row k still gives zero unscaled source, the interior reference still gives source plus curvature reserve at most zero, and the actual a/b row does as well. The anchor fields have zero generator after the birth edges cease. Thus

\[
 C(t)=0\qquad\text{for every }t\in[t_b,t_e+\Delta]
 \tag{F3}
\]

is a genuine future source allowance, not an assertion about a history that has not been defined.

## 2. The continued positive-part objective is inactive

After `t_b` the rare mass p_L is constant. Its conditional proportions continue by the same two-state semigroup with actual rates a,b. The source features, Gaussian-free finite observer decision and signed functional are therefore smooth functions of time on a fixed neighbourhood of `t_e`.

Let `F_block,R,L` denote the mass-one rare-block functional. RBD proves

\[
 F_{\rm block,R,L}(t_e)=0,\qquad
 \dot F_{\rm block,R,L}(t_e)\longrightarrow J_0<0.
 \tag{F4}
\]

The explicit finite formulas and root expansion converge in `C^1` on a fixed sufficiently short neighbourhood of `t_e`, also on its future side. First decrease Delta, if necessary, so the limiting derivative is below `J_0/2<0` throughout `[t_e,t_e+Delta]`. Then take R,L sufficiently large. This gives

\[
 F_{\rm block,R,L}(t)<0,
 \qquad t_e<t\le t_e+\Delta.
 \tag{F5}
\]

The anchor blocks have signed functional zero. Thus the full unshifted functional is negative there. With `S=t_e+Delta` and the literal common buffer

\[
 b(t)=\int_t^S[C(u)+2\eta_{\rm src}]du,
 \qquad
 \widehat F=sF-R(1+\ell)(1-s),\quad s=e^{-\beta b},
\]

the shifted functional is also negative throughout that future interval, including at `t_e` because `b(t_e)>0`, and at S because F is already negative there.

Any one-sided positive-part multiplier is consequently zero after `t_e`. The continued a/b row is therefore an optimizer for the actual **positive-part** objective on that whole future interval. RBD's pointwise raw optimization holds before `t_e`; no claim that the same row maximizes the unmultiplied raw objective after its sign reversal is required or made.

## 3. Legal order and unchanged crossing

Choose the small target contrast, the early birth/end times and the root family as in RBD. Choose the fixed Delta from the uniform field positivity and limiting negative derivative, and set `S=t_e+Delta`. One may then choose any fixed observer terminal label `T_obs` strictly between `t_e` and S.

Finally choose the fixed positive slack `eta_src` small enough for RBD R19--R20 to have its positive value at a fixed `t_a<t_e` and its negative crossing before `t_e`. The just-constructed future interval has zero C and remains source feasible for that slack. Thus `b(t)=2 eta_src(S-t)` on the entire post-birth interval used in the crossing argument is now fully justified.

No rescaling of an unproved continuation cost or change of the original material row is used. The rare mass, height scale, complete negative current and necessary linear penalty loss in RBD are unchanged. The fixed numerical probe remains exploratory; the existence proof chooses Delta through the stated analytic uniform margins.
