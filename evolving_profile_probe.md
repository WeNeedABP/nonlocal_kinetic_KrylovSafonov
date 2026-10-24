# Quantitative obstruction to slowly evolving focusing profiles

**Status: CHECKED author calculations; independent review requested.** This develops a quantitative version of the earlier temporal-profile obstruction. It treats the full ellipticity interval and arbitrary measurable radial/base dependence. Its additional hypotheses concern the proposed profiles, not the kernels. It is not the target Holder theorem and does not construct an admissible counterexample.

Put `sigma=2s`, `a=(1+sigma)/sigma`, `b=1/sigma`,
\[
B(X,V)=(aX+V,bV),\qquad
\nu(dw)=|w|^{-d-\sigma}dw.
\]
All classical functions below are locally `C^1` in the transport variables and `C^2` in velocity, with derivatives continuous on compact interior sets. Every velocity integral uses all receiving velocities. This is the same explicit classical domain used in the earlier checked profile results.

## EP1 — A polynomial, cutoff-uniform open-ball support bound

Fix two compact sets of initial and target points in `R^(2d)`. There are constants `c_0,c_1,c_2,C>0` and `eta_0>0`, depending only on these compact sets and `d,sigma,lambda,Lambda`, with the following property. Let a finite-rate process have deterministic drift `-B` and velocity jump intensity
\[
k(t,Z,w)\mathbf1_{\{|w|>\zeta\}}\nu(dw),\qquad
\lambda\le k\le\Lambda,\quad k(t,Z,w)=k(t,Z,-w),
\]
where the coefficient is Borel and `zeta>0`. Such a process is constructed literally by finite Poisson proposals and measurable acceptance. For `0<eta<=eta_0`, set
\[
T=c_0\eta^\sigma,\qquad r=c_1\eta,
\qquad m=2d+\sigma(d+2\sigma+2).
\tag{EP1.1}
\]
For every `zeta<r`, every allowed initial point `z`, and every allowed target point `y`,
\[
\mathbb P_z\left\{Z_T\in B_\eta(y),\
 \sup_{t\le T}|Z_t|\le C/T\right\}
\ge c_2\eta^m.
\tag{EP1.2}
\]
The exponent is deliberately nonoptimal. Crucially, neither the coefficient's oscillation scales nor the jump cutoff occurs in the constants.

### Two-jump geometry and its Jacobian

Choose two time windows `I_1=[T/5,2T/5]`, `I_2=[3T/5,4T/5]`. A velocity jump `w` with remaining time `u` contributes to the terminal state
\[
(g(u)w,h(u)w),\qquad
g(u)=e^{-au}-e^{-bu},\quad h(u)=e^{-bu}.
\]
For `t_i in I_i`, the two-jump control map from `(w_1,w_2)` to the terminal state has scalar block determinant
\[
D=h(T-t_1)h(T-t_2)
 [e^{-(T-t_1)}-e^{-(T-t_2)}].
\]
For `T<=1`, `cT<=|D|<=CT`, uniformly on the two windows. Thus its full determinant is `D^d`, and its inverse has norm at most `C/T`.

For each such pair of times, let `Omega` be the preimage of `B_(eta/4)(y)` under the affine terminal map. Then
\[
|\Omega|\ge c\eta^{2d}T^{-d},\qquad
|w_1|+|w_2|\le C/T\quad\hbox{on }\Omega.
\tag{EP1.3}
\]
Remove the sets where `|w_1|<=r` or `|w_2|<=r`. For fixed `w_1`, the terminal velocity restriction confines `w_2` to a ball of radius `C eta`, and conversely. Each removed volume is therefore at most `C r^d eta^d`. Since the original volume is at least `c eta^(2d)T^(-d)`, choosing `c_1` sufficiently small retains at least half of it, uniformly for `T<=1`.

### Prescribed large proposals and the true small-jump continuation

