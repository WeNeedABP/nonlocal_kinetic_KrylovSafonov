# Independent reconstruction of EST35

Date: 22 November 2026 UTC. Auditor: `/root/proof_challenge`.
Source: `../notes/communication_exponential_height_student_current_tail_obstruction.md`.
Audited predecessor: **09109b92a78b3531658cddeabf4fef1b1a4cef4e**.
Current clarified source: **a582e760a5520051fdf32a505f9a077ef2069cbd**.
Verdict: **NO_GAP_FOUND within the pointwise relative-kernel scope**.

I read the full predecessor and requested the explicit compact-minorant
hypothesis for its varying-source corollary. The current version makes
that clarification; no formula or fixed-source conclusion changes.

The exponential chain identity retains the complete nonnegative jump
remainder. Its transformed row is generally neither source-even nor
structurally bounded below. At orders at least one, the stated small-mark
drift is a real term: it is finite at a classical source because the
ratio increment is first order and the drift integrand is second order.
Neither the original even floor nor zero drift is silently transferred.

The exact scalar factor `r*exp(-y)-1+y` has derivative
`1-r*exp(-y)` and minimum log r at y=log r. This verifies the full
source-tangent cancellation and also its limitation: choosing y that
way for each observation output is not an actual receiver field.

For the Student kernel, the paired logarithm is bounded below by
`-m log(1+|a|^2)` because the product of the two shifted squared-radius
factors is at most `(S+|a|^2)^2`. The row upper bound is applied only
to the negative part. Radial integration by parts gives
`pi/[sigma*sin(pi*sigma/2)]` exactly, including the full outer tail.

The kinetic Gramian inverse has
`J_t^T Gamma^(-1) J_t=(a0+2)theta^(-1)tau^(-2/sigma) Id`.
Differentiating its density at a fixed free-coordinate center gives
the normalization contribution `d(a0+2)/tau` and the negative quadratic
contribution with coefficient `2m(a0+2)/tau`. Its global infimum is
therefore exactly `-(a0+2)(2m-d)/tau`. This agrees with the determinant
power `tau^(2d(a0+2))`; the factor two is essential.

For two separated Student atoms, rescaling the overlap integral by their
whitened distance gives `B(D) asymp D^(2d-2m)`. The limiting harmonic-mean
integrand is integrable at each atom because the other profile stays
finite, and at infinity because 2m>2d. A separation in the terminal
velocity direction has whitened distance comparable to tau^(-1/sigma).
Thus its fine-face exponent is `(2m-2d)/sigma`. Subtraction from the
copy constant gives `(2m-d)+2m/sigma>0`, before adding the nonnegative
stable log-row cost. Increasing the exponential height parameter does
not change two own-zero source weights or those observer tails.

Finally `-partial_tau log K_tau>=-C/tau` integrates to the stated
kernel minorant `K_tau>=(tau/tau0)^C K_tau0`. Coordinatewise increasing
degree-one overlaps inherit it. A UNIFORM varying-source compact
version additionally needs a positive uniform coarse-kernel minorant,
as now stated. Pointwise positivity alone would not suffice.

The result rules out the particular strategy that spends the entire
height remainder on the scalar logarithm and controls the copy only
by a pointwise relative bound. It does not rule out an integrated
weighted current using genuine receiver-field or native-pair structure,
and it supplies no counterexample to the mathematical target.
