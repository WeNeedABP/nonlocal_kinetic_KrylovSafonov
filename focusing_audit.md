# Independent audit of terminal spatial focusing

CANDIDATE_VERSION:

- Whole `source_checks.md` at initial reading: Git blob `784493b9f47c1c6d2e6aa598b10f1f0e35ebd029`. At final verification: `62341f7b2d6752ac0cf12a2f71efc712c923f902`; an unrelated N11 section was inserted, and the N10 bytes remained identical.
- Exact N10 span: starts at `## N10 —` and ends immediately before the next level-two heading, including the intervening final blank line. That next heading was `## Exact unresolved bridge` initially and `## N11 —` at final verification. Length: 6055 bytes. Git blob: `44d0fe0c8a010ef11947d7846560613621e8a0bb`. SHA-256: `85a93f4008f7e8e465b7fcd2a728a1582b3692c28c4849af59a8bd86864bfc58`.
- The mathematical theorem and construction, from `## N10 —` through immediately before `### N10c —`, occupy 4128 bytes. Git blob: `cb0edb240cdc9867f2fee0b727fb3bef97a3b74a`. SHA-256: `dd2836fe52fe47c4bb0b751a8e275a923f8b6cc86c0ed686d9c3b06cc6eef43e`.
- `finite_time_nonconcentration.md`: whole-file Git blob `1adc77b7c3f27f9bce7f4ffe81a709b7b60e4b2d`. Removing only its new post-audit status paragraph reproduces the previously identified proof blob `c61cb509a30b2a45da5fbd0838e5cfbb09bc8dc0`; this byte-level check was actually performed.
- `invariant_measure_probe.md`: whole-file Git blob `f22ffbe3a23fadbd6957aa7de4a4d280f2e1c676`. Removing only its new post-audit status paragraph reproduces the reviewer's previously audited proof blob `7dac3e18f5acef5de28ac13b1845843d4e3a95c0`; this byte-level check was actually performed.
- N8 dependency span, from `## N8 —` through immediately before `## N9 —`: 7864 bytes, Git blob `08b80cbf34838259706d6f3121e8ff560bf253a0`, SHA-256 `e0b54d844b01ca3c9de034054d36ace5322722b9cb718ff8de7d48f8633ff172`.
- Consulted prior review: `finite_time_audit.md`, whole-file Git blob `82b5e6edbbd4511ca37603dee5209d099316d19e`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE:

Manual mathematical reconstruction by the separate `/root/invariant_audit` reviewer worker. The reviewer previously read the full research procedure, exact target, and invariant-measure proof, and now read N10, N8, and the complete finite-time nonconcentration proof. The earlier finite-time audit was consulted, but its verdict was not treated as evidence for the new focusing step. The reviewer reconstructed the generator transformation, time-change uniqueness, terminal-time limit, process construction, and density existence. No formal proof assistant or numerical certificate was used. All seven worker slots were occupied; no additional reviewer was spawned for this subtask.

SCOPE_CHECKED_AND_NOT_CHECKED:

Checked the N10 theorem, equations N10.1--N10.5, and N10a--N10b: at the same terminal time `T0=3/4`, actual real-space kinetic laws from the same uniform rectangle initial density can have spatial marginals concentrating on sets of vanishing Lebesgue measure in one fixed bounded interval, while retaining the same prescribed strict ellipticity constants. Checked the required FT1/N8a and microscopic-invariant-measure interfaces. Checked the stated limitation that this supplies neither a time-integrated projected concentration theorem nor a counterexample to the target.

N10c's repeated-focusing scaling discussion is interpreted only as its stated diagnostic for one proposed mechanism, not as a nonexistence theorem. The external source attribution in N10d was not checked against the published paper. Its elementary conditional calculation is correct if the stated representation and decay of the derivatives hold: the integral of a third derivative vanishes when its second derivative vanishes at both ends. No N10d assertion is used in the focusing theorem.

VERDICT: **NO_GAP_FOUND in N10.1--N10.5 and their stated fixed-terminal-time spatial-marginal consequence.**

ISSUES:

