# Root audit: Gaussian covariance order and the physical velocity score

Date: 2026-11-09 UTC. Reviewer: `/root`.
Candidate: `notes/gaussian_transport_covariance_order_and_score_barrier.md`.
Frozen candidate blob: `292a7918331e7506a0f2acca2da6bcd88c4a6a4c`.

**NO_GAP_FOUND in the stated covariance-order and score-certificate
scope.** The mixed covariance algebra is inherited from FCM and the
exact shear barrier from SSB. The candidate's general positive-
semidefinite order argument and its uniform Fourier/L1 lower bound
were supplied by `/root/scalar_endpoint`.

I checked the directed equation's signs. The -partial_tau derivative
contributes -Sigma'/2, while the transport commutator is div_x M_v
with M_v=-Sigma_vx grad_x P-Sigma_vv grad_v P. Their sum is exactly
-K:D2 P/2. The quadratic information contribution has the opposite
sign from forward diffusion and is +int P grad b^T K grad b.
The exact SSB shear has K=0; a fixed pure velocity Gaussian has the
stated indefinite off-diagonal term.

For A^2=0, differentiation of exp(tau A)Sigma exp(tau A^T) gives
exp(tau A)K exp(tau A^T). Therefore K<=0 implies the displayed
transported covariance order. Its spatial block is the variance of
w_x+tau w_v and is bounded by the ORIGINAL fine spatial block,
regardless of the other blocks' sizes. With zero spatial block,
positive semidefiniteness also kills its cross blocks, proving the
support statement on the exact shear subspace.

For the reflected stable copy, its invariant spatial noise equals
int_0^tau s dL_s. Its exponent is a tau^(1+sigma)|xi|^sigma/(1+sigma),
giving the stated ell_tau. At frequency e/ell_tau the added Gaussian
cost is at most one half if ell_tau>=epsilon. Fourier transforms of
the first and second derivatives are bounded by their L1 norms, so
GTO10 follows with the uniform exp(-3/2) constant. Stable derivatives
are integrable and extra Gaussian convolution preserves that fact.

In coordinates y=x+tau v, a velocity derivative at FIXED x is
partial_v at fixed y plus tau partial_y. Integrating over the v
fiber removes its v derivatives, including the cross terms of the
second derivative. This proves GTO11 with the powers of tau. Relative
derivative bounds therefore imply the two lower constants GTO12 by
integration, without choosing a parameter-dependent point where a
derivative is large.

The final clock concerns the specified absolute score certificate,
whose stable radial integral has size B_2^(sigma/2). It does not
claim the same lower bound for the actual generator applied to a
colored posterior. If quotient-score estimates also retain a first-
derivative-square term, that only enlarges this certificate. The
interval ell_tau>=epsilon gives the stated logarithmic cost, while
identical tag laws still have zero information current.

The assumption K<=0 is a sufficient sign condition for every
posterior, not a necessary condition for every useful signed
cancellation. The candidate retains this restriction and does not
prescribe a native fine spatial scale or prove its payment. The
original temporal-current estimate and unrestricted target remain
open.
