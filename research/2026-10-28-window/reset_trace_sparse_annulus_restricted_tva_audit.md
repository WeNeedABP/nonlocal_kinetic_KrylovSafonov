# Independent audit of restricted approximation and one-band Liouville

Date: 2026-10-28. Reviewer: `/root/reset_trace`, separate from author
`/root`. Frozen candidate: `sparse_annulus_restricted_tva.md` (SBA),
blob `22b7bc61cd4a731a5086e0ad3d592c95e65228fe`.

Verdict: **NO_GAP_FOUND in SBA1--SBA6**. The result is the exact restricted
classical approximation and the ensuing one-band viscosity estimate and
Liouville theorem. It assumes the restricted sandwich at the outset and
does not extract it from unrestricted Pucci inequalities.

Sources inspected in this audit:

- The complete saved TVA proof, substantive version
  `b142d2a4df250ef186d695f634bfac7e065d3664`, including its moving-coordinate
  classical existence and same-time-independent tail clipping.
- The complete JSR proof, blob
  `9c63ba6f8b53bc2c04584a7c1f2e65d29cfbdc38`.
- The complete SNR source, fetched from the repository as blob
  `594a4db14327feba93ed9ff74de82388c22f8c84`, particularly SNR2, SNR4,
  and SNR5. Its superseded SNR6 negative L-infinity statement is not
  used; JSR explicitly repairs that statement.
- The complete new EDH proper-class corollary. Its previously audited
  EAD/HHC geometric closure is retained as an established input rather
  than re-proved in this audit.

## 1. Restricted one-sided approximation preserves the mask

The kinetic left translations used in SNR5 map a receiving increment w
to the same increment w: their spatial shift depends on base time and
the translation velocity, not on the receiving velocity. Thus they
preserve the fixed annulus E. The reflection used in TVA2 sends w to -w
and also preserves E. Both are essential here; replacing the restricted
extremals by unrestricted ones would lose the assertion being proved.

At each increment, the lower scalar integrand is linear off E and is
`Lambda q-(Lambda-lambda)q^+` on E. Its exact Jensen defect is therefore
`(Lambda-lambda)1_E[E(q^+)-(Eq)^+]`. It is nonnegative and bounded above
by the unmasked JSR defect. The small-increment semiconcavity bound, the
middle-increment Lipschitz bound, the large-increment bounded tail, and
the transport commutator all remain valid. Thus the compact-uniform
one-sided residual tends to zero in the same order of limits.

The earlier SNR interfaces also survive with no hidden selector. At
Alexandrov points the second difference is O(|w|^2); the patched lower
test and its shrinking velocity ball give the almost-everywhere
inequality for the restricted integrand just as for the unrestricted
one. Its Lipschitz constant in q is bounded by Lambda uniformly in w.
Hence the Hessian-measure estimate from SNR4 proves local absolute
integrability and justifies convolution/Fubini. The whole-velocity
envelope uses only the just-checked translation invariance and
monotonicity in receiving values, so it preserves the restricted
viscosity inequality. These checks avoid reliance on an unproved
extension of an unrestricted realizing kernel.

The separate upper/lower smooth approximations can consequently be
patched and ordered exactly as in TVA2. The velocity patch changes
receivers only at a fixed large distance and costs at most
C Lambda ||u||_infinity R^-sigma. Its spatial cutoff equals one on
the equation neighborhood. The global constants, strict barrier gap,
and bounded transport/phase jets are preserved. This step produces
two separate inequalities, not a common convolution satisfying both.

## 2. Exact realization and the additive baseline

The baseline c_E equals lambda on E and a0 elsewhere and is everywhere
between lambda and Lambda. Since E has finite Levy mass, all nonlinear
terms in SBA3.1 have finite intensity. The smoothing error is at most
`(Lambda-lambda) eta nu(E)` for the sum of the two extremal errors.
Choosing eta after the barriers and applying the same affine time
corrections makes their residuals have the required signs.

For every current value of w and theta, the mixture of the two smooth
operators is exactly the operator with kernel SBA3.3. On E that kernel
is lambda plus at most Lambda-lambda, since the positive and negative
beta terms cannot be nonzero together. On E complement it is exactly
a0. It is increment-even because the centered second difference is
even in the increment. Thus smoothing creates neither off-band
roughness nor an extra source error. The empty-band case is included.

