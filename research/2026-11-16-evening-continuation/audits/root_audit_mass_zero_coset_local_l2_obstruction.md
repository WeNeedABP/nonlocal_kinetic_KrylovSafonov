# Audit of mass-zero cosets and actual local L2 failure

Date: 2026-11-17 UTC. Reviewer: `/root`.
Status: CHECKED at the stated actual signed-law obstruction scope.

Frozen source: MZD26 v1,
`../notes/fourier_mass_zero_cosets_and_single_row_local_l2_failure.md`,
blob `e562d530b008ce192f948c53906847c0a014c451`.
The complete proof was read and all new steps reconstructed. Root authored
the inherited LPF/SBO localization scheme, which has separate prior
reviews, but did not develop the new shifted-coset construction.

## Genuine sources and bounded signed-characteristic equation

The compact autocorrelation has nonnegative Fourier transform, so
g=-Delta(phi*phi_tilde) has transform |k|^2|phihat(k)|^2. Its integral
is zero and its fixed e_1 mode is positive with the stated small support.
A smooth common base strictly positive on the compact support of g
permits one fixed positive perturbation size. Thus f_+ and f_- are
genuine probability densities and their signed difference is exactly
2a g. The Student transform is positive by its Gaussian mixture.

Subtracting the two actual FMP characteristic equations is legitimate.
The signed solution is bounded by two; the same positive Neumann
operator has norm at most epsilon and remainder at most 2 epsilon^K.
It follows that every real phase Fourier coefficient of the signed law
is nonnegative, including after all preceding bursts. This is Fourier
positivity, not positivity of a mass-zero physical measure.

## Uniform coset barriers and the nonzero low state

The off-target coset chain retains row mass at most epsilon. In the
Mellin rescaling, replacing n+kappa by n in the barrier adds a bounded
O(1/N) offset, uniformly for kappa in the compact interval K. The
two cancellation neighborhoods still have uniformly integrable
|u|^(-b) singularities, with the innermost O(1/N) region bounded by
C N^b and total mass O(N^(b-d)). At the origin the quadratic cosine
factor and the O(|z|^b) ratio are integrable for sigma<2; at infinity
the stable tail is integrable. Directional compactness and the exact
rounded-label bound therefore justify the stated uniform limit.

For each fixed nonzero integer n, the open mark cell j(w)=-n has
positive measure and lies away from zero and infinity. The frequency
n+kappa is never zero on K, so the cosine defect cannot vanish on
that whole open cell. Continuity and compactness give a uniform
positive direct-hit lower bound for each finite boundary set. The
strict inherited Mellin inequalities and the contraction maximum
principle yield MZD8 with uniform constants.

The discounted hitting-time tail gives MZD9 exactly with the displayed
T_N. Stopping at kappa is used only for this hitting calculation.
The actual chain can leave or die there; retaining no further event
costs exp(-|kappa|^sigma t), which proves MZD10 without making kappa
artificially absorbing. Geometric killing controls the total number
of accepted jumps despite unbounded holding rates.

## One actual row and fixed low-mode entrance

The countably many disjoint burst rows satisfy the exact timewise FMP
representation, including their zero-label marks and accumulation time.
Their comparability interval is fixed. The free actual characteristic
term at (e_1,H_j e_1) has initial velocity argument T_j e_1 and exponent
(T_j^(1+sigma)-H_j^(1+sigma))/(1+sigma), bounded uniformly. This gives
the same strictly positive physical low mode at every entrance; no new
product law or Haar distribution is inserted.

The projected process is kept in real space, where every real Fourier
frequency is legitimate. Its transport cancels and its exact clock is
M_j^sigma integral (T_j-r)^sigma dr. At the terminal clock the survival
cost of kappa_j=e_1/M_j is precisely H_j^(1+sigma)/(1+sigma), independent
of M_j. The positive semigroup therefore propagates the fixed low-mode
lower bound to the distinct integer output frequencies M_j n+e_1.

## Signed localization and exponent

Each actual probability law has the inherited full-tail p-moment bound.
Adding their modulus estimates gives MZD16 for the signed difference.
The common terminal window has length c M_j^(-1)N_j^(-1-beta_+/p).
The compact cutoff chi has a nonnegative integrable Fourier transform,
so convolution against the nonnegative signed-law Fourier coefficients
loses no cancellation. The small frequency ball gives exactly the
extra N_j^(-d beta_+/p) factor in MZD18.

If a local signed L2 density existed, its compactly supported cutoff
could be periodized with only finitely many overlaps. Cauchy--Schwarz
and Parseval then bound the sum over all integer frequencies by that
local L2 norm. Summing the selected annulus and integrating the common
time window gives exponent
d-1-2 beta_+-(2d+1)beta_+/p=43/64. The bound
M_j<=C 2^(5j)(1+j)^8 and N_j>=exp(j^2) makes the required local norm
diverge on every neighborhood of the interior accumulation time.

No material gap was found. The result blocks a universal L2 difference
estimate based solely on total-mass cancellation, even for one row and
two fixed smooth product sources. It does not block weaker signed norms,
total-variation overlap, a sufficiently small structural L^p exponent,
or the exact bounded-classical Holder target.
