# Ordered emissions and a conditional critical density transfer

Written by `/root/backward_coupling`, 2026-10-25.
Status: author-checked auxiliary interfaces. No actual multiscale chain theorem
or projected occupation estimate is claimed. The time-weighted density
cancellation in OED3 was suggested by root. The remaining child-scale noise
condition is made explicit rather than inferred from ordinary AEB persistence.

Dependencies: AEB1–4 in `annular_emission_budget_20261025.md`, frozen
`94dc58c677f4bcdb9c5a8521723debe0fb82a8c2`; MCT1 and MCT4 in
`mollified_center_tracking_20261025.md`, frozen
`4c10b689f038f73288ea71503d1bb380ad4a712b`; MSC1 in
`multiscale_center_coherence_20261025.md`, frozen
`612e708e741ea91a2bdadbd6b6ecd1dd4bec3e60`.

## OED1 — Coexisting good anchors are ordered by scale

Use AEB's single deterministic center u, scales r_j, parameter eta, and good
events G. Fix one actual path and observation time t. Suppose two anchors
`s_i<s_j<=t` both contribute to emitted occupation before discarding tracking
(`E_i,E_j` in AEB2). Then

\[
 r_j<\frac\eta4 r_i.
 \tag{OED1.1}
\]

Indeed the later anchor is a jump larger than r_j. The earlier good event
forbids every jump of size at least `eta r_i/4` strictly after s_i through t.
Thus an earlier smaller-scale anchor and a later larger-scale anchor cannot
coexist at the same observation time. For each fixed scale there is at most
one such anchor, as in AEB3.

Write `b_i=V_(s_i)` for the first emitted velocity. Its original core condition
and its jump size give

\[
 (1-\eta)r_i<|b_i-u(s_i,X_{s_i})|<(2+\eta)r_i.
\]

At the later anchor, use the earlier good event on the left limit and the
later *pre-jump* core condition:

\[
 |b_i-u(s_j,X_{s_j})|
 \le |b_i-V_{s_j-}|+|V_{s_j-}-u(s_j,X_{s_j})|
 \le\eta r_i+\eta r_j<2\eta r_i.
 \tag{OED1.2}
\]

Therefore every later coexisting anchor certifies actual inward tracking of
the earlier emitted velocity, even if the center subsequently moves outward.
This is a stronger logical conclusion than assigning every absolute center
change to a defect. It is purely pathwise and uses no regularity of u.

It does **not** give a tracking factor `r_j/r_i`: the term `eta r_i` in
OED1.2 cannot be replaced by `eta r_j` under the AEB good event. Arbitrarily
widely separated coexisting scales are allowed.

## OED2 — Exact density/velocity-gap comparison with child-scale errors

Work now in d=1 with a smooth positive spatial posterior from an actual
forward law, optionally killed at rate at most Q. Use the polynomial positive
kernel

\[
 \phi_\delta(x)=c_p\delta^{-1}(1+(x/\delta)^2)^{-p},\qquad p>1/2,
\]

and write its density, mean and variance as `m_delta,u_delta,S_delta`.
The actual-law moment identities from MCT/AEK imply, along an actual path,
with a fixed reference b,

\[
 E=b-u_\delta(t,X_t),\quad \zeta=V_t-b,
\]
\[
 \begin{aligned}
 \frac{d}{dt}\log|E|-\frac{d}{dt}\log m_\delta(t,X_t)
 &=\frac{\partial_x(m_\delta S_\delta)}{m_\delta E}
   +\frac{\operatorname{Cov}_{\delta}(q,V)}{E}
   -\frac{\zeta\,\partial_xu_\delta}{E}\\
 &\quad -(E+\zeta)\partial_x\log m_\delta+\overline q_\delta.
 \end{aligned}
 \tag{OED2.1}
\]

The covariance and average killing terms vanish in the nonkilled case. In
particular, wherever E has fixed sign,

\[
 \left|\frac d{dt}\log|E|-\frac d{dt}\log m_\delta\right|
 \le \frac C\delta
 \left(\frac{S_\delta+|\zeta|\sqrt{S_\delta}}{|E|}
              +|E|+|\zeta|\right)
       +Q\left(\frac{\sqrt{S_\delta}}{|E|}+1\right).
 \tag{OED2.2}
\]

This is an exact signed identity followed by an absolute estimate; no heat
flux or killing covariance has been dropped.

Fix a scale ratio `q_*>1`, parent radius r and child radius `r'=r/q_*`, with
`delta=L r^(1+sigma)` and `h=epsilon r^sigma`. Suppose on an actual segment
`[s,t]` of duration at most h,

