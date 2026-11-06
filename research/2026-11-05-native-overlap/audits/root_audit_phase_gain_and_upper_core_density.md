# Audit of the phase-gain calibration and the constant-core density cost

Date: 2026-11-05. Reviewer: `/root`.

CANDIDATE_VERSION:

- `notes/krylov_jump_phase_gain_calibration.md`, Git blob
  `eb4a810bfd327fee7e4256d2179dd8f7139b74f9` (KPG).
- `notes/krylov_jump_upper_core_density_cost.md`, Git blob
  `3c32b8cfb5197d9709bdf2d68bedab600fa6c427` (UCD).

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate-agent written-proof review.
The reviewer read both complete candidates, the complete KCR criterion,
the complete historical RTA calculation, and OEG's literal-clock and
weak-Dynkin construction. This is additional LLM scrutiny, not formal
verification. Root contributed earlier coarse-observation reasoning but
did not author the two candidates under review.

SCOPE_CHECKED_AND_NOT_CHECKED: The kinetic-curve construction and all
its stated concentration, Fourier, smoothing-power conclusions; the
short-age inner-kernel bound; the independent-last-potential-proposal
mixture; the parameter conditions and core-radius cost; the application
to KCR. No unrestricted native phase-gain estimate, uniform core limit,
overlap theorem, or original Holder estimate is established.

VERDICT: **NO_GAP_FOUND** for these stated auxiliary results.

## Most fragile steps reconstructed

### 1. The curve calibration does retain the quoted Fourier conclusions

For `V=A^2`, `X=A+t A^2`, a normalized phase projection has coefficients
`(a,at+b)` in the polynomial `a A+(at+b)A^2`. On `0<=t<=1` this
coefficient vector is uniformly separated from zero. If the quadratic
coefficient is bounded below, completing the square bounds every
sublevel preimage by `C sqrt(r)`; otherwise its derivative on `[1,2]`
is bounded below and the preimage has length `C r`. This proves the
uniform projection estimate with the bounded initial density.

The unweighted spatial Fourier integral permits repeated integration
by parts because `1+2t A>=1` on the support. More substantively, the
full RTA amplitude claim can be reconstructed without pretending this
zero-jump process satisfies RTA's original lower-row hypothesis. Its
velocity marginal has a bounded density, which supplies RTA's scalar
Sobolev trace for any fixed `q>0`. Its weak transport identity has zero
collision term. In RTA6--14 choose the damping parameter `mu=1`.
The time-dual bound is then `C_F k^{-(1/2-q)} ||b||_2`, at least as
strong as the decay asserted there after balancing with collisions.
No derivative of the temporal dual test is needed. Conditional-after-
history concentration is absent, exactly as the candidate states.

### 2. The anisotropic smoothing cost is exactly transverse dimension one

The kinetic Gaussian has spatial width `T rho` and conditional velocity
width comparable to `rho`, with `rho=T^(1/sigma)`. Since the spatial
marginal of the curve is uniformly bounded, conditioning the Gaussian
on its spatial component bounds the full smoothed density by `C/rho`.
For the converse choose an interior parameter interval with positive
density, a shorter spatial interval, and a velocity tube of thickness
`c rho`. Integrating over parameter intervals of length `c' T rho`
stays in a fixed Gaussian ellipsoid and gives density at least `c''/rho`
on a set of area comparable to `rho`. Hence the exact `L^p` power is
comparable to `rho^{-(p-1)}`. Multiplication by KCR's band weight gives
`rho^{-(p-1)^2/p}`; the sum diverges for every fixed `p>1`.

The missing-gain threshold is likewise exact: a bound
`rho^{-a(p-1)}` is summable against `rho^{1-1/p}` precisely when
`a<1/p`. The projection-only exponent in KPG is strictly larger than
one. These are sufficient-criterion calculations, not a proof that
the actual coarse covariance potential diverges for this curve.

### 3. Conditioning on potential proposals, not accepted jumps

The additive truncated-stable driver and the potential outer Poisson
clock in OEG are independent. Conditional on the final potential
proposal time, its entire past and its postproposal phase, the final
interval contains only independent additive core increments. Rejection
of that proposal does not change this fact. Conditioning instead on
the last accepted jump would not justify this independence, and is
not done.

For an age `a<=r^sigma`, the omitted stable tail costs only
`C a r^{-sigma}` in the Fourier exponent. This is bounded in this
range. The exact kinetic dilation therefore gives density height
`C a^{-Q}`, where `Q=d(1+2/sigma)`. The homogeneous function
`integral_0^1 |eta+s xi|^sigma ds` is positive on the unit sphere,
so its exponential is integrable in all `2d` frequency variables.
For longer ages the final interval of length `r^sigma`, independent
of the preceding phase law, bounds the height by `C r^{-sigma Q}`.
The kinetic shear has determinant one.

The last potential age has density `lambda_r exp(-lambda_r a)` and
the no-proposal atom at age `t`, with `lambda_r` comparable to
`r^{-sigma}`. Minkowski gives the displayed mixture upper bound.
Its integral at age zero is finite exactly under the sufficient
condition `Q(1-1/p)<1`. Scaling the age by `r^sigma` yields
`||mu_t^r||_p <= C_p (t wedge r^sigma)^{-Q(1-1/p)}`. Raising to
power `p` and integrating in physical time requires the stronger
condition `Q(p-1)<1`, as recorded in UC2. The resulting cost is
`r^{-d(sigma+2)(p-1)}` for `0<r<=1`.

Convolution is an `L^p` contraction. The KCR geometric weight sum is
`C_{p,sigma} H^{(1-1/p)/sigma}` for its stated `0<H<=1`. This proves
UC7 with the same polynomial core-radius cost. It does not pay the
limit `r->0` at a fixed exponent, and letting the exponent vary does
not automatically supply uniform integrability.

## Source and hypothesis checks

- KCR frozen source `6e00719a9c40c373e326cdeb74fe7d4c7ca93376`:
  the fixed coarse width and fine covariance are retained; the result
  is used only for `1<p<=2` and `0<H<=1`.
- RTA source `f8ff3ef9ad218c8ff2d7fa97e1bc8eaef03d4bf8`:
  the explicit resolvent proof, not its unrestricted actual-stable-law
  theorem, is reused for the zero-jump calibration.
- OEG source `071c35ad2341df54ff0f8a12f5eabbf892149953`:
  the law has a constant additive core and an independent finite
  potential outer clock, with predictable Borel acceptance. An
  arbitrary variable inner row would not support this proof.

ISSUES: No material gap found at these frozen versions. All statements
about the target and about a uniform native phase-gain premise remain
unresolved. The inherited actual-law existence and native reduction
are used within their stated scope and are not re-proved by this audit.
