# Root reconstruction of the comparable-age cell and its scope

Date: 2026-11-09 UTC. Auditor: `/root`.
Frozen source: CAM v2,
`notes/comparable_age_common_row_microencoding_countertest.md`,
blob `c22972f64af2276be112be5378467986d201d616`.

Verdict: **CHECKED for the initial-product common-row current
countertest.** This is not a native fixed-horizon counterexample
or a refutation of the exact target.

## Analytic reconstruction

The scalar rate stays in the declared fixed ellipticity interval,
is increment-even, and is one smooth function of the common state.
The stable time change has bounded positive clock derivative and
locally Lipschitz state dependence along each bounded cadlag
operational path, so its use for this particular law is legitimate.

The focal coordinate cancels the initial velocity exactly. Splitting
the predictable weighted jumps at a fixed focal threshold gives a
large-jump rate of order h and a truncated quadratic variation of
order h. Evenness removes the drift, including at Cauchy order.
Thus the true selector-exit probability is O(h), with no first
velocity moment. The shared-path comparison is valid up to that
exit; it transfers the two final risk values, not a derivative.

I independently recomputed the projected jump weight 1-r/L.
The independent copy exponent is A_0 rho^2/(2L). The unperturbed
mode n=-1 in CAM11 has decay exp(-m r^2/(2L)), and the propagation
of its first coupling to mode zero has decay
exp(-m int_r^s (1-l/L)dl). Their product gives precisely the
exponent in CAM10. The normalized Cauchy time h=epsilon/c_1
is required for this formula and is retained.

Alternating-sign conjugation gives a positive contractive band
evolution with at most linear nearest-neighbor rates. The
nonexplosive chain/Trotter construction and the independent
positive-copy Fourier damping justify the first-order response
and its finite-derivative remainder. The conditional coefficient
calculation has the factor in CAM12 after division by the SAME
observed density.

The smooth initial velocity and Student observation may be replaced
by their slow factors after truncating the microscopic shifts.
Uniform sub-Cauchy moment bounds pay the removed shifts, and the
positive-copy cell density supplies the strong periodic density
limit. This is the required two-scale L1 argument. Weak convergence
of the unsmoothed laws alone would not justify the Bayes-risk limit.

Along s+rho=L the two slow color densities are independent of rho.
They differ by the fixed opposite translations in CAM13. For
Phi(p0,p1)=p0 p1/(p0+p1), its second p1 derivative is
-2p0^2/(p0+p1)^3. The cell has mean exactly one. Hence the linear
term cancels and averaging cos^2 gives the factor one half in
CAM16. The resulting gap is strictly positive. Passing only its
two risk faces through the common-row comparison and using the
exact same-prior identity proves the positive full-current
integral. Its interval length tends to zero, while risk is at most
one quarter. This is enough to disprove the stated generic
constant-times-risk current bound; positivity by itself would not
have been enough.

## Independent finite Fourier calculation

`experiments/cam_periodic_response_check.py` integrates the generalized
CAM11 hierarchy for twelve Fourier harmonics and compares it with
an independent quadrature of CAM10. Parameters are sigma=1,
m=1, A_0=1/4 and s=rho=1/2. The computed analytic coefficient is

    D = 0.29187813500739096.

At delta=0.02, 0.05, 0.1 and 0.2, the relative errors of the first
coefficient against -delta D/2 are respectively approximately
6.084e-6, 3.803e-5, 1.521e-4 and 6.088e-4, consistent with the
next perturbative order. The local equal-weight risk gaps divided
by delta^2 D^2/32 are 1.00001388, 1.00008677, 1.00034716 and
1.00138976. The density remains positive in each computation.
Changing the Fourier band from 32 to 48 at delta=0.1 changes the
retained coefficients by at most 4.15e-17 in this calculation.

The complete numerical output is retained in
`experiments/cam_periodic_response_results.json`. This finite-band
calculation supports the sign and normalization checks only. It
does not certify the infinite hierarchy, the common-row coupling,
the two-scale limit, or the target problem; those use the written
analytic arguments above.

## Essential limitation

The tested initial spatial separation and physical horizon both
shrink with h. The ordinary physical tag risk is indeed O(h) on
that shrinking horizon by the focal-coordinate estimate. The
fixed-velocity-observed fine risk can nevertheless stay of order
one. DCA's D/(L_0 f_H) estimate allows exactly this when L_0 is
of order h. Extending a focal field through a fixed past horizon
would require additional source/curvature control that CAM does
not provide.

The birth here is an initial product cohort. It is not the original
law's genuine first-source family over a fixed-width time strip.
Neither the full source-time identity nor a vanishing fixed-horizon
native field budget is supplied. CAM therefore cannot be used to
reject the remaining DCA/FAS native-source route or to assert a
classical counterexample to the repository's exact estimate.