- No material mathematical gap or required repair was found in the audited theorem.
- The generator calculation for `sigma<=1` must not be justified by separately integrating the two transport drift terms in expectation: a first velocity moment need not exist. The pathwise semimartingale product identity, or localization before cancellation, justifies the calculation without that assumption. This is a valid interpretation of the written cancellation and is reconstructed below.
- The endpoint law should be understood as equality of probability measures obtained from continuous-test convergence or the time-change characterization. One need not assume that the boundary of `E_N` has zero probability. This closes a possible presentation ambiguity without changing the proof.
- The single selected microscopic time may depend on `N`. The factor `c_N` is what aligns those times with the common physical terminal time while preserving ellipticity. Dropping this factor or its interior ellipticity reserve would remove a load-bearing step.
- The theorem concerns a spatial marginal at one fixed time. It gives no interval of spatial concentration of length bounded below independently of `N`, and no conclusion about the target's bounded classical backward solutions. These restrictions are correctly stated in the candidate and must remain in summaries.

MOST_FRAGILE_STEP_RECONSTRUCTED:

The transformed variable `Y_t=X_t+(T0-t)V_t` has a closed one-dimensional time-inhomogeneous generator. Its jump law depends only on `Y_t`; the two deterministic transport terms cancel pathwise. Changing increments from `w` to `u=(T0-t)w` gives the factor `(T0-t)^sigma`, not its reciprocal. The modulo process consequently has exactly the fixed microscopic semigroup run at clock `q(t)`. At the common terminal time the velocity contribution to `Y` vanishes, so this is an exact spatial law identity. Full details follow below.

SOURCE_AND_HYPOTHESIS_CHECKS:

The load-bearing input is the written FT1 concentration theorem from a Haar initial law, not stationary concentration and not entropy divergence alone. The N8a spacetime two-scale argument, its finite-moment use in FT1, and the finite-shell process/core arguments were inspected at the versions above. Standard semimartingale integration by parts, the change-of-variables formula for Levy measures, Feller semigroup uniqueness on a core, Poisson interlacing, and the elementary maximal martingale bound have all their hypotheses checked here. The new argument imports no external kinetic regularity theorem.

## 1. FT1 supplies the required microscopic input

Fix `0<sigma<2` and `0<lambda<Lambda`. Choose strict interior constants `lambda<bar_lambda<bar_Lambda<Lambda`, and a fixed `0<delta<1/2` satisfying

\[
(1-\delta)\bar\lambda\ge\lambda,
\qquad (1+\delta)\bar\Lambda\le\Lambda.
\]

These choices can depend only on the original ellipticity constants. No limit in `N` changes them. Set

\[
q_0=\frac{T_0^{1+\sigma}}{1+\sigma},
\qquad I=[(1-\delta)q_0,(1+\delta)q_0].
\]

This is one fixed interval of positive length, bounded away from zero. FT1 applies with the interior ellipticity constants to give finite-shell kernels `b_N` and sets `E_N`, with

\[
H(E_N)\le\frac{2}{m^2N},\qquad
\frac1{|I|}\int_I P_q^{(N)*}H(E_N)\,dq
\ge 1-\frac{36}{m^2N}.
\]

Here `m>0` depends only on the fixed microscopic parameters. The list for each final `N` is allowed to depend on `N` and on `I`.

For clarity, the FT1 dependency is substantive and valid. With the old frequency list fixed, N8a identifies the old forward law from Haar by uniform convergence of fixed Fourier modes and uniqueness of the old weak forward equation. At frequency `k+ell n`, integration against a compactly supported time test and division by `n^sigma` removes the time derivative and the old shell terms. Conditional microscopic stationarity then forces the conditional law to be the unique non-Haar microscopic invariant probability `pi`. This is a spacetime statement; no equilibrium assertion at time zero is used. Averaging it over the fixed interval yields the two-scale product convergence needed for the finite family of first- and second-moment tests in FT1. The IM2 moment recursion then gives the displayed concentration, not just unbounded entropy.

Choose a microscopic time `q_N` in `I` whose set probability is at least its average, and define `c_N=q_N/q0`. The selected time exists for the measurable probability function; no common time of concentration for all microscopic kernels is required. Then

