# Independent audit of the joint stable amplitude ordering note

Date: 2026-11-14 UTC. Reviewer: /root/covariance_gate.

CANDIDATE_VERSION: JAO version 1, `notes/joint_stable_amplitude_ordering_and_sharp_spectral_threshold.md`, Git blob `3354de6a2976ab29091c89e7eb6f794391fa87d5`, read in full during this review.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate-agent written reconstruction. The reviewer did not author JAO. This is not formal verification and does not audit the exact target theorem or the preceding MSO construction.

SCOPE_CHECKED_AND_NOT_CHECKED: the exact joint characteristic-exponent derivative; its signed jump measure; the positive-minimum countertest; the sharp endpoint-to-average Fourier inequality in every dimension; the amplitude-growth consequence and the spatial-marginal calibration. The review does not establish a native covariance bound, nor infer that every possible Bayes-risk monotonicity statement is equivalent to a convolution-generator order.

VERDICT: NO_GAP_FOUND within that stated scope.

## 1. Signed-generator and endpoint-measure reconstruction

Write `A_r w=(r w,w)`. Differentiating
`Phi_tau=kappa(tau) int_0^tau psi(r xi+eta) dr`
gives the symbol of
`kappa(tau) L_(A_tau)+kappa'(tau) int_0^tau L_(A_r) dr`.
The signed jump measure has finite Levy norm on each compact positive
tau interval, since `|A_r w|` is comparable to `|w|` uniformly for bounded
r. Thus the compensation and Fourier calculations on Schwartz tests
are legitimate.

For a compact positive-volume ball `E_0` disjoint from zero, let
`E={(tau w,w):w in E_0}`. If `(r w,w)=(tau u,u)` with `u` in `E_0`,
the second coordinate forces `w=u`, and the first then forces `r=tau`.
The averaged diagonal measure consequently gives E zero mass, while
the endpoint diagonal gives it `nu(E_0)>0`. Both measures are finite
on a fixed compact neighborhood of E separated from zero. Smooth
nonnegative cutoff functions equal to one on E and supported in
shrinking such neighborhoods therefore have vanishing averaged mass
and endpoint mass bounded below. For every finite `kappa'`, their
integral against the signed measure is positive eventually.

Those tests vanish near the origin, so every local drift, diffusion,
or Levy compensation term vanishes there. The value of the negated
operator at their global minimum is strictly negative. This violates
the positive minimum principle of a positivity-preserving Markov
generator, not merely one particular jump representation.

## 2. Sharp constant reconstructed without numerical optimization

For a nonzero endpoint `e=tau xi+eta`, projection of the vector affine
line onto `e/|e|` decreases every intermediate norm while preserving
the endpoint magnitude. Dividing by `|e|` reduces the minimization to
the scalar affine line `a+b s`, with `a+b=1`.

If `b<=0`, the line is at least one on the interval. If `0<b<=1`,
it is nonnegative and its integral decreases with b to
`1/(sigma+1)`. For `b>1`, set `b=1+k`, `a=-k`; direct integration
on both sides of its zero gives

`F(k)=(1+k^(sigma+1))/((sigma+1)(1+k))`.

Its derivative has the sign of
`D(k)=sigma k^(sigma+1)+(sigma+1)k^sigma-1`.
For every `sigma>0`, D is strictly increasing on `(0,infinity)`,
has negative limit at zero, and is positive at one. There is exactly
one root `k_sigma` in `(0,1)`, which is the global minimum over all
affine lines. The root equation gives
`F(k_sigma)=k_sigma^sigma` and hence
`B_sigma=k_sigma^(-sigma)=sigma+1+sigma k_sigma`.

Parallel choices `eta=-k_sigma e`, `tau xi=(1+k_sigma)e` attain
equality in the vector inequality; the constant is sharp already in
dimension one and unchanged in higher dimensions. At sigma=1,
`k=sqrt(2)-1`, and at sigma=2, `k=1/2`. The stated calibrations follow.

## 3. Consequence and exact limits of the obstruction

Writing `b=-tau kappa'/kappa`, the sign condition on the complete
Fourier derivative is exactly `b>=B_sigma`, by the sharp extremizing
line above. Integration of that logarithmic differential inequality
gives `kappa(tau)>=kappa(tau_0)(tau_0/tau)^B_sigma`.
Since `B_sigma>sigma+1`, its spatial stable scale diverges as
`tau` tends to zero. The spatial-only threshold is exactly
`sigma+1`, obtained by setting eta=0; equality leaves a nonvanishing
constant spatial scale.

This is a method obstruction for universal convolution-generator
reversal and its weaker uniform Fourier quadratic-form version.
It neither estimates the actual coefficient/color covariance nor
excludes signed native cancellations, amplitude mixtures with their
boundary terms, or a different observation channel.

ISSUES: none requiring correction found.

MOST_FRAGILE_STEP_RECONSTRUCTED: the positive endpoint diagonal measure
cannot be canceled by any finite multiple of the earlier-diagonal
average, even when the Fourier symbol has the opposite quadratic-form
sign. The compact-neighborhood test makes that distinction exact.

SOURCE_AND_HYPOTHESIS_CHECKS: all proofs reviewed here are direct.
The jump assertion uses `0<sigma<2`, positive kappa, finite kappa',
and positive tau. The scalar optimization itself also permits sigma=2,
but its local calibration is not used to extend the jump-measure claim.
