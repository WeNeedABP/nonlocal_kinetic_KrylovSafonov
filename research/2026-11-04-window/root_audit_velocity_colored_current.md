# Independent audit of faithful velocity coefficient-current payment

Date: 2026-11-04. Reviewer: /root.
Candidate: `core_velocity_observation_colored_current.md`, frozen Git blob
`73692896ea51051c34296cea82fb197c2dc4f5b7`.
Verdict: **NO_GAP_FOUND within VCC1--6's stated scope.**

The decoder is a function of the OBSERVED position, independent of
velocity. Retaining I-b(t,x) inside the conditional expectation is
therefore valid under every velocity derivative and every jump chord.
For the polynomial-tail observation and delta>=epsilon, the translated
kernel and its first two derivatives are bounded by C delta^-j times
the unshifted kernel. The original covariance bound then yields the
same bounds for both the total chord matrix and its decoder-weighted
version, with precisely the same error density h.

Differentiating (rho_1-b rho)/rho twice gives
|D_v^j(pi-b)|<=C delta^-j h/rho. The quotient differentiation introduces
only bounded logarithmic velocity derivatives of rho. Subtracting
(pi-b)G from G_1-bG gives |D_v^j R|<=C Lambda_0 delta^-j h.
Since 0<=h<=rho, both the weighted square estimates and the absolute
information-current bound C Lambda_0 D/delta^2 follow. No spatial
derivative of the decoder or the actual row is taken.

For J=int rho_1^2/rho, the exact matrix term is
2R:D_v^2 pi-2G:(grad_v pi tensor grad_v pi), and the horizontal term
is -2(B_1-pi B).grad_x pi. The constant tag mass has zero derivative,
so the signs in VCC9 are correct for E=int rho pi(1-pi). At fixed
positive observation widths, time derivatives of the convolved currents
are L1; the perspective has bounded first derivatives on 0<=rho_1<=rho.
Positive regularization and phase cutoffs justify the stated chain rule.

The Gaussian identity B_i=-delta^2 grad_v rho_i is exact. It does not
follow from the polynomial-tail derivative bound, which is why GCC's
separate conditional-Gaussian argument is needed. For the polynomial
kernel, differentiating its density with exponent m-1 gives exactly
the constant delta^2/(2m-d-2) in VCC12. Its numerator is the differently
smoothed density tilde rho_i; replacing it by rho_i would be incorrect.

The paid VOF family has D decaying as a positive power of alpha up to
logarithms, whereas delta^-2 is of order log(1/alpha). Thus the claimed
vanishing matrix work follows. Merely D->0 would not suffice.
The horizontal information current remains; the exact entropy identity
can make its SIGNED time-tested integral small without bounding its
absolute variation or yielding spatial compactness. No such stronger
conclusion has been certified.
