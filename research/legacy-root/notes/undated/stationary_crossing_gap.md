# A derivative-free stationary profile gap in one spatial dimension

Version SCG1, 2026-10-24. **Self-checked candidate; independent review pending.** This concerns the stationary approximate profiles in `approximate_profile_bridge.md`. It does not prove the target estimate for time-dependent solutions, and it does not treat spatial dimension greater than one. The key input is one-dimensional crossing of fixed spatial sets, not an occupation estimate for arbitrary spacetime sets.

Put `sigma=2s`, fix `0<lambda<=Lambda`, and write
\[
 a=(1+\sigma)/\sigma,\qquad b=1/\sigma,\qquad
 B=(aX+V)\partial_X+bV\partial_V.
\]
The velocity extremals use the full class of even densities between `lambda |w|^(-1-sigma)` and `Lambda |w|^(-1-sigma)`.

## SCG1 — Statement

For every compact `K subset R^2`, there is a constant `C_K`, depending only on `K,sigma,lambda,Lambda`, such that every `U in C_c^infinity(R^2)` with `|U|<=1` and
\[
 \mathcal M^-U-e\le BU\le\mathcal M^+U+e
 \quad\hbox{on }\mathbb R^2,\qquad 0<e\le1,
 \tag{SCG1.1}
\]
satisfies
\[
 \operatorname{osc}_K U\le C_K e.
 \tag{SCG1.2}
\]
In particular no family satisfying AB1.1 can satisfy AB1.2 in spatial dimension one. This excludes that **global stationary approximate-profile mechanism**, at every fixed contrast and every `0<sigma<2`. No uniform derivative bound or support-radius bound is assumed.

## SCG2 — An actual full-ellipticity auxiliary process

The pointwise realization in ER1 selects a measurable even coefficient `k(X,V,w)` in `[lambda,Lambda]` for which
\[
 |L_kU-BU|\le e.
\]
For example, project `BU` onto the interval `[M^-U,M^+U]` and interpolate the two sign-selected extremizing kernels; their endpoint integrals are measurable. If the interval collapses, use either endpoint. All required integrals are absolutely convergent for the stated U.

For a cutoff `zeta>0`, put `k_zeta=lambda` on `|w|<=zeta` and `k_zeta=k` elsewhere. The change in `L U` is at most
\[
 C(\sigma,\Lambda)\|U_{VV}\|_\infty\zeta^{2-\sigma}.
\]
Choose zeta small enough that this is at most e. Then, with
\[
 \mathcal A_\zeta=-B+L_{k_\zeta},
\]
we have
\[
 |\mathcal A_\zeta U|\le2e\quad\hbox{globally}.\tag{SCG2.1}
\]
The cutoff may depend on U and e. All constants below are independent of it.

This process exists directly. Between independent Poisson proposals with intensity `(Lambda-lambda) 1_{|w|>zeta}|w|^(-1-sigma)dw dt`, run the additive lambda-stable Ornstein--Uhlenbeck process with drift `-B`. At a proposal accept with probability `(k_zeta-lambda)/(Lambda-lambda)`, using an independent uniform mark. For `Lambda=lambda` omit the proposals. The proposal rate is finite, so interlacing defines a nonexplosive cadlag Markov process for every measurable coefficient. Evenness gives zero finite-annulus compensation drift. Its jump density remains between the full two ellipticity bounds, including below zeta. Thus the construction does not discard the small-jump lower bound.

Choose once `0<p<min(1,sigma)` and define
\[
 \Phi(X,V)=\bigl(1+(X+V)^2+V^2\bigr)^{p/2}.
\]
In the coordinates `(X+V,V)`, B is diagonal with positive eigenvalues a,b. Consequently
\[
 B\Phi\ge bp\Phi-bp,
 \qquad L_{k_\zeta}\Phi\le C,
 \qquad\mathcal A_\zeta\Phi\le C_0-c_0\Phi,
 \tag{SCG2.2}
\]
where `c_0=bp>0`. The collision bound follows by splitting increments at a fixed multiple of `1+|(X+V,V)|`, using a Hessian bound for smaller increments and p-growth for larger ones. Since p<sigma, both integrals are finite and bounded uniformly in the base point and zeta.

For later Dynkin identities, the same argument with any exponent `q in (p,min(1,sigma))` bounds the q-moment on bounded time intervals, including stopped velocity overshoots. It also yields nonexplosion if needed. Localization and this higher moment justify Dynkin for `U-e Phi` and `-U-e Phi` at the bounded stopping times below. No coefficient derivatives are used.

## SCG3 — A uniform controlled crossing event

