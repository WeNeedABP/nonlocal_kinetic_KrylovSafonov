# Uniform coefficient stability fails for variable references

**Status: CANDIDATE AUXILIARY COUNTEREXAMPLE, author reconstruction complete; independent audit pending.** Written during the explicitly authorized six-hour continuation beginning 2026-10-24T16:40:33Z. This is a counterexample to the coefficient-stability premise CC4.1 in `contrast_continuation_probe.md`, not a counterexample to the target Holder estimate. The kernels below are smooth in the base velocity, independent of time and position, even in the increment, and constant below a positive cutoff. Every process used is consequently an actual finite-proposal construction.

## VRS1 — Exact statement

Fix `d=1`, `0<sigma<2`, and any strict ellipticity interval `0<lambda<Lambda`. Fix also

\[
0<\gamma<\min(1,\sigma),\qquad
c((x,v),(x',v'))=
\bigl(|v-v'|+|x-x'|^{1/(1+\sigma)}\bigr)^\gamma.
\]

There exist pairs of Borel increment coefficients `k_j^+,k_j^-`, and positive cutoffs `delta_j`, such that

\[
\lambda\le k_j^\pm(v,w)\le\Lambda,\qquad
k_j^\pm(v,w)=k_j^\pm(v,-w),\qquad
k_j^\pm(v,w)=\lambda\quad (|w|<\delta_j),
\tag{VRS1.1}
\]

\[
\sup_{v,w}|k_j^+(v,w)-k_j^-(v,w)|\longrightarrow0,
\tag{VRS1.2}
\]

while their actual kinetic endpoint laws, from the same deterministic initial state `(X_0,V_0)=(0,0)`, satisfy

\[
W_c\bigl(P_{k_j^+}^{1}(0,0),P_{k_j^-}^{1}(0,0)\bigr)
\ge c_*>0.
\tag{VRS1.3}
\]

Here `W_c` is the infimum of the expected displayed cost over all endpoint couplings, and `c_*` depends only on `sigma,lambda,Lambda` (it may also be regarded as depending on `gamma`). The velocity part alone separates the laws. In particular there is **no cutoff-uniform modulus tending to zero** for coefficient perturbations, even in this smooth finite-shell subclass and at the single fixed time `T=1`.

The strict interval can be arbitrarily narrow. Thus the conclusion does not require leaving a fixed small-contrast class. It is compatible with the checked small-contrast Holder theorem: that theorem controls sensitivity to the starting point for a fixed operator, whereas (VRS1.3) concerns sensitivity to the operator.

## VRS2 — A microscopic bias and a bounded majority test

All periodic calculations use `T=R/(2pi Z)` with normalized Haar measure. All jump integrals still use real increments and the Levy measure

\[
\nu(dw)=|w|^{-1-\sigma}\,dw.
\]

Put

\[
a=\frac{\lambda+\Lambda}{2},\qquad
\kappa=\frac{\Lambda-\lambda}{4},
\]

and take `0<eta<kappa`, later tending to zero. Define

\[
L_0\phi=\operatorname{P.V.}\int[\phi(v+w)-\phi(v)]\nu(dw),
\quad
L_n\phi=\int_{1/n\le |w|<2/n}[\phi(v+w)-\phi(v)]\nu(dw),
\]

\[
L_M\phi=\int_{3\le |w|<4}[\phi(v+w)-\phi(v)]\nu(dw).
\]

The microscopic generators

\[
M_\pm=aL_0\pm\eta\cos(v)L_1
\tag{VRS2.1}
\]

have unique invariant probability measures `pi_+,pi_-`. Existence, uniqueness, smooth density, and the characterization by trigonometric-polynomial stationarity follow by the explicit small-jump/finite-proposal construction, uniform-reset component on a circle, Fourier core argument, and Fourier bootstrap in IM1. Those arguments apply with `epsilon=eta`; they do not require an eta-uniform mixing rate here. Translation by `pi` interchanges the two generators, so `pi_-` is the translate of `pi_+` by `pi`.

