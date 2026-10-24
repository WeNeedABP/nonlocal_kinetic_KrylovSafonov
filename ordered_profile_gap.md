# A power gap for profiles with bounded spatial sign complexity

Version OPG1, 2026-10-24. **Complete self-checked candidate; independent review pending.** This rules out a different remaining counterexample mechanism: an arbitrarily rapidly moving single front, or any fixed finite number of spatial fronts. There is no temporal degree, temporal derivative, or phase-variation bound. The receiving-velocity average has a bounded spatial sign complexity at each phase. The full target has no such hypothesis and remains open.

Work in d=1, sigma=2s in (0,2), with the OU transport B and full extremals of FHG/HEG. Fix a structural spatial interval I=[-ell,ell] and the receiving interval J=[-1,1]. Let U(q,X,V) be globally bounded by one, periodic in q with period P<=P_max, locally C^1 in q,X and C^2 in V, and satisfy
\[
 \mathcal M^-U-e\le U_q+BU\le\mathcal M^+U+e
\]
globally, almost everywhere. Define
\[
 g(q,x)=\tfrac12\int_J U(q,x,v')dv'.
\]

## OPG1 — Precise spatial complexity condition and conclusion

Fix an integer N>=1. Assume that for every phase q and every real level c, there do not exist N+2 ordered points
\[
 x_1<x_2<\cdots<x_{N+2}\quad\text{in }I
\]
for which all values g(q,x_j)-c are nonzero and their signs alternate. Thus a monotone function satisfies the condition with N=1; a profile with at most N strict crossings of every level satisfies the displayed condition as well. The definition through ordered strict signs avoids any ambiguity from level plateaus.

Then for every compact K in phase space,
\[
 \bigl(\operatorname{osc}_{q\in\mathbb R,\ z\in K}U\bigr)^2
 \le C_{K,N,P_{\max}} e.                                \tag{OPG1.1}
\]
The constant is independent of temporal oscillation scales and all spatial derivatives. The slightly redundant N+2 count is retained explicitly; no optimal crossing count is needed.

## OPG2 — Synchronized, spatially ordered actual paths

Use the real phase-dependent kernel realization and the upper/lower contacts of FHG2, whose proof does not require finite temporal degree. Let their values be c_+,c_-, their phases q_+,q_-, and their base points in the structural contact compact K_0. With nu=osc_(phase times K) U,
\[
 c_+-c_-\ge\nu-C_K e.                                   \tag{OPG2.1}
\]
After choosing a fixed comparison rectangle and the profile-specific constant-small-jump cutoff, every contact process has the unconditional stopped energy and martingale budget
\[
 E\int_0^{T\wedge\tau_R}\Gamma(U)(q_t,Z_t)dt
 +E\sup_{t\le T}|U(q_{t\wedge\tau_R},Z_{t\wedge\tau_R})-c_\pm|^2
 \le C_Te.                                               \tag{OPG2.2}
\]
Full lower ellipticity on bounded-velocity bases gives
\[
 \Gamma(U)(q,X,V)\ge c_R|U(q,X,V)-g(q,X)|^2.              \tag{OPG2.3}
\]
Exit overshoots and essential source bounds are treated exactly as in FHG2.

Take m=N+2 independent copies of the contact process, using the plus contact for odd indices and the minus contact for even indices. Fix a common phase q_0. Let copy j first run for the deterministic waiting time w_j in [0,P) which sends its starting phase to q_0. The times may differ, but every subsequent stage is measured from the end of that copy's own wait. The stopped Lyapunov estimate, or its nonnegative stopped supermartingale form, gives a fixed large compact in which each complete waiting path stays with probability at least one half. The bound is uniform since w_j<=P_max and the initial contacts lie in K_0. No equality of the copies' physical waiting times is asserted; their phases at the start of the next stage do coincide.

Choose m disjoint ordered closed spatial intervals I_1,...,I_m strictly inside I, with positive gaps. Conditional on a successful wait, the finite prescribed-jump support construction steers copy j in the same fixed duration T_s into a small phase-space neighborhood of a selected center with position in I_j. After steering, a fixed additional controlled stage of duration T_h>0 keeps its position in the interior of I_j and its velocity in a fixed bounded interval. Such a stage can be implemented by following the deterministic OU flow for sufficiently short T_h from a suitably chosen bounded velocity, or by finitely many prescribed jumps; strict spatial margins are retained. The full small-jump martingale has uniformly small maximal error with positive conditional probability after choosing a fixed splitting threshold. This is the actual EP1/HEG support construction, not a change of the jump compensator under a success condition.

Thus there is p_*>0, depending only on N,P_max and structural parameters, such that each copy has a success event E_j of probability at least p_*. On that event its complete relevant path remains in a fixed comparison rectangle and during the common final relative-time interval [0,T_h],
\[
 X_1(t)\in I_1< I_2\ni X_2(t)<\cdots<I_m\ni X_m(t),
 \qquad q_j(t)=q_0-T_s-t.                               \tag{OPG2.4}
\]
In (OPG2.4), X_j(t) denotes the position after its own wait and steering stage. The inequalities mean every point of an earlier interval is less than every point of a later one. Independent copies give P(intersection_j E_j)>=p_*^m. The horizon in (OPG2.2) can be chosen as P_max+T_s+T_h for every copy.

## OPG3 — The ordered values contradict finite sign complexity

If e>=c_K nu, boundedness already implies (OPG1.1) after increasing its constant. Otherwise (OPG2.1) gives Delta=c_+-c_->=nu/2. Put c=(c_++c_-)/2.

At every time in the final hold stage on the joint success event, it is impossible that
\[
 |g(q_j(t),X_j(t))-c_{\operatorname{sign}(j)}|<\Delta/4
 \quad\text{for all }j=1,...,m,
\]
where c_sign(j) is c_+ for odd j and c_- for even j. Indeed the common phase and spatial ordering in (OPG2.4) would then give m=N+2 strictly alternating signs of g-c, contrary to OPG1's exact hypothesis. Therefore at every such time at least one copy has squared error at least Delta^2/16, and
\[
 \sum_{j=1}^m\int_0^{T_h}
       |g(q_j(t),X_j(t))-c_{\operatorname{sign}(j)}|^2dt
 \ge T_h\Delta^2/16.                                    \tag{OPG3.1}
\]
Take expectations restricted to the joint success event. The lower bound is at least T_h p_*^m Delta^2/16. On the upper side, drop the other success indicators for each individual term, use (OPG2.2)--(OPG2.3), and retain only the final time interval. The result is at most C m e. Hence Delta^2<=C e, and then (OPG2.1) proves (OPG1.1). The zero-error case follows by a positive-error limit.

The proof never differentiates g in time or space. It uses independent actual processes only for a positive joint probability; all energy bounds remain unconditional. Different initial waits merely synchronize the deterministic phase before the common hold interval, and do not couple different physical clocks for a transition-kernel claim.

## Scope

A bounded monotone moving front satisfies N=1 regardless of how rapidly its location or shape changes in q. More generally any uniform finite spatial level-crossing bound is covered. Thus arbitrary temporal complexity alone does not rescue these front mechanisms: their compact oscillation is at most C sqrt(e).

General bounded profiles can have arbitrarily many spatial level crossings in every phase. No finite N is supplied by the target hypotheses. This is a checked-type candidate obstruction to a specific construction class, not a proof or refutation of the full Holder estimate.