Fix a compact set of possible initial states `K_0`. There exist finite constants `T,R,D` and `p_cross>0`, depending only on `K_0,sigma,lambda,Lambda`, such that for every auxiliary process from SCG2, with zeta sufficiently small, an event E of probability at least p_cross has all these properties:

* the path stays in `D_R=(-R,R)^2` through time T;
* for some `0<t_L<t_R<=T`, `X_(t_L)<-1` and `X_(t_R)>1`;
* `|dX_t/dt|=|aX_t+V_t|<=D` throughout `[0,T]`.

Here is a direct uniform construction. Set T=1. Without noise the velocity-jump response at remaining time u is
\[
 (\Delta X,\Delta V)=(g(u)w,e^{-bu}w),\qquad
 g(u)=e^{-au}-e^{-bu}<0\quad(u>0).
\]
Choose a positive mark `M` near time `1/4`. Since `g(2/3-1/4)<0`, M can be chosen large enough that every deterministic initial point in K_0 has `X_(2/3)<-3`. A second negative mark `-J M` near time `3/4`, with J sufficiently large, then ensures `X_1>3` for all those initial points. Both choices are fixed structural constants. By continuity, the same strict inequalities hold with margin one for jump times in two sufficiently small disjoint windows and marks in sufficiently small intervals around M and -JM. These skeleton paths all lie in a fixed bounded rectangle.

Choose a small jump threshold r, less than half the absolute size of every allowed large mark. Realize jumps of size `|w|>r` through an independent upper-intensity Poisson process of density `Lambda |w|^(-1-sigma)`, with an independent uniform mark. Require exactly one proposal in each prescribed time/size window with uniform mark at most `lambda/Lambda`, and no other proposal with `|w|>r` before time one. Each prescribed proposal is accepted at every possible state. This event F has a positive probability p_F depending only on the fixed parameters and r, not on zeta<r.

Conditional on the entire large-proposal configuration in F, the sum of jumps of size at most r, with symmetric compensation, remains a martingale M_small in its own enlarged filtration. The two large jumps are now deterministic scheduled inputs. Evenness and the upper bound give
\[
 \mathbb E[\sup_{t\le1}|M_{{\rm small},t}|^2\mid F\text{ and its full configuration}]
 \le C\Lambda r^{2-\sigma}.
\]
This conditional statement uses independent driving measures for the large proposals and for the small noises; accepting the latter according to the actual state preserves predictability and the uniform quadratic-variation bound. It does not condition on a future event of the accepted small-noise path.

The linear variation-of-constants formula, or integration by parts in its convolution, bounds the position and velocity error by `C(a,b) sup|M_small|`. Choose r small enough that conditional probability at least one half keeps this error below the fixed skeleton margin. Then `P(E)>=p_F/2`. Increase R to contain all successful paths with a margin, and take `D=(a+1)R`. Further decreasing zeta to satisfy zeta<r has no effect on the conclusions.

## SCG4 — Hitting fixed measurable phase-space sets

Let `I=J=[-1,1]`. For the same constants and compact starting set K_0, every **closed** set `A subset I x J` satisfies
\[
 \mathbb P(\tau_A\le T,\ \tau_A<\tau_{D_R})\ge c_H |A|,
 \tag{SCG4.1}
\]
where `c_H>0` is structural and `|A|` is two-dimensional Lebesgue measure. The closed-set version is sufficient for SCG1 and avoids any unattained-debut issue. The occupation calculation itself applies to Borel A.

Set `h_A(x)=|{v in J:(x,v) in A}|`, a Borel function in `[0,2]`. On every successful path E, the one-dimensional area formula gives
\[
 \int_0^T h_A(X_t)\,dt
 \ge {1\over D}\int_I h_A(x)\,dx
 ={ |A|\over D}.\tag{SCG4.2}
\]
Indeed apply the chain rule to the absolutely continuous primitive of h_A on the portion of the continuous absolutely continuous X-path crossing I, and use `|X'|<=D`. The standard one-dimensional chain rule holds for the Borel derivative representative: its exceptional spatial null set contributes zero after multiplication by `|X'|`. Monotonicity of the crossing path is unnecessary.

Write `P_A=P(tau_A<=T,tau_A<tau_D_R)` and stop at `tau=tau_A wedge tau_D_R wedge T`. Since E entails no exit before T, removing the part after the first hit loses at most `2T` on each hit path. Hence
\[
 \mathbb E\int_0^\tau h_A(X_t)\,dt
 \ge {p_{\rm cross}|A|\over D}-2TP_A.
 \tag{SCG4.3}
\]
No conditional jump-intensity identity on E is being used.