For completeness, write

\[
c_\sigma=\int(1-\cos w)\nu(dw)>0,
\qquad q(\xi)=\int_{1\le |w|<2}(1-\cos(\xi w))\nu(dw).
\]

The stationarity identities at frequencies 1 and 2 give, with `psi(y)=-cos y`,

\[
m_\eta:=\int\psi\,d\pi_+
=\frac{\eta q(1)}{2ac_\sigma}
 \left(1+\int\cos(2y)\,d\pi_+(y)\right),
\]

\[
\left|\int\cos(2y)\,d\pi_+(y)\right|
\le\frac{\eta q(2)}{ac_\sigma 2^\sigma}.
\]

Consequently, for all sufficiently small positive eta,

\[
m_\eta\ge\frac{q(1)}{4ac_\sigma}\eta>0,
\qquad \int\psi\,d\pi_-=-m_\eta.
\tag{VRS2.2}
\]

Choose a smooth function `chi_eta:R->[0,1]` which is zero on `(-infty,0]` and one on `[m_eta/2,infty)`. For an integer `N`, define the smooth periodic gate

\[
\Phi_N(y_1,\ldots,y_N)
=\chi_\eta\left(\frac1N\sum_{i=1}^N\psi(y_i)\right),
\qquad
p_\pm=\int\Phi_N\,d\pi_\pm^{\otimes N}.
\tag{VRS2.3}
\]

The independent bounded variables `psi(y_i)` have variance at most one. Chebyshev gives

\[
p_+\ge1-\frac4{Nm_\eta^2},\qquad
p_-\le\frac1{Nm_\eta^2}.
\tag{VRS2.4}
\]

Select `N>=64/m_eta^2`. Then `p_+-p_->=3/4`. Although the number of microscopic scales grows as eta decreases, every coefficient still lies in the same fixed ellipticity interval.

## VRS3 — Two-scale averaging with a coarse gate

Here is the precise extension of IM1/N8a needed for the construction. Fix finitely many old positive integer frequencies with `n_1>2` and `n_{i+1}>2n_i` (or the empty list), a sign `e in {+1,-1}`, and a smooth function `A(v,y)` on the two-dimensional torus with values in `[0,1]`. The separation keeps the old microscopic shells disjoint and separate from the coarse shell, so the displayed coefficients remain admissible. Consider

\[
\mathcal L_n
=aL_0+e\eta\sum_{i=1}^J\cos(n_i v)L_{n_i}
 +e\eta\cos(nv)L_n+\kappa A(v,nv)L_M,
\tag{VRS3.1}
\]

where `n>2 max_i n_i` and `n>2`. Every law starts from the same fixed probability `mu_0` on the circle, in particular it may start from `delta_0`. As `n` tends to infinity through integers, the time-`t` laws converge weakly, uniformly for `0<=t<=T`, to the laws generated by

\[
\overline{\mathcal L}
=aL_0+e\eta\sum_{i=1}^J\cos(n_i v)L_{n_i}
 +\kappa\overline A_e(v)L_M,
\quad
\overline A_e(v)=\int A(v,y)\,d\pi_e(y).
\tag{VRS3.2}
\]

The old finite-shell part and the gate are bounded operators on `C(T)` added to `aL_0`; their coefficients are smooth. Each generator therefore has the explicit Feller process, and uniqueness of its forward evolution also follows from the bounded-perturbation variation-of-constants formula.

To prove convergence, for every fixed Fourier test `e^{ikv}` the new-shell multiplier satisfies

\[
\|L_n e^{ikv}\|_\infty
=n^\sigma q(k/n)\le C_\sigma k^2 n^{\sigma-2}\longrightarrow0.
\tag{VRS3.3}
\]

All other terms acting on this fixed test are bounded uniformly in `n`, since the gate lies in `[0,1]` and `L_M` has finite rate. Thus the Fourier moments of the laws are uniformly equicontinuous in time. Compactness of the circle and a countable Fourier diagonal extraction give a subsequence converging weakly uniformly in time to probabilities `mu_t`, retaining the same initial law.

