# Independent audit of backward covariance entrance and compression

Date: 2026-11-09 UTC. Auditor: `/root/native_regularization`.
Source: `../notes/backward_covariance_characteristics_and_compression_gate.md`,
blob `54e6e916730c53234399510dbb87abc5d0e472d7` (BCA).
Verdict: **NO_GAP_FOUND in the conditional characteristic and frozen
pointwise diagnostic scope**.

I authored the complementary CTJ covariance equation. Its use is
disclosed here; the characteristic, Jacobian, and Gaussian diagnostic
below were reconstructed from BCA's formulas rather than accepted from
that shared provenance.

## 1. Entrance and conservation signs

Variation of constants for
`Theta'=-BTheta-Theta B^T+(1/2)iota_v A iota_v^T`
gives BCA3 with the written signs. Bounding A between fixed positive
matrices gives the exact kinetic Gramian bounds in BCA4. The lower
Gramian is positive definite at every positive age, so a backward
curve can enter the cone even though the pure-v face has zero
first-order normal flux. The positive-floor approximation requires
the stated interior regularity in covariance (measurable time and
the corresponding Caratheodory passage suffice); it does not assert
uniqueness of an unspecified rank-face extension.

For scalar constant `A=2k`, direct multiplication gives

    det Theta=C k s^3/3+k^2s^4/12,
    (Theta^(-1))_vv~3/(k s).

The flow divergence is `(1/2)Div_(Theta_vv) A`, because the transport
matrix field F has zero divergence on the symmetric covariance space.
Substituting the PDE along backward physical time gives
`E'=-S-(E/2)Div A`. Liouville's identity therefore transports E TIMES
the flow Jacobian, with derivative `-S J`. Bounded A supplies the
Gramian enclosure, not a lower bound on that Jacobian. The material
domain and pointwise-in-terminal-time caveats in the source are valid.

## 2. Scalar Gaussian compression diagnostic

The Gaussian convolution formula in BCA14 follows by completing the
square. Expanding the latent product first yields the exact constant,
first harmonic, and second harmonic coefficients

    m-a epsilon/2,   m epsilon-a,   -a epsilon/2.

At `c=k^(-2)`, its first harmonic damping tends to e^(-1). The leading
second velocity derivative of N is `+a k^2 d_1 cos(theta)`.
Multiplication by the linear term
`(p-1)epsilon d_1 cos(theta)` in `P^(p-1)` therefore produces

    -(1/2)p(1-p)a epsilon e^(-2)k^2

after Gaussian averaging. All other high-frequency terms are either
quadratic in epsilon or exponentially small after averaging; envelope
derivatives have the stated O(k)+O(1) upper bound. The normalizing
factor and the E denominator do not change the leading coefficient.

When the two color scores agree, substitution into SLP's third form
gives exactly
`p(1-p)(2-p) int P^p (N/P)|partial_v log P|^2` times the fixed
tag prefactor. The heat derivative of E is nonnegative and has the
same `C(1+epsilon^2 k^2)` scale bound. Since L=A E,

    S+(E/2)partial_c A=J_phys-(A/2)partial_c E

has the stated large negative sign for one fixed sufficiently small
epsilon and large k. Thus the positive third form cannot supply the
claimed pointwise compression payment by itself.

## 3. Embedding near the pure-vertical entrance

For BCA5 with C=k=1,
`xi_s=s^(-1/2)(-b_s/a_s,1)` satisfies

    Theta_s xi_s=(0,s^(1/2)/3+O(s^(3/2))),
    xi_s^T Theta_s xi_s=1/3+O(s).

Using `I-(I+Theta)^(-1)=Theta(I+Theta)^(-1)`, the observed vertical
frequency is `s^(-1/2)+O(s^(1/2))`. Completing the multidimensional
Gaussian square gives damping tending to e^(-1/3). The oscillatory
Gaussian average therefore supplies the coefficient e^(-2/3) and the
negative order `epsilon/s` action in BCA18. The latent frequency is
held fixed while taking the vv covariance derivative, as explicitly
required in the source. Differentiating its separately chosen value
xi_s with respect to s would be a different calculation.

The full observed Gaussian covariance `I+Theta_s` remains uniformly
positive, so its envelope derivatives have bounded moment integrals;
the only divergent factors used in BCA18 are the displayed vertical
oscillation frequency. This checks the claimed error and Fisher
scales without a hidden inverse-Theta estimate.

## 4. Scope

The backward cone entrance is a valid conditional geometric mechanism.
The diagnostic excludes the specified POINTWISE compression estimate
from bounded labels and the nonnegative SLP remainder. It does not
show bad compression along an entire actual native characteristic,
construct an unbounded integrated Jacobian loss, or meet a shrinking
native risk premise. A signed temporal estimate or an independently
controlled material measure remains outside this obstruction.