At every time strictly before tau, a jump from `|V|<R` into the fiber A_X has intensity at least
\[
 q_0 h_A(X),\qquad q_0=\lambda(2R)^{-1-\sigma},
\]
after increasing R to exceed two. The full small-jump lower bound in SCG2 is relevant here. The count of such jumps up to and including tau is at most one and its expectation is at most P_A. The compensation identity therefore gives
\[
 P_A\ge q_0\mathbb E\int_0^\tau h_A(X_t)\,dt.
\]
To justify potentially singular fibers, first restrict the counted jumps to `epsilon<|w|<1/epsilon` and then use monotone convergence. There is no jump at the deterministic horizon with positive probability. A landing in A cannot be a domain exit because A lies strictly inside D_R. The stopped indicator `1_{t<=tau}` is predictable; its values at individual stopping times do not affect the time integral. Closedness and right continuity ensure that the finite hitting debut is attained, so it is also suitable for the value comparison below.

Combining with (SCG4.3) proves (SCG4.1), with
\[
 c_H={q_0p_{\rm cross}\over D(1+2q_0T)}.
\]

## SCG5 — Derivative-free gap proof

The coercive functions
\[
 W_+=U-e\Phi,\qquad W_-=-U-e\Phi
\]
attain their global maxima, say at `z_+` and `z_-`. At such a maximum, the drift term is zero and every velocity second difference is nonpositive, so `A_zeta W_+<=0`. On the other hand, (SCG2.1)–(SCG2.2) give
\[
 \mathcal A_\zeta W_+\ge-2e-eC_0+ec_0\Phi.
\]
The same holds for W_-. Thus both contact points lie in the fixed compact set
\[
 K_0=\{\Phi\le(2+C_0)/c_0\},\tag{SCG5.1}
\]
independent of U, its support, its derivatives, and e. Also, globally,
\[
 \mathcal A_\zeta W_\pm\ge-(2+C_0)e.\tag{SCG5.2}
\]
Write `u_+=U(z_+)`, `u_-=U(z_-)`, `d_0=u_+-u_-`, and `omega=osc_K U`. Comparison with the maximum and minimum of U on K gives
\[
 d_0\ge\omega-2e\sup_K\Phi.\tag{SCG5.3}
\]
If d_0<=0 this already proves the desired bound. Otherwise let `m=(u_++u_-)/2`. The two closed sets
\[
 A_-=(I\times J)\cap\{U\le m\},\qquad
 A_+=(I\times J)\cap\{U\ge m\}
\]
cover I x J, so at least one has measure at least two.

If A_- has this measure, start the process at z_+ and stop at its first hit of A_-, domain exit, or T. SCG4 gives hitting probability at least `p_0=2c_H>0`. Since W_+ starts at its global maximum, its stopped loss is always nonnegative. On the hit event it is at least
\[
 u_+-m-e\Phi(z_+)\ge d_0/2-e C_\Phi,
 \qquad C_\Phi=(2+C_0)/c_0.
\]
If this last number is negative, then `d_0<=2e C_Phi` already. Otherwise Dynkin and (SCG5.2) yield
\[
 p_0(d_0/2-eC_\Phi)
 \le W_+(z_+)-\mathbb E W_+(Z_\tau)
 \le(2+C_0)eT.
\]
If instead A_+ has measure at least two, the identical calculation starts at z_- and uses W_-. In both cases
\[
 d_0\le 2e C_\Phi+{2(2+C_0)T\over p_0}e.
\]
Combining this with (SCG5.3) proves (SCG1.2).

## SCG6 — Exact scope

The proof uses actual full-ellipticity processes with a coefficient-independent small-jump baseline; zeta is chosen after U only to make its equation defect small. It proves no uniform convergence of these processes, and needs none.

The crossing step is special to one spatial dimension and to a **fixed** target A. A curve in higher spatial dimension need not traverse every positive-volume spatial set. For a time-dependent target A(t), crossing a spatial interval does not imply (SCG4.2). Consequently SCG1 does not establish the target Holder estimate, projected spacetime nonconcentration, or a time-dependent profile gap. It does remove all global stationary approximate-profile families of the form required by AB1.1–AB1.2 in dimension one, including families whose local derivatives and supports diverge arbitrarily rapidly.

## SCG7 — Local gap with an arbitrary constant offset

**Status: new self-checked extension, independent review pending.** The preceding SCG1–SCG6 text is unchanged from frozen source `4523fa2d2bf794d24f2cad23e3cc98fc4ff97ac4`, independently reviewed without a material gap in `stationary_crossing_audit.md`.

