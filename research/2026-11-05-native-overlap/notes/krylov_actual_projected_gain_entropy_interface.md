# Exact phase and entropy-interface costs of the matched projected gain

Date: 2026-11-06. Author: /root/kjn_audit.
Abbreviation: NFI.
Status: proved transfer ledger for NPI; no general telescope or native
overlap conclusion.

The question here is whether NPI's improvement from the trivial projected
entropy slope \(d(1+\sigma)\) to \(2d\), when \(\sigma>1\), can be spent
at the already written FHB or KCR interface. This note calculates the
actual exponents and identifies the precise missing cancellation.

## 1. Frozen inputs and comparable observations

The complete sources used are:

- [NPI](krylov_actual_matched_scale_projected_integrability.md),
  blob 8f253e6845910542919432df4178cb391db77fa5.
- [KCR](krylov_jump_coarse_fractional_smoothing_criterion.md),
  blob 6e00719a9c40c373e326cdeb74fe7d4c7ca93376.
- [KSE](krylov_jump_small_power_entropy_factor_ledger.md),
  blob 833166041517a299f3d810c43cb90c184d5ee06b.
- [FHB](../../2026-11-04-window/regularization_full_latent_entropy_deficit.md),
  blob d8ca15327aefd82c61e24dd55f8010a4d5d8e2a0, and
  [its audit](../../2026-11-04-window/core_audit_full_latent_entropy_deficit.md),
  blob 7d81efd69e931aa71e4e11e5af39d04ba1f07938.
- [FHD](../../2026-10-30-second-window/flux_fine_scale_rectangle_hardy_debit.md),
  blob ec46a9ed0df4367cf12839b3b3e9e1679e5eed1c, and
  [SOL](../../2026-10-30-second-window/flux_sheared_observation_entropy_limit.md),
  blob df061798315054df177103b00ae1a394d6923814.

Let \(\mu_t^w\) be NPI's Gaussian-velocity-weighted stopped phase
subprobability. The same calculations hold for unweighted pre-exit laws
with \(|V_t|\le V_*\): as explained in PWI4a, use bounded smooth velocity
tests equal to \(1,v\) on the pre-exit velocity region and keep the true
endpoint values. This changes the divergence constant by a fixed
\(V_*\)-dependent amount.

For \(0<h\le1\), set \(\rho=h^{1/\sigma}\) and
\(\ell=h\rho\). For a fixed positive \(c\) consider the fine Gaussian
phase density
\[
             q_h(t,x,v)=\mu_t^w*g_{c\Sigma_h}(x,v),
 \qquad
       \Sigma_h=\int_0^h r^{2/\sigma-1}
            \binom{-rI}{I}(-rI,I)\,dr .
 \tag{NFI1}
\]
Its spatial marginal
\[
                       n_h(t,x)=\int q_h(t,x,v)\,dv
\]
is the actual spatial law convolved with a Gaussian covariance equal
to a fixed positive constant times \(\ell^2I\). The NVP/NPI proofs
permit that fixed covariance change.

## 2. Exact transfer to the fine phase density

The fine Gaussian has a conditional velocity density, given its spatial
coordinate, with covariance a fixed positive multiple of \(\rho^2I\).
This follows either from its block Schur complement or from the fixed
positive-definite kinetic dilation
\[
       \Sigma_h=
       \operatorname{diag}(\ell I,\rho I)\,
             \Sigma_1\,
       \operatorname{diag}(\ell I,\rho I).
\]
Consequently the conditional Gaussian density is at most
\(C\rho^{-d}\). Integrating the latent phase measure gives the
pointwise bound
\[
                         q_h(t,x,v)\le C\rho^{-d}n_h(t,x).
 \tag{NFI2}
\]
Therefore, for every \(p>1\),
\[
 \int_{\mathbb R^{2d}}q_h^p
     \le C^{p-1}\rho^{-d(p-1)}
                        \int_{\mathbb R^d}n_h^p.
 \tag{NFI3}
\]
This transfer is valid without an exact-position conditional velocity
density. It is solely the conditional density of the added Gaussian.

NPI13 now gives, on \([h,T]\),
\[
             \int_h^T\int q_h^p
                         \le C_p\rho^{-3d(p-1)},
       \qquad 1<p<p_*.
 \tag{NFI4}
\]
Its constants can be kept in the explicit small-power form of NPI13,
times \(C^{p-1}\rho^{-d(p-1)}\).

For the positive entropy, NFI2 implies
\[
       \log_+q_h\le\log_+n_h+d\log(1/\rho)+\log_+C.
\]
Integrating first in velocity and using NPI19 gives
\[
     \int_h^T\int q_h\log_+q_h
                   \le 3dM_h^*\log(1/\rho)+C_T,
 \tag{NFI5}
\]
where \(M_h^*=\int_h^T\mu_t^w(\mathbb R^{2d})\,dt\).
The maximal Gaussian phase-kernel coefficient in this normalization is
\(d(\sigma+2)\). Thus NFI4--5 improve the trivial fine-phase ceiling
when \(\sigma>1\), as well as the projected ceiling in NPI.