The replacement of the isotropic baseline in TVA5 is valid. The even
positive density c_E nu is a Levy measure; its additive process yields
the probability convolution evolution in the transport coordinates.
The joint characteristic exponent is exactly
`int_s^t psi_(c_E)(eta-r xi)dr`, with no missing factor: the physical
half-centered generator has symbol `-int(1-cos(zeta dot w))c_E nu`.
Probability convolution gives positivity, contraction and commutation
with every phase derivative. Stochastic continuity gives strong
continuity on BUC. No isotropic heat-kernel regularity is needed.

The finite nonlinear operator is globally Lipschitz after the temporary
scalar cap. Receiving values have the favorable monotone sign; the
central values and theta/source dependence have a finite Lipschitz
cost. Thus N+C Id is order preserving for a finite C. The convolution
integral equation supplies existence and comparison, sandwiches the
solution between the ordered barriers, and makes the cap inactive.

There is no hidden derivative of the discontinuous increment mask.
Phase derivatives of the baseline applied to the compact phase part of
a barrier are placed on that part. At large base velocity the receiving
increments have comparable size, so every such derivative decays like
(1+|v|)^(-d-sigma). The finite-E nonlinear term is zero there. This
pays time continuity of the transformed coefficients by discarding
large velocities before using uniform continuity on the remainder.
The finite remainder shifts are bounded in size. Differentiated Picard
iteration therefore gives bounded phase derivatives by induction and
Gronwall, exactly as in TVA5. Two phase derivatives pay the small-jump
baseline, boundedness pays its tail, and the continuous classical time
equation follows. On the desired cylinder the exterior correcting
sources vanish, leaving |h|<=H exactly.

The construction constants may depend on the annulus radius or nu(E).
They need not be uniform: the approximation is sent to its limit at a
fixed equation cylinder and fixed annulus before any large-scale limit.

## 3. Uniform EDH interface and same-time Liouville

Every realizing kernel is a constant factor a0 plus a remainder of
amplitude at most Lambda-lambda supported on E. Its logarithmic square
budget is bounded by

    |S^(d-1)|(Lambda-lambda)^2 log(r_+/r_-).

The constant factor norm product is a0<=Lambda. Thus EDH's exponent
and estimate constant depend only on the structural data and the
upper log width W, uniformly in the annulus radius and baseline a0.
Kinetic dilation replaces E by E/R and preserves this bound. Applying
EDH to the classical approximants and then passing their compact
uniform limit transfers the estimate to the bounded continuous
restricted viscosity sandwich. The whole receiving-velocity strip
and its continuity are retained throughout.

For an ancient profile with growth R^alpha, choose a smooth scalar
clipping height C'R^alpha on the radius-R time/space box, large enough
to leave all base values with |v|<=2R unchanged. At |v|<=R altered
receivers have increments of size at least R. The polynomial growth
and alpha<sigma give a tail error C R^(alpha-sigma) using only the
stable upper bound. This remains an error at the SAME restricted
extremals. After dilation, the solution bound and the scaled source
bound are both O(R^alpha).

At a fixed equal-time pair, the scaled velocity separation is O(R^-1)
and the scaled spatial separation is O(R^-(1+sigma)). The transferred
Euclidean gamma estimate therefore gives oscillation
O(R^(alpha-gamma)), which tends to zero. No time separation is used,
so alpha<sigma gamma is not required even below order one. Estimate
cylinders can have a top time strictly below zero and still contain
each fixed negative-time pair in their inner portion for large R.
The profile is thus constant in phase at every negative time. Testing
the resulting scalar c(t) in the viscosity sandwich gives c'=0, and
continuity supplies the terminal cap. This proves the stated Liouville
conclusion for alpha<min(gamma,sigma,1).

The exact stable normalization is consistent throughout: SBA works
with the physical half-centered integral, and the saved (2-sigma)
factor is removed once at this fixed order. No limiting-order claim is
made. The sparse-band compactness theorem still has to supply its own
restricted limiting inequalities; this audit does not replace that
separate geometry and quantifier argument or resolve the unrestricted
research target.