Lift the spacetime measures to `(t,v,nv mod 2pi)` and take a weak subsequential limit on `[0,T] x T^2`. Test the forward equation with

\[
\zeta(t)e^{ikv+i\ell nv},\qquad
\zeta\in C_c^1((0,T)),
\]

and divide by `n^sigma`. Every old finite-shell term and the entire gate term vanish: each is a bounded jump operator with a rate independent of `n`, even on this high-frequency test. The temporal term also vanishes. The stable and newest-shell terms converge to the microscopic stationarity identities for `M_e` in the fast variable. By varying `k`, `ell`, and a countable dense collection of temporal tests, disintegration and the microscopic core/uniqueness argument imply that the lifted limit is exactly

\[
dt\,\mu_t(dv)\,\pi_e(dy).
\tag{VRS3.4}
\]

The first marginal is `dt mu_t` by the already obtained uniform weak convergence. There is no endpoint atom in the time measure: every lifted measure has the fixed time marginal `dt`.

Now pass to the integrated forward equation against a fixed Fourier test. Equation (VRS3.3) removes the newest shell, and (VRS3.4) averages the continuous function `A(v,y)L_M e^{ikv}`. This gives the forward equation for (VRS3.2), with its original initial law. Its bounded-perturbation uniqueness identifies every subsequence. Thus the whole sequence converges, including each terminal-time moment. No stationarity of the initial law and no uniform mixing rate are assumed.

## VRS4 — Many fast phases switch a coarse jump rate

For separated positive integers `n_1<...<n_N`, define

\[
k^\pm_{\eta,\mathbf n}(v,w)
=a+\kappa\Phi_N(n_1v,\ldots,n_Nv)
          \mathbf1_{\{3\le|w|<4\}}
\ \pm\eta\sum_{j=1}^N\cos(n_jv)
          \mathbf1_{\{1/n_j\le|w|<2/n_j\}}.
\tag{VRS4.1}
\]

Require `n_1>2` and `n_{j+1}>2n_j`. The microscopic shells and coarse shell are disjoint. Therefore

\[
\lambda< a-\eta\le k^\pm\le a+\max(\eta,\kappa)<\Lambda,
\quad
\sup_{v,w}|k^+-k^-|\le2\eta.
\tag{VRS4.2}
\]

These bounds are pointwise; the same gate is used in both kernels.

Successively apply VRS3, first sending `n_N` to infinity with all earlier frequencies fixed, then `n_{N-1}`, and so on. At each step the gate is replaced by its integral in the eliminated variable against `pi_+` or `pi_-`, respectively. Its remaining dependence is still smooth and lies in `[0,1]`. The iterated limit of the velocity law from zero is the additive law generated by

\[
\mathcal L_{\mathrm{eff},\pm}=aL_0+\kappa p_\pm L_M.
\tag{VRS4.3}
\]

This is an iterated limit, not an unjustified simultaneous independent-phase assertion. To obtain actual finite frequencies, choose `n_1` so that the outermost iterated limit is sufficiently close to (VRS4.3), then choose `n_2` to approximate the next inner limit, and continue to `n_N`. The finitely many requirements for both signs are imposed together. The separation restrictions can be included in every choice.

Let

\[
q_M=\int_{3\le|w|<4}(1-\cos w)\nu(dw)>0.
\]

For the limiting additive laws at time one,

\[
\mathbb E_\pm\cos V_1
=\exp[-ac_\sigma-\kappa p_\pm q_M].
\]

Since `p_+-p_->=3/4`, their cosine expectations differ in absolute value by at least

\[
D_*:=\frac34\kappa q_M\exp[-ac_\sigma-\kappa q_M]>0.
\tag{VRS4.4}
\]

For every sufficiently small eta, choose a finite separated frequency list so that each of the two actual cosine expectations is within `D_*/8` of its iterated limit. Their difference is then at least `3D_*/4`. The number and magnitudes of the frequencies may depend on eta; `D_*` does not.

