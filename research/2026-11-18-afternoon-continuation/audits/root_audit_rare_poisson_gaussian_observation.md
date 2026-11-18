# Root audit of RPG30 v2

Date: 18 November 2026. Auditor: /root.
Exact source: `7930c902a718342621f1e93d6f68b8336f39acd0`.
Verdict: **NO_GAP_FOUND** in the auxiliary channel, full-mark bounds, entropy decomposition and stated parameter schedules.

The rare-Poisson channel and the separation of its good production were proposed by /root; the forecast branch supplied the density and parameter proof. This audit separately reconstructs that proof. It is not an independent-discovery claim or a proof of the original target.

## 1. Actual auxiliary process and normalized law

The sum of propagated Poisson marks is absolutely convergent on every bounded age interval: its expected total variation is bounded by a constant times zeta times the integral of s^(1/sigma-1). The Student mark has two finite moments by M>2d+2. No compensating drift is hidden in this construction. Adding the independent Gaussian process with driving covariance Q_r gives exactly the displayed Markov equation.

Direct matrix multiplication gives
A_u=u^(1/sigma)[[uI,(1-u)I],[0,I]],
det A_u=u^[d(1+2/sigma)], and norm A_u at most C u^(1/sigma). The normalized seed law is therefore independent of r. Its first absolute moment and its centered second moment are O(zeta). The total absolute sum has second moment O(zeta+zeta^2), which suffices for the later entropy weight.

## 2. Polynomial density floor and derivative bounds

For normalized jumps larger than one, the upper density estimate follows from
|A_u^{-1}z| at least c u^(-1/sigma)|z| and the integrability of
u^[M/sigma-Q_hom-1]. The lower bound uses only u in [1/2,1].
Thus the large-jump Levy density is comparable to zeta q_M outside the unit ball.

The small-jump component has bounded exponential moments in each fixed direction because its jumps are bounded and its first absolute Levy moment is finite. Consequently it has every fixed polynomial moment uniformly for zeta in a bounded interval. Convolution of it with a Gaussian, or a polynomial times a Gaussian, has an upper q_M tail: split according to whether the small seed exceeds half the output radius and use a sufficiently high moment on the latter event.

The large-jump compound-Poisson series has density at most C zeta q_M by the Student subconvolution inequality. The no-large-jump term controls the compact central region, while its one-large-jump term supplies the lower polynomial tail after convolution with a bounded positive-mass portion of the Gaussian/small-seed law. This proves the source's two-sided, deliberately nonsharp bounds c zeta q_M≤k_zeta≤C q_M.

Gaussian differentiation gives the same upper tail for every fixed derivative. Convolution Cauchy–Schwarz gives
|grad k|^2/k≤H*(|grad g|^2/g).
The latter has upper bound Cq_M. Dividing by the polynomial floor yields the improved log-gradient O(zeta^-1/2), while the relative Hessian is O(zeta^-1). The reciprocal polynomial shift bound follows from the same floor and upper tail.

## 3. All original marks

On normalized shifts of size at most sqrt(zeta), the log-gradient bound makes neighboring ratios uniformly comparable. The relative Hessian of k raised to the negative power then gives the paired O(zeta^-1 |h|^2) remainder. Its original stable integral is O(zeta^-sigma/2).

On all larger marks the inverse ratio costs at most
C zeta^-kappa_p(1+|h|)^(M kappa_p).
The integral at infinity converges exactly under M kappa_p<sigma. The range from sqrt(zeta) to one costs O(zeta^-sigma/2-kappa_p). Rescaling the physical mark w=L r^(1/sigma)h produces L^-sigma/r. These estimates prove the full displayed bound without discarding any mark, and pairing is legal for every actual increment-even sender row. L=L0 zeta^[-1/2-kappa_p/sigma] cancels the zeta loss.

The estimate is an inverse-power mark estimate, not a favorable sign for the entire frozen physical current. The source preserves this distinction.

## 4. Entropy identity and the one remaining kernel defect

The forward equation of the auxiliary observation has common kinetic output transport, Gaussian Q diffusion, and the new Poisson mark generator. Common output transport contributes zero to the integrated homogeneous Shannon risk. Both remaining entropy productions are nonnegative. The new-mark production is the integrated posterior relative entropy with the displayed receiving shift; it must be retained as a good term.

Holding the forecast means fixed while differentiating the noise produces three terms: Gaussian covariance derivative Gamma', the same new-mark generator, and transport of the accumulated seed. This follows directly by differentiating the Gaussian/seed convolution. GMA's Loewner comparison pays the first by C_sigma times the Gaussian Q production, and C_sigma>1 also pays the new-mark term.

For the accumulated seed, S_r^{-1} N S_r=r^{-1}N. Thus its absolute derivative, in the independent Gaussian/seed representation, has r times its score bounded by C|V_zeta||G_std|. The overall noise amplitude L cancels. This weight has first and second moments O(zeta). The independent-noise reweighting identity from the GMA audit therefore bounds its posterior log-loss integral by C zeta[1+log(1/zeta)] times the prior mass. This verifies the exact O(zeta log(1/zeta)/r) defect, uniformly over arbitrary phase/history priors.

The Shannon source-label chain rule is valid separately for every common Gaussian direction and the common new-mark generator. Applying the positive-production bound to its three terms yields the full integrated absolute difference in Section 6. This controls variation over the age interval, rather than differentiating a small endpoint error.

For completeness, finite log-decision trims justify the formulas initially. In the jump term their convex posterior divergences increase to the untrimmed divergence as the trim is removed, just as the corresponding Gaussian Fisher corrections increase. The polynomial shift bound gives finite new-mark log productions at each positive age. The independent-noise estimate licenses the accumulated-seed passage without a phase first moment.

## 5. Schedules and limits of the assertion

The exponential schedule's strict parameter interval is nonempty precisely under the stated sigma gamma c_*<1. The Gaussian width and seed bad-noise term have the claimed margins. These are only observation and trim estimates; they do not dispose of a physical receiving sink.

The simpler unweighted schedule is particularly useful: zeta=A^-B0 with B0>1 and L=A^[P+B0 c_*], P sigma>3. The inverse-mark integral over log(1/r_f)=O(A) is O(A^[1-P sigma] log A) for O(log A) log losses. The seed transport integral is O(A^[1-B0] log A). Both vanish. Polynomial amplitude affects fine geometry only by O(log A), so the strict O(A) margin survives. No assumption kappa_p<1-sigma/2 is needed in this unweighted corollary.

The genuine physical row is never replaced by the auxiliary Gaussian/Poisson process. The good entropy comparison requires priors independent of age, or an additional explicit prior-variation ledger. It is unweighted. Most importantly, this construction supplies no coercive lower comparison between the original native work and the order-one base good dilation. That is still a mathematical obligation of the original research target.
