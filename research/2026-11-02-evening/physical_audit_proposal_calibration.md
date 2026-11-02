# Independent reconstruction of the proposal-information calibration

Date: 2 November 2026. Reviewer: `/root/physical_response`.
CANDIDATE_VERSION: `covariance_proposal_information_calibration.md`, CPI1--5,
Git blob `806e0417d841e106ada0df68c7f69d2055536586`.
REVIEW_MODE_AND_ACTUAL_PROVENANCE: independent algebraic reconstruction of
the complete note by a separate research worker, followed by full source read.
VERDICT: NO_GAP_FOUND in the stated auxiliary scope.

## Scope checked and not checked

Checked: the accepted/rejected information identity, four-state actual-law
calibration, smooth finite-atomic kinetic realization with convolution, and
the exact cost of adding the isotropic stable floor. Not checked or asserted:
a classical counterexample under the target kernel bounds, a sharp-profile
two-anchor failure family, or a general stable-floor payment theorem.

## Reconstruction

At one proposal, the two conditional label displacements from `b` are
`c/a` and `-c/(R-a)`. Their weighted variance is exactly

    (a/R)c^2/a^2 + ((R-a)/R)c^2/(R-a)^2 = c^2/[a(R-a)].

Conditional projection onto `(O+,B)` and then `O+` gives the erasure square
`D`. Refitting the old posterior at the postproposal observation gives the
separate nonnegative square `C`. Thus the frozen score difference is `S-D-C`,
not `S-D`. Multiplication by `R` recovers BCI, with the original coefficient
conditioned at the UNSHIFTED observation.

In the four-state example, `c(0)=q(1-q)(Lambda-lambda)`, the sign at one is
opposite, and the posterior jump is `+/- (2q-1)`. Expanding gives

    2q(1-q)(Lambda-lambda)(2q-1)
       -[Lambda(1-q)+lambda q](2q-1)^2
      =(2q-1)[Lambda(1-q)-lambda q].

This agrees with the derivative of `(q-1/2)^2` under the actual two-state
equation for the matching probability. Its positive value is an actual
information face, while the permanent exact state profile has zero error.

For the kinetic example, the two atomic marks do not change `v1`, so the
cosine profile is exactly harmonic. The rate is in `[lambda,Lambda]` because
`U+J-2UJ` is a convex combination of `J` and `1-J`. Both lie in `[0,1]`.
After `epsilon` tends to zero at fixed Gaussian width, the first-coordinate
likelihoods coincide; the remaining posterior is the displayed two-Gaussian
ratio. At the inward translated source sample its limit exchanges `q` and
`1-q`; at the outward translated sample it keeps the old endpoint. Each mark
has half the chain's rate, proving the factor `1/2` in CPI3.4. Boundedness
justifies both limits and the local-in-time positive-current assertion.

The broader approximate-identity statement needs only separation of the two
remaining phase atoms, in probability under each translated source sample.
The posterior always stays in `[1-q,q]`; the polynomial
`2c delta-a delta^2` is nonnegative on the outward increment range under
CPI3.5. It therefore supplies a lower limit, without incorrectly claiming
the Gaussian equality for every convolution kernel.

Finally scaling the stable cosine eigenvalue gives
`a=kappa J_(2,sigma)(pi/epsilon)^sigma`. The terminal cosine moments are

    E[c_T | I]=(2I-1)e^(-aT),
    E[c_T^2 | I]=(1+e^(-2^sigma aT))/2.

Expanding `(c_T-(2I-1))^2/4` yields precisely
`3/8-e^(-aT)/2+e^(-2^sigma aT)/8`. It is zero at `T=0` and tends to `3/8`
at fixed positive `T` as `epsilon` tends to zero. At a cosine maximum every
additional nonnegative jump kernel contributes nonpositively, so the stated
stationary forcing cost cannot be canceled by such additions.

## Most fragile interface

The stable-floor restoration is a diagnostic for the specified sinusoidal
profile. The finite-atomic process itself fails the target's Lebesgue-density
stable ellipticity assumptions. Even after adding a floor, the remaining
atoms still lie outside the target's upper density bound. The note explicitly
keeps this auxiliary scope, and uses the calculation only to locate the
missing physical payment. It supplies no uniform conclusion for other
possible profiles, source laws, or two-anchor failure families.

