# Review of the small-Gaussian rare-Poisson conservative power current

**SC-SGP30-A1, 18 November 2026. Reviewer: /root/repository_identity.**

**Audited source:** SGP30 v2,
`9a4ebf914dde813cbbfc32046de616b6d4f5d980`,
`notes/forecast_small_gaussian_poisson_power_current.md`.

**Outcome: NO_GAP_FOUND in its conservative auxiliary scope.**
The full physical-row/Fisher estimate survives the independent seed, the two non-Gaussian age terms have the declared small adverse price, and the Gaussian-mixture contrast estimate includes every original mark. Moving-height Bregman work and true receiving/death costs remain unproved by this result.

I reconstructed the NEW Poisson estimate, DFG embedding, exact covariance geometry, paired mixture contrast, and weighted noise schedule. PST30 is my own supporting transport note; its separate independent audit by forecast_energy is
`d103379463d919fb37eb5de8f68d36d75914449e`.

## 1. Fixed small covariance and exact kinetic chart

The future-free chart at a fixed horizon T maps the free physical mark L_s=(-sI,I)^T to D_r=(rI,I)^T, r=T-s. Under the same fixed linear shear, DFG's covariance becomes exactly

\[
 \Omega_r=2\theta\int_0^r u^{2/\sigma-1}D_uD_u^T\,du.
\]

Between physical marks the forecast center X_s+rV_s has zero physical drift. Its actual covariance derivative is therefore -Omega'_r, with no omitted changing-mean term. The normalized mark leverage is

\[
 \| \Omega_r^{-1/2}D_r\|^2
 ={1+2/\sigma\over\theta}r^{-2/\sigma}.
\]

This agrees with DFG's a_0+2=1+2/sigma. The GMA age Markov matrix is separately
Q=Omega'-N Omega-Omega N^T>0. These are compatible but distinct physical-time and auxiliary-age calculations.

The observation Gaussian amplitude stays structurally small. SGP does not import the growing-amplitude inverse-kernel estimate into a Fisher absorption which requires small theta.

## 2. All NEW Poisson marks are paid

The normalized kernel has
K(y-S_rh)<=A_h K(y),
with
A_h=C_theta zeta^{-1}(1+|h|)^M>=1.
Convolution gives the same bound for every observed colored prior.

For R=f^a f_0^p f_1^p, its incoming first-variation pairing has a total-density part and two minority parts. The former is at most m because R/f<=1. For the latter,

\[
 \begin{split}
 \int R\,{f_i^h\over f_i}
 &\le\int f^{1-p} f_i^{p-1} f_i^h\\
 &\le A_h^{1-p}\int f^{1-p}(f_i^h)^p\\
 &\le A_h^{1-p}m .
 \end{split}
\]

The second line uses the receiving-to-sending ratio in its correct direction. The final line uses Hölder and conservation of each shifted mass.

Multiplying by the full new-mark rate zeta/r gives zeta^p/r after integration against q_M. Indeed
q_M(h)(1+|h|)^{M(1-p)}
is integrable exactly under the stated Mp>2d condition. The negative receiving risk in the homogeneous concavity gap can be discarded for this upper bound, while the complete gap is nonnegative.

Thus the whole auxiliary Poisson production is between zero and C_p m zeta^p/r. There is no cutoff in auxiliary mark size and no native hinge-power hypothesis is used.

## 3. Seed transport and boundary limits

The seed transport is a different term from the new jump production. The cited PST bound gives its absolute contribution at most C_p m zeta^p/r. The moment condition M>2d+ceil(1/p) suffices for the conditional-noise Hölder argument and is compatible with Mp>2d.

Inactive colors have identically zero risk under the common auxiliary channel. For positive color masses, Gaussian convolution gives strictly positive densities. The new-Poisson estimate directly proves finiteness of the otherwise unbounded first-variation pairing. A common positive color mixing gives the same integrated limit if desired.

## 4. The original physical row and DFG remain unchanged

At a fixed age, adding the independent seed simply replaces each latent prior by its seed convolution before the same Gaussian observation. In the actual physical current, the seed is held unchanged through each original mark.

