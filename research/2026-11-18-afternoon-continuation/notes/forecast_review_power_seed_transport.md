# Independent review of PST30 v1

Reviewer: /root/forecast_energy. Date: 2026-11-18.
Reviewed source: PST30 v1, blob 2e80b5334d8780fb3fd05042907d149b09a04bea, notes/scalar_power_entropy_seed_transport_and_full_dilation_stability.md.
Verdict: **NO_GAP_FOUND in the declared auxiliary scope.**

## Reconstructed checks

1. The normalized seed representation has finite positive total-variation moments through every fixed integer \(N\) for which the Student exponent satisfies \(M>2d+N\). On each finite Poisson truncation, the set-partition formula makes its \(N\)-th moment a finite polynomial in \(\zeta\) with no constant term. The integrals of every block moment are finite because \(\|A_u\|\le C u^{1/\sigma}\). Monotone passage and interpolation between first and \(N\)-th moments yield \(E|V_\zeta|^k\le C_k\zeta\), for every real \(1\le k\le N\). No exponential tail of a Student variable is used.

2. The accumulated-seed transport is exactly the divergence of \(N_{\rm kin}LP_r\) against the Gaussian convolution. Its joint score is bounded by \(C|V_\zeta||G|/r\). The kinetic scaling identity \(S_r^{-1}N_{\rm kin}S_r=r^{-1}N_{\rm kin}\) and cancellation of the common amplitude \(L\) are correct. The weight is independent of input and bit, and need not be independent of the output.

3. Conditional Jensen gives
\(\int P_i(E[W\mid Y,i])^{1/p}\le m_iEW^{1/p}\).
Applying Hölder with weights \(1-2p,p,p\) to the SAME three observed densities yields the stated minority first-variation estimate. In particular there is no illicit replacement of an output posterior by an unconditional mean.

4. The total-density first variation is bounded separately by \(R/P\le1\), so the moment requirement is \(1/p\), not \(1/\min(p,1-2p)\). The resulting absolute pairing is \(C_pm\zeta^p/r\). Zero-color input is handled by the identically zero risk rather than by assigning a finite derivative to an inactive color.

5. The full unweighted dilation comparison follows by adding the absolute transport estimates of the actual base and augmented priors to PSC30's exact signed good-production chain. The logarithm belongs only to the independently estimated transport. The two priors are held fixed while age varies.

6. Both schedules have the claimed exact scope. The polynomial-\(A\) choice pays the unweighted transport if \(B_0p>1\). The exponential choice pays its singularly weighted integral if \(Bp>\sigma\gamma K\). Neither assertion bounds the weighted GOOD-production difference; the source explicitly retains that gate.

## Conclusion and limit

The source supplies a valid absolute estimate for the raw power risk's accumulated-seed transport despite its unbounded endpoint first variations. It does not control an original height-weighted native Bregman measure, a true receiving death law, or a singular age weight on PSC's good-production comparison. These limitations are accurately stated.

Related independently derived interface: SGP30, blob edf9da6459920c3876954cd02589fbd70e70e166, proves the complementary NEW Poisson production estimate under the stronger \(Mp>2d\) condition and retains the fixed small Gaussian covariance needed by DFG.
