# Quantitative obstructions to paired microscopic focusing phases

**Status: new written auxiliary results; self-review only, independent audit pending.** These are constraints on proposed coupled-focus constructions for actual uniformly elliptic kinetic jump processes. They neither prove projected spacetime uniform integrability for the whole class nor refute the target backward Holder estimate. The single-focus estimates submitted separately for independent review remain in `spacetime_focus_probe.md` and are not modified here.

The substantive new result is that two opposite velocity phases cannot acquire independent non-Haar microscopic laws in spacetime occupation when their sum is a high-frequency pure time-space phase. The required mixed correlation is forced to vanish. A second consequence rules out concentration within an explicit class of dissociated affine-phase Riesz-product occupation densities.

## MF1 — Uniform oscillatory occupation for actual stopped processes

Fix `0<sigma<2`, `0<lambda<=Lambda`, `T<infinity`, and an initial bound `|V0|<=R0`. Let `(X,V)` be an existing nonexplosive real kinetic process in dimension one with `dX=V dt`, zero continuous martingale covariance in velocity, zero symmetric compensated drift, and an even predictable jump compensator between `lambda |w|^{-1-sigma}` and `Lambda |w|^{-1-sigma}`. The coefficients may depend on time, position, velocity, and the entire past. Let `tau<=T` stop the process before velocity leaves `[-R,R]`, with endpoint overshoots allowed. Finite-shell processes with the common uniform rectangle initial law are examples.

There are constants `C<infinity` and `eta>0`, depending only on these fixed parameters, such that

\[
\left|\mathbb E\int_0^\tau
 e^{i(\omega t+\xi X_t)}\,dt\right|
\le C(1+|\omega|+|\xi|)^{-\eta}.
\tag{MF1.1}
\]

This is the actual-process form of the reciprocal-velocity corrector calculation in VS5 of `velocity_slab.md`. The only lower-ellipticity input is VS3: for every bounded range of centers `a` there is `epsilon>0` such that

\[
\mathbb E\int_0^\tau
 \mathbf1_{\{|V_t-a|<r\}}dt\le C r^\varepsilon,
\quad 0<r\le1.
\tag{MF1.2}
\]

The following reconstruction records its precise use. In particular the statement is not borrowed from a free-transport averaging claim.

### Corrector proof

Take a fixed smooth compactly supported velocity cutoff `chi`, equal to one on `[-R,R]`, supported in `[-S,S]` for some fixed `S>R`. If `|omega|>2S|xi|`, use

\[
g(v)=\frac{\chi(v)}{i(\omega+\xi v)}.
\]

The quotient and its first two derivatives are bounded by `C/|omega|`. The centered-difference formula gives `||L_Kg||_infinity<=C/|omega|`. Applying the stopped Dynkin identity to `exp(i(omega t+xi x))g(v)` bounds the desired integral by `C/|omega|`.

Otherwise, at large frequencies one has `xi!=0` and the resonance center `a=-omega/xi` lies in `[-2S,2S]`. Let `theta` be a fixed smooth cutoff equal to one on `[-1,1]` and zero off `[-2,2]`. For `0<delta<=1/2`, use

\[
g(v)=\frac{\chi(v)[1-\theta((v-a)/\delta)]}
 {i(\omega+\xi v)}.
\]

It is smoothly defined as zero at the resonance. Its supremum is at most `C|xi|^{-1}delta^{-1}`, and its second derivative is at most `C|xi|^{-1}delta^{-3}`. Splitting the even jump integral at `|w|=delta` gives

\[
\|L_Kg\|_\infty
\le C|\xi|^{-1}\delta^{-1-\sigma}.
\]

Before `tau`, the transport part of the test equals the desired phase times `1-theta`. The discarded part is bounded in absolute value by the slab occupation (MF1.2), with width `2delta`. Endpoint values of the test are bounded even on a velocity overshoot, because `g` is compactly supported. Thus

\[
\left|\mathbb E\int_0^\tau e^{i(\omega t+\xi X_t)}dt\right|
\le C\left[\delta^\varepsilon
+|\xi|^{-1}\delta^{-1-\sigma}\right].
\]

