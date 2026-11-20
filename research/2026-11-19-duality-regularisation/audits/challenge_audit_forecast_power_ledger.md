# Independent audit: forecast averaging and its transport ledger

Date: 2026-11-19. Auditor: `/root/regularisation_challenge`.

Candidate: `notes/root_forecast_averaged_power_ledger.md`, frozen
Git blob `f485af1d3c1f12a6527050c579c8d96b3b69d46f`.

Outcome: **NO_GAP_FOUND in the stated algebraic and conditional scope.**
The complete candidate was read. Its forecast collision input was
independently audited at blob
`91e7b30e5ef29a0f25727eeb4c9a9379b77d6d6d`. The actual-history
chain rule remains a separate input in this candidate, as explicitly
stated there.

The observation is the Gaussian smoothing of the original shear
`(X,V)->(X+cV,V)`, followed by vertical Bessel convolution in
the observed coordinates. At a point prior the spatial Gaussian
therefore cancels from the ratio; the exact point maximum is
independent of `c` and of the spatial observation variance. The
ratio, point maximum, and convexity-deficit bounds in (A3)--(A4)
have the correct normalizations.

For the chosen normalized weight, direct computation gives
`omega'^2/omega=15u^2` and
`(omega+u omega')^2/omega=(15/16)(1-5u^2)^2` in the interior.
Their integrals are respectively `10` and `5`. Both differentiated
weights have zero integral and zero boundary contribution in the
required integrations by parts. Weighted Cauchy--Schwarz uses
`0<=D_c<=M F_delta` and gives exactly (A7), with the averaged
deficit as the other factor.

Free flight changes `c` to `c+t` in both observed densities.
It does not change the Bessel observation convention. Thus
the physical derivative is `-int omega' F/h`, with the positive
deficit sign in (A9). This identity is valid without a velocity
moment: the pointwise shear equality is exact for every finite
prior, the functional is bounded as a function of `c`, and the
compact differentiable averaging weight can be differentiated
after translating its integration variable. No multiplication
by an unintegrable original `V` is needed for this group identity.

At fixed `c`, the two Gaussian covariance derivatives divided by
two are `(1+1/sigma)h^(1+2/sigma)` and
`h^(2/sigma-1)/sigma`, as in (A11). The common heat-flow
perspective dissipation has coefficient `q(q-1)` and the stated
nonnegative sign. Varying `c=hu` contributes
`-int(omega+u omega')F/h`, equivalently the positive deficit
term in (A12). Thus both forecast contributions, their signs,
and the factors `sqrt(10)` and `sqrt(5)` are correct. These
identities can be obtained first for bounded priors and passed
through Gaussian observation; no derivative of a rough row is
present.

The first variation in (A15) acts on one original signed source.
Conditioning on the forecast position leaves a velocity Gaussian
convolution of a positive measure with variance `epsilon^2`.
The reciprocal-potential lemma applies fiber by fiber, uniformly
in the forecast parameter. In particular
`W J(r^q)<=W r0^(q-1)Jr=C0 Jr`, so the logarithmic source
bound is the correct combined one. The constants may depend on
the fixed Bessel parameter; their asserted uniformity in the
prior and forecast is valid. Finite total source mass alone
does not imply a finite logarithmic moment on a moving physical
diagonal, and the candidate correctly preserves that restriction.

Finally, under its separately stated chain-rule premise, the
fixed-scale gap inequality (A19) follows by dividing the negative
of the physical derivative by the exact `M F_delta`. The bound
`C0/F_delta>=1` is used in the favorable direction. Each of the
two adverse terms below the threshold (A20) is at most
`kappa_a/4`; hence the speed `kappa_a/(2h)` and comparison
(A21) are correct. At fixed scale no auxiliary reaction occurs,
so the allowed choice `q=2` is consistent with the collision
proof. The scope exclusions in the final section are necessary:
a gap below a bounded point maximum does not itself give an
occupation density or a spatial overlap estimate.
