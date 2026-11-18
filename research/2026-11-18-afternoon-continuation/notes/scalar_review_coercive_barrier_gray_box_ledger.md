# SC-BGS30-A2 — Review of the coercive barrier and complete original-mark stopping ledger

Date: 2026-11-18 UTC. Reviewer: /root/repository_identity.

Publication source: BGS30 v2 `3731817f0b410dea1d7c3945bef981f0535c2523`, intended path `research/2026-11-18-afternoon-continuation/notes/communication_coercive_free_flight_barrier_gray_box_ledger.md`. I first read v1 `369a3c46b42ddc85e98ae77b4f5f76f4c3ac5392`; v2 only corrects the slot notation in Section 6, using the actual weights \(\omega_* =1-2p,\omega_0=\omega_1=p\) rather than an undefined symbol that could be confused with EXF's KKT probabilities.

**Result: NO_GAP_FOUND in the source/barrier/stopping lemma at its declared scope and limit order.** The native Fisher comparison is expressly not supplied.

## 1. Inputs verified against their full statements

I reread CPB v2 `9c264371414cff9e6206dfe9c9abb6c36147c00d`, AHB `1f03dfed40ed048469ae409ca9921d6bc36be82c`, and RHI28 `7b8cb6108da54d0dbe763823c233e2c02f381f58`. CPB gives uniform approximation on the growing \(2R_j\) box, a global bound \(M_j\le C_T(1+R_j)^\alpha\), and the original actual continuous folded clock after its bounded residual has been absorbed. RHI/DFB provide the additional paired fold reserve
\[
dK_j\ge\frac{\lambda}{4}\left(A_{W_j}+\int R_j(w)\nu(dw)\right)dt.
\]
The sender and true receiver conventions in BGS match these sources. No occupation-density hypothesis is inserted.

## 2. The deterministic barrier has the stated generator bound

For \(F_t(x,v)=(x-tv,v)\), the material derivative of \(F_t\) is zero. A real velocity jump changes it by \((-tw,w)\). For \(f(z)=(1+|z|^2)^{\beta/2}\), \(0<\beta<\min(1,\sigma)\), bounded Hessian and global beta-Hölder continuity give
\[
|\Delta_\xi^2 f|\le C\min(|\xi|^2,|\xi|^\beta).
\]
The two radial stable integrals split at \((1+t)^{-1}\) both have order \((1+t)^\sigma\). Original row evenness justifies the paired expression. Hence
\[
|L_{q_j}B_\alpha|\le C_B\alpha^P(1+t)^\sigma
\]
uniformly in state and the actual admissible row.

Subtracting the exact integral of \(h_j+\eta_\alpha\), together with this generator upper bound, gives the source-free modified height and the nonnegative additional clock in BGS (7). The barrier martingale needs finite beta moments and localization, not an unjustified square moment of its large jumps. All constants in the explicit finite-horizon shift remain present.

## 3. Global receiving control survives the classical cutoff

AHB's phase/time gauge is bounded by a polynomial in \(2+T_*\) times the free-flight radius \(R=(1+|x-tv|^2+|v|^2)^{1/2}\). Its exact range envelope therefore has only the stated logarithm and alpha-th power. Splitting at
\[
R_*=\alpha^{-Q}(2+T_*)^Q
\]
with sufficiently large fixed \(Q\) proves the lower bound for \(U_\alpha+B_\alpha\). Above that radius, the ratio of \(\alpha^P R^\beta\) to \(\alpha(1+\log R)R^\alpha\), including the explicit time factors, increases and is already large at the threshold.

Inside the actual \(2R_j\) approximation box, folding is 1-Lipschitz and costs only \(\delta_j\). Outside it, invertibility of \(F_t\) on the fixed strip gives \(B_\alpha\ge c_{T_*}\alpha^P R_j^\beta\), which dominates the GLOBAL \(M_j\) as \(j\to\infty\) at fixed alpha and horizon. The same argument works at the actual exit receiver, including arbitrarily large velocity overshoots and continuous spatial exits. Thus every genuine box exit has modified folded height at least \(g\), and its loss is literally zero for every decision.

The lower bound is global, while the sharper negative moment estimate follows simply from \(B_\alpha\ge0\):
\[
(-\widetilde H_j)_+\le O_j+E_{\alpha,j}(T_*).
\]
No receiver projection or cutoff of its actual height occurs.

