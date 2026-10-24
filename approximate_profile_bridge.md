# Turning approximate focusing profiles into actual target counterexamples

**Status: CONDITIONAL, with a written author proof of the implication.** No profile family satisfying the hypothesis below has been constructed. This bridge makes the next counterexample obligation concrete and checks the full velocity strip, bounded source, coefficient regularization and continuation past the concentration time. It does not assert a solution of the target.

Put `sigma=2s`, `a=(1+sigma)/sigma`, `b=1/sigma` and `B(X,V)=(aX+V,bV)`. The extremal operators are exactly ER1's operators for one fixed tuple `(d,sigma,lambda,Lambda)`.

## AB1 — Sufficient profile family

Suppose there exist `U_n in C_c^infinity(R^(2d))`, `0<e_n<1/4` with `e_n->0`, and one fixed compact set K such that
\[
\|U_n\|_\infty\le1,\qquad
\mathcal M^-U_n-e_n\le BU_n\le\mathcal M^+U_n+e_n
\quad\hbox{on all of }\mathbb R^{2d}.
\tag{AB1.1}
\]
Write `omega_n=osc_K U_n`. If for every `theta>0`
\[
\limsup_{n\to\infty}\omega_n e_n^{-\theta}=\infty,
\tag{AB1.2}
\]
then the exact target estimate is false for this one fixed parameter tuple, for every positive Holder exponent. In particular a fixed lower bound `omega_n>=nu>0` suffices, as does subpower decay `log(omega_n)/log(e_n)->0` with positive omega_n.

The compact supports and derivative bounds may depend arbitrarily on n. They are not required to be uniformly bounded. The whole-space defect in (AB1.1), however, is essential to this particular bridge.

## AB2 — Smooth finite-annulus realization of an extremal sandwich

We first record the elementary regularization needed to obtain a classical continuation. Let u be smooth on a compact time interval, compactly supported in the spatial/velocity variables, with all derivatives bounded, and suppose
\[
\mathcal M^-u-H\le Tu\le\mathcal M^+u+H.
\]
For every `epsilon>0` there is an even kernel `k(t,x,v,w)nu(dw)`, with coefficient in `[lambda,Lambda]`, smooth in the base variables, equal to the constant `a_0=(lambda+Lambda)/2` for sufficiently small and sufficiently large increments, for which
\[
Tu=L_ku+h,\qquad \|h\|_\infty\le H+\epsilon.
\tag{AB2.1}
\]
Its perturbation of `a_0 nu` is supported in one fixed finite increment annulus, which may depend on u and epsilon. The source h is smooth and has bounded derivatives.

For the construction put `Delta=(Lambda-lambda)/2`, choose a smooth even annular cutoff chi, and set
\[
a_\pm(z,w)=a_0\pm\Delta\chi(w)
 \tanh(N\delta_w^2u(z)).
\]
Their values lie in `[lambda,Lambda]`, and their operator values are
\[
m_N=a_0L_0u-J_N,\quad M_N=a_0L_0u+J_N,\qquad
J_N=\frac\Delta2\int\chi(w)\delta_w^2u
 \tanh(N\delta_w^2u)\nu(dw)\ge0.
\]
Deleting the inner and outer increments changes each extremal endpoint by at most
\[
C\|D_v^2u\|_\infty\rho^{2-\sigma}
+C\|u\|_\infty R^{-\sigma}.
\]
On the retained finite annulus, `|r|−r tanh(Nr)<=C/N`. Taking `rho` small, R large, and then N large makes both `m_N,M_N` uniformly close to the exact extremal endpoints. All these functions are smooth in the base variables.

Let `d_N=M_N-m_N>=0`. The coefficient
\[
\theta_0=\operatorname{clamp}_{[0,1]}
 \frac{Tu-m_N}{d_N+eta}
\]
produces an operator value `m_N+d_N theta_0` within eta of the projection of Tu onto `[m_N,M_N]`. Replace the clamp by a smooth map into `[0,1]`, uniformly as close as needed; since d_N is bounded, this changes the value by an arbitrarily small additional amount. The denominator is strictly positive. Set `k=(1-theta)a_-+theta a_+`. Choosing the three errors to total at most epsilon proves (AB2.1). If `lambda=Lambda`, the kernel is already fixed and no selection is necessary.

## AB3 — The physical family and its bounded-source continuation

