# Independent audit of PEB32 and RAH32

Date: 19 November 2026 UTC. Auditor: `/root/alternative`.
Candidates:

- `notes/native_polynomial_causal_endpoint_ratio_obstruction.md`,
  PEB32, blob `e1b7ff24eaedcc924cf856b889cb708346d59495`;
- `notes/native_raw_hinge_curvature_and_endpoint_test.md`,
  RAH32, blob `76d42e6b4b5b5b293dc52360addcb9c0d4610fbc`.

Verdict: **NO_GAP_FOUND in the stated kernel, actual raw-hinge source,
and pointwise calibration scopes.** Neither source asserts an
integrated negative native current or a PDE counterexample.

Both complete candidates were read. The complete original RHI28 source
at `7b8cb6108da54d0dbe763823c233e2c02f381f58` was fetched at the fixed
remote head and reread, including its actual folded row, full receiving
remainder, mollification convention, true removals and original source
error. This is important: the strict raw-hinge estimate is not a claim
for an arbitrary row in the same numerical ellipticity interval.

## 1. PEB32: actual density, positivity and full polynomial tails

On an interior interval of slopes, the truncated velocity exponent is
bounded below by c|u xi+eta|^sigma-C. Homogeneity and compactness of the
unit frequency circle give the full phase lower bound. Differentiating
the bounded-mark exponent is justified by its finite second and higher
mark moments; the first derivative is controlled by the sine
cancellation. Its derivatives have polynomial growth, so the
characteristic function and all derivatives are Schwartz. Fourier
inversion gives a nonnegative Schwartz density p_s, and its value at
zero is strictly positive by the positive Fourier integrand.

The change of variables (u,w) to (u w,w) has Jacobian |w|. Thus the
large-mark phase density has exponent n=2+sigma+a, not 1+sigma+a.
It is bounded by an integrable radial tail F_n. The elementary split
in the convolution integral proves F_n*F_n<=C F_n, and hence controls
the entire compound-Poisson series despite its exponential convolution
constants. Convolving with p_s gives the same upper tail for K and all
fixed derivatives. No differentiability of the large-mark cone cutoff
is required, because all derivatives may fall on p_s.

For every prescribed phase z, two sufficiently large opposite-cone
marks have sum z on a set of positive area. Hence f*f(z)>0 everywhere,
and the two-jump term convolved with p_s makes K strictly positive
everywhere. This verifies the denominator in PEB3.

At (0,R), an endpoint mark near -R lands in the fixed positive-density
neighborhood of zero and supplies c R^(-(n-1)). All outer outgoing
mass is O(R^-n). The full small-mark negative contribution is also
O(R^-n), using the second derivative tail at every intermediate
velocity within one of R and the finite stable second moment.
The numerator is positive for large R; dividing by the upper bound
K(0,R)<=C R^-n then gives the stated linear lower growth of L_bK/K.
All signs and paired factors check. The same argument covers a=0
and the finite mixtures stated in the candidate.

## 2. RAH32: original same-law raw-hinge source

At a strict tail sender, the convex remainder R_l is nonnegative and
A_l<=A_W+int R_l. The independent exact convex jump formula gives
the coefficient lambda/4 on R_l and the debit
D A_W, D=(Lambda+u)/2. Mixing it with the actual RHI tail inequality
using the displayed zeta gives exactly lambda/8 on A_W. Since
c_h=zeta lambda/4<=lambda/16, one can retain c_h A_l as well as
lambda/16 of each stated original reserve. At a strict central
sender, every received loss is nonnegative and its material derivative
is zero, giving the stronger lambda/4 curvature coefficient directly.

Compact convex mollification is an average of shifted admissible
decisions. The slightly enlarged decision interval retains RHI5.
The absolute curvature of the averaged loss is at most the average
absolute curvature. Sending the smoothing scale to zero therefore
preserves the actual jump/Tanaka inequality with its nonnegative
terms. The normalized source RAH7 and the small-row-perturbation
algebra follow with the stated factor two. RAH8 uses its explicitly
additional stopped near-bit moment and does not erase live removal
receipts.

## 3. RAH32: the two pointwise diagnostics

For the odd tanh profile, every paired increment at its center is
exactly zero. Pairing the original cross term leaves
tanh(w/r)[K(y-w)-K(y+w)]. Taylor expansion gives the negative
coefficient -2q A0 K'(y). Scaling w=r u yields r^(1-sigma) and the
finite c_sigma for 1<sigma<2; sigma=1 gives the logarithm. The cubic
Taylor remainder and the full outer tail are uniformly integrable.
The raw-hinge embedding keeps all receivers on the same linear
branch of both the hinge and the concave fold, so the paired original,
hinge and fold curvatures really vanish at this sender.

The power product formula RAH12 uses the full physical row. The
scalar minimization in RAH13 gives the precise inverse-power term
in RAH14; the endpoint term is not removed by substituting q-b.

For the polynomial kernel test, derivatives of the full product on
|w|<=1 are O_(Q,r)(R^-n). On outer w<=R/2 the receiving output
velocity is at least R/2, so the full incoming kernel has the same
tail bound. On w>R/2 the decreasing tanh loss is exponentially
small. These two regions cover every original outer mark, including
arbitrarily negative w. Thus RAH16 is valid for any fixed bounded
even row. The endpoint incoming contribution has one fewer power,
so the complete local component divided by A0^Q K(0,R) tends to
minus infinity. The absence of a lower density tail is harmless:
the numerator is eventually negative and the available upper density
bound gives the required upper bound on that negative ratio.

## 4. Integrated and native scope

The countercalibrations have zero original equation residual at the
specified sender only; they are not asserted to realize the exact
sharp two-anchor native field on a future strip. For a fixed output
decision, integrating the endpoint generator over all outputs gives
zero, and the symmetric calibration has nonnegative integrated
physical power action. The candidate explicitly preserves this
distinction. Its positive raw-hinge reserve remains usable, while
the shared optimizer, full source history and actual signed integral
are still the remaining objects to analyze.
