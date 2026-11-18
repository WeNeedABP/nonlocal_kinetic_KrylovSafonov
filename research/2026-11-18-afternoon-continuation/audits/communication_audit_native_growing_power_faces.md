# Independent audit of the native growing-power specialization

**Audit identifier:** COM-FGH30-A1, 18 November 2026.

**Frozen subject:** FGH30 v1, “Growing power hinges on the original folded law: native faces, true exits, and one dilation residual,” exact Git blob **`e61dc208dbad20ff12859e70775cae676b2cba4b`**, intended repository path `research/2026-11-18-afternoon-continuation/notes/forecast_native_growing_power_faces_and_dilation_residual.md`.

**Verdict:** **NO_GAP_FOUND in the stated native specialization and conditional reduction.** In particular, the growing-power moments, coarse and fine faces, actual source and receiving payments, asymptotic full-mark constant, and weighted endpoint arithmetic are consistent. The signed native criterion **FGH26 remains unproved**. This audit does not establish that criterion or a target Hölder theorem.

The audit directly read the complete frozen subject and the relevant complete source blobs:

- FNH30: `dea844896c405a7027642b6d49dd67c5190eb1f7`.
- RHI28: `7b8cb6108da54d0dbe763823c233e2c02f381f58`.
- RHI28 independent audit: `d8097c88e0ec4f3275ecc2d448f3566360e0f30e`.
- CPB v2: `9c264371414cff9e6206dfe9c9abb6c36147c00d`.
- AHB: `1f03dfed40ed048469ae409ca9921d6bc36be82c`.

No numerical or formal verification is claimed.

## 1. The original law and the nonlinear label are the correct ones

CPB v2 constructs one actual folded strong Markov continuation with row between `lambda/2` and `Lambda+lambda/2`. Its row is built from the same classical field `W_j` and is independent of the immutable initial bit. RHI28 keeps this row, its true box exit, and the one original first-own-gray stop. Those choices are not changed by an observation horizon, output decision, or power.

The symbol `Lambda` in FGH19 may absorb the harmless fixed factor `(Lambda+lambda/2)/Lambda<=3/2`. This does not affect the claimed independence of the mark constant from the schedule parameters.

The legitimate scalar input is

\[
 A_a=\delta^{-1}\operatorname{dist}
                  (W_j,[a,a+1-\delta])\ge0,
\]

with its RHI28 inequality

\[
 (T+L_c)A_a\ge R_a-e_j/\delta.
\]

There is no claim that `W_j` is a near-martingale under the folded law. This distinction matters: CPB pays absolute raw transport on the actual folded occupation, but does not give a small pointwise raw source for that row. FGH uses the favorable hinge drift instead.

For `q>2`, the map `A->A^q` has nonnegative derivative on `A>=0`. Its receiver inequality is

\[
 rA'^q-A^q-qA^{q-1}(A'-A)
 \ge(q-1)A^q[1-r^{-1/(q-1)}].
 \tag{1}
\]

The minimizing value in the conjugate calculation is
`A'=A r^{-1/(q-1)}>=0`, so allowing only genuine nonnegative receiver labels causes no problem. The inequality holds for all actual receiver values, whether on the same hinge branch, in the decision interval, or on the opposite branch.

At a strict central sender, `A=0` and the whole received powered loss remains nonnegative. At a hinge boundary the power has vanishing first derivative; the original convex jump/Tanaka construction supplies the legal limit. There is no adverse continuous martingale local-time term.

The RHI tail reserve and the new power Fenchel remainder are distinct contributions in an exact product decomposition. Retaining both does not spend one convexity term twice.

## 2. High moments really follow from the actual raw envelope

On a fixed physical strip, AHB bounds the maximal raw overshoot of the ancient field by

\[
 C\alpha(1+\log R_*)R_*^\alpha
\]

on every existing actual upper-bounded-row path. The same path has a fixed `beta` moment of `R_*`. CPB supplies the classical approximation inside its true box and the global bound `M_j<=C(1+R_j)^alpha` at the actual overshoot.

For any real `k>=1` satisfying `k alpha<=beta/2`,

\[
 (1+\log R)^k R^{k\alpha}
 \le(C_\beta k)^k R^\beta.
\]