## VRS5 — Exact constant-small-jump cutoff and real kinetic laws

For the finite list just selected, both kernels equal `a` for `|w|<1/n_N`. To match the exact cutoff class in CB7 and CC4, choose `0<delta<1/n_N` and replace that common coefficient by `lambda` only on `|w|<delta`. Denote the resulting coefficients by `k^{\pm,delta}`. They satisfy (VRS1.1), remain smooth in the base variable, and still obey

\[
\sup|k^{+,\delta}-k^{-,\delta}|\le2\eta.
\tag{VRS5.1}
\]

For this fixed finite frequency list, their circle semigroups converge strongly on `C(T)`, uniformly on bounded time intervals, to those of (VRS4.1) as `delta` decreases to zero. Here is a direct justification avoiding any limiting rough-process assumption. Write their generators as

\[
A_\delta+B_\pm,
\quad
A_\delta=\lambda L_{|w|<\delta}+aL_{|w|\ge\delta},
\]

where `B_+` and `B_-` are the fixed bounded operators containing the finite microscopic shells and coarse gate. The convolution semigroups of `A_delta` converge strongly to that of `aL_0`, uniformly in bounded time intervals: this is immediate on each Fourier mode from

\[
\|(A_\delta-aL_0)e^{ikv}\|_\infty
\le C_{\sigma,a,\lambda}k^2\delta^{2-\sigma},
\]

then on all continuous functions by trigonometric approximation and contraction. The uniformly norm-convergent bounded-perturbation series transfers this convergence to `A_delta+B_\pm`; its `m`th term is bounded by `T^m||B_\pm||^m/m!`. No uniformity in the already fixed finite list is needed.

Choose delta small enough that the additional error in each time-one cosine expectation is at most `D_*/8`. Thus

\[
\left|\mathbb E_{k^{+,\delta}}\cos V_1
-\mathbb E_{k^{-,\delta}}\cos V_1\right|
\ge D_*/2.
\tag{VRS5.2}
\]

Now use the same periodic coefficients on real velocities. Each real process is the additive symmetric small-jump process of coefficient `lambda` on `|w|<delta`, interlaced with finitely many dominating Poisson proposals of intensity `Lambda 1_{|w|>=delta}nu(dw)`, accepted with probability `k^{\pm,delta}(v,w)/Lambda`. It is defined globally, has exactly the stated generator, and its projection modulo `2pi` is the circle process. Hence (VRS5.2) remains exact for the real process. Set

\[
X_t=\int_0^t V_r\,dr.
\]

These are literal kinetic processes with the required drift. The uniform upper intensity bound and evenness give finite velocity moments of every order below sigma and finite moments of the corresponding integrated velocity, by the usual large-jump split and compensated-small-jump maximal estimate. Thus the cost in VRS1 has finite expectation under, for example, the independent endpoint coupling.

Finally

\[
|\cos v-\cos v'|\le2|v-v'|^\gamma
\le2c((x,v),(x',v')).
\]

Integrating against any endpoint coupling and using (VRS5.2) yields

\[
W_c(P_{k^{+,\delta}}^1(0,0),P_{k^{-,\delta}}^1(0,0))
\ge D_*/4.
\tag{VRS5.3}
\]

Taking any sequence `eta_j downarrow0`, and making the finite choices above for each j, proves VRS1 with `c_*=D_*/4`.

## VRS6 — Consequence for the proposed continuation route

CC4.1 cannot hold uniformly over every old variable kernel in a fixed strict ellipticity interval, for any `S<infty`, `beta>0`, and fixed admissible gamma. Indeed the two kernels above differ by at most `2eta`, whereas their endpoint cost at time one is bounded below independently of eta. The same argument excludes an arbitrary right-hand modulus `omega(2eta)->0`.

This remains true if the old class is contained in a sufficiently narrow interval to satisfy the checked small-contrast Holder theorem. If a prescribed continuation convention requires the perturbation to be nonnegative rather than signed, the displayed construction does not by itself prove that more restricted failure; CC4.1 as written allows a bounded signed perturbation. No failure of starting-point regularity, cross-kernel one-block contraction, or the target Holder estimate is inferred.