For a profile in AB1 set `t_n=1-e_n`, and for `0<=t<=t_n` define on the entire phase space
\[
u_n(t,x,v)=U_n\left(\frac{x}{(1-t)^a},
                         \frac{v}{(1-t)^b}\right).
\tag{AB3.1}
\]
Direct differentiation and velocity rescaling give
\[
Tu_n=(1-t)^{-1}BU_n,
\qquad
\mathcal M^\pm u_n=(1-t)^{-1}\mathcal M^\pm U_n
\]
at the corresponding rescaled point. Hence the sandwich error is at most
\[
\frac{e_n}{1-t}\le1.
\tag{AB3.2}
\]
For this fixed n the time interval stays a positive distance from one, and the profile is smooth and compactly supported. Apply AB2 with `H=1` and `epsilon=1` to obtain a smooth finite-annulus kernel `k_n(t,z,w)` and a smooth source `h_n(t,z)` with `|h_n|<=2`, realizing (AB3.1) exactly up to time t_n. The kernel retains the original fixed ellipticity constants and increment evenness.

For `t>=t_n`, freeze this kernel and source at their values at t_n and solve
\[
Tf_n=L_{k_n(t_n)}f_n+h_n(t_n),\qquad
f_n(t_n,\cdot)=u_n(t_n,\cdot).
\tag{AB3.3}
\]
This continuation requires no rough-coefficient regularity theorem. Write its generator as the additive kinetic stable generator with coefficient a_0 plus a finite-annulus perturbation. On each space `C_0^j` of functions whose derivatives through order j are continuous and vanish at infinity, the perturbation is bounded, with a finite norm depending on n and j. The compact initial datum and the source belong to every such space: outside the velocity support the source is a stable tail of a compact smooth function, and it remains compactly supported in x. The additive kinetic semigroup is strongly continuous on these spaces and transports derivatives by its linear flow and convolution. Duhamel's series therefore constructs the smooth solution on every finite time interval, consistently for all j. Local time differentiability follows from the equation. These arguments allow constants depending on n; no uniform derivative estimate is being claimed.

For completeness, a positive Markov construction uses the additive reference profile `a_0-Delta chi(w)` from AB2 and the nonnegative finite-annulus remainder of k; proposals for that remainder have finite rate. Thus the positive-kernel maximum principle, or this explicit interlaced Markov representation, gives
\[
\|f_n(t)\|_\infty\le1+2(t-t_n)\le2,
\qquad t_n\le t\le1.
\tag{AB3.4}
\]
At t_n the right time derivative from (AB3.3) equals the left derivative because AB2 realized the same equation there. Spatial and velocity derivatives agree with the smooth initial datum. Thus the joined function is classical across t_n, smooth in the phase variables and `C^1` in time. Freezing the coefficient and source introduces no discontinuity in their values at that time.

Restrict the construction to `D=[0,1] times B_1 times R^d`. Its solution norm is at most two and its source norm at most two. The equation holds in the entire target Q, and every exterior receiving velocity is defined and bounded. The kernel and source are ordinary measurable representatives with the stated pointwise bounds, so their essential bounds require no additional repair.

## AB4 — Every positive exponent is violated under the hypothesis

Choose points `Z_n,Z'_n in K` attaining the oscillation omega_n. At the physical time t_n, their rescaled points lie in `B_(1/2) times B_(1/2)` for all sufficiently large n and have Euclidean separation at most
\[
C_K e_n^{1/\sigma}.
\]
The corresponding solution difference is exactly omega_n. Thus for every fixed `0<alpha<1` in the target range,
\[
[f_n]_{C^\alpha((1/2,1)\times B_{1/2}\times B_{1/2})}
\ge c_{K,\alpha}\omega_n e_n^{-\alpha/\sigma}.
\tag{AB4.1}
\]
The right side is unbounded along a subsequence by (AB1.2), while both target right-hand norms remain uniformly bounded. This proves the conditional disproof implication.

Conversely, the target estimate would force the quantitative profile bound
\[
\operatorname{osc}_K U\le C_K e^{\alpha/\sigma}
\tag{AB4.2}
\]
for every compactly supported smooth profile with norm at most one and global defect at most `0<e<1/4`. This necessary estimate has no profile-derivative constant.

The checked EP2 estimate currently supplies only
\[
\operatorname{osc}_K U\le C_K L^{1-\kappa}e^\kappa,
\qquad \kappa=1/(1+m-\sigma),
\]
where L controls the profile's local Lipschitz norm. Therefore a family satisfying (AB1.1)–(AB1.2) with subpower oscillation must have
\[
L\ge c\,\omega^{(1+m-\sigma)/(m-\sigma)}
 e^{-1/(m-\sigma)}.
\tag{AB4.3}
\]
This is a concrete minimum complexity requirement, not a construction. The open task is to produce such approximate profiles at fixed ellipticity, or prove a derivative-free version of (AB4.2). The original target remains unresolved.