Fix a compact K. There are `R_0,C_K<infinity`, depending only on K and the structural parameters, such that, for every `R>=R_0`, the following implication holds. Suppose F is bounded by one on `(-2R,2R)_X x R_V`, is locally classical (`C^1` in X and `C^2` in V, with the corresponding locally continuous derivatives) at bases in `(-2R,2R)^2`, and
\[
 \mathcal M^-F-D\le BF+c_0\le\mathcal M^+F+D
 \quad\hbox{a.e. in }(-2R,2R)^2,
 \tag{SCG7.1}
\]
where `D>=0` and c_0 is any real constant. Then, for the fixed exponent p in SCG2,
\[
 \operatorname{osc}_K F\le C_K(D+R^{-p}).
 \tag{SCG7.2}
\]
In particular, for any fixed `nu>0`, one can choose `R_*` and `D_*>0` depending only on `K,nu,sigma,lambda,Lambda` such that `osc_K F>=nu` forces `D>=D_*` on the radius-`2R_*` box. No normalized derivative or Lipschitz bound is required.

### Localization, including the essential-error interface

Choose smooth cutoffs in X and V, equal to one on the radius-R box and supported in the radius-2R box, and let G be their product with F, extended by zero. It is bounded by one and has the stated classical regularity globally. For bases in the radius-`R/2` box, the transport is unchanged, and the collision tail change is at most `C R^(-sigma)`. Thus there
\[
 \mathcal M^-G-D_R\le BG+c_0\le\mathcal M^+G+D_R,
 \qquad D_R=D+C R^{-\sigma}.\tag{SCG7.3}
\]
The clipped function G and its derivatives are continuous with compact support. Splitting the second-difference integral into small, medium, and large increments shows that its two extremals are continuous on each compact base set. Hence (SCG7.3) extends from almost every base point to every base point. This does not assume continuity of the original exterior velocity values of F.

Put `epsilon_R=C_1 R^(-p)`, with fixed C_1 sufficiently large. The growth of Phi and `|G|<=1` force both extrema of `G-epsilon_R Phi` and `G+epsilon_R Phi` to occur inside the radius-`R/2` box. For example, outside that box choose C_1 so that `epsilon_R Phi>4`, whereas at the origin the corresponding penalized comparison value is within `1+epsilon_R` of zero; enlarge R_0 to ensure `epsilon_R<=1`.

At the maximum of `G-epsilon_R Phi`, the gradient relation and second-difference ordering give
\[
 \mathcal M^+G-BG
 \le\varepsilon_R(\mathcal M^+\Phi-B\Phi)
 \le C\varepsilon_R.
\]
At the minimum of `G+epsilon_R Phi`, they give
\[
 \mathcal M^-G-BG
 \ge\varepsilon_R(B\Phi-\mathcal M^+\Phi)
 \ge-C\varepsilon_R.
\]
The favorable sign `B Phi>=0` is retained; no absolute bound on B Phi at these possibly distant contacts is asserted. Equation (SCG7.3) now yields
\[
 |c_0|\le D_R+C\varepsilon_R.\tag{SCG7.4}
\]
Consequently G has a realizable defect of at most
\[
 H=2D_R+C\varepsilon_R
\]
for the operator `-B+L` at bases in the radius-`R/2` box.

Let `E=H+epsilon_R`; in particular E>=epsilon_R. Select the realizing kernel on this box and extend it by lambda outside. Replace its small jumps by lambda below zeta, choosing zeta for this individual G so that the collision error on the box is at most E and zeta is below the fixed threshold used in SCG3. The resulting actual process has
\[
 |\mathcal A_\zeta G|\le2E
\]
on the box. The global maxima of `+G-E Phi` and `-G-E Phi` lie inside the box because E>=epsilon_R. Their operator comparison, using SCG2.2, forces them into the fixed compact set `{Phi<=(2+C_0)/c_0}`. This contact set is independent of R,D,F and their derivatives.

Choose R_0 also large enough to contain K and the whole fixed crossing domain from SCG3, including its closure, inside the radius-`R/2` box. Apply SCG4–SCG5, stopping at that crossing domain. The generator lower bound for the penalized functions is needed only before this stop. Their global maximum property still makes every stopped loss nonnegative, including jumps that overshoot the domain. The same opposite-level argument gives
\[
 \operatorname{osc}_K F=\operatorname{osc}_K G\le C_K E
 \le C_K(D+R^{-p}),
\]
because p<sigma and R>=1. This proves (SCG7.2).