\[
 |\zeta|\le\eta r',\qquad S_\delta\le A^2(r')^2,
 \qquad a\eta r'\le|E|\le Br,
 \tag{OED2.3}
\]

for positive fixed a,B,A. Integrating OED2.2 gives

\[
 \left|\log\frac{|E(t)|}{|E(s)|}
       -\log\frac{m_\delta(t,X_t)}{m_\delta(s,X_s)}\right|
 \le\mathcal E,
 \tag{OED2.4}
\]
\[
 \mathcal E=C\frac\epsilon L
 \left(B+\frac\eta{q_*}
       +\frac{A^2+A\eta}{a\eta q_*}\right)
     +Q\epsilon r^\sigma\left(\frac A{a\eta}+1\right).
 \tag{OED2.5}
\]

In particular, if a first inward crossing stops the segment at
`|E(t)|=a eta r'`, while `|E(s)|>=(1-eta)r`, then

\[
 m_\delta(t,X_t)
 \le\frac{a\eta}{(1-\eta)q_*}\,e^{\mathcal E}
 m_\delta(s,X_s).
 \tag{OED2.6}
\]

The assumptions in OED2.3 are part of this interface. One may enforce the
lower bound by stopping at its first crossing and the upper bound by an
additional stop; the latter is not silently ignored. All formulas hold only
while the actual moment identities and posterior bounds are valid.

## OED3 — The critical time-weighted density factor cancels exactly

Let `delta'=L(r')^(1+sigma)` and `h'=epsilon(r')^sigma`. At every point,
positive polynomial kernels satisfy the exact one-sided comparison

\[
 \phi_{\delta'}(z)\le\frac\delta{\delta'}\phi_\delta(z)
             =q_*^{1+\sigma}\phi_\delta(z).
 \tag{OED3.1}
\]

Indeed their ratio is
`q_*^(1+sigma)[(1+(z/delta)^2)/(1+(z/delta')^2)]^p`, whose bracket is at
most one. Thus the same inequality holds for the smoothed densities.
Multiplying OED2.6 by `h'` gives

\[
 \boxed{\quad
 h'm_{\delta'}(t,X_t)
 \le\frac{a\eta}{1-\eta}e^{\mathcal E}
       h m_\delta(s,X_s).
 \quad}
 \tag{OED3.2}
\]

The three scale factors are respectively `q_*^(-sigma)`,
`q_*^(1+sigma)` and `q_*^(-1)` and cancel. For small fixed eta and controlled
error this is a strict gain. This is a conditional *transition inequality*,
not a pointwise inequality between arbitrary scales or times.

At a downcrossing, actual velocity is within `(a+1)eta r'` of the parent
posterior mean by the first condition in OED2.3. If additionally the child
and parent means differ by at most `eta r'`, the actual state is in the child
core of width `(a+2)eta r'`. A sufficient condition for this coherence follows
from MSC1: with `B_*=q_*^(1+sigma)`,

\[
 |u_{\delta'}-u_\delta|\le B_*^p\sqrt{S_\delta}.
\]

Hence a variance bound `sqrt(S_delta)<=eta B_*^(-p) r'` supplies it.
This stronger variance condition is explicit and is not obtained merely
from a high spatial density.

## OED4 — Why the actual chain is still an obligation

The upper stable bound can enforce the child-scale noise event after an
anchor with the estimate

\[
 \mathbb P\left(\sup_{s\le t\le s+h}|V_t-V_s|>\eta r'
        \ \text{or a jump }\ge\eta r'/4\right)
 \le C\Lambda\epsilon\eta^{-\sigma}q_*^\sigma.
 \tag{OED4.1}
\]

This is exactly the small-jump martingale and large-jump counting proof of
AEB1, now at radius r'. For fixed q_* and eta one can choose epsilon so the
probability is small. But this stronger event excludes a child annular jump
of size r' itself. A construction using it must stop the parent segment
immediately before that jump, or at a continuous downcrossing into the child
core. It cannot assert that both parent and child anchors retain this event
through one later common observation time.

Ordinary coexisting AEB anchors give only the parent-scale error in OED1.2.
Using that weaker error in OED3 leaves an additional factor of order
`eta q_*`, which need not be small. The stronger stochastic segment, the
variance/coherence hypotheses, the continuation after a core failure, and the
counting or Palm weights of successive transitions all still require proof.
The exact cancellation OED3.2 by itself supplies neither a general density
bound nor uniform projected occupation.