## 4. The honest stop and nonzero receiver classification are exact

Before the declared first own-height stop, \(Y_I<g+E-B\le\kappa<1/4\), so the raw own branch equals the folded branch. At a killing mark with modified folded receiver below \(g\), the own receiver must be above \(1/2\); otherwise its own and folded values coincide and the stop condition contradicts that inequality. Moreover,
\[
Y'_I>1-g-E+B'\ge1-\kappa.
\]
The original single-mark fold remainder is consequently
\[
r(w)=2Y'_I-1\ge1-2\kappa.
\]
Its paired sum is exactly the inherited \(R(w)\).

All continuous own-gray crossings have zero loss. Initial nonzero opposite exclusions are kept in the birth convention and paid by their initial near-bit mass; no initial clock payment is asserted.

## 5. Full inverse preservation is stronger than deleting killed marks

The whole-loss CRF identity is applied to the actual modified height increment, including the physical barrier jump. Let \(a=-\phi_H\ge0\). The taper gives
\[
\phi/a\le(g-h)/\ell.
\]
At a killed mark, the true receiving term and its true removal cancel, leaving
\[
J^{\rm kill}=-G\phi+Ga(h'-h).
\]
If \(h'\ge g\), this is at least \((\ell-1)G\phi\). Because \(\ell\ge q=m-1\) and the exact inverse term satisfies \(I_w\ge-(q-1)G\phi\), one has \(J^{\rm kill}+I_w\ge0\). This is exactly the margin needed to keep the SAME inverse integral on every original mark.

For a nonzero opposite death, both heights are at least \(-\bar\eta\) and the sender is below \(g\), giving
\[
J^{\rm kill}+I_w\ge-2(g+\bar\eta)Ga.
\]
The all-mark rate bound is
\[
\int_{\rm opposite}q_j\nu
\le\frac{q_{\max}}{2(1-2\kappa)}\int R\,\nu.
\]
The factor \(1/2\) is the pairing identity \(\int r\,\nu=\frac12\int R\,\nu\). Therefore the debit is an arbitrarily small fraction of the actual \(Ga\)-weighted fold clock when \(g+\bar\eta\to0\). It is uniform in outputs and unbounded decision roots.

The exact jump sum uses \(1_{\{t\le S_j\}}\), so the terminal mark is retained. Only in the continuous compensator can it be replaced almost everywhere by \(1_{\{t<S_j\}}\). The final inverse integral is over the FULL original even row, not a survivor-conditioned row.

## 6. Faces and parameter scope

I also read COV30 `38ceb7b2788b0348e88bba839ddf20e18cf11c2b`. Its bounded likelihood core at time zero transfers the original compact initial near-bit first moment to each color posterior. The same argument transfers the own-height positive first moment used for the initial opposite exclusion.

The pointwise inequality \((1-h)_+^\ell\ge1-\ell h_+\), plus the compact bound \(B_\alpha(0,Z_0)\le C\alpha^P\), gives BGS (32). An initial deleted zero-loss point already has a nonpositive right-hand side. The remaining initial deletions have probability \(O(\alpha)\) by \(Y_I>1-\kappa\). This verifies the stated coarse lower bound without an unbounded-loss Lipschitz estimate.

For live opposite colors, \(B_\alpha\ge0\) yields the raw gap \(1-2[g+E(T_*)]\), exactly the threshold used by the fine exclusion. Pure-color risk remains zero, but bad-input moments and observation tails still need their explicit separate estimates.

The notes correctly distinguish fixed or polynomial-log horizons, where the displayed error schedule can be small with \(P>1\), from arbitrary growing horizons. For the latter, the explicit \(\alpha^P(1+T_*)^{\sigma+1}\) term must be checked. Fixed-alpha \(j\to\infty\) remains first.

## 7. Precise conclusion

BGS v2 supplies a valid source-free modified height, a global actual receiving bound, zero loss at true box exits, a complete payment of nonzero opposite own-gray deaths, and preservation of the full even-row inverse term. These are useful exact ledger improvements.

They do not make the inverse term a small-\(p\) clock. The observation covariance derivative and the mixed native height/observation coercivity remain genuine obligations; dropping the positive receiving reserves would not establish EXF's Fisher comparison.
