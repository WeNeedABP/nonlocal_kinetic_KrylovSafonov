# Independent audit of the spacetime focusing bounds

**Candidate:** `spacetime_focus_probe.md`, SF1–SF4, frozen whole-file Git blob `bd0978f999e45647a1b846e0b8517323978229f4`.

**Review provenance:** Written mathematical review by the separate `/root/theorem_interface` worker, requested by `/root`. The reviewer read the candidate in full and independently reconstructed SF1–SF4 below. The reviewer authored the earlier N10 focusing construction, which is a dependency, but did not author SF1–SF4 or their independent-initial-variable argument. No formal proof assistant or numerical test was used. The exact frozen candidate hash was verified before writing this audit on 2026-10-23.

The research procedure had been read in full at setup; its present Git blob is `64805277286a091ae28f0cbea6b485e5fb8ce8d3`. The current checkpoint blob is `cc60bbc0c91505d82296f7ceb681ec9a4d826292`. The N10 mathematical dependency is the unchanged span with Git blob `44d0fe0c8a010ef11947d7846560613621e8a0bb`; its finite-proposal construction and pathwise shear were checked directly, rather than inferred from an audit status label.

## Verdict and exact scope

**VERDICT: NO_GAP_FOUND in SF1–SF4 within their stated auxiliary scopes.**

The checked conclusions are:

- For the specified single-focus, periodic-coordinate, finite-proposal family from the fixed independent uniform initial position and velocity, the real spatial law at `t<T0` has density bounded by `1/[P(T0−t)]`.
- Consequently its spatial occupation on `[0,T0]×R` has a uniform square-root set modulus, weak `L²` bound, and strong `Lᵖ` bounds for `1<p<2`.
- A globally closed nonsingular scalar affine phase has ratio `a/b=τ*−t`, so it has only one possible focal time.
- Fresh-phase focusing blocks satisfying the specified near-Haar and terminal-aperture assumptions have the vanishing occupation bound SF4.5.

These assertions do not cover general kernels depending on several coupled focal coordinates, arbitrary initial laws, all repeated focusing schemes, or the target backward Hölder estimate. SF4's near-Haar preparation and terminal-aperture restriction are essential hypotheses of that auxiliary statement. No projected-spacetime concentration counterexample or general projected occupation theorem is established by this audit.

**Issues:** No mathematical repair is required. Constants in SF4 suppress the fixed parameters `σ`, the microscopic amplitude, and the prescribed upper bound for the clock multiplier, as is usual with those parameters fixed. The time interval in SF2 is exactly `[0,T0]`; this review does not silently extend that displayed claim beyond its interval.

## SF1: reconstructing the independent-variable mechanism

Put `a(t)=T0−t`, `J_t=V_t−V0`, and `θ_t=(X_t+a(t)V_t) mod P`. Because `X0` is uniform on one full period and independent of `V0`, conditional translation on the circle shows that `θ0` is Haar and independent of `V0`. External proposal, acceptance, and additive-small-jump noise is independent of both initial variables. Hence `(θ0, noise)` is independent of `V0`.

The product identity is pathwise:

\[
d(X_t+a(t)V_t)=a(t)\,dJ_t.
\]

It uses no first moment of velocity. In each additive interval, the increments of `J` are functions of external noise alone. At every proposed large jump, the acceptance decision depends only on the current circle coordinate, time, proposed increment, and acceptance mark. Recursion over the finite number of proposals therefore constructs both `θ` and `J` from `(θ0, noise)` without using `V0`. This is a statement about the joint pair of paths, stronger than autonomy of the `θ` marginal. It proves the required joint independence from `V0` even when `θ` and `J` are themselves strongly dependent.

Consequently, conditionally on that pair of paths,

\[
X_t\bmod P=[\theta_t-a(t)J_t-a(t)V_0]\bmod P.
\]

Since `0<a(t)<1`, the independent final summand is uniform on a circle arc of length `Pa(t)`. Its density relative to circle Lebesgue measure is at most `1/[Pa(t)]`. Translation and mixing preserve the bound.

There is no missing real-lift Jacobian. For every real Borel set `A`, the measure of `A mod P` is at most `|A|`, by cell decomposition and subadditivity. Therefore

\[
\mathbb P(X_t\in A)
\le\mathbb P(X_t\bmod P\in A\bmod P)
\le |A|/[Pa(t)].
\]

This directly proves absolute continuity and the stated real-space density bound. The possible dependence of the initial real lift on `V0` is harmless because only the modulo law was conditioned on.

For every finite-shell N10 kernel, all nonconstant increments are above the fixed positive cutoff `1/(T0 n_max)` for that member of the family. The additive small-jump coefficient is constant, the remaining dominating proposal intensity is finite, and the acceptance probability depends only on `θ`, time, and external marks. The deterministic rescaling `c_N` introduces no initial-state dependence. Thus no uniform cutoff or uniform proposal-rate bound is needed for SF1's application to the entire N10 family.