This follows by maximizing `(1+y)^k exp(-beta y/2)` for `y>=0`. Raising the pointwise envelope to the `k`-th power and taking the actual expectation therefore gives

\[
 \limsup_{j\to\infty}E O_*^k
 \le(C_\beta\alpha k)^k.
 \tag{2}
\]

The prelimit true-box remainder is bounded by a constant depending on the fixed `alpha,k` times `R_j^{k alpha-beta}`. It vanishes in the prescribed fixed-`alpha,k` classical limit. No uniform-in-`j` derivative norm is multiplied by a source error.

Set `L=log(1/alpha)` and, eventually,

\[
 q=c\log L,\quad
 \delta=D\alpha\log L,\quad
 \eta=C_M\alpha\log L.
\]

For every fixed `k_0>=1`, `k_0q alpha->0`, so (2) applies. Minkowski's inequality makes the polynomial-log cost particularly explicit:

\[
 \|1+\eta/\delta+O_*/\delta\|_{L^{k_0q}}
 \le 1+C_M/D+C_\beta k_0 c/D+o_j(1).
\]

Raising this fixed quantity to `k_0q` gives a fixed power of `L`. The factor `2^{q-1}` is another fixed power. Since the pointwise range constant on `R_kin<=L^M` grows at most linearly in `M`, the logarithm of this moment constant grows at most as `log(2+M)`. Thus the exponent loss is `O(c log(2+M))`, rather than a loss proportional to `M`.

This validates the parameter ordering used later to make the phase tail arbitrarily small.

## 3. The coarse face retains actual good initial submasses

The original compact initial tagged law has a fixed positive mass of each bit and

\[
 E|W_j(0,Z_0)-I|\le C\alpha+o_j(1).
\]

Choosing a fixed large `M_0` retains fixed positive masses of both colors on `|W_j-I|<=M_0alpha`. These records are not initially killed: the own-gray threshold `2(delta+eta)` is much larger than `M_0alpha` for small `alpha`.

For prospective horizons in one compact interval `[T_1,T_2]` with `T_1>0`, the initial future-free chart remains compact. The coarse mixture observation has a positive lower bound on a common compact output set, uniformly over those horizons and small `alpha`.

For every decision interval of length `1-delta`, its two distances from the retained near-bit groups have sum at least `delta-2M_0alpha`. The weighted `q`-power risk is therefore bounded below after the normalization `2^{q-1}` by a fixed positive multiple of

\[
 (1-2M_0\alpha/\delta)^q.
\]

Since `q alpha/delta->c/D`, this expression has a positive lower limit. There is no growing-power Lipschitz argument applied to an uncontrolled small exceptional initial mass.

Multiplication by a fixed positive reference and a fixed outer exponent `0<p<1` gives the required positive coarse face, uniformly over the horizon interval.

## 4. The same-output source and true receiving measures are paid

The adverse native source has the exact factor

\[
 2^{q-1}q A^{q-1}e_j/\delta.
\]

Output padding gives the uniform first-variation bound
`beta_y<=p epsilon_pad^{p-1}`. After integrating the normalized observation, the actual `A^{q-1}` moment is polynomial in `L` by Section 2.

The fixed-`alpha` term containing `h_j` vanishes first as `j->infinity`. The remaining `O(alpha^2)` fold error is multiplied by `q/delta=O(1/alpha)`. Its total debit is therefore

\[
 \alpha L^{C}\longrightarrow0.
\]

All constants represented by `C` are fixed after the structural schedule has been selected.

Every powered loss is literally zero on the RHI common middle interval. Thus a continuous first-gray receiver or a jump receiver in that interval produces zero deletion secant, including under deterministic output padding. Deleting such a receiver leaves every candidate risk unchanged.

Any other first-own-gray receiver is a true opposite endpoint overshoot. The original clipped jump bracket bounds its probability by `C alpha+o_j(1)`; the initial-exit convention has the same bound from initial near-bit fidelity. There is at most one first receiver per original path.

Cauchy--Schwarz with the **actual** `2q`-moment gives

\[
 E[2^{q-1} Z_*^q;\text{opposite receiver}]
 \le \sqrt{\alpha}\,L^C+o_j(1)
\]

