# Sequential closed-focus cascades coalesce rather than preserve a microscopic label

Version SFC1, 2026-10-24. **New self-checked candidate; independent review pending.** This is a concrete test of a rapidly switched focusing mechanism. It proves a cutoff-uniform terminal total-variation estimate and, for a specified periodic switching class, a derivative-free periodic approximate-profile gap. It does not cover a kernel that depends simultaneously on two hidden focal phases, nor arbitrary time-dependent kernels.

The scalar/vector coupling input is the independently reviewed FC1–FC5 in `focusing_coupling_probe.md`, using the actual coupling from `scalar_coupling_probe.md`. Put `sigma=2s in (0,2)`, fix any spatial dimension d and fixed ellipticity bounds lambda,Lambda. All coefficients below are even in the jump increment. The stable density is `|w|^(-d-sigma)`.

## SFC1 — One physical cutoff for an entire switching cascade

Fix `T_0>0`, `0<theta<1`, and
\[
 T_j=T_0\theta^j,\qquad t_0=0,\qquad
 t_j=\sum_{i<j}T_i,\qquad T_*=T_0/(1-\theta).
\]
Initially consider the forward kinetic drift `(V,0)`. On the j-th interval, let
\[
 k(t_j+t,x,v,w)
 =b_j\bigl(t,x+(T_j-t)v,(T_j-t)w\bigr),\qquad 0\le t<T_j,
 \tag{SFC1.1}
\]
where `lambda<=b_j<=Lambda` and `b_j(t,y,z)=b_j(t,y,-z)`. The functions b_j can be completely different, measurably depend on their displayed variables, and have arbitrarily fine radial structure.

Fix a **single physical cutoff** `delta>0` and require
\[
 b_j(t,y,z)=\lambda\quad\hbox{if }|z|\le\delta T_j.
 \tag{SFC1.2}
\]
Consequently `k=lambda` for `|w|<=delta` throughout every time piece. This is an actual full stable lower bound, not deletion of small jumps. The entire process on `[0,T_*]` is one additive lambda-stable kinetic process interlaced with an independent upper proposal process of intensity
\[
 (\Lambda-\lambda)\mathbf1_{|w|>\delta}|w|^{-d-\sigma}dw\,dt.
\]
This rate is finite and fixed over the whole interval, despite the infinitely many coefficient switching times. State-dependent acceptance realizes k. Extend k by lambda at and after T_*.

Thus each marginal has its ordinary cadlag velocity limit and continuous position limit at T_*. There is almost surely no jump at that deterministic time: neither the stable component nor the finite proposal process has a time atom. No limiting rough martingale problem or uniform continuity of the coefficients is assumed.

## SFC2 — The one-block estimate in a useful normalization

For the structural exponent gamma in FC1 and FC5, put
\[
 \beta={\gamma\over2(1+\sigma)},\qquad
 r=|\Delta v|+|\Delta x|^{1/(1+\sigma)}.
\]
The actual FC coupling over a closed-focus interval of length T gives, whenever `r<=T^(1/sigma)`,
\[
 \mathbb E[r_{\rm next}^{\beta}\mid\hbox{the two starting states}]
 \le C T^{-\beta}r^{(1+\sigma)\beta}.
 \tag{SFC2.1}
\]
Indeed put `A=T/r^sigma>=1` in FC3.5 and absorb `A^(-2beta)<=A^(-beta)`. This estimate includes the unsuccessful scalar-meeting event; it is not merely conditional on a favorable path.

The derivation retains the hidden terminal velocity. On an early scalar meeting, FC2 gives exactly `Delta X_T=0` and
\[
 \Delta V_T=-{\Delta x_0\over T}
 -\int_0^\tau{D_s\over(T-s)^2}\,ds.
\]
A subsequent focus therefore starts with zero position discrepancy on that event, and the stochastic error is controlled by the scalar meeting-time and maximum estimates. We use the stronger unconditional estimate (SFC2.1), so no independence between successive meeting events is needed.

For normalized endpoint distances `u_j=r_j/T_j^(1/sigma)`, (SFC2.1) becomes
\[
 \mathbb E[u_{j+1}^{\beta}\mid\mathcal F_{t_j}]
 \le C\theta^{-\beta/\sigma}u_j^{(1+\sigma)\beta}
 \quad\hbox{when }u_j\le1.
 \tag{SFC2.2}
\]
On any history where this condition fails, continue by an arbitrary valid coupling, for example independent future noises. At every interval boundary each marginal still has its actual conditional transition law.