## SF2: the spacetime modulus and density norms

For `0<h≤T0`, discard the terminal layer using mass one and use the preceding density bound elsewhere:

\[
\mathbb E\int_0^{T_0}\mathbf1_E(t,X_t)\,dt
\le h+|E|/(Ph).
\]

When `sqrt(|E|/P)≤T0`, that choice of `h` gives `2sqrt(|E|/P)`. Otherwise the total mass bound `T0` is sufficient. For null sets let `h` decrease to zero. This argument allows arbitrary measurable time sections of `E`, so it is a genuine spacetime estimate, not merely a bound for static spatial sets.

Measurability of the process gives a measurable time-indexed probability kernel. Absolute continuity of its time sections implies absolute continuity of the occupation measure, whose Radon–Nikodym derivative gives a jointly measurable version `ρ(t,x)`. For almost every time its mass is one and its essential supremum satisfies SF1.2. Thus

\[
\int_0^{T_0}\!\int\rho^p
\le \int_0^{T_0}\|\rho_t\|_\infty^{p-1}\,dt
=\frac{P^{1-p}T_0^{2-p}}{2-p},\qquad1<p<2.
\]

The set modulus also gives the weak endpoint: with `E={ρ>r}`, the inequalities `r|E|≤∫_Eρ≤2sqrt(|E|/P)` imply `|E|≤4/(Pr²)`. There is no strong `L²` conclusion. A concentration phenomenon at the single terminal time is compatible with all these bounds because that time carries zero occupation mass.

## SF3: the affine classification

For `Z=bX+aV+d`, the deterministic drift is

\[
b'x+(b+a')v+d'.
\]

As a function on the whole state plane, this is constant on each level line of `bx+av+d` precisely when the two linear coefficient vectors are parallel. With `b≠0`, this is equivalent to `b'=γb` and `b+a'=γa`. The constant part becomes `γZ+d'−γd`. Dividing the two coefficient equations gives

\[
(a/b)'=(a'b-ab')/b^2=-1.
\]

Therefore `a/b=τ*−t` on the interval. The statement is about generator closure throughout state space, not accidental closure on a specially supported trajectory. Time multiplication and translation of the phase do not change the ratio or introduce another focal time. A reset or moving focal parameter introduces the stated extra hidden-velocity term, so the classification is correctly limited.

## SF4: fresh concentration requires a nonvanishing microscopic clock

For the finite microscopic shell list, the adjoint applied to Haar density is

\[
G^*1=-\varepsilon q(1)\sum_j n_j^\sigma\cos(n_j y).
\]

The shell symbol identity is `q_{n_j}(n_j)=n_j^σ q(1)`. Frequency separation gives `Σ_j n_j^σ≤n^σ/(1−2^{−σ})`, so its `L¹(H)` norm is bounded by a fixed multiple of `n^σ`.

The constant stable semigroup is strongly continuous on `L¹(H)`, and the finite shell adjoint is a bounded perturbation there. The density `1` belongs to the generator domain. Positivity and mass preservation give `L¹` contraction. Therefore the semigroup integral identity yields

\[
\|P_q^*1-1\|_1
\le\int_0^q\|P_r^*G^*1\|_1\,dr
\le Cqn^\sigma.
\]

If `η` is within `β/4` of Haar in the supremum-over-sets total variation convention, while `ηP_q(A)≥β` and `H(A)≤β/4`, contraction gives `HP_q(A)≥3β/4`. Hence `HP_q(A)−H(A)≥β/2`, which forces `qn^σ≥c_β`. The alternative total variation normalization changes only constants.

The exact focusing clock `q=cℓ^{1+σ}/(1+σ)`, with its multiplier bounded above, gives `ℓ≥c_β n^{−σ/(1+σ)}`. For each allowed terminal aperture,

\[
\min\{\ell,L/n\}
\le L/n
\le C_{\beta,L}n^{-1/(1+\sigma)}\ell.
\]

Summing over disjoint blocks and using `n≥n_min` proves SF4.5, regardless of the number or unequal lengths of the blocks. This deduction does not presume that later phase laws are near Haar; that preparation is explicitly an assumption of the fresh-phase statement. Nor does it prove that every possible concentration witness lies in those terminal apertures.

## Consequence for the ongoing target

SF1–SF2 rigorously prevent the single-focus N10 construction from producing projected spacetime concentration merely by increasing its shell complexity. SF3–SF4 identify additional restrictions on two specified attempted extensions. They leave open the effect of genuinely coupled focal phases and leave the original bounded-solution Hölder problem unresolved.
