# Independent audit: same-kernel relative small-core payment

Date: 2026-11-19. Auditor: `/root/regularisation_challenge`.

Candidate read in full: `../notes/mollification_same_kernel_relative_small_core.md`, blob `d41d440b1aee4ac2af1810e6693742dfc296e6ca`.

**Verdict: NO_GAP_FOUND in W1--W21 in the stated bounded-function/finite-curvature and fixed focusing scopes.** The theorem pays the small-core source using the same kinetic observer. It does not supply the missing reserve-to-action inequality for its hard outer sign selector.

## 1. Whitney and fibre estimates

The even mollifier identities in W2 use the full centered differences at the same sender. Comparing the compact kernel and its second derivatives with the stable density gives the exact powers `R^sigma` and `R^(sigma-2)`. Applying the usual second-order L1 Poincare estimate to the mollified function and then adding the approximation error proves W3 without any boundary extension of f.

The affine coefficient bounds in W6 follow by comparing the two affine approximants on the smaller ball, using the larger ball's approximation estimate for the second one. The direct annular term and the telescoped constant and linear terms all give the exponent `2^(j(sigma-L))E_(j+1)`. Interchanging the nonnegative sum with the curvature integral proves W5 for every prescribed polynomial weight by choosing a sufficiently large Schwartz decay order. The two moments of the test annihilate the initial affine approximant.

The truncated kinetic characteristic exponent is coercive modulo a bounded error; all its differentiated factors have polynomial growth. Thus its characteristic function and all derivatives are rapidly decreasing, giving the Schwartz small-jump density used in W8. Its value at zero is positive by Fourier inversion of the strictly positive symmetric characteristic function. Applying W5 independently in each velocity fibre is legitimate: both cancelling moments hold on each fibre, and the Schwartz constants decay arbitrarily fast in the transverse variable. This produces only velocity-fibre curvature, as claimed.

## 2. Exact homogeneous kinetic kernel comparison

I reopened the primary source, Hou--Zhang, *Heat kernel estimates for nonlocal kinetic operators*, arXiv:2410.18614v2, https://arxiv.org/html/2410.18614v2. Theorem 1.1 together with Lemma 2.7 gives the homogeneous profile comparable to

`(1+|z|)^(-d-sigma) int_0^1 (1+|x-sv|)^(-d-sigma) ds`.

Reflection gives the candidate's slope convention. Each factor changes under phase translation by at most a power `d+sigma`, proving W10 with `L0=2d+2sigma`. Only the homogeneous theorem is used; no time-dependent kernel conjecture is needed.

The small-jump density's positive ball lower bound yields the compound-Poisson local mass bound W11. Partitioning the variable `u=z-r` into fixed small cubes gives

`rho_N*mu_big(z)<=C sum_u (1+|u|)^(-N) p(z-u)`.

W10 makes this at most Cp(z) when `N>L0+2d`. Thus W12 has the correct convolution orientation. Combining W8, the central-difference triangle inequality under positive convolution, and W12 proves W13 with exactly the original full kinetic kernel p on the right.

## 3. Scaling and the retained reserve

For the extracted component on `[c/2,c]`, the change to `(Y-cV,V)` makes a physical `J_c w` shift a pure velocity shift. The normalized velocity scale is ell, so two derivatives contribute `ell^(-2)` and the fractional curvature contributes `ell^sigma`. This gives W15. The same full-kernel translation comparison is uniform for `|w|<=ell` and survives independent remainder convolution, proving W16. Integrating the Hessian along the two central-difference segments and then over the core gives exactly the factor `(r/ell)^(2-sigma)` in W17.

The guarded source's pre-convolution inequality is stronger than its abbreviated post-convolution curvature statement: it retains `(lambda/8)P_c R_sigma F`, as follows directly from G9. Thus W18 is available. The excess of the midpoint core over the extremal row is precisely `(r_*/2)int_core|delta^2 V|`; a structural delta makes that excess at most one half of the reserve. W20 retains every original guard, contact, receiving-tail and Jensen source and adds no relative-sign reaction.

## 4. Actual-law and audit boundary

On each preterminal interval the core cutoff radius is bounded below. Use the deterministic midpoint core and lower outer coefficient as an additive baseline, and interlace the bounded state-dependent outer remainder at finite rate. This constructs the stated unique consistent actual Markov family. Uniform stable characteristics supply its terminal cadlag extension in the same sense as the earlier focusing construction. The row stays increment even, so no omitted-core drift appears.

The hard sign can alter the coefficient for arbitrarily small nonzero curvature, so no estimate of its action by `Rbar/V` follows from W18. The candidate expressly retains that distinction. Its improvement is source payment with the exact existing kernel and removal of the separate sign-rounding reaction, not a closed final overlap estimate.