The mechanism is an interaction between arbitrarily many radial shells and a coarse rate that reads their base-variable phases. Each microscopic invariant bias is only of order eta; the bounded gate distinguishes the product laws after sufficiently many phases. The finite averaging and cutoff choices are made before forming each actual process. There is no infinite-shell process, anticipative dynamics, external random environment, or replacement of the true future by free flight.

## Suggested independent audit

Check the extended two-scale limit VRS3 with its coarse gate, the order of the nested finite choices in VRS4 for both signs, and the exact constant-lambda cutoff repair in VRS5. Dependencies are IM1's finite-shell process/core/uniqueness facts and elementary Fourier/convolution semigroup facts; the proof does not use the full target or any unproved stability statement.

## VRS7 — Strengthening: nonnegative perturbations and a two-cell old reference

**Later addition; the original VRS1–VRS6 body above was frozen as blob `9b70d1ff37230f8400b2bd6d6423d351d33eb2f2`.** The signed-perturbation qualification in VRS6 can be removed by the following variation. No change to the preceding proof is needed.

Keep `a,kappa,L_0,L_n,L_M` as above, and take `0<eta<kappa/2`. Use the two microscopic generators

\[
M_0=aL_0,\qquad
M_\eta=aL_0+\eta(1+\cos y)L_1.
\tag{VRS7.1}
\]

Their invariant laws are Haar measure `H` and a smooth probability `pi_eta`, respectively. For the latter, the same finite-proposal/reset/core proof applies: the added shell coefficient is nonnegative and bounded by `2eta`, and outside the shell the coefficient is `a`. Let `psi=-cos` and `m_eta=int psi d pi_eta`. The frequency-one and frequency-two stationarity identities now read

\[
m_\eta=
\frac{\eta q(1)}{2(ac_\sigma+\eta q(1))}
 \left(1+\int\cos(2y)\,d\pi_\eta\right),
\]

\[
\left|\int\cos(2y)\,d\pi_\eta\right|
\le\frac{\eta q(2)}{ac_\sigma2^\sigma+\eta q(2)}.
\tag{VRS7.2}
\]

Thus `m_eta>=c eta>0` for all sufficiently small eta. Choose a smooth gate function `chi_eta` which is zero below `m_eta/4` and one above `m_eta/2`, and define `Phi_N` by the same average of `psi` as in VRS2. Under the product Haar law its gate expectation is at most `16/(N m_eta^2)`; under `pi_eta^N` the expectation is at least `1-4/(N m_eta^2)`. Taking `N>=128/m_eta^2` makes the difference at least `3/4`.

Define the old and new kernels before the final small-jump repair by

\[
k^0(v,w)=a+\kappa\Phi_N(n_1v,\ldots,n_Nv)
                  \mathbf1_{\{3\le|w|<4\}},
\]

\[
k^1(v,w)=k^0(v,w)
 +\eta\sum_{j=1}^N(1+\cos(n_jv))
                  \mathbf1_{\{1/n_j\le|w|<2/n_j\}}.
\tag{VRS7.3}
\]

Pointwise disjointness of the shells gives

\[
a\le k^0\le k^1\le a+\kappa<\Lambda,
\qquad0\le k^1-k^0\le2\eta.
\tag{VRS7.4}
\]

VRS3 applies with the following explicit changes. On the old side there is no added microscopic shell, so the high-frequency identities identify the conditional fast law with the unique invariant law `H` of `M_0`. On the new side, the highest shell has coefficient `eta(1+cos(nv))`; after division by `n^sigma` its constant part contributes the extra term `eta q(ell)` on the diagonal, and its cosine part gives the two neighboring Fourier modes. These are exactly the stationarity identities of `M_eta`. All old shells and the coarse gate still have bounded rates when the newest frequency tends to infinity. The fixed-frequency newest-shell term is bounded by `2eta C k^2 n^(sigma-2)` and vanishes. Therefore the same proof, with the same initial-law and terminal-time conclusions, averages the successive old phases against Haar and the new phases against `pi_eta`.

