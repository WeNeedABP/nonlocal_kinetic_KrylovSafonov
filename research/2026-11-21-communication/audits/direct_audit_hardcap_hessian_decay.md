# Independent audit of HHD36: decaying logarithmic Hessian

21 November 2026 UTC. Auditor: `/root/direct_proof`.

Candidate: `../notes/particle_hardcap_hessian_decay_and_holder_score.md`,
exact Git blob **`6c2c71442085f65e08840812a61c60ee935cc464`**.

**Verdict: NO_GAP_FOUND in the stated auxiliary kernel theorem.**
This review covers H1--H22 and the scope warning H23. It does not
certify a native current, a payment of H23, or the repository target.
I did not participate in the derivation of the candidate. I read its
complete frozen text and reconstructed its new Fourier normalization,
near-support packet argument, and segment integration independently.

## 1. Inputs checked at their exact versions

The complete NQF32 source was read at
`25eef00f7e38a093d58ed686a7d24bec6afdd986`, together with its complete
matching reviews `6b48c9cec1c7ad7e96d0db59697733f9356059bc` and
`1fc7d13b593a42fbb70728f798305c1857c2ea85`.
The complete HLS32 source and review were read at
`45888cc3a772c172f21c440acb256128158c01d1` and
`52d51177428f17a43746b9a846de363e280cc32c`.
The complete HLC32 source and review were read at
`1ebd563ca1b228bb7b1c50e4796836dd92aada3a` and
`e1c8b3cf07f772f02ad68426c8ff3353fef76d80`.
WNC36's complete calculation was read at
`6a6f7d885c48c8fb4185272a5f4b9380f4d5afb9`; the use here is its
already explicit conditional-Jensen lower remainder and the scaling
of the nonaffine original-row cost.

In particular, NQF provides a fixed local frequency ball with a
Gaussian bound in the FULL tilted Hessian, a uniformly positive
centered integral after Gaussian normalization, and a remote-frequency
bound containing `exp[-c t exp(beta |theta|)]`. These assertions hold
for the positive kernel and for the signed quotient only in the
declared range `t >= T_0`. The candidate retains that range throughout.

## 2. Matrix-normalized moments

On the local ball, the substitution
`u = sqrt(t) H(theta)^(1/2) k` gives the exact factor
`t^(-(n+j)/2) det(H)^(-1/2)` for the numerator in H8.
No lower eigenvalue replacement is made in this step.

On the complementary region, the insertion of
`|H^(1/2) k|^j` costs at most `||H||^(j/2) |k|^j`.
The stable-order Fourier bound gives the stated polynomial moment
integral for `t >= 1`; its high-frequency contribution is exponentially
small in t and is bounded by the required Gaussian power.
After division by the target normalization, both the operator-norm
and determinant factors grow at most exponentially in `|theta|`.
NQF's double exponential factor dominates their product uniformly.
Thus H8 is a genuine full-frequency estimate, not a conclusion from
the scalar moments alone.

At the evaluation point the contour tilt is held fixed. Cauchy--Schwarz
in the quadratic form gives
`|xi.k| <= (xi^T H^(-1) xi)^(1/2) |H^(1/2) k|`.
Using H8 for orders one and two, and dividing by the positive centered
integral, bounds both complex moments in H11. The logarithmic Hessian
is their second cumulant; its first-moment square has precisely the
same quadratic-form bound. This proves H12, with no derivative of the
saddlepoint map and no probability interpretation of the complex
normalization.

## 3. Near-support covariance lower bound

The compact symmetric support has full linear span, so its support
function is uniformly positive on the unit sphere. For each fixed
direction, an interior slope/velocity parameter point can approach
the support maximum to any fixed relative accuracy. A sufficiently
small open parameter box retains that accuracy and avoids the mark
origin and cap boundary.

The noncentered covariance of its positive packet is positive definite.
Indeed a linear form vanishing on all `((s-h)w,w)` in an open parameter
box would require `eta + (s-h) xi = 0` for a whole interval of s,
and hence both phase components would vanish. This also checks the
case `d > 1`, where the one-jump measure is singular in the ambient
phase space. A finite cover of the direction sphere gives uniform
packet masses and a positive covariance eigenvalue. The boxes depend
on the chosen relative accuracy, but do not shrink with `|theta|`.

The signed case legitimately uses NQF's `H >= H_+/2`.
For the gradient upper bound, the signed fine measure is dominated
by the coarse positive measure: in common slope coordinates the
coarse cap `(L+u)^(1/sigma)` contains the fine cap
`(1+u)^(1/sigma)`. Hence `|eta| <= (1+kappa) mu_L` as measures.
Finite second moment and `|sinh a| <= |a| exp(|a|)` prove H15.

The direction of the last inversion is correct. The upper bound
`1+|x|/t <= C exp[(1+epsilon) h(theta)]` supplies a lower bound
on `h(theta)` in terms of the output. Combining it with the packet
lower bound for H gives H17. Choosing epsilon so that
`(1-epsilon)/(1+epsilon) >= 1-delta` yields H3 uniformly for
all x and all `t >= T_0`.

## 4. Global translations and kinetic scaling

Along a segment of length R, projection onto its unit direction
gives `|x+s e| >= |x.e+s|`. The integral of the decreasing even
function `(1+|s|/t)^(-1+delta)` over an interval of length R is
maximized by the centered interval. Its integral, multiplied by
`1/t`, is bounded by `C_delta [(1+R/t)^delta-1]` and hence by
`C_delta (R/t)^delta`. This proves H4 without restricting the
base point or the displacement. A second segment integration gives
H5 with the exact factor `t^(-delta)`.

The kinetic inverse scale sends a vertical increment to
`w/(c h^(1/sigma))`. A forecast increment `(h w,w)` has the same
size up to a fixed factor. Therefore the remainder coefficient is
`C_r t^(1-r) c^(-r) h^(-r/sigma)`. Raising it to `sigma/r` in
WNC gives H22, including the factor
`t^(-(r-1)sigma/r)c^(-sigma)h^(-1)`.
The interval `max(1,sigma) < r < min(2,sigma p)` is nonempty
because WTA fixes `q=1/p < min(1,sigma)`.

For a positive convolution with a bounded nonnegative loss, conditional
Jensen preserves the LOWER first-order logarithmic remainder. It does
not preserve the two-sided decaying Hessian: the posterior covariance
of the kernel score has a favorable lower-bound sign but can be large.
The candidate states precisely this distinction.

## 5. Retained limitation

H22 estimates the full original-row receiving conjugate. Subtracting
the causal copy does not turn its copy-height contribution into a
favorable drift. The displayed H23 contains both the actual convexity
debit and the actual physical/height cross. HCA pays that cross only
under its proved dissipation and age/anchor ledger; its total small
reserve is not a weighted estimate on an arbitrary terminal diagonal.
No part of this audit removes that obligation or changes the true
receivers, native labels, original row, or limiting order.