Choosing `delta=|xi|^{-1/(1+sigma+epsilon)}` at sufficiently large frequencies proves (MF1.1) with

\[
\eta=\frac{\varepsilon}{1+\sigma+\varepsilon}>0.
\]

Bounded frequencies are covered by `tau<=T`. The noncompact spatial test is justified by a spatial cutoff and localization: its velocity factor is compactly supported, so the spatial-cutoff transport error is uniformly bounded and tends to zero. The collision term is bounded by the centered-difference estimate. No first velocity moment is used.

### Fixed initial law and positive stopped mass

Take the same initial law as N10, independent uniforms on `[0,2pi)` for `X0,V0`. The large-jump/small-jump maximal estimate uses only the upper compensator bound and gives, for sufficiently large `R`,

\[
\sup_K\mathbb P\left(\sup_{t\le T}|V_t|>R\right)
\le C_\sigma\Lambda T R^{-\sigma}.
\]

Consequently a single sufficiently large `R` gives `E tau>=T/2` for `tau=T wedge inf{t:|V_t|>R}`. Constants in (MF1.1) then remain uniform after normalizing the stopped occupation measure to be a probability. This supplies actual full-class processes, a common initial law, and a nonvanishing occupation mass for the results below.

## MF2 — Two opposite velocity phases cannot have independent biased microscopic limits

For a sequence of these processes, suppose `E tau_N>=m0>0` uniformly and let `P_N` be their normalized stopped spacetime-velocity occupation probability. Choose deterministic frequencies `(omega_N,xi_N)` with `|omega_N|+|xi_N|` tending to infinity, and any measurable real functions `h_N(t)`. Define the two circle phases

\[
\phi_{N,+}=\omega_N t+\xi_N x+h_N(t)v\pmod{2\pi},
\qquad
\phi_{N,-}=\omega_N t+\xi_N x-h_N(t)v\pmod{2\pi}.
\tag{MF2.1}
\]

Let `Q_N` be their joint law on two circles under `P_N`. Every weak subsequential limit `Q` has **Haar sum-angle marginal**:

\[
(y_+,y_-\mapsto y_++y_-\bmod2\pi)_\#Q=H.
\tag{MF2.2}
\]

Indeed, for every nonzero integer `k`, the velocity terms cancel exactly, regardless of the regularity or size of `h_N(t)`, and (MF1.1) gives

\[
\begin{aligned}
\left|\int e^{ik(y_++y_-)}\,dQ_N\right|
&=\left|\int e^{2ik(\omega_Nt+\xi_Nx)}\,dP_N\right|\\
&\le \frac{C}{m_0}
 (1+2|k|(|\omega_N|+|\xi_N|))^{-\eta}\longrightarrow0.
\end{aligned}
\]

Fourier characterization of probability measures on the circle proves (MF2.2). No stochastic differential identity for the individual phases is needed, so arbitrary measurable `h_N` is allowed.

In particular, a product limit `pi_+ tensor pi_-` would have to satisfy

\[
\widehat\pi_+(k)\widehat\pi_-(k)=0
\quad\text{for every nonzero integer }k.
\tag{MF2.3}
\]

This excludes independent copies of the non-Haar microscopic law in IM1: its first cosine coefficient is strictly negative, as proved in IM2, so its first Fourier coefficient is nonzero. It also excludes pairing that law with its reflection, since the resulting first product has modulus equal to the squared modulus of that nonzero coefficient.

### Consequence for a paired-shell proposal

For opposite velocity phases with a common spatial phase,

\[
\cos\phi_++\cos\phi_-
=2\cos(\omega t+\xi x)\cos(h(t)v).
\]

Both factors have the same velocity wave number in magnitude and therefore the same natural velocity jump scale. Their amplitudes can be split to respect ellipticity on that shell; this algebra alone does not rule out a construction. Different pairs could also be assigned to disjoint shells, so a simplistic total-amplitude objection is insufficient.

The actual obstruction is more precise: treating the two phase laws as independently equilibrated copies of a biased microscopic invariant law would generate a nonvanishing sum-phase coefficient. MF2 forces that coefficient to decay. Thus the proposed independence/product interface is false for these phases in normalized spacetime occupation. The dynamics must retain correlations that cancel the pure time-space bias. This conclusion holds for the actual elliptic process even when the coefficient is specifically engineered from both phases.