The two limiting coarse generators are again `aL_0+kappa p_i L_M`, with `p_1-p_0>=3/4`. The same bound `D_*` in (VRS4.4), finite nested choices for both kernels, and constant-lambda replacement below one common sufficiently small delta give (VRS5.2)–(VRS5.3). The perturbation remains pointwise nonnegative after that common replacement.

This proves failure of CC4.1 even if its perturbation is required to satisfy `0<=b<=1` (write the size as `2eta`). Before the common small-jump cutoff repair, the old reference has only **two increment cells**, the coarse shell and its complement; after the repair it has three. Its sole nonconstant base coefficient is the smooth bounded gate. Consequently the obstruction already applies to a reference family with a fixed finite number of radial cells and uniform starting-point Holder estimates from the checked finite-partition theorem. The old reference is allowed to vary with eta, as is required when refuting a stability modulus uniform over that family. No claim is made about continuity at one fixed reference with constants allowed to depend on its full base-variable profile.

## VRS8 — The added martingale can have vanishing quadratic variation

**Post-audit strengthening, separate from VRS1–VRS7 frozen at `7b1691cdb0d66a297c0daef5c15e742d4bc11ea3`.** The preceding audited construction has an additional quantitative property which excludes another tempting stability premise.

Use the nonnegative pair in VRS7, including its common constant-lambda cutoff repair, and write `Delta k=k^1-k^0`. The nested frequency choice permits imposing any extra lower bound on `n_1`; in particular require `n_1` to tend to infinity along the counterexample sequence. The shell separation and `sigma<2` give

\[
\sup_v\int_{\mathbb R}w^2\Delta k(v,w)\nu(dw)
\le C_\sigma\eta\sum_{j=1}^N n_j^{\sigma-2}
\le \frac{C_\sigma\eta}{1-2^{\sigma-2}}
                  n_1^{\sigma-2}
\longrightarrow0.
\tag{VRS8.1}
\]

The common cutoff change cancels in Delta k. Its support is contained in `|w|<=2/n_1`, and its increment density is even. Consequently, for every bounded twice continuously differentiable real-velocity test with bounded second derivative,

\[
\| (L_{k^1}-L_{k^0})\phi\|_\infty
\le\frac12\|\phi''\|_\infty
      \sup_v\int w^2\Delta k(v,w)\nu(dw)
\longrightarrow0.
\tag{VRS8.2}
\]

The convergence is uniform over the unit ball of the second-derivative seminorm; the coefficient perturbation is still uniformly small as well. Nevertheless the endpoint cosine separation from VRS5/VRS7 stays bounded below by the same structural positive constant.

There is also an actual-noise interpretation. Construct the new process by the old kernel evaluated at the new process's current state, plus an independent finite proposal channel for Delta k. The sum R of accepted added increments is a square-integrable martingale, because this added kernel is even and has bounded jump support. On a fixed time interval,

\[
\mathbb E\sup_{t\le T}|R_t|^2
\le4T\sup_v\int w^2\Delta k(v,w)\nu(dw)
\longrightarrow0.
\tag{VRS8.3}
\]

Thus a uniformly vanishing added martingale does not imply endpoint stability over the varying reference family. This does **not** say that the two velocity paths differ by R: the reference acceptances are evaluated at different states in the two actual evolutions, exactly as diagnosed in CC2.

For `0<sigma<1`, the same finite shells also satisfy

\[
\sup_v\int |w|\Delta k(v,w)\nu(dw)
\le \frac{C_\sigma\eta}{1-2^{\sigma-1}}
                    n_1^{\sigma-1}\longrightarrow0.
\tag{VRS8.4}
\]

The expected total variation of R on `[0,T]` is at most T times this bound. Even this stronger smallness does not restore a uniform endpoint modulus for the varying references. Neither statement concerns a fixed reference with its own regularity constants, and neither is a same-kernel starting-point counterexample.