in the fixed-`alpha` order of limits. Multiplying by the padded first-variation bound still leaves a positive power of `alpha` times a fixed power of `L`. This is a payment of the one actual receiving measure, without an artificial sum of fractional powers of separate cohorts.

At a true box receiver, the full raw loss is retained and bounded by

\[
 C_{\alpha,q}\,\delta^{-q}M_j^q R_j^{-\beta}
 \le C_{\alpha,q}\,\delta^{-q}R_j^{q\alpha-\beta}
 \longrightarrow0.
\]

Eventually `q alpha<beta/2`, so this limit is legal. The constants can depend badly on the fixed `alpha,q` because the classical limit is taken first. A simultaneous box/gray receiver is counted once.

## 5. The static fine-face construction has the stated scale

The fine remaining age is

\[
 r_f=L^{-\sigma K},\qquad K>D+1.
\]

The normalized observation noise is restricted to
`|N|<=L^{K-D-1}`. At one common output, two latent inputs satisfying this restriction have velocity distance at most `C L^{-D-1}`. In the future-free chart their position difference is at most

\[
 C r_f^{1+1/\sigma}L^{K-D-1}.
\]

Taking its `1/(1+sigma)` power gives

\[
 C L^{-(K\sigma+D+1)/(1+\sigma)}
 \le C L^{-D-1},
\]

where the last inequality uses `K>D+1`. Thus the complete same-time kinetic distance, rather than only a chart coordinate, has the required bound.

The exact sharp modulus puts all good raw values in an interval of diameter

\[
 (C L^{-D-1})^\alpha
   =1-(D+1)\alpha\log L+O(\alpha)
                         +O(\alpha^2(\log L)^2).
\]

This is smaller than `1-delta` by a fixed multiple of `alpha log L` for small `alpha`. The fixed-`alpha` classical approximation error is removed before using this margin.

The good-phase localization `R_kin<=L^M` also bounds all those values within `[-eta,1+eta]`. RHI's expanded decision set therefore contains a decision interval covering every good input at that output. Their actual powered losses vanish.

For bad phase inputs, Hölder yields