## SFC3 — Exact coalescence at the finite accumulation time

Set
\[
 \kappa=1+\sigma/2,
 \qquad \delta_*=(1+\sigma-\kappa)\beta=\sigma\beta/2>0.
\]
If `0<u_0<1`, define `epsilon_j=u_0^(kappa^j)` and let G_j be the event that `u_i<=epsilon_i` for `0<=i<=j`. Conditional Markov inequality applied to (SFC2.2) gives
\[
 \mathbb P(G_j\setminus G_{j+1})
 \le C\theta^{-\beta/\sigma}
          u_0^{\delta_*\kappa^j}.
 \tag{SFC3.1}
\]
Here the probability bound can be obtained conditionally on G_j and then integrated; it does not condition the dynamics on future successes.

Since `kappa^j>=1+j(kappa-1)`,
\[
 \sum_{j\ge0}u_0^{\delta_*\kappa^j}
 \le {u_0^{\delta_*}\over1-u_0^{\delta_*(\kappa-1)}}.
\]
For all sufficiently small structural u_0, therefore,
\[
 \mathbb P\left(\bigcap_{j\ge0}G_j\right)
 \ge1-Cu_0^{\delta_*}.
 \tag{SFC3.2}
\]
On this event
\[
 r_j\le T_j^{1/\sigma}u_0^{\kappa^j}\longrightarrow0.
\]
Both marginals have their actual cadlag limits at T_* by SFC1, so their full phase states coincide at T_* on this event. This is **exact** phase-space coalescence at a finite time, not convergence in a weak metric with two distinct limiting states.

For precision about the infinite concatenation, construct the joint law successively on every finite list of intervals, with fresh conditional coupling randomness after each boundary. The consistent laws define the pair on `[0,T_*)`. Each marginal agrees, on every finite prefix, with the single globally constructed finite-proposal process from SFC1. It therefore almost surely has that process's cadlag extension to T_*. Taking the intersection of the two probability-one extension events defines the joint endpoint. After a coincident endpoint, synchronous continuation is admissible because the full states and the kernel are now the same.

