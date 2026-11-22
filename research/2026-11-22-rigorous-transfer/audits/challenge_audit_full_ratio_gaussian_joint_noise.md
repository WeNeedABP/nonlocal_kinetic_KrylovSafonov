# Audit of the full-ratio Gaussian joint-noise reserve

Date: 22 November 2026. Reviewer: `/root/proof_challenge`.

Exact source: `../notes/communication_full_ratio_gaussian_joint_noise_reserve.md`,
Git blob **851bbb3827e9411722e79f041f657aa4c3be28f2** (JNR35).
Verdict: **NO_GAP_FOUND in the stated pointwise-source, full-mark scope**.
The reviewer contributed the fixed-sum concavity observation and authored
the cited SCW scalar estimate; this review independently reconstructs the
additional radial absorption and joint-noise transfer, rather than claiming
independent origin of every ingredient.

## 1. Exact conditional law and scalar comparison

The Gaussian ratio identity has the correct sign and factor:
`K(y-z-Lw)/K(y-z)=exp(w.B_z-b_w/2)`. Thus the two true ratios are
`exp(-b_w/2) E exp(+-w.B_z)`. For `S=E exp(xi)`, `U=E exp(-xi)`,
Cauchy--Schwarz gives `SU>=1`. At their fixed sum `2 cosh Z`, the
admissible interval for S is `[exp(-Z),exp(Z)]`. The sum of the two
concave scalar functions is minimized at an endpoint. This proves J5
without replacing the conditional distribution by its mean.

The logarithmic Lipschitz bound M costs `M b_w` for the pair, because
each logarithm decreases by `b_w/2`. The outside factor `q u^k phi/2`
is retained throughout. The original nonnegative paired-curvature
reserve can indeed be omitted for this lower estimate.

## 2. Radial bad-window absorption

For A>=1, the second derivative of `cosh(A arcosh t)` on t>1 has
the sign of `A tanh x-tanh(Ax)`, x=arcosh t. Concavity of tanh and
tanh(0)=0 give the required nonnegative sign. Jensen therefore gives
`Z(Ar)>=A Z(r)` for the same conditional distribution.

On `Z(r)<=d_0<=1`, this implies
`min(Z(r/d_0)^2,1)>=Z(r)^2/d_0^2`. The substitution r=d_0 s gives
the factor `d_0^(2-sigma)` in J8. The additional interval beyond R
has integral at most `R^(-sigma)/sigma`; no unproved upper comparison
between an exponential moment and a second moment enters this step.

Before the external factor 1/2, the positive coefficient is a/24.
The bad window costs at most `2b(48h)^(2-sigma)` times that same
radial positive integral, plus the stated outer-rate debit. J9 leaves
at least a/48 before the external factor. The leverage integral on
`|w|<=1/kappa` is bounded by a structural multiple of kappa^sigma.
In the near-saturation range, `k(M-1)<=2h`; hence the complete outer
negative part is bounded uniformly in k by J10 and the full stable
tail rate. No outer receivers are deleted.

## 3. Joint fractional moment and constants

If Z<=1, then
`r^2 E xi^2/2 <= cosh Z-1 <= Z^2`. Consequently
`(1/2) E min(r^2 xi^2,1)<=Z^2`. If Z>=1, that same right-hand
expectation is at most 1/2. This proves J11, including conditional
laws with rare large values. Polar integration of
`min((w.B)^2,1)` gives exactly
`[1/(2-sigma)+1/sigma] int_S |omega_1|^sigma d omega |B|^sigma`.
Restricting to the ball of radius 1/kappa loses at most its outer
stable mass, independently of B. Tonelli is legal for these
nonnegative terms. These observations reconstruct J13 with positive
structural constants after the outside 1/2.

The affine calibration J14 follows by integration by parts and the
positive Laplace integral over a in `[1/(k-1),1]`. In particular the
formula and its sigma=1 limit have the displayed sign, no missing
factor 2, and the stated large-k behavior.

## 4. Scope retained

The conclusion is valid only at sources satisfying
`(k-1)log(1/u)<=h_*`. The theorem retains the full source-to-receiver
conditional noise; it remains informative when the mean source
score vanishes. It does not pay the complementary sources, promote
a sigma moment to quadratic Gaussian-copy control, or supply a
uniform fine-face/clock comparison. The full target remains open.
The finite-stage ordinary full-tail interpretation and the common
annular lower-bound alternative in the source are sufficient for
the stated scalar current; no independent divergent gain/loss
terms are assigned a meaning.