MF2 does not prohibit all couplings of two biased phase marginals, and it does not control arbitrary small spacetime sets. It identifies the exact product-limit mechanism that fails.

## MF3 — Dissociated affine-phase Riesz products cannot accumulate occupation concentration

This is a quantitative obstruction for another precisely defined candidate family. Fold the normalized stopped time-space occupation probability onto a two-dimensional torus, using fixed periods for time and position. The corresponding integer Fourier coefficients satisfy

\[
|\widehat\nu_N(k)|\le C(1+|k|)^{-\eta},
\quad k\in\mathbb Z^2\setminus\{0\},
\tag{MF3.1}
\]

by MF1, with constants depending additionally on the fixed periods. Folding is used only to state a proposed density ansatz; it does not change the stochastic process.

Suppose this probability has a density of the exact form

\[
R_N(z)=\prod_{j=1}^{J_N}
 [1+\beta_{N,j}\cos(k_{N,j}\cdot z+\vartheta_{N,j})],
\qquad |\beta_{N,j}|\le1,
\tag{MF3.2}
\]

with respect to normalized Haar measure on the two-torus. Assume the frequencies are **2-dissociated**: a relation

\[
\sum_j c_jk_{N,j}=0,
\qquad c_j\in\{-2,-1,0,1,2\},
\]

forces all `c_j` to vanish. Also assume a uniform lacunary lower bound `|k_{N,j}|>=Q^j` for some fixed `Q>1`, after labeling the frequencies. The lists and phases may depend on `N`.

Then these densities have a uniform `L^2` bound, and hence cannot supply spacetime concentration on sets of vanishing area.

To prove this, expand each cosine into its two exponentials. Dissociation makes every sum `sum epsilon_j k_j`, with `epsilon_j` in `{-1,0,1}`, unique. The constant coefficient is one, and the coefficient at `k_{N,j}` is exactly

\[
\widehat R_N(k_{N,j})
=\tfrac12\beta_{N,j}e^{i\vartheta_{N,j}}
\]

up to the irrelevant sign convention for Fourier coefficients. There are no aliasing terms at this frequency. Therefore (MF3.1) forces

\[
|\beta_{N,j}|\le2C(1+|k_{N,j}|)^{-\eta}
\le2C Q^{-\eta j}.
\tag{MF3.3}
\]

The same uniqueness of the Fourier expansion and Parseval give the exact identity

\[
\|R_N\|_{L^2(H\otimes H)}^2
=\prod_j\left(1+\frac{\beta_{N,j}^2}{2}\right)
\le\exp\left(\frac12\sum_j\beta_{N,j}^2\right)
\le\exp\left(2C^2\sum_{j=1}^{\infty}Q^{-2\eta j}\right)<\infty.
\tag{MF3.4}
\]

The bound is uniform in `N`. Thus any actual occupation law within this ansatz has its high-frequency factor amplitudes forced to decrease rapidly enough that their entropy/concentration cannot accumulate as in the velocity invariant-measure construction.

**Scope.** No assertion is made that a general coupled-focus occupation density has the form (MF3.2). An approximation by such products would require an error estimate strong enough to preserve occupation on small sets. The estimate also does not say that arbitrary Fourier-decaying measures are absolutely continuous; that assertion is false. The exact dissociated product structure is essential for extracting each factor and applying Parseval in this way.

## What remains for a genuine multi-focus construction

These results leave only more strongly correlated possibilities. A successful candidate cannot justify its projected bias by independent non-Haar laws for opposite velocity phases, and it cannot produce a dissociated affine-phase Riesz product with nondecaying factor amplitudes. The conditional-variance interaction estimate in `moment_interaction.md` additionally says that positive occupation concentration must lie predominantly where the conditional velocity variance tends to zero; that independent restriction is not proved again here.

An unresolved concrete possibility is a hierarchy whose conditional velocity law tracks a measurable time-space graph, while the mixed phase correlations obey MF2 and no dissociated product description applies. No admissible process with that property has been constructed. Conversely, MF1--MF3 do not rule it out. The projected spacetime modulus for the full class and the original Holder target both remain unresolved.
