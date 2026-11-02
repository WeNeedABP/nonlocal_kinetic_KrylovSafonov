# Independent audit of the rational Markov scale and Student-five potential

Date: 2026-11-02. Auditor: `/root/direct_route/audit_ock`.
Verdict: PASS for the stated auxiliary identities and scopes.

Frozen candidates:

- `direct_rational_markov_scale_channel.md` (RMC), blob
  `428e6dd783a218d7566c4bfd18fe581536930ba5`.
- `direct_student_five_stein_potential.md` (SFP), blob
  `66e4c21e1114f9b882f4b1f5b4b826a47ab939b1`.

The earlier RMC blob `daba44b9edad6184751c8f213323cfeba143b72e`
called the displayed ordinary-KL formula regularized. The current
candidate corrects this terminology and explicitly gives the distinct
`grad log(1+r)` formula for the FCC regularized perspective. This was
the only correction found; the Markov sign was valid in both versions.

## RSA1. Positive Levy measure, normalization, and covariance

Write `r=|w|` and `alpha=(d+1)/2`. RMC's density is exactly

    nu_R(w)=c_d R r^(-d-1)
        integral_0^infinity a exp(-a)
                  [1-(1+(Ra/r)^2)^(-alpha)]da.

This formula proves positivity and the global bound
`nu_R<=C_d R r^(-d-1) min(1,R^2/r^2)` by using the first and third
exponential moments of a. It is an admissible Levy measure, with a
finite second moment: the radial second-moment integrands are bounded
at zero and decay as `r^(-2)` at infinity.

The Cauchy Levy constant is the same c_d as the Cauchy density:
`integral(1-cos(eta.w))c_d |w|^(-d-1)dw=|eta|`.
The resolvent J_R is a probability with transform `(1+R|eta|)^(-1)`.
Subtracting their finite characteristic exponents therefore gives

    Psi_R=R|eta|-1+(1+R|eta|)^(-1)
         =R^2|eta|^2/(1+R|eta|).

The second derivative at zero is `2R^2 I`; finite second moment
licenses the differentiation, so the covariance rate is exactly the
one stated in RMC3. The generator symbol is `-Psi_R`.

## RSA2. Scale flow, channel inclusion, and entropy sign

Direct logarithmic differentiation gives

    partial_(log R) log[(1+R|eta|)exp(-R|eta|)] = -Psi_R.

Integrating the nonnegative Levy measure `nu_a da/a` between two
positive scales gives the asserted probability convolution. Its
second moment is integrable down to a=0, and the integrated exponent
is `R|eta|-log(1+R|eta|)`. Hence starting at scale zero indeed recovers
the same p3_R, rather than an unrelated kernel.

The Fourier transform of the noise flux is
`-i R^2 eta exp(-R|eta|) muhat`; thus

    Z=-R^2 grad(J_R*f),   -div Z=L_R f.

For ordinary KL the entropy derivative along this common Markov
channel is `integral (Z_n-r Z_m).grad log r`, and its negative is
nonnegative. For `psi(r)=(1+r)log(1+r)-r`, the identical calculation
has `grad log(1+r)`. Positive regularization handles zero ratios.
These are vertical gradients. Replacing them by spatial gradients
does not preserve the sign.

The comparison with a sigma-stable floor is exact for `1<=sigma<2`:
the dimensionless ratios are `(r/R)^(sigma-1)` below R and
`(r/R)^(sigma-3)` above R. Both are at most one. The resulting
constant channel can be marked from actual jumps with independent
fresh thinning; leaving a strict part of the lower floor costs only
a smaller constant. For sigma<1 the small-mark comparison fails.
After GMS removes large physical marks, only the admitted restriction
of the channel is actual. The candidate states both limitations.

## RSA3. Student-five constants and the all-prior bound

Differentiate the explicit p3 density. In
`p3-(R/3)partial_R p3`, its first two terms cancel and leave

    p5=((d+3)(d+1)/3)c_d R^5/(R^2+|u|^2)^((d+5)/2).

Its transform is `(1+R|eta|+R^2|eta|^2/3)exp(-R|eta|)` and its
covariance is `R^2 I/3`. The scalar kernel
`tau=(R^2+|u|^2)/(d+3)` gives

    Q=tau p5=(R^2/3)p3,  grad Q=-u p5,
    tau^2 p5=R^4 (d+1)/(3(d+3)) C_R.

All constants and powers check. The fourth moment is finite because
the radial fourth-moment tail is of order `r^(-2)`.

The multiplier
`(1+R|eta|+R^2|eta|^2/3)^(-1)` is a probability resolvent: its
exponential-mixture representation uses the independent sum of a
Cauchy process with exponent `R|eta|` and a Gaussian process with
exponent `R^2|eta|^2/3`. Thus `C_R=p5_R*J` exactly.

For any finite prior, posterior Cauchy--Schwarz gives `q^2/f<=C R^4 g`.
For gamma>1, Holder and the probability contraction give
`integral f^(gamma-1)g<=||f||_gamma^(gamma-1)||g||_gamma<=H_gamma`.
For gamma=1 this is simply equality of masses. The all-gamma bound,
the factor d for the Frobenius norm of qI, and the lower ratio
`q/f>=R^2/(d+3)` follow as stated. Extra variables require an actual
density, or an expressly chosen common dominating measure; the bound
does not manufacture spatial absolute continuity.

## RSA4. Physical placement and the retained obstruction

Current vertical observation satisfies

    (partial_t+v.grad_x)f = C_f+S_f+div_x Z
                         = C_f+S_f-sum_i partial_(x_i v_i)q.

The sign and cross-block factor `-q I/2` are correct. A symmetric
matrix with zero x-x block and this nonzero cross block is indefinite,
irrespective of the positivity of a separate v-v block. Neither the
positive potential nor its auxiliary heat dissipation repairs that
missing physical sign.

The fixed Student-five observation has bounded relative derivatives
and polynomial shift moderation. These pay actual bounded-mark or
bounded-Gaussian-clock collision/source terms under the stated
reductions. They do not pay uncut stable polynomial moments. A
separate exact audit of this distinction is supplied in
`direct_fixed_student_collision_numerator.md`.
