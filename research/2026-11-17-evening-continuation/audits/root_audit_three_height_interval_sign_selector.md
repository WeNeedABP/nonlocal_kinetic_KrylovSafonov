# Independent review of THI28 v1

Reviewer: `/root`. Date: 2026-11-18 UTC.

Reviewed source:
`notes/material_three_height_full_interval_sign_row_test.md`,
exact Git blob **72b2d6f8f7870d7d76a555e15165f5b5c9c6fdbf**.

Verdict: **NO_GAP_FOUND in the stated all-mark, one-time method diagnostic.**
This is not an audit of a target counterexample or a whole native strip.

## Reconstructed calculation

1. With P,Q,R the three weighted source Gaussians, the optimizer slopes
   in the successive threshold intervals are P-Q-R and P-R. This gives
   the three regions in THI1. Integrating their exact costs gives
   E=L_A min(P,Q+R)+Delta_A min(P,R) before output integration.
   Differentiating the two independent height gaps yields precisely
   the full KKT tangents Z1, Z1-Z2, Z2. In particular, the near red
   tangent remains bounded below although its own excess L_A vanishes.
2. The single red receiver profile is constant below 3A/4 and constant
   again above 7A/8. At the near source its full stable generator is
   Delta_A c_chi A^(-sigma); at the far source it is its stated negative
   analogue. The one-sided selector therefore takes q_hi on the positive
   curvature near-source marks and q_lo on every far/blue mark. Both
   original-row comparison and native nonnegative drift signs agree.
3. For a red receiving height u in [a1,a2], its original-optimizer loss
   is L_A on B0 plus (u-a1) on D. The blue loss is L_A on {P<Q+R} plus
   Delta_A on {P<R}. These identities retain every relevant kink and
   avoid optimizing a different receiving experiment.
4. Gaussian convolution of a bounded indicator has a uniformly bounded
   second velocity derivative. Pairing before integration yields the
   full stable bound, including sigma>=1. For the blue/far half-space,
   the distance is comparable to A. Marks below A/4 retain an exponential
   derivative tail; larger marks have total stable mass O(A^(-sigma)).
   Every nonconstant near-red receiving height lies beyond 3A/4, whereas
   the blue/far decision plane lies at A/2+O(1). Its positive receiving
   loss is consequently exponentially small throughout that mark tail.
5. At the far source replacing a receiving height by the larger a2 gives
   an UPPER bound on its physical current, which is the needed direction.
   Combining these full physical bounds with the exact original material
   tangent leaves -Delta_A c_chi Z1 A^(-sigma), up to a q_lo multiple of
   A^(-sigma) and exponential errors. Z1 has a fixed positive lower bound;
   choosing q_lo sufficiently small once proves THI13 for all large A.
6. The affine height transformation multiplies every active old loss,
   label increment and complete current by delta0*tau, and sends the
   admissible threshold segment to the stated near-cap segment. The
   opposite coordinate stays zero. Thus the diagnostic is not removed
   by requiring the occupied original coordinates to be close to their cap.

## Scope that remains essential

The source field and its original-PDE material jet are prescribed at one
time. Smooth interpolation between the two spatial slices does not turn
that jet into the original near-bit launch law or a full future solution.
The exact deterministic barrier, initial modulus, future occupation and
fixed-alpha limiting order must be supplied separately for any target
application. A small added selector-approximation superdrift can be removed
at fixed A; it is not a new uniform-in-A whole-strip estimate.

The conclusion concerns the DECLARED q_lo choice at exact zero paired
height curvature. The blue physical cost is positive there and can be
assigned a different rate by a genuinely output-dependent selector.
Nothing in this review rules out such a law, a signed time-integrated
ledger, or the target itself. Conversely, the two-source theorem cannot
be promoted to a generic instantaneous theorem for this fixed selector.

Fixed active deadline: 2026-11-18 04:39:15 UTC.