For a fixed positive physical-time buffer \(t_*>0\), the same statements
hold on \([t_*,T]\) whenever \(h\le t_*\). This is the clean comparison
with the small-age tail of KCR's sum. No initial-time cutoff is silently
identified with an auxiliary age.

## 3. KCR needs a strictly smaller phase exponent

KCR's exact band factor is
\[
        \rho^{1-1/p}\|\mu_t^w*g_{c\Sigma_h}\|_p^p.
 \tag{NFI6}
\]
If an available fine-phase bound has exponent \(a(p-1)\), its band
upper bound scales as
\[
                \rho^{(p-1)(1/p-a)}.
 \tag{NFI7}
\]
Summability therefore follows from this particular criterion only
when \(a<1/p\). NFI4 supplies \(a=3d\). Even for \(d=1\), and for
every \(p>1\), the resulting exponent
\[
                         (p-1)(1/p-3d)
\]
is strictly negative. The improved NPI/NFI upper bound consequently
does not establish the KCR sum. This calculation does not claim the
actual sum diverges; it identifies exactly why this new estimate
does not bound it.

A hypothetical substitution of the projected exponent \(2d\) directly
into NFI6 would also miss the inequality \(a<1/p\). More basically,
that substitution is invalid: NFI6 contains the fine phase input
before the varying coarse shear, while NPI concerns an actual
spatial convolution. The coarse observation cannot simply be moved
to that input. Coarse shear directions vary with age, and their
rank-\(d\) covariance matrices do not have a common fixed positive
coarse part on a whole multiplicative age band. KCR's proof retains
this variation in its Fourier resonance estimate.

Thus the new projected gain is real, but the written KCR interface
still needs a phase exponent below one as \(p\downarrow1\), or a
different operator estimate that uses the new posterior geometry
directly. Neither follows from the exponent \(3d\).

## 4. The FHB information identity uses a different entropy direction

FHB uses a two-oblique stable convolution, not NFI's Gaussian.
For that exact kernel its homogeneous phase exponent in auxiliary
age is \(Q=d(1+2/\sigma)\), and its full-source information satisfies
\[
       \mathcal I_h=E(K_h)-E(p_h),\qquad
       -\partial_h\mathcal I_h=Q/h-\mathcal D_h(p_h).
 \tag{NFI8}
\]
These are FHB12 and FHB15. The physical comparison is
\[
       \partial_tE(p_h)+c_1\mathcal D_h(p_h)
                                  \le C_1\mathcal Q_h,\qquad
       \mathcal Q_h\le-\partial_h\mathcal I_h.
 \tag{NFI9}
\]
It yields the full-source Shannon coefficient
\(\theta Q\), with \(\theta=C_1/(c_1+C_1)<1\).

NPI does not lower the right side of NFI8. An upper bound on the
observed entropy makes \(\mathcal I_h=E(K_h)-E(p_h)\) larger in that
identity; it is not an upper bound on the adverse full-source
information loss. Moreover an integrated entropy ceiling alone
gives no pointwise derivative estimate in \(h\).
Accordingly replacing \(Q/h\) in NFI8 by the projected coefficient
\(2d/(\sigma h)\), or by \(3d/(\sigma h)\), is not an inference from
NPI. It would require a new physical comparison paid by projected
information and a derivation of the omitted conditional-source terms.

For coefficient comparison only, both observations have kinetic
scales \((\ell,\rho)\). FHB's written full-phase Shannon coefficient
in \(\log(1/\rho)\) is \(\theta d(\sigma+2)\); NFI's Gaussian
coefficient is \(3d\). These are bounds for different observations
and different weight/stopping scopes, so one cannot silently take
their minimum as a theorem about either kernel. Even if a compatible
transfer were separately proved, a positive entropy coefficient
would not by itself give the fixed \(p>1\) input NFI6. No Renyi bound
is obtained by differentiating a Shannon upper bound backward in
\(p\).

The exact source-concentration interface in FHD1 requires a uniform
relative superlinear bound after a genuinely fixed velocity
observation, with the physical base retained. An absolute projected
entropy ceiling that grows like \(\log(1/\rho)\) does not supply
that relative bound. KSE4 additionally shows that the one factor
\(p-1\) in the physical power comparison is spent by Shannon
normalization. NPI13 keeps its first-order coefficient explicitly:
after that normalization it contributes
\(2dM_h^*\log(1/\rho)\), not a constant.

## 5. What would make the gain usable

The new actual-law information consists of NVP's conditional
natural-scale covariance tail and NPI's determinant-weighted
physical-time estimate. There are two precise ways it could enter a
later proof:

1. A new coarse operator estimate could use the posterior slab norm
   itself, instead of estimating every output through the fine-phase
   \(L^p\) norm in NFI6. Such an estimate must retain the actual
   age-dependent label and coarse shear. NPI's projected entropy
   slope alone is not that estimate.
2. A spatial or binary relative-information balance could remove
   velocity/source information from FHB9 while explicitly paying
   the conditional source and transport terms. It would have to
   provide the relative superlinear endpoint used in FHD1.

The calculations above leave both routes open and state the exact
quantity each would need. They do not declare the NPI exponent a
closure merely because it is strictly below a point-mass coefficient.

