# Review of the absolute spatial-flux budget across one focus

CANDIDATE_VERSION: complete CFS1–CFS5 in `closed_focus_spatial_flux.md`, frozen Git blob `2e1f2ea6efc9ef99e567250100841224fbdae53f`.

DEPENDENCY_VERSIONS: `closed_focus_occupation.md` and its separate audit were checked as `89101a60b6afba1373f5c74e6b8c69d73a740373` and `e1f3881c125b49de9600f0c2d4c68ed6b2ffe37e`. The spatial derivative/interpolation input is FLS2–FLS4, `878f9c833ae51078c0323d983532a1ac859bdb07`, with review `fc9b93269d56857693e65bbe458459e3d660753f`.

PROVENANCE: `/root/theorem_interface` proposed extending the weighted spatial derivative argument to the closed-focus coordinates and initially suggested a fixed smooth velocity kernel. The author independently sharpened that proposal to an arbitrary velocity law by using the constant direction `D_r` and Gaussian vertical Fisher information. The reviewer then read and reconstructed all CFS1–CFS5, together with the precise CFO1–CFO4 inputs and their separate audit. This is a separate-worker review with prior discussion disclosed, not a blinded review, formal verification, or external certification.

VERDICT: **NO_GAP_FOUND** for the stated single closed-focus, un-killed finite-perturbation class in `d=1`, `1<sigma<2`, on physical intervals of length at most one. The Fisher estimate permits any independent velocity probability convolution; the flux estimate additionally uses a mean-zero finite-variance label. No general position-dependent, killed-law, or infinite-time conclusion is included.

## Weighted terminal-state Fourier input

The weighted block variables telescope exactly. In each block the coefficient of its starting velocity is minus the remaining integrated weight `G(b_j,1)`, and that of its terminal velocity is `G(e_j,1)`. This gives the displayed unit-modulus conjugation of the CFO weighted Fourier operator. Bounded positive weights preserve the uniform centered excursion moments and the Fourier cancellation estimate. The same three-factor argument as FLS leaves one unchanged Fourier-decaying block after a derivative and a first difference. Polynomial frequency weights, TV-Bochner inversion, and the frequency-shift argument give an integrable `|X|^(-p_0)` terminal-measure tail, with `p_0>1`. Scaling therefore proves CFS2.3 for the derivative in the accumulated weighted phase while terminal velocity is held fixed. This argument does not assume independent endpoint noise after state-dependent acceptance.

## Exact closed coordinate and derivative direction

For each endpoint time distinct from the focus, the final interval has length `ell=min(t-s,|T_*-t|)/2` and avoids the focus. On it the ratio `a(z)/a(t)` lies in `[1/2,3/2]`, on either side of the focus. The normalized closed phase has coefficient `|q(z)|^sigma b_delta(z,rU,rw)`, deterministic baseline `lambda |q(z)|^sigma`, and residual cutoff at least `delta/2`. These are exactly the common-baseline hypotheses of CFO1, with structural constants independent of the focus parameter.

Differentiating `X/a` along the actual transport gives the position identity with weight `(r/a(z))^2`, between `4/9` and `4`. Conditional on the complete state at the beginning of the final interval, the first term is a deterministic translation, while the future closed-phase law depends only on its current closed value. The weighted derivative estimate can thus be applied conditionally and then averaged; no independence between the two starting coordinates is required.

At the endpoint the map is `(x,v)->(X,U)=(x,v+x/r)`, of determinant one. The derivative at fixed `U` is precisely `partial_x-r^(-1)partial_v`. This verifies the sign, coefficient, and total-variation interpretation in CFS3.2. The argument is unaffected by any earlier crossing of the focus.

## Fisher bounds and physical-time integration

At each fixed physical time the direction is constant, so its distributional derivatives commute with both probability convolutions. Applying the nonnegative FLS interpolation lemma in the determinant-one coordinates gives the directional Fisher bound from the third directional derivative. The Gaussian score inequalities separately control vertical and spatial Fisher information, independently of the label law. The L2 triangle inequality for the two score components then gives exactly CFS4.2. In particular, the term `h^(-1/2)/|t-T_*|` is retained rather than discarded.

The reciprocal `ell` is the maximum of two reciprocal distances, up to a fixed factor. Splitting the minimum with the Gaussian bound into the two corresponding center terms gives, after integration in physical time, `C h^(-3/(2sigma+2))`. One may integrate each decreasing distance kernel over the full real line, so the estimate is uniform in the location of the focus. The second term is split at distance `h` from the focus; on an interval of length at most one its integral is at most `C h^(-1/2)(1+|log h|)`. Both powers are integrable over `0<h<1` in the stated range. The focus itself is a null physical time and creates no omitted time atom for the un-killed law. The proof correctly restricts the physical horizon rather than claiming an infinite-time bound from the reciprocal-focus-distance estimate.

Finally, conditional Jensen gives `integral q_h^2/p_h<=m`. Cauchy–Schwarz with the proved Fisher budget gives the phase-integrated absolute flux for either denominator. The Bessel Stein identity identifies the GP mixed term exactly. This is a direct continuous-label bound, without a binary telescoping assertion. The candidate correctly does not transfer nonlinear Fisher or flux quantities from the un-killed law to a killed sublaw by domination, and it retains the closed-focus structure on which the weighted Fourier argument depends.
