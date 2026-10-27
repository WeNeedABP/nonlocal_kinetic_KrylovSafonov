# Reconstruction of the Gaussian-fibre Shannon budget

Date: 2026-10-27. Reviewer: `/root/viscosity_approximation`.
Candidate: `gaussian_velocity_fibre_shannon_budget_20261027a.md`,
frozen Git blob `adc9aa6e42de48eff6a63cef9d885d074b34a745`.
Verdict: **NO_GAP_FOUND in GFS1--GFS6** within the stated frozen,
one-dimensional Gaussian-fibre experiment.

The source was read completely. The reviewer authored BSD and APB,
which supply the motivating divergence example and the critical stable
ratio identity; the new Gaussian-fibre construction, two clock moments,
and full integration are due to `/root/near_local_audit`. This review
reconstructs those calculations, rather than importing their conclusion.
It is written mathematical scrutiny, not formal verification.

## GFA1. Posterior and state-dependent-current comparison

The label-conditional observation covariance is exactly

    [[2b M_2,h, -2b M_1,h],
     [-2b M_1,h, tau+2b M_0,h]].

Its scalar sufficient statistic is `S=O_x+mu_h O_v`, with
`mu_h=2b M_1,h/(tau+2b M_0,h)`. The residual variance is the displayed
Schur complement `Btilde_h`. For fair means `+d` and `-d`, the logit is
`2d S/Btilde_h`. Consequently its positive-label law is
`D_h+sqrt(2D_h)Z`, and a vertical jump changes it by `b_h j`, with
the exact factors two in GFS2.1.

Conditional on the true label, initial velocity, and copied observation,
the current Gaussian mark is centered and symmetric. Oddness and the
conditional independence stated in GFS1 are sufficient even when the
map depends arbitrarily on the hidden velocity. The two logarithmic
scores are concave. Thus each current is nonpositive by conditional
Jensen.

Their centered concavity gap increases with the magnitude of its jump
argument: its derivative for positive argument is the difference of
the concave score's derivative at the two endpoints, with the stated
nonnegative sign. Hence the pointwise bound `|T(B_q)|<=L|B_q|` gives
the upper comparison in GFS2.2 before averaging the hidden velocity.
There is no invalid replacement of a correlated mark by an independent
one in an equality.

## GFA2. The full-q curvature calculation and order boundary

Both scores have second derivative `-q_0(l)`, where
`q_0(l)=exp(l)/(1+exp(l))^2` integrates to one and has exponential tails.
Writing the centered gap as its triangular integral against `q_0`,
then integrating the jump variable, yields the kernel
`|y|^(1-sigma)` with a finite positive coefficient precisely for
`1<sigma<2`. The integral at large jump size requires `sigma>1`;
the local power at `y=0` requires `sigma<2`.

Convolving this power with `q_0` gives two-sided bounds by
`(1+|l|)^(1-sigma)`. Under `l=D+sqrt(2D)Z`, the event
`|l-D|<=D/2` gives the desired power for `D>=1`; its complement has
exponentially small probability, while the curvature profile is bounded.
For `D<=1` the global bound suffices. This verifies GFS3.4 with the
specified stable subordination normalization, up to its harmless positive
structural constant.

For `sigma<=1`, the score's linear wrong-side tail yields a loss
comparable to `|b_h|sqrt(q)` at large q. Its integral against
`q^(-1-sigma/2)dq` diverges. A uniform lower radial bound on the marks
preserves this lower comparison by monotonicity of the concavity gap.
The claimed finite-order range is therefore correct; the Gaussian
initial fibre removes the small-horizon obstruction only above order one.

## GFA3. Both copied-clock moments avoid the critical positive moment

First, Cauchy--Schwarz gives

    (M_1/M_2)^sigma <= (M_0/M_2)^(sigma/2).

For `a=sigma/2`, the critical stable-ratio formula uses
`G(r)=integral_0^1 (u^2+r)^a du`. At small r,

    G'(r) <= a integral_0^1 u^(2a-2)du < infinity,

because `a>1/2`. Hence the logarithm in GFS4.2 is `O(r)` at zero.
It is `O(1+log r)` at infinity. Both integrals with weight `r^(-1-a)`
are finite. The formula's prefactor is consistent, for example, with
the constant numerator/denominator-weight case, where the ratio is one.

For the second moment, condition on the ranked positive clock jump
sizes. Their normalized weights sum to one, and their time marks remain
independent uniforms. With `T=M_0`, the exact ratio is

    T^(sigma-1) (sum w_k U_k)^sigma/(sum w_k U_k^2).

Cauchy--Schwarz bounds it by
`T^(sigma-1)(sum w_k U_k^2)^(a-1)`. The negative power is convex,
so Jensen has the direction used in the source. Conditional expectation
is at most

    T^(sigma-1) integral_0^1 u^(-2(1-a))du
      =T^(sigma-1)/(sigma-1).

Countable-weight Jensen follows by the usual truncation or directly
for a probability measure on the marks. Finally
`sigma-1<a` for every `sigma<2`, so this uses a strictly subcritical
positive stable moment. Neither moment estimate presumes independence
of normalized stable weights and their total mass.

## GFA4. Exact horizon algebra and final scale

Put `r=2b h^(2/sigma)` and `A=tau M_2+r Delta`. Direct substitution
of the three copied scalings gives

    b_h=2d M_1/(h A),
    D_h=2d^2(tau+rM_0)/(r h^2 A).

Therefore the first clock moment gives the global bound
`C d^sigma tau^(-sigma)h^(-sigma)`. Independently,

    |b_h|^sigma D_h^(1-sigma)
      =2 d^(2-sigma)h^(sigma-2) M_1^sigma/A
         *[r/(tau+rM_0)]^(sigma-1).

Using `A>=tau M_2` and `r/(tau+rM_0)<=r/tau` gives the second global
bound `C d^(2-sigma)tau^(-sigma)h^(sigma-2/sigma)` after the second
clock moment. The power is integrable at zero exactly when sigma is
greater than one. The first bound is integrable at infinity in the
same range.

The crossover `h_d=d^(sigma/(1+sigma))` makes both horizon integrals
equal in scaling to

    tau^(-sigma) d^(2sigma/(1+sigma)).

All copied-current losses are nonnegative after the concavity step,
so Tonelli justifies the order of the q, horizon, amplitude, and copied
clock integrals. Only the compact positive amplitude interval contributes
to constants. This proves the complete absolute budget, not merely a
truncated-clock estimate.

## GFA5. Scope retained

The accepted result is a finite, favorable full Shannon budget for a
specified frozen two-spatial-atom prior with a common Gaussian velocity
fibre when `1<sigma<2`. The later laws of an adaptive actual process
need not remain a two-Gaussian mixture, and their posterior logit need
not stay affine. This review supplies no actual-time entropy closure,
no projected-overlap lower bound, and no resolution of the full target.
