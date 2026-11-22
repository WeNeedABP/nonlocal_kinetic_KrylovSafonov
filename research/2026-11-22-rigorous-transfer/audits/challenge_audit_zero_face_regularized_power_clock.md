# Independent audit of the zero-face regularized-power current counterexample

Date: 22 November 2026 UTC. Auditor: `/root/proof_challenge`.
Source: `../notes/communication_zero_face_regularized_power_clock_counterexample.md`, exact **ca276a67436585ed06f4beef848651c207cfeaab**.
Verdict: **NO_GAP_FOUND in the stated auxiliary current counterexample**. The complete source was read and the periodic calculation, finite-prior realization and kinetic embedding were reconstructed. No native PDE counterexample is inferred.

## 1. Exact functional and signed current

For B=delta(1+delta), the scalar function `[B+u(1-u)]^p-B^p` has the displayed strictly negative second derivative. Its homogeneous perspective therefore is concave, has zero pure faces, and has bounded first variations for each fixed positive delta and p. Setting P0=1 reduces the entropy to H_p(P1); differentiating twice gives exactly `H_p''=Phi''/(1+z)^3`.

The observed arrays are literal Gaussian convolutions of the declared periodic priors and their source coefficient arrays. In particular L cos=-c_sigma cos and the coefficient choice reverses the cosine in N1 with amplitude two. Integrating the exact current by parts gives `2 lambda0 c_sigma epsilon^2 A^2 int H_p'' sin^2`, with a negative sign because H_p''<0. All stable marks are present.

The numerical bounds are conservative. Here z<=9B/800<1/40, u<1/40 and B+u(1-u)<(41/40)B. The retained factors `(3/4)(19/20)^2(41/40)^(-5)` exceed one half, proving Z11 uniformly in p and delta. The concavity bound on H_p then gives the ratio `-lambda0 c_sigma eta^2/(200 exp(1))` in Z13. This lower magnitude does not vanish with p. The source coefficient values stay strictly within the fixed ellipticity interval by the stated eta choice.

## 2. A single physical coefficient and genuine finite priors

The two interlaced grids are disjoint. Smooth bumps centered on the second grid and avoiding the first realize both arrays using one scalar source coefficient a_n(v), common to both colors and every mark. At fixed n it is smooth, uniformly positive and bounded. Periodic Riemann-sum convergence after Gaussian observation is in every fixed derivative norm. The complete stable generator passes by the shared small-mark second-derivative and large-mark sup-norm bounds. Thus the strict periodic negative ratio survives for sufficiently fine grids.

For finite-period truncations, homogeneity removes the common normalization in the first variations. At fixed p and delta those variations remain uniformly bounded. Their Gaussian backprojections have uniformly bounded Hessians, hence the full sourcewise paired current has the integrable majorant `C_(p,delta) min(|w|^2,1)`, independent of the truncation length. Interior sources converge to the periodic calculation; the fraction near the edges tends to zero. This justifies the current limit before the strict negative ratio is retained. The entropy limit follows from its bounded variations and the same interior/edge split with Gaussian tails.

The optional far-away pure-color cluster also passes this test: near that cluster the opposite observed density tends to zero, and the relevant own-color dual tends to its constant pure-face value. Near the main cluster the additional density vanishes. The same full-mark majorant pays cross-cluster large jumps and permits dominated convergence. Equal finite colored masses can therefore be imposed without losing the strict ratio.

The smooth positive scalar row has an actual process: the stated strictly increasing time change of the symmetric stable process gives generator a_n(v)L. Thus the finite-prior current is an actual instantaneous forward current and not merely a formal array assignment.

## 3. Kinetic observation and precise scope

Whitening the positive-definite kinetic covariance sends the source line parallel to L_t to a single Euclidean direction. The transverse Gaussian factor is identical for both colors. Homogeneity makes it factor out of the entropy and current, and its integral is one. The effective scalar observation width is exactly `||Gamma^(-1/2)L_t||^(-1)`. The source coefficient can still depend on physical velocity alone. A decreasing observation covariance contributes a nonpositive Fisher term for this concave entropy, so it cannot repair the exhibited negative physical current.

The source therefore disproves a p-uniform O(p) relative clock for the baseline-subtracted functional, even for one common smooth scalar row and finite singular priors. It does not show that these priors arise from the native complementary cap pair, and it does not invalidate the retained-baseline GFC/DFG/IBC currents. That distinction is explicit and load-bearing.