\[
 E[2^{q-1}Z_*^q;R_{\rm kin}>L^M]
 \le L^{C'_M}L^{-M\beta/2},
 \qquad C'_M=O(c\log(2+M)).
\]

For bad noise, independence of the added observation noise from the original latent population permits factoring its probability against the actual raw moment. The fast and polynomial components give, respectively,

\[
 C\exp[-cL^{a(K-D-1)}],
 \qquad
 C L^{-B_{\rm mix}}
       L^{-(2m-n)(K-D-1)}.
\]

The outer-power Hölder estimate

\[
 \int\rho^{1-p}B^p\le(\int B)^p
\]

and the output-padding contribution `L^{-pB_pad}` are correct. No posterior independence or conditional posterior tail is inserted.

## 6. Reconstruction of the asymptotic full-mark constant

The new asymptotic refinement is valid.

For the fast-plus-polynomial mixture, both first and second logarithmic derivatives are uniformly bounded in the mixture weight. Every center has the two shift bounds

\[
 \ell_+(z,h)\le C|h|^a,\qquad
 \ell_+(z,h)\le B_{\rm mix}\log L+C+2m\log(1+|h|).
\]

Let `theta=1/(q-1)`. On any fixed mark annulus, the paired expression

\[
 \theta^{-1}
 [e^{\theta\ell(z,h)}+e^{\theta\ell(z,-h)}-2]
\]

converges uniformly over centers to its paired logarithmic increment. Near zero, the remainder is bounded by `C theta |h|^2`, because the individual logarithmic increments are `O(|h|)`. The limiting paired increment is `O(|h|^2)` near zero and `O(|h|^a)` at large fixed marks. Its stable integral is bounded structurally.

On `|h|>R`, for all sufficiently large `L`,

\[
 \theta^{-1}(e^{\theta\ell_+}-1)
 \le C e^{2B_{\rm mix}/c+C}
            |h|^{a+(\sigma-a)/2}.
\]

The power is strictly below `sigma`. Choose a finite `R`, depending on the fixed ratio `B_mix/c`, to make this tail contribution at most one. Then choose `L` large enough that the compact-annulus expansion error is at most one. This proves a bound whose numerical constant is structural and independent of `c,B_mix`; only the threshold depends on those parameters.

Rescaling the physical mark by `r^{-1/sigma}` yields the factor `1/r`. Evenness of the original row supplies the paired cancellation at small marks; an upper bound on its positive paired integrand is valid for every measurable even row.

This is an eventual-in-`alpha` estimate, not a simultaneous bound for arbitrary finite `L` and arbitrary parameters. FGH makes exactly that qualified claim. The resulting freedom to choose `B_mix` after the clock exponent is therefore legitimate.

## 7. The parameter ordering and both time faces are consistent

Choose the fixed kernel parameters, `c,D,K,p` first. The asymptotic mark estimate supplies `gamma=p C_*Lambda` independently of the later mixture and padding exponents.

Choose a desired fine exponent `B_*>sigma K gamma/p`. Next choose `M` large enough that the linear gain `M beta/2` beats the logarithmic moment loss `O(c log(2+M))`. Then choose `B_mix` and `B_pad` to beat the declared remaining fine costs. All these are fixed numbers before sending `alpha` to zero. The threshold for the mark estimate can deteriorate with their ratios; the sharp-failure limit permits that deterioration.

The source and receiver estimates remain `alpha L^C` and `sqrt(alpha)L^C`. The maximal clock weight is only

\[
 r_f^{-\gamma}=L^{\sigma K\gamma}.
\]

Multiplying by it preserves their vanishing. Consequently no condition `gamma<1` is needed for the coarse maximum-weight estimate on this fixed positive fine floor. This is a genuine improvement over an argument that first sends the floor to zero and needs an integrable singular horizon weight.

At fixed horizon `T`, `r=T-t` gives

\[
 d(r^{-\gamma}E)
 \ge r^{-\gamma}(\operatorname{Res}-\operatorname{Dil})\,dt
      -r^{-\gamma}d(S+D).
\]

Thus

\[
 r_f^{-\gamma}E(T-r_f)
 \ge T^{-\gamma}E(0)
   +\int_0^{T-r_f}r^{-\gamma}
              (\operatorname{Res}-\operatorname{Dil})\,dt
   -\int_0^{T-r_f}r^{-\gamma}d(S+D).
\]

The sign of the integrating factor and both endpoint terms are correct. The coarse face is positive uniformly on the fixed horizon interval; the weighted fine face vanishes by `pB_*>sigma K gamma`.

Every horizon observes the same folded law and the same actual stop. Integrating over horizons therefore does not create a new collection of independent native budgets. The actual source and one receiver measure can be bounded by the stated common maximal weight.

## 8. The remaining signed residual is not a paid estimate

The exact current contains

\[
 \operatorname{Res}
 =\int\beta_y\,2^{q-1}\int
 \left[Gq A^{q-1}R_a
       +\int G F_q(G'/G,A,A')\,c\,d\nu\right]d\mu\,dy
 \ge0
\]

and

\[
 \operatorname{Dil}
 =\int\beta_y\,2^{q-1}\int A^q\partial_rG\,d\mu\,dy.
\]

The auxiliary dilation has its real sign. It cannot be replaced by a fixed-prior Fisher functional, and the output decision cannot be held fixed while differentiating the already minimized risk in the output variable.

At fixed classical `j`, fixed `alpha,q`, positive padding, and `r>=r_f>0`, the original receiver, observation, and tail integrals are legal. In particular the polynomial mixture makes the inverse-kernel power integrable under sufficiently large eventual `q`; the true box keeps the live phase compact, and the raw receiver field is bounded at fixed `j`. The current can be proved first on finite mark annuli and through the declared envelope regularizations.

FGH26 asserts a lower bound only for the **actual signed horizon integral of Res-Dil**. If that estimate is supplied with the stated limit order, the endpoint inequality and the already checked errors give a contradiction. Nothing in Sections 1--7 independently proves that lower bound.

Accordingly the audited outcome is a complete conditional reduction with one explicit native residual obligation. It is not an unconditional current estimate, a same-clock communication theorem, or a complete resolution of the repository target.