The true original row is still a bounded increment-even function of the original sender and retained original history. Treating the seed as an additional latent coordinate does not require that row to be a function of the observed phase alone. GFC/DFG allow precisely this retained latent correlation.

Gaussian semiconvexity therefore holds at the same covariance for all the observed color densities and their sum, and DFG's complete finite-reserve/full-tail estimate applies with the same c_* and C_*, independent of zeta. The actual negative Gaussian derivative is
-theta r^{2/sigma-1} V_{D_r}. Choosing theta by the original DFG structural absorption leaves the advertised positive Fisher margin.

The physical-time derivative of the seed is the negative of its age derivative. Its two non-Gaussian pieces are adverse in absolute value by Sections 2--3. This yields the conservative inequality

\[
 {dE\over dt}\ge
 \theta r^{2/\sigma-1}V_{D_r}
 -{p\Gamma_* E\over r}
 -{C_p m\zeta^p\over r}.
\]

DFG's positive color regularization is legitimate here: it is a fixed common linear mixing of the original colors, preserves the row bounds, and has uniformly bounded masses as that regularization decreases to zero. The CP and seed estimates pass uniformly through it. The complete integrated inequality is passed to the raw power before retaining the nonnegative Fisher term by localization/Fatou. No unrelated infinite currents are subtracted.

## 5. Exact Gaussian-mixture contrast

Semiconvexity of log K gives

\[
 {K(y+h)K(y-h)\over K(y)^2}\ge e^{-h^T\Omega^{-1}h}.
\]

The algebraic identity

\[
 j(R_+)+j(R_-)
 =R_++R_--2+
       {4(1-R_+R_-)\over1+R_++R_-+R_+R_-}
\]

is exact for arbitrary positive R_+,R_-. If their product exceeds one, the correction is negative and can be kept or dropped in an upper bound. Otherwise its positive part is at most 4 min(b,1).

After pairing the SAME original even row, the first term is its full physical kernel generator. The correction integrates against the entire stable measure to at most C Lambda kappa_r^sigma K. This proves SGP (20) with no negative power of zeta.

In particular, the physical generator on the right is not separately replaced by its positive part, and no receiver tail is removed. The statement still does not bound this contrast after multiplication by an arbitrary unbounded power first variation on a native Bregman measure; the source correctly leaves that gate open.

## 6. Weighted schedule and fine mass homogeneity

Choose p and theta structurally first, with gamma=p Gamma_*<1. With zeta=e^{-BA}, r_f=e^{-sigma K A}, the weighted CP/seed price is

\[
 C_p m\zeta^p\int_{r_f}^{r_0}r^{-1-\gamma}\,dr
 \le {C_p m\over\gamma}
          e^{-(Bp-\sigma K\gamma)A}.
\]

The strict inequality Bp>sigma K gamma is sufficient. Unlike the unrelated inverse-kernel construction, the observation amplitude does not acquire a competing exponential factor.

The Student moment choice supplies an integer k>=1/p with k<M-2d. Its bad normalized-noise probability at e^{ell A} is bounded by a Gaussian superexponential tail plus C zeta e^{-k ell A}. For an input mass m, the actual bad-input mass is at most m times this probability. If good inputs are exactly one-colored at each output, the power risk is zero there; restoring bad inputs costs at most C_p m times the bad-noise probability to power p. The same strict schedule kills its r_f^{-gamma} weight.

Version 2 incorporates this exact mass factor. I compared its full source delta with v1: apart from that harmless homogeneity clarification and PST attribution, no current, kernel, or parameter estimate changes.

The one-color native field property is explicitly conditional here. It must be proved from the actual height stop and sharp-field geometry in an eventual application.

## 7. Exact outcome

SGP gives a valid conservative original-row current for a fixed small Gaussian plus rare Poisson observation, including the complete auxiliary-age price and the complete physical mark range. It also gives a useful Gaussian-mixture extension of the paired contrast bound.

The remaining work is the actual native height/clock and true-death ledger with unbounded power first variations. Neither the positive auxiliary Markov production nor the unweighted six-term comparison can be used as an unpaid substitute for those terms.