Use the proposal measure `dt nu(dw)du`, `0<u<Lambda`. The large-proposal event consists of exactly two proposals with `|w|>r`, their times in `I_1,I_2`, their marks in the retained joint set above, and both `u` coordinates below `lambda/2`. Both jumps are then accepted regardless of the state. The probability of this event is at least
\[
c\exp(-C\Lambda T r^{-\sigma})\,
 T^2\eta^{2d}T^{-d}T^{2d+2\sigma}
=c\exp(-C\Lambda T r^{-\sigma})
 \eta^{2d}T^{d+2\sigma+2}.
\tag{EP1.4}
\]
The factor `T^(2d+2sigma)` bounds the two Levy densities from below on `|w_i|<=C/T`. The joint mark condition is an event in the independent proposal configuration; no causal choice of a future jump mark is claimed.

Condition on the complete large-proposal configuration. The remaining proposal driver is independent. Its accepted small-jump sum `M_t` is a martingale for the conditional filtration, since for every state the finite-annulus compensator vanishes by evenness. Its conditional maximal second moment obeys
\[
\mathbb E\left[\sup_{t\le T}|M_t|^2
  \mid\hbox{all large proposals}\right]
\le C\Lambda T r^{2-\sigma}.
\tag{EP1.5}
\]
The actual path minus its two-jump skeleton solves a linear equation with drift `-B` and input `(0,dM)`. For `T<=1`, integration by parts for its matrix exponential bounds the path supremum by `C sup|M|`. With (EP1.1), the right side of (EP1.5) is `C Lambda c_0 c_1^(2-sigma) eta^2`. Choose `c_0` small enough that the conditional probability of a path error above `eta/2` is at most one half. The two-jump skeleton stays in `|Z|<=C/T` by (EP1.3), as does this good perturbation after enlarging C.

Finally, `T r^(-sigma)` is a fixed constant and substituting `T=c_0 eta^sigma` in (EP1.4) gives exponent `m` in (EP1.1). This proves (EP1.2). The argument retains the actual state-dependent acceptance of every small jump. It does not replace the future law by free transport.

## EP2 — Quantitative Liouville with a controlled local profile modulus

Fix a compact set `K subset R^(2d)` and let `K^+` be its closed unit neighborhood. Define
\[
M=m-\sigma=d(2+\sigma)+\sigma(2\sigma+1)>0,
\qquad \kappa=\frac1{1+M}.
\]
Suppose `U` is globally bounded by one, globally continuous and classical, and
\[
BU\le\mathcal M^+U+e\quad\hbox{on }\mathbb R^{2d},
\qquad e\ge0.
\tag{EP2.1}
\]
If `U` is Lipschitz on `K^+` with constant at most `L>=1`, then
\[
\operatorname{osc}_K U
\le C_K L^{1-\kappa}e^\kappa.
\tag{EP2.2}
\]
The constant depends on `K,d,sigma,lambda,Lambda`; it does not depend on any other derivative of U. The case `e=0` follows by applying the same estimate with arbitrarily small positive e.

### Proof

Choose `0<p<min(1,sigma)` once and set
\[
\Phi(X,V)=(1+|X+V|^2+|V|^2)^{p/2}.
\]
The calculation in TP2 gives
\[
\mathcal M^+\Phi\le C_\Phi,\qquad
B\Phi\ge bp\Phi-bp.
\tag{EP2.3}
\]
For `e>0`, `W=U-e Phi` attains a global maximum at `z_e`. At that point (EP2.1) and the touching second differences imply
\[
B\Phi(z_e)-\mathcal M^+\Phi(z_e)\le1.
\]
Thus all `z_e` lie in a fixed compact set, independently of U and e.

Write `omega=osc_K U`. If `e sup_K Phi>omega/4`, then `omega<=C_K e`, which implies (EP2.2) for `0<e<=1`; for `e>=1` boundedness is enough. Otherwise, choose a minimizing point `z_- in K` and
\[
\eta=c_K\omega/L,
\]
with `c_K` small enough that `eta<=eta_0`, `eta<=1`, and `L eta<=omega/4`. On `B_eta(z_-)`,
\[
W(z_e)-W\ge\omega/2.
\tag{EP2.4}
\]

