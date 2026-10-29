# Independent audit of the asynchronous real-phase reset obstruction

Date: 2026-10-29. Reviewer: /root.
Candidate: trace_asynchronous_focal_riesz_reset.md, AFR1--6,
Git blob 2136d1e3f6be762e386b13ac6f3694229e5b332b.
Verdict: NO_GAP_FOUND in the regular-envelope product scope.

Read the entire candidate. AFR2--5 are reconstructed directly below.
The older JRC/MRR/TSR/LAR/SDF sources are provenance/scope comparisons;
their contents are not substituted for a new calculation in this audit.
The result is not a classical counterexample or an unrestricted theorem.

## Frequency separation and model normalization

A nonzero digit vector with top index j has spatial frequency at least
n_j-sum_(i<j)n_i>3n_j/4>B. Every nonconstant product term therefore
integrates to zero against the bandlimited envelope. Two distinct vectors
differ by lower coefficients of magnitude at most two, so their frequency
difference exceeds n_j/2>2B. Their Fourier supports are disjoint even
when velocity frequencies coincide at a reset.

The envelope's finite second moment gives a twice continuously
differentiable Fourier transform. It is zero on a neighborhood of every
excluded frequency, so its derivatives there are zero too. Thus the
products have exactly the same x^2+v^2 moment as the envelope. Decoder
moments can introduce coefficients up to three at one digit; the factor
four lacunarity still excludes all unwanted frequencies. This yields
means +/-eta N/2, variance N(1/2-eta^2/4), and the stated Chebyshev bound.

## All asynchronous resets are counted before the digit sum

For a top-j signed combination, partition at ALL active resets up to j.
Their number is at most C T/T_j because periods decrease by at least
two and T_1<=T. On each interval the slope magnitude exceeds 3n_j/4.
Integration of (1+R^2 y^2)^(-1) over the whole real line bounds its
contribution by 4pi/(3R n_j). Summing gives C T/(R M_j). This retains
the rapidly increasing fine-digit reset count rather than treating it
as a fixed constant.

## The physical velocity reset erases the whole product difference

The two-annulus symmetric uniform reset multiplier is bounded by
min(1,2/(R|z|)). A Fourier envelope translate has residual velocity
frequency |u|<=B, so its squared multiplier is at most
C_BR/(1+R^2 m_epsilon^2). Plancherel has no cross terms because the
spatial Fourier supports are disjoint.

At top digit j, the exact sum of squared coefficients is
(eta^2/2)(1+eta^2/2)^(j-1). The digitwise clock bound and
M_j>=M_1 Q_0^(j-1), Q_0>1+eta^2/2, give AFR4.3. Arbitrary time-dependent
phases only multiply coefficients by unit complex numbers.

In real phase dimension two, the L1 norm in a radius-A ball is at most
C A times its L2 norm. The reset laws have second moments at most
M+4R^2, so the outside contribution is at most C(M+4R^2)/A^2.
Optimization and Jensen give the one-third exponent in AFR4.4.
The common envelope moment bound is essential here; no uniform L2
bound on the unreset products is asserted.

## Original energy lower bound and fixed parameters

For fair tags, optimal classification error after the reset is
(1-TV)/2 and posterior variance is at least half this amount.
Every predictor has squared error at least (1-TV)/4. The squared
triangle inequality bounds its error above by twice the pre-error
plus twice the jump change. Hence jump change is at least
(1-TV)/8 minus pre-error.

The selected original channel has total rate
gamma=2R lambda(2R)^(-1-sigma). Multiplication and integration give
AFR5.3. No channel is removed and no common Markov restart is assumed.
With delta_bar,q_*<=1/4 the limiting energy floor is gamma T/16,
contradicting O(alpha) energy and pre-error at fixed parameters.

## Exact scope

The finite-shell coefficients are admissible and have finite-interlacing
realizations, but their actual laws have not been identified with the
product model. The theorem excludes maintaining that particular regular
common-envelope approximation along a sharp nearbinary family. It leaves
more correlated populations, concentrated envelopes and other resonance
architectures open. Such a construction must still produce classical
failures for one fixed ellipticity/order tuple.
