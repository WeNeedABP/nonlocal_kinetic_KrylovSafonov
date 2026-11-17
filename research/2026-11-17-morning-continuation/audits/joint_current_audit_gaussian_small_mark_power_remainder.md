# Independent audit of Gaussian small-mark powers and the moving-matrix test

Date: 2026-11-17 UTC. Reviewer: `/root/joint_current`.
Candidate: GSP27 version 1,
`notes/alternative_gaussian_small_mark_power_remainder_and_scale_potential.md`.
Frozen Git blob: `b9d3eedd8703be1924558414cca6cd0a571dff5f`.

Verdict: **NO_GAP_FOUND at the explicitly stated auxiliary scope.**
The same-prior p-1 estimate, full-row clock, weighted kinetic covariance,
and static finite-prior obstruction are correct. None is an unrestricted
occupation/Holder theorem, and the candidate retains both the changing
cutoff matrix and the focal-prior derivative as unpaid terms.

## 1. Gaussian remainder and the p-1 gain

I read the complete frozen candidate and recomputed every displayed
normalization. For a directional increment u, the fourth-order centered
Taylor remainder has coefficient 1/6 times the integral of (1-t)^3
and the two fourth derivatives. The paired generator adds its separate
factor 1/2. Writing each fourth derivative as the divergence of
`u D_u^3 p_C` gives the claimed vector G. Multiplication by C^(-1/2)
adds the fourth normalized increment factor, so the radial mark
integral is precisely bounded by
`C delta^(4-sigma)R^(-sigma)` under `B^T C^(-1)B<=R^(-2)Id`.
The use of a wider covariance cC, c>1, correctly pays translated
Gaussian polynomials; no false same-covariance pointwise ratio is used.

Direct calculation gives

    p_(cC)^2/p_C=[c(2-c)]^(-N/2) p_((c/(2-c))C),
                                                      1<c<2.

Cauchy--Schwarz against one and the same positive prior therefore gives
the quotient inequality in GSP7. Holder followed by the probability
convolution contraction gives its integrated H_p bound, including p=1
by mass conservation. It would not be legitimate with different latent
numerator and denominator priors; that is not what the candidate does.

The posterior Hessian identity is valid for an arbitrary finite prior:
all conditional polynomial moments are finite under the Gaussian
weight at a fixed output. It gives `D^2 log f>=-C^(-1)`. Integrating
`div(f^p C grad log f)` then yields the exact constant N/p in GSP8.
One convenient preliminary integrability check is

    int f |C^(1/2)grad log f|^2 <=N mu(R^N),

by the Gaussian posterior score and Jensen. Since f is bounded, this
already makes the corresponding f^p Fisher integral finite for p>=1.
The compact-cutoff error consequently vanishes. The candidate's stated
cutoff justification can therefore be implemented without a latent
second-moment assumption.

The final integration by parts pairs
`f^(p/2) C^(1/2)grad log f` with `f^(p/2-1)f_c`; its two squared
integrals are exactly GSP8 and GSP7. This reconstructs GSP9--10,
including the factor p-1 and the uniformity for 1<p<=2.

## 2. Complete mark regions and kinetic covariance

For one fixed original-even mark pair, integration by translation gives
the exact signed product in GSP11. In the ordering a=f(y+u)>=b=f(y),
a positive contribution requires a negative increment of g_w. Its
magnitude is bounded by `Lambda b-lambda a`. Concavity of the power
with exponent p-1 gives

    (a^(p-1)-b^(p-1))(Lambda b-lambda a)
       <=(p-1)b^p z[(Lambda-lambda)-lambda z],
    z=(a-b)/b.

The quadratic maximum is `(Lambda-lambda)^2/(4lambda)`. The opposite
ordering is identical after translation. This proves GSP12 without
receiving symmetry. Integrating every mark outside R keeps the full
tail. On the remaining region the second-order divergence version of
the same Gaussian argument has normalized increment squared; its mark
integral is again of size R^(-sigma). Thus GSP13 retains the whole row.

I independently integrated the weighted kinetic covariance after the
shear at s. Its scalar matrix is

    r^(a+1)/(a+1)
       [[2r^2/((a+2)(a+3)), -r/(a+2)],
        [-r/(a+2), 1]].

The inverse lower-right entry is `2(a+2)r^(-a-1)`, and a+1=2/sigma.
The instantaneous derivative is exactly the rank-d matrix stated in
GSP15. At a physical cutoff delta r^(1/sigma), covariance theta C
introduces theta^(-2) into the fourth-order remainder. The candidate
retains this factor: theta comparable to delta^(2-sigma) gives the
coefficient delta^sigma/r. The positivity requirement on the small
diffusion gap is also kept. No full-rank derivative of an incorrectly
rescaled ordinary Brownian covariance has been dropped.

## 3. The static shell example and finite Euclidean prior

The bands W_j are disjoint for L>=4. For
`R_j<=R<=(1+eta)R_j`, eta<1/2, the cutoff includes every band l>=j
and none with l<j. The normalized integral in one velocity dimension
therefore has exactly the coefficient c_delta in GSP19. Its series is
uniformly bounded by geometric summation.

For a uniform torus prior, convolution multiplies the k_l velocity
mode by `exp[-theta k_l^2 R^2/(2(a+1))]`. Squaring and using Fourier
orthogonality gives the factor 1/2 and exponent in GSP20. The l=j term
has a fixed positive lower bound throughout each displayed R interval.
Their logarithmic lengths are fixed and they are disjoint. Hence the
sum in GSP21 diverges while the absolute density power stays one.

The Euclidean localization is handled with the correct sign. It does
not restrict a possibly signed pointwise difference of potentials.
At fixed B_R, direct Gaussian heat differentiation gives

    -partial_theta int f^p b^2
      =int f^p[|grad b|_C^2
          +2(p-1)b grad b.C grad log f
          +p(p-1)b^2|grad log f|_C^2/2]
      >=(2-p)/p int f^p|grad b|_C^2.

Completing the square gives exactly the coefficient (2-p)/p. In the
smaller constant-density box the periodic leading velocity derivative
has L2 size at least c/R. The velocity Schur complement of C is
`R^2/[2(a+2)]`, which lower-bounds the C-gradient energy even if the
actual Euclidean y derivative is nonzero. Gaussian tails outside the
larger box give exponentially small density and differentiated
coefficient errors, uniformly in each scale interval. After integration
in theta this again gives a fixed positive contribution per shell.
The compact prior's absolute powers remain uniformly bounded by Lp
contraction. Thus the claimed static obstruction applies to an actual
finite Euclidean prior as stated.

It does not produce a stationary law for that row or an adverse
physical trajectory. The candidate makes neither assertion. It refutes
the particular proposed static one-edge bound with a scale-varying
coefficient; no conclusion about the external local theorem is needed
for this audit.

## 4. Focal projection and remaining scope

Projecting by `(y,v)->P(y+Tv)` maps L_u to `(T-u)P`. Its covariance is
therefore exactly `r^(a+3)/(a+3)Id_m`. Holding physical s fixed while
varying T changes the latent variable to `PX_s+rPV_s`. Its derivative
includes the displayed ordinary velocity numerator, in addition to the
Gaussian covariance and moving-shell derivatives. The candidate keeps
all three. Fixed-prior covariance monotonicity cannot pay that extra
focal transport term.

The useful positive lemma is the same-prior signed power remainder.
The full clock has not been telescoped, and the static test explains
why the proposed matrix-only telescope is invalid. A native spatial
proof still needs the physical coefficient, tail, and focal-prior
currents together. The frozen note accurately states that boundary.
