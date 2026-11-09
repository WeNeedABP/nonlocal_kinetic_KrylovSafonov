# Root audit of Gaussian tensor entropy and the signed shear

Date: 2026-11-09 UTC. Auditor: `/root`.

Frozen source: `notes/gaussian_fixed_tensor_entropy_and_shear_geometry.md`,
Git blob `b23ab2b0d716549e79b4621a2edfae7258285b9a` (GFT).
The fixed-radius tensor and Gaussian/mixed-flux direction were discussed
collaboratively before this separate reconstruction.

Verdict: **CHECKED for the stated Gaussian square domination, linear
entropy identities, and full covariance geometry.** The source does
not prove a binary-current potential or a vanishing fine face.

Completing the square gives
`r_H(W-h)^2/r_H(W)=exp(|h|^2/H^2) r_H(W-2h)`.
The supremum of a shifted narrow Gaussian divided by the broader one
has the stated normalization and exponent. Its combination yields
exactly the admissible constant in GFT3. Conditional Jensen with the
finite positive segment measure proves the matrix and trace bounds;
the normalized matrix mark has unit Frobenius norm. No signed matrix
entry is treated as a probability measure.

Convexity of `||n||^2/p` passes this bound through the additional
common observation. The entropy estimate then uses that the broader
Gaussian equals the original Gaussian convolved with an independent
vertical Gaussian. This last step uses the stated convolution scope;
it would not follow for an arbitrary noncommuting observation channel.
Holder and Gaussian `L^p` contraction give GFT7. The colorwise and
discrepancy estimates follow from the displayed elementary inequalities,
including at zero color mass by continuity. Lower ellipticity comes
from the symmetric segment average, without an upper Gaussian ratio
bound.

For a scalar matrix component, direct differentiation of
`p^p A^2` under the common heat flow gives the quadratic form
`2|X|^2+4(p-1)X.Y+p(p-1)|Y|^2`, where
`X=grad A` and `Y=A grad log p`. Its two completions give precisely
GFT10--11, including `2(2-p)/p`. These are linear density/tensor pairs.
The nonlinear discrepancy is not assigned a linear heat equation.
At positive full covariance the finite source and bounded segment
shifts supply the Gaussian moments needed for the stated cutoff
passage; lower-semicontinuous inequality limits retain their scope.

In Galilean coordinates the actual velocity derivative is
`D_s=partial_v-s partial_y`. Differentiating the full covariance
`beta L_s L_s^T+theta Sigma_(s,t)` produces both
`-theta L_s L_s^T` and the mixed term
`-beta(E L_s^T+L_s E^T)`. Thus GFT14 has the claimed full physical
mixed derivative and finite outer remainder. Integration by parts
gives the signs and factors in both the density entropy and binary
perspective currents. The independent shear derivative reproduces
this indefinite term exactly; it is not a positive covariance
direction to which de Bruijn dissipation can be applied.

The two-by-two determinant in GFT19 and its inverse entry in GFT20
were recomputed. At vertical alignment the segment cost is at most
`1/beta`; after the full shear it is asymptotic to `3/(theta h)`.
The smaller `h^(3/2)` shear window has the stated bounded cost, since
the quadratic denominator is at least `h^2/12`. A growing spatial
copy covariance has the unfavorable negative sign in the directed
equation, as the source records.

The available matrix entropy bound therefore does not by itself pay
the full signed binary current. Its shear term, colored covariance
comparison, and actual fine-face estimate must be supplied separately.
For a fixed pure vertical Student observation, the older STP/LAR
normalized collision bound already controls the collision clock;
the remaining critical term there is the spatial transport flux.
The present Gaussian route does not replace that distinction.
