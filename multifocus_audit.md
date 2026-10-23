# Independent audit of the multifocus phase obstructions

CANDIDATE_VERSION: `multifocus_probe.md`, Git blob `1fd2bf4564b7e1a63f06ba3516b065afda978763`, sections MF2–MF3.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Written mathematical audit by the separate `theorem_interface` worker, which did not write the candidate. The reviewer shares prior project context and authored related single-focus notes; this is an independent derivation of the two claims, not a fresh-context or formal proof certificate. The source file was read in full and its blob checked before review.

SCOPE_CHECKED_AND_NOT_CHECKED: The conditional phase-cancellation and exact Riesz-product conclusions MF2–MF3, using MF1's stated uniform oscillatory occupation estimate and positive lower bound on stopped mass. The algebraic application of that estimate was reconstructed. The MF1 corrector argument was inspected for the hypotheses used here; no new audit of its underlying velocity-slab theorem is claimed. General projected spacetime uniform integrability, process existence, and the target backward Holder estimate are not conclusions of this audit.

VERDICT: **NO_GAP_FOUND** in MF2–MF3 at this frozen version and exact scope.

## MF2: the sum-angle law is forced to be Haar

Let `P_N` be the normalized stopped occupation law and `m_N=E tau_N>=m0`. The candidate defines two circle-valued phases whose real representatives satisfy the exact identity

\[
 \phi_{N,+}+\phi_{N,-}
 =2(\omega_N t+\xi_Nx).
\]

The cancellation does not differentiate `h_N(t)`. Thus measurable `h_N`, of arbitrary size, is sufficient, and no stochastic equation for the individual phases is silently assumed. For each fixed nonzero integer `k`, MF1 applied at frequency `(2k omega_N,2k xi_N)` gives

\[
 \left|\int e^{ik(y_++y_-)}dQ_N\right|
 \le \frac C{m_0}
 [1+2|k|(|\omega_N|+|\xi_N|)]^{-\eta}\longrightarrow0.
\]

Probability measures on the compact two-torus admit subsequential weak limits. The displayed character is continuous, so the identity passes to any such limit. Its sum-angle pushforward has mass one, and every nonzero integer Fourier coefficient is zero. Trigonometric polynomials are uniformly dense in continuous functions on the circle; this characterizes Haar measure without a density assumption.

If the two-torus limit is `pi_+ tensor pi_-`, its sum-angle character is exactly the product of the two corresponding Fourier coefficients. Consequently that product must vanish at every nonzero integer. In particular a fixed nonzero first coefficient cannot occur independently in both factors. For a law paired with its reflection the product is the squared modulus of that coefficient. This verifies the stated exclusions, subject to the separately proved nonzero microscopic coefficient cited from IM2.

The proof does not prohibit correlated limits with biased marginals. Nor does it identify arbitrary microscopic marginals from the kernel. The candidate states both limitations explicitly.

## MF3: dissociation makes the individual amplitudes observable

Fix one finite frequency list. Suppose two expansions

\[
 \sum_j\varepsilon_j k_j=\sum_j\widetilde\varepsilon_j k_j,
 \qquad \varepsilon_j,\widetilde\varepsilon_j\in\{-1,0,1\},
\]

coincide. Their difference has coefficients in `{-2,-1,0,1,2}`. The stated 2-dissociation therefore makes the two expansions identical. This proves all three coefficient facts used in MF3: the constant coefficient is one; the coefficient at `k_j` has magnitude `|beta_j|/2`; and every term in Parseval occurs at a distinct frequency. In particular no additional mixed term aliases into an individual frequency.

Folding occupation onto the fixed time-space torus changes the integer test characters only into fixed multiples of real `(omega,xi)` frequencies. MF1 and `m_N>=m0` therefore give the asserted polynomial bound uniformly in the lists. Applying it to `k_j` yields

\[
 |\beta_j|\le2C(1+|k_j|)^{-\eta}\le2C Q^{-\eta j}.
\]

Each cosine factor contributes three Fourier coefficients with squared magnitudes `1,beta_j^2/4,beta_j^2/4`. Uniqueness of all finite sums and Parseval yield exactly

\[
 \|R_N\|_2^2
 =\prod_j(1+\beta_j^2/2)
 \le\exp\!\left(2C^2\sum_{j\ge1}Q^{-2\eta j}\right).
\]

The series is finite because `Q>1` and `eta>0`. Cauchy–Schwarz now gives `nu_N(A)<=C_2 |A|_H^{1/2}` for every torus Borel set, so uniform integrability follows within the exact product ansatz. Negative amplitudes cause no problem: `|beta_j|<=1` keeps each factor nonnegative, and the norm calculation uses squares.

Both dissociation and the exact product representation are load-bearing. Polynomial Fourier decay alone does not justify the conclusion, and weak approximation by such products would not preserve small-set mass. The candidate does not make either invalid extension.

## Source and hypothesis checks

MF1's corrector uses the stopped velocity range, a compactly supported velocity factor, the even stable upper bound for its collision norm, and the previously audited slab occupation estimate near the resonance `v=-omega/xi`. Its frequency exponent is positive and its constants are independent of the particular process and the phase function `h_N`. Normalization requires the explicit `m0>0`; without it the claims would have no uniform constant. The candidate supplies this lower bound for the finite-shell examples using a fixed large velocity stopping radius and the common bounded initial law.

MF2–MF3 themselves require no new external theorem beyond elementary Fourier approximation and Parseval for finite trigonometric polynomials. Neither conclusion changes the unresolved status of the full target.