\[
1-\delta\le c_N\le1+\delta,
\qquad P_{q_N}^{(N)*}H(E_N)\to1.
\]

## 2. The full process exists and remains admissible through the focusing time

Write `a(t)=T0-t` for `t<T0`. The physical coefficient is

\[
c_N b_N(x+a(t)v,a(t)w).
\]

It is measurable and even in `w`. Its values lie between `c_N bar_lambda` and `c_N bar_Lambda`, hence between the originally prescribed `lambda` and `Lambda`. At and after `T0`, the chosen constant coefficient `c_N a0` satisfies the same bounds.

For a fixed finite list, put

\[
r_N=\frac1{T_0 n_{\max}}>0.
\]

Whenever `|w|<r_N` and `0<=t<T0`, one has `|a(t)w|<1/n_max`; all nonconstant shells are absent. The small-jump coefficient is thus the single time-independent constant `c_N a0`. The same is true after `T0` by definition. Use its additive symmetric small-jump Levy process, and dominate all remaining increments by the Poisson measure with intensity

\[
\Lambda\mathbf1_{\{|w|\ge r_N\}}|w|^{-1-\sigma}\,dw\,dt.
\]

Its rate is finite for each `N`. Accept proposals using the stated coefficient divided by `Lambda`, evolve `X` by integrating `V`, and interlace these operations. This construction is nonexplosive on finite time intervals. It is valid for the time- and position-dependent coefficient; acceptance probabilities remain measurable and bounded between zero and one.

There is no terminal singularity hidden in moving the shells to large physical increments. For the shell corresponding to frequency `n_j`, its physical jump mass is exactly

\[
\int_{1/(n_ja(t))\le |w|<2/(n_ja(t))}|w|^{-1-\sigma}\,dw
=a(t)^\sigma n_j^\sigma
  \int_{1\le|u|<2}|u|^{-1-\sigma}\,du.
\]

For each fixed list this tends to zero as `t` increases to `T0`. Its time integral is finite. The finite-rate proposal construction also shows directly that no accumulation of jumps with diverging sizes occurs at the terminal time. The resulting velocity is cadlag and therefore pathwise bounded on each compact time interval, although its expectation need not have a first moment.

## 3. Exact generator transformation and clock

The semimartingale product rule gives, pathwise,

\[
dY_t=dX_t+a(t)\,dV_t+V_{t-}\,da(t)
=a(t)\,dV_t.
\]

The cancellation uses `dX_t=V_t dt` and `da=-dt`; the distinction between `V_t` and `V_{t-}` is irrelevant to the Lebesgue-time integral. Localization justifies any intermediate Ito test if desired. No expectation of `|V_t|` is needed.

A velocity increment `w` therefore gives a `Y` increment `u=a(t)w`. For a smooth periodic test function and `t<T0`,

\[
\begin{aligned}
G_t^Y\varphi(y)
&=c_N\int[\varphi(y+a(t)w)-\varphi(y)]
 b_N(y,a(t)w)|w|^{-1-\sigma}\,dw\\
&=c_Na(t)^\sigma\mathscr L_{b_N}\varphi(y).
\end{aligned}
\]

The change of variables gives `dw=a^{-1}du` and `|w|^{-1-sigma}=a^{1+sigma}|u|^{-1-sigma}`, so the net multiplier is `a^sigma`. When compensation is required, changing the cutoff produces only an integral of an odd function over a finite symmetric annulus; it vanishes because `b_N(y,u)` is even. This holds state by state.

The generator is closed in the variable `y`: no remaining dependence on the hidden velocity or position appears. The time-homogeneous microscopic generator `G=L_{b_N}` has the Feller semigroup and core established for finite-shell kernels. Its time-inhomogeneous martingale problem with generator `q'(t)G` has the deterministic time-change law, where

\[
q'(t)=c_Na(t)^\sigma,\qquad
q(t)=\frac{c_N}{1+\sigma}
\left[T_0^{1+\sigma}-(T_0-t)^{1+\sigma}\right].
\]

One can verify uniqueness directly: for a terminal test in `D(G^2)`, use the backward test `P_{q(b)-q(t)}phi`, whose time derivative is `-q'(t)G` applied to that test. The weak forward equation makes its expectation constant. Density of `D(G^2)` gives equality of laws for all continuous tests. This argument allows `q'` to vanish at the terminal time and requires no inverse clock with a bounded derivative.