Select the exact maximizing coefficient for `M+U`, and truncate only its increments below `zeta`. On each fixed compact set, its generator `A_zeta=L_zeta-B dot D` satisfies
\[
\mathcal A_\zeta U\ge-e-C_R\zeta^{2-\sigma},\qquad
\mathcal A_\zeta\Phi\le C_\Phi.
\]
Stop on exiting a ball containing the paths in EP1. The finite-jump formula therefore gives
\[
\mathbb E[W(z_e)-W(Z_{T\wedge\tau_R})]
\le C eT+C_R\zeta^{2-\sigma}T.
\tag{EP2.5}
\]
The left side is nonnegative because `z_e` is a global maximum of W. The unbounded negative part of W at an overshoot is integrable: for each fixed cutoff the proposal count is finite, and the large-jump p-moment is finite since `p<sigma`. Thus the stopped formula follows directly by truncation and dominated convergence; no infinite-rate rough process is required.

Apply EP1 with target `z_-`. By (EP2.4), its successful event contributes at least `c omega eta^m` to the left side. Let `zeta` decrease to zero after this fixed U, eta and stopping ball have been chosen. Since `T=c_0 eta^sigma`,
\[
e\ge c_K\omega\eta^{m-\sigma}
=c_K\omega^{1+M}L^{-M}.
\]
This is (EP2.2). The argument is quantitative only through the prescribed local modulus L; it does not manufacture such a modulus for general target solutions.

### EP2b — A local version with an unknown constant offset

Fix `0<nu<=2` and `L>=1`. There exist `R_*<infinity` and `D_*>0`, depending only on `K,nu,L,d,sigma,lambda,Lambda`, such that the following holds. Suppose `F` is bounded by one on `B_(2R_*)^X times R^d_V`, is classical at bases in `B_(2R_*)^X times B_(2R_*)^V`, is L-Lipschitz on `K^+`, and `osc_K F>=nu`. For any real constant `c_0`, the two inequalities
\[
\mathcal M^-F-D\le BF+c_0\le\mathcal M^+F+D
\tag{EP2.6}
\]
on that base box force `D>=D_*`. Essential, almost-everywhere versions are sufficient.

Here are the localization details. Cut F off smoothly in X and V between radii R and 2R, leaving it unchanged on the radius-R box. The resulting global function G is bounded by one. At bases of radius at most `R/2`, the collision change is at most `C R^(-sigma)`; its extremal operators and transport are continuous there. Thus the a.e. inequalities extend everywhere with error `D_R=D+C R^(-sigma)`, without requiring continuity of the original exterior velocity data.

Take `epsilon_R=C_0 R^(-p)`, with C_0 fixed large enough that both extrema of `G minus epsilon_R Phi` and `G plus epsilon_R Phi` lie inside the radius-`R/2` base box. This follows already from `|G|<=1` and the growth of Phi. Testing (EP2.6) at these two extrema gives
\[
|c_0|\le D_R+C\varepsilon_R.
\tag{EP2.7}
\]
Hence `BG<=M+G+2D_R+C epsilon_R` in that box. Repeat the proof of EP2 with a penalty at least epsilon_R. Its maximizing point is again in the fixed compact set from (EP2.3), while its target ball has the fixed radius `eta=c nu/L`. Choose R large enough to contain the EP1 skeletons, of size `C eta^(-sigma)`, and large enough that `C R^(-p)` is below a fixed fraction of `nu eta^M`. The same stopped calculation gives
\[
2D+C R^{-p}\ge c\nu^{1+M}L^{-M}.
\]
Increasing R once more proves the assertion, with `D_*` a fixed positive multiple of `nu^(1+M)L^(-M)`. All cutoff Hessian errors are removed for the individual F after fixing these constants. This local statement is what is used for the expanding physical rescaling domain below.

## EP3 — Adiabatic normalized profiles must have power-decaying amplitude

Consider a physical focusing time `t_*` strictly inside the target time interval, translated to spatial/velocity center zero. Write
\[
\tau=t_*-t,\quad q=-\log\tau,\quad
X=\tau^{-a}x,\quad V=\tau^{-b}v,
\]
and suppose on a log-time interval `[q_0,Q]` a bounded target solution has the representation
\[
f(t,x,v)=c(q)+A(q)F(q,X,V),\qquad A(q)>0.
\tag{EP3.1}
\]
The functions A,c are `C^1`, and F has the corresponding stated classical regularity on the rescaled base domain. The representation includes **all receiving velocities**, with `|F|<=1` there. Assume the following fixed profile controls on this interval:

