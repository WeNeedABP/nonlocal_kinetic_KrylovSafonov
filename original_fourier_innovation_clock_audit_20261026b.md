# Independent audit of the original Fourier-innovation clock

Date: 2026-10-26. Reviewer: `/root/clock_hessian/general_prior_passive`.
Reviewed whole file: `original_fourier_innovation_clock_20261026b.md`, frozen Git blob `55b1349ad29845c03643a5e26e9098c8a7c26cb3`.
Verdict: **NO_GAP_FOUND** in FNI1–3, with the stated interpretation that arbitrary endpoint phase offsets do not alter the MAGNITUDE bound.

The test's time derivative exactly cancels `-v partial_x`. A velocity jump contributes the scalar multiplier `exp(i a_q(r)w)-1`. Increment evenness cancels its odd sine part in the principal-value convention, leaving the nonnegative cosine-dissipation multiplier. Scaling w gives its upper bound `Lambda c_sigma |a_q(r)|^sigma`. The constant is finite for every sigma in (0,2). Localizing the bounded smooth test, combining the transport derivatives before estimating them, and then using the deterministic generator bound justifies the full nonexplosive-law expectation formula without an unbounded velocity moment or new rough-process existence assumption.

Strong norm lacunarity gives a unique signed-digit representation for each Fourier mode of an endpoint product. A nonzero mode which is not plus or minus a fundamental digit has either zero coefficient or at least two nonconstant factors, of total magnitude at most `(eta/2)^2`. The new fundamental has magnitude eta/2. A TV perturbation delta changes a complex modulus-one test expectation by at most 2delta at each endpoint. Therefore the magnitude increase is at least

    eta/2-eta^2/4-4delta >=5eta/16

under eta<=1/4 and delta<=eta/32. This explicitly verifies a positive innovation constant. The reverse triangle inequality then permits the original complex-amplitude bound to control this magnitude increase, irrespective of endpoint phases. No intermediate product-law approximation is needed.

Near a resonance, the velocity frequency is exactly `(k+l)(r-r_q)/epsilon`. On a length-at-most-h interval contained within distance h of r_q, its sigma-clock is bounded by `(|k+l|/epsilon)^sigma h^(1+sigma)`. Combining with the positive innovation requirement gives the displayed lower duration. If a looser distance convention allows a far endpoint at 2h, the same conclusion holds with a structural factor `2^sigma`. The case k+l=0 has the asserted constant velocity frequency and linear duration bound.

The result does not prohibit prewriting the mode away from resonance, nor does it charge relabeling of an already strong fundamental mode. An arbitrarily varying deterministic phase offset can rotate the complex coefficient without physical innovation; only its magnitude is claimed phase-invariant. This is consistent with the use made in FNI2. No complete correlated handoff or fixed-horizon obstruction follows from this necessary clock alone.