## 4. The initial law is exactly the required Haar law modulo one period

Take the same independent uniforms `X0,V0` on `[0,2pi)` for every `N`, independent of all jump noise. For each fixed value of `V0`, translation of the uniform `X0` modulo `2pi` gives

\[
Y_0\bmod2\pi=(X_0+T_0V_0)\bmod2\pi\sim H.
\]

This even makes the folded initial `Y0` independent of `V0`, although that extra independence is unnecessary once the projected generator is closed. The real variable `Y0` need not be Haar on an interval; only its circle projection is being used. The initial joint real density remains exactly `(2pi)^{-2}1_[0,2pi)^2`, with no `N`-dependent preparation.

Thus the circle law of `Y_t` is `P_{q(t)}^{(N)*}H` for `t<T0`. At the endpoint, the pathwise boundedness of velocity gives `a(t)V_t ->0`; `X_t` is continuous, so `Y_t -> X_T0`. Also `q(t)->q_N`, and the microscopic semigroup is weakly continuous. Taking limits against continuous circle tests identifies the entire law

\[
\operatorname{Law}(X_{T_0}\bmod2\pi)=P_{q_N}^{(N)*}H.
\]

This identity is valid on every Borel set after the measures have been identified. It does not require a continuity-set assumption on `E_N`. In particular the probability of `E_N` tends to one, as claimed.

## 5. Compact spatial receiving sets and actual density functions

The increment-evenness and upper bound are global and unchanged. Splitting at a large jump radius gives the same uniform tail estimate as before: the probability of at least one large jump is bounded by its compensator, and the compensated small-jump martingale has a uniformly bounded quadratic variation. State and time dependence do not alter these estimates. Alternatively the low-order maximal moment argument in N8c works for any fixed `0<p<min(1,sigma)`. Consequently one can choose a single radius `R`, independent of `N`, with

\[
\mathbb P(|X_{T_0}|>R)\le\tfrac14.
\]

Here `|X_T0|<=2pi+T0 sup_{t<=T0}|V_t|` pathwise, so only the uniform velocity tail is needed. Intersect the periodic lift of `E_N` with `[-R,R]`. It meets only a fixed finite number of periods, and hence has Lebesgue measure at most `C_R H(E_N)`, tending to zero. Its probability is at least the folded probability minus `1/4`, and is therefore at least `1/2` for all sufficiently large `N`.

For each fixed `N`, the joint process has an actual bounded density on every finite time interval. This can be checked without assuming strong continuity of a semigroup on all of `L^infinity`: between proposed jumps, the constant small-jump kinetic evolution is a random affine map with determinant one and preserves the `L^infinity` bound on a density. For a fixed proposed increment, acceptance and rejection split the current density into two bounded multiples, and the accepted piece is translated in velocity. The resulting density has at most twice the previous `L^infinity` bound. The proposal count has finite Poisson rate, so averaging `2` to that count gives a finite bound for each fixed `N`. Absolute continuity and conservation of total probability follow at the same time. This directly supports the density claim for the time-dependent, position-dependent construction.

Equivalently, the adjoint shell perturbation is bounded on both `L^1` and `L^infinity`, with norm at most a constant times

\[
c_N\varepsilon\,a(t)^\sigma\sum_j n_j^\sigma.
\]

Its time integral is finite. No uniform-in-`N` bound on this perturbation norm is required. Integrating the joint density over velocity yields an absolutely continuous spatial probability law; a uniform bound on that spatial density is neither assumed nor proved.

## Conclusion within the audited scope

The construction proves failure of uniform integrability for fixed-time spatial receiving densities, from one fixed bounded compactly supported joint initial density, over globally increment-even kernels with the same prescribed strict ellipticity bounds. The terminal time is the same for every kernel. The alignment of microscopic times through the bounded factors `c_N`, the closed generator for `Y`, and the lack of any terminal singularity are all valid.

This auxiliary theorem does not establish projected spacetime concentration on a nonvanishing interval, and it does not settle the exact target Holder estimate.