## SCG8 — Logarithmically slowly varying shapes in dimension one

**Status: new self-checked consequence, independent review pending.** This strengthens the one-dimensional portion of EP3 by removing its local Lipschitz hypothesis and by allowing an integrated shape-variation budget.

Use the focusing variables and representation
\[
 q=-\log(t_*-t),\quad X=(t_*-t)^{-a}x,\quad
 V=(t_*-t)^{-b}v,\qquad
 f=c(q)+A(q)F(q,X,V),\quad A(q)>0.
\]
Fix a compact K and `nu>0`. There is a fixed sufficiently large radius `R_*`, depending only on K,nu and the structural parameters, with the following property. On a log-time interval `[q_0,Q]`, suppose:

* A,c are C^1 and the profile has the classical regularity induced by the target solution;
* the rescaled physical equation domain contains the radius-`2R_*` base box throughout this interval;
* the representation holds for every receiving velocity, with `|F|<=1` on `(-2R_*,2R_*)_X x R_V`;
* `osc_K F(q,.)>=nu` throughout the interval;
* the measurable function
  \[
    \eta(q)=\|\partial_q F(q,\cdot)\|_{L^\infty((-2R_*,2R_*)^2)}
  \]
  is locally integrable.

Then there are constants `0<c_*<1` and `C_*<infinity`, depending only on these fixed structural controls, such that almost everywhere
\[
 A'(q)+c_*A(q)
 \le C_*\eta(q)A(q)+C_*\|h\|_\infty e^{-q}.
 \tag{SCG8.1}
\]
No bound on spatial or velocity derivatives of the normalized shapes is assumed.

Indeed put `alpha=A'/A`, `beta=c'/A`, and `J=||h||_infinity e^(-q)/A`. The exact rescaled extremal equation implies
\[
 \mathcal M^-F-(|\alpha|+\eta+J)
 \le BF+\beta
 \le\mathcal M^+F+(|\alpha|+\eta+J).
\]
SCG7, with R_* chosen large relative to nu, supplies a structural `D_*>0` such that
\[
 |\alpha|+\eta+J\ge D_* .\tag{SCG8.2}
\]
This step absorbs the arbitrary offset beta.

For the sign, use the extrema of `G-epsilon_(R_*) Phi` and `G+epsilon_(R_*) Phi` from SCG7. Their F values differ by at least nu/2 after increasing R_*. At the upper contact use the upper rescaled inequality; at the lower contact use the lower one. Subtracting cancels beta and, if alpha is positive, gives
\[
 \alpha_+\le C_\nu(\eta+J+R_*^{-p}).\tag{SCG8.3}
\]
The clipping tail is included in `C R_*^(-p)`. The favorable transport signs are exactly those displayed in SCG7. When `S=eta+J` is below a sufficiently small fixed multiple of D_*, (SCG8.2) and (SCG8.3) force alpha to be strictly negative by a fixed amount. When S is larger, (SCG8.3) bounds alpha by a structural multiple of S. Increasing R_* first makes its fixed error sufficiently small. Combining the alternatives gives `alpha<=-c_*+C_*eta+C_*J`, proving (SCG8.1).

The norm of h is its essential norm. As in SCG7, clipping the velocity exterior leaves a controlled tail error and continuous extremal expressions on the contact box. The almost-everywhere spacetime inequalities extend to the classical contact expressions before evaluation; the resulting scalar differential inequality is only needed almost everywhere in q. Thus no pointwise representative of h at a contact is assumed bounded.

Writing
\[
 E(q)=C_*\int_{q_0}^q\eta(u)\,du,
\]
variation of constants gives the explicit finite-interval estimate
\[
 A(q)\le C_*\bigl[A(q_0)+\|h\|_\infty e^{-q_0}\bigr]
 \exp\{-c_*(q-q_0)+E(q)\}.
 \tag{SCG8.4}
\]
For this upper bound use `E>=0` and `c_*<1` to bound the source convolution. In particular, a common budget
\[
 E(q)\le\tfrac12c_*(q-q_0)+C_0
\]
forces power decay in `t_*-t`, uniformly with constants depending additionally on C_0. For an individual profile, `integral_(q_0)^q eta=o(q)` gives eventual power decay; a family-dependent onset does not by itself give a uniform estimate for the target.

This removes rapidly growing spatial/velocity derivatives as an escape from EP3 in dimension one. A subpower-amplitude construction in this profile class must retain a positive mean rate of normalized shape variation on the fixed rescaled box, or fail the other explicitly stated normalization/domain hypotheses. It is not a construction of such a profile and is not a solution of the full target.