The coupling inequality proves, with total variation defined as `sup_A |mu(A)-nu(A)|`,
\[
 \left\|P_{0,T_*}(z,\cdot)-P_{0,T_*}(z',\cdot)\right\|_{\rm TV}
 \le C\min\left\{1,
 \left({|v-v'|+|x-x'|^{1/(1+\sigma)}\over T_0^{1/\sigma}}\right)^{\delta_*}\right\}.
 \tag{SFC3.3}
\]
For initial distances above the small threshold use the bound by one and increase C. At zero initial distance use synchronous paths immediately. Constants are independent of delta, all shell numbers, all radial frequencies, and all choices of b_j within (SFC1.1)–(SFC1.2). The geometric focus schedule is an extra hypothesis.

This terminal result alone is not a local Holder theorem for an arbitrary bounded source: a source integral before the coalescence time still needs its own estimate. It does, however, rule out preservation of a terminal bounded label by this exact sequential cascade.

## SFC4 — The same cascade for the stable Ornstein--Uhlenbeck profile drift

Now use
\[
 a=(1+\sigma)/\sigma,\qquad b=1/\sigma,\qquad
 dX=-(aX+V)dt,\quad dV=-bVdt+dJ.
\]
For a focus interval of length T define, for `0<=t<T`,
\[
 A_T(t)=e^{-a(T-t)},\qquad
 C_T(t)=e^{-a(T-t)}-e^{-b(T-t)},
 \qquad Y_t=A_T(t)X_t+C_T(t)V_t.
 \tag{SFC4.1}
\]
Then `A_T'=a A_T`, `C_T'=A_T+b C_T`, so Y has zero transport drift and its jump increment is `C_T(t) w`. At t=T, Y_T=X_T. Let the kernel have the closed form
\[
 k(t,x,v,w)=b_j\bigl(t,A_T(t)x+C_T(t)v,C_T(t)w\bigr).
 \tag{SFC4.2}
\]
The scalar/vector Y evolution is closed, with intensity factor `|C_T(t)|^sigma`. For `0<T<=1`,
\[
 c_\sigma(T-t)\le |C_T(t)|\le T-t,
 \qquad e^{-a}\le A_T(t)\le1.
 \tag{SFC4.3}
\]
Thus the scalar meeting estimates on the first half interval have exactly the same T-powers as FC1, with structural constants.

Here is the hidden velocity calculation, including its sign. For the coupled scalar difference D before meeting,
\[
 dD_t=C_T(t)d(\Delta J_t),\qquad
 d(e^{bt}\Delta V_t)={e^{bt}\over C_T(t)}dD_t,
\]
and
\[
 {d\over dt}{e^{bt}\over C_T(t)}
 =-{e^{bt}A_T(t)\over C_T(t)^2}.
\]
At an early meeting tau, subsequent velocity increments can be synchronous because the Y values and therefore the entire kernels coincide. Integration by parts gives
\[
 \Delta X_T=0,\qquad
 \Delta V_T=e^{-bT}\left[
 -{A_T(0)\Delta x_0\over C_T(0)}
 +\int_0^\tau {e^{bs}A_T(s)D_s\over C_T(s)^2}\,ds
 \right].
 \tag{SFC4.4}
\]
By (SFC4.3), the deterministic term is bounded by `C |Delta x_0|/T` and the integral by `C T^(-2) tau sup|D|`. Also `|D_0|<=C(|Delta x_0|+T|Delta v_0|)`. The same Holder exponents as FC2 give its bound with changed structural constants.

The failure-event estimate also transfers. The centered velocity noise has moments at scale `T^(1/sigma)` and its integrated position noise at scale `T^(1+1/sigma)`, because the OU convolution kernels are bounded by a constant and by `T-t`, respectively. Deterministic pair differences have the same bounds as in FC3, up to structural factors. Therefore (SFC2.1)–(SFC3.3) hold for this OU cascade whenever `T_*<=1`.

Condition (SFC1.2) still enforces the same physical cutoff delta: (SFC4.3) gives `|C_T(t)w|<=T|w|`. Hence the entire OU cascade is again one additive lambda-stable OU process plus a uniformly finite-rate residual proposal process. In particular its terminal cadlag limit and lack of a deterministic-time jump are actual marginal facts, not assumptions about the coupling.

## SFC5 — A genuine periodic approximate-profile gap for this switching class

Fix period one and a ratio `0<theta<1`. On each phase period, require the kernel to contain the OU cascade from SFC4 on the phase interval `[1/2,3/4)`, with `T_j=(1-theta)theta^j/4`. Outside that interval it can be any measurable increment-even kernel between lambda and Lambda. Throughout the period require the same `k=lambda` for `|w|<=delta`, for one fixed delta>0; repeat the entire coefficient periodically. Set any admissible coefficient at the accumulation phase `3/4`.

Let `vartheta` denote the increasing phase clock and
\[
 \mathcal G=\partial_\vartheta-B+L_{k(\vartheta)}.
\]
For every compact K in phase space, there is a structural constant C_K, independent of delta and all internal shell data, such that every bounded, globally classical, one-periodic profile U with `|U|<=1` and
\[
 |\mathcal G U|\le e\quad\hbox{a.e.},\qquad0<e\le1,
 \tag{SFC5.1}
\]
satisfies
\[
 \operatorname{osc}_{[0,1]\times K}U\le C_K e.
 \tag{SFC5.2}
\]
For the original decreasing log-phase convention, replace `vartheta` by `-q mod 1`. This is a statement about an actual realizing kernel with the specified switching structure. It is not asserted for every profile satisfying only the unrestricted extremal sandwich.

### Contact points and legitimate use of the essential defect

Use `Phi=(1+|X+V|^2+|V|^2)^(p/2)`, with `0<p<min(1,sigma)`. Uniformly,
\[
 \mathcal A_\vartheta\Phi\le C_0-c_0\Phi,
 \qquad\mathcal A_\vartheta=-B+L_{k(\vartheta)}.
 \tag{SFC5.3}
\]
At a maximum over the phase circle and full phase space of `+U-e Phi` or `-U-e Phi`, the phase derivative vanishes. The two extremal inequalities obtained from (SFC5.1) extend everywhere by continuity of the classical transport and the extremals. The latter continuity follows from local Hessian bounds, dominated convergence on annuli, and the bounded-profile tail. The same maximum comparison as in SCG5 therefore forces both contact states into one structural compact K_0, independently of their phase coordinates.

Moreover the actual finite-cutoff process avoids every spacetime Lebesgue null set in occupation. To see this, condition on its finite independent upper proposal schedule up to a positive observation time. After the last proposal there is a strictly positive additive stable OU interval. Its transition law has a density: its characteristic exponent is
\[
 \lambda\int_0^t|g(s)\xi+e^{-bs}\eta|^\sigma ds,
 \quad g(s)=e^{-as}-e^{-bs},
\]
up to the positive stable Fourier normalization. For fixed t>0 the integral is a strictly positive continuous homogeneous function on the frequency unit sphere, since g and `e^(-bs)` are linearly independent. It therefore bounds `c_t |(xi,eta)|^sigma` below, and the characteristic function is integrable. Convolution with the arbitrary state at the last proposal preserves absolute continuity. Conditioning and Fubini prove the occupation assertion. The event of no proposal has the same additive-density conclusion.

Thus (SFC5.1), with its essential rather than pointwise bound, can be integrated in Dynkin along the actual process. Localization and the higher q-moment version of (SFC5.3), for some `p<q<min(1,sigma)`, handle overshoots and justify removal of spatial stops. Consequently, for each of the globally maximized functions `W_+=U-e Phi`, `W_-=-U-e Phi`, the expected nonnegative loss over a path of duration at most two is at most C e.

### A fixed positive probability of equal terminal states and phases

Start one process at each of the two contact phase/state points. Run them independently until the next occurrence of phase `1/4`; the two waiting durations may differ but are each at most one. Their expected Phi values at that phase are uniformly bounded by (SFC5.3). Choose one structural compact K_1 large enough that both states belong to K_1 with probability at least one half.

From phase `1/4` to `1/2`, use independent paths. The two-jump OU open-ball support construction of TP3/EP1, with fixed duration `1/4`, gives a uniform positive probability p_s from every point of K_1 of arriving inside an arbitrarily prescribed fixed small ball around zero. Its constants are independent of the physical cutoff: the full lambda baseline always remains present, and the conditional small-jump quadratic-variation bound uses only Lambda. No arbitrary measurable target set is involved here.

Choose this fixed ball so small that any two points in it have normalized kinetic distance small enough for the OU version of (SFC3.2) to give cascade coalescence probability at least one half. At phase `1/2`, condition on the two endpoints and use that cascade coupling through phase `3/4`. The resulting full paths have their genuine marginals, and their phase states are exactly equal at the common terminal phase with probability at least
\[
 p_c\ge\tfrac12 p_s^2\tfrac12=p_s^2/4>0.
 \tag{SFC5.4}
\]
Failure histories are continued by any valid coupling. Total elapsed time for either marginal is bounded by `1+1/2<2`.

Let the contact values be `u_+=U(vartheta_+,z_+)` and `u_-=U(vartheta_-,z_-)`, and put d_0=u_+-u_-. Their difference is at least
\[
 \operatorname{osc}_{[0,1]\times K}U-2e\sup_K\Phi.
\]
Every terminal loss of its corresponding globally maximized W is nonnegative. On the coalescence event the sum of these two losses is exactly
\[
 d_0-e\Phi(z_+)-e\Phi(z_-)+2e\Phi(Z_{\rm terminal})
 \ge d_0-Ce,
\]
because the two terminal U values cancel at the same phase and state. If this lower bound is negative, the required estimate is already immediate. Otherwise the expected-loss bounds and (SFC5.4) give
\[
 p_c(d_0-Ce)\le Ce.
\]
This proves (SFC5.2).

## Exact remaining obstruction

This eliminates a concrete rapidly switching candidate: a periodic profile cannot sustain subpower oscillation with vanishing defect merely by passing a label through an infinite, geometrically scheduled succession of **closed** focusing mechanisms. The proof works in every spatial dimension and at arbitrary fixed contrast.

It does not permit each b_j to read an additional independent focal coordinate. In that case equality of Y need not make the two actual kernels equal, synchronous continuation after scalar meeting is invalid, and the one-block estimate used here is unavailable. Nor may one impose the geometric cascade schedule on an arbitrary kernel. A genuinely coupled multi-phase construction remains outside both this result and the stationary crossing argument.