- `osc_K F(q,.)>=nu` and the spatial/velocity Lipschitz constant on `K^+` is at most L;
- the rescaled physical base domain contains the fixed box of radius `2R_*` from EP2b;
- `||partial_q F(q,.)||_(L infinity(B_(2R_*) times B_(2R_*)))<=eta_*`, where the positive structural threshold eta_* is chosen sufficiently small below.

Then there are `c_*>0` and `C_*<infinity`, depending only on these fixed controls and the target parameters, such that
\[
A'(q)+c_*A(q)\le C_*\|h\|_\infty e^{-q}
\quad(q_0\le q\le Q).
\tag{EP3.2}
\]
Consequently, taking `c_*<1` if necessary,
\[
A(q)\le C_*\bigl[A(q_0)+\|h\|_\infty e^{-q_0}\bigr]
 e^{-c_*(q-q_0)}.
\tag{EP3.3}
\]
No monotonicity assumption on A is needed. This excludes logarithmically slow decay or a nondecaying amplitude within this controlled, adiabatic profile class, even on long finite log-time intervals.

### Equation and the amplitude sign

Put `alpha=A'/A`, `beta=c'/A`, and `J=||h||_infinity e^(-q)/A`. The exact rescaling gives
\[
\mathcal M^-F\le
BF+\partial_qF+\alpha F+\beta
\le\mathcal M^+F
\]
up to an error J on each side. Thus EP2b, with the constant offset beta, gives
\[
|\alpha|+\eta_*+J\ge D_*.
\tag{EP3.4}
\]
To keep the sign information, use the same penalized maximum and minimum as in the proof of EP2b. Their F values differ by at least `nu/2` when R_* is sufficiently large, because they dominate the extrema on K up to `C epsilon_(R_*)`. Subtract the lower bound at the minimum from the upper bound at the maximum; the constant beta cancels. This gives
\[
\alpha_+\le C_\nu(\eta_*+J+R_*^{-p}),
\qquad \alpha_+=\max(\alpha,0).
\tag{EP3.5}
\]
Indeed, the constant beta cancels, the transport and extremal test errors are `O(epsilon_(R_*))`, and both source/shape-derivative terms have magnitude at most `eta_*+J`. This estimate uses no bound on beta.

Choose R_* larger, if needed, and eta_* smaller so that the terms in (EP3.5) independent of J are much smaller than D_*. If J is below a sufficiently small fixed fraction of D_*, then (EP3.4) and (EP3.5) force `alpha<0` and `alpha<=-D_*/2` after harmless adjustment of that fraction. If J is above that threshold, (EP3.5) bounds `alpha` from above by a structural multiple of J. Combining the two alternatives gives
\[
\alpha\le-c_*+C_*J,
\]
which is (EP3.2). Integrating this scalar differential inequality proves (EP3.3).

The source norm is essential throughout. Velocity clipping before the fixed compact cutoff, followed by the continuous extremal comparison in EP2b, extends the a.e. rescaled inequalities before evaluating any contact point. The fixed rescaled box lies inside the original equation domain at sufficiently late q, while the original domain supplies every receiving velocity needed in its collision integral.

## Exact limitation and next counterexample obligation

The extra assumptions are the uniform local modulus of the **normalized** shape, its fixed positive oscillation on K, and its sufficiently slow logarithmic-time change on one fixed larger box. These are not hypotheses of the target. Uniform exclusion of a family requires common constants and a common starting log-time q_0; merely eventual adiabaticity with a family-dependent onset does not give the requested uniform target estimate.

A slowly decaying focusing construction that evades this result must therefore lose the normalized local modulus, retain order-one shape evolution on some fixed rescaled box, or postpone the controlled regime to later and later scales. In particular, using an amplitude like `1/q` with a fixed or uniformly slowly changing classical shape is not an admissible bounded-source mechanism. The remaining task is an actual construction with the necessary growing profile complexity, or a kernel-uniform estimate that rules out that growth. No such construction or estimate is supplied here.
