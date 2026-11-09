# Independent audit of Gamma scale compensation and its quadratic clock

Date: 2026-11-09 UTC. Reviewer: `/root/cohort_decoder`.
Candidate: `notes/gamma_scale_compensation_and_quadratic_clock.md`.
Frozen candidate blob: `3b2c90e5e1776f86cadb201ab2497de05e02608d`.
Verdict: **NO_GAP_FOUND in the stated auxiliary scope.**

I reconstructed the Fourier identity, the actual source capacity, the
directed source/scale signs, the terminal likelihood condition, and the
explicit example. I did not treat the obstruction to one bare upper
bound as a lower bound on an actual current or as a resolution of the
original mathematical target.

## 1. The two kernels and the derivative are correctly distinguished

Writing `z=|xi|^sigma` and `s=H^sigma`, the Gamma mixture has transform
`(1+s z)^(-a)`, while the source resolvent has transform `(1+s z)^(-1)`.
Direct differentiation gives

    partial_r (1+s z)^(-a)
       =a (s'/s)[(1+s z)^(-1)-1](1+s z)^(-a).

Since `s'/s=sigma H'/H`, this is exactly GSC3 with the stated positive
coefficient c_H. The source is the UNIT-shape resolvent R_H, rather
than the shape-a smoothing kernel. Nondecreasing H makes c_H
nonnegative, as required for an actual added source.

Possible central singularities of the probability densities do not
affect this finite-measure distributional identity. The note does not
claim that every shape a has the relative derivative estimates of a
smooth born kernel. Its final reference to a bound of the form
`C/(H^sigma+r)` is a conditional scope statement, not an unproved
all-a score theorem.

## 2. The stable capacity restriction is both sufficient and necessary

The upper stable-density estimate integrated against exp(-u) gives
`R_H<=C H^sigma nu`, so the channel with rate
`kappa_H=c_* H^(-sigma)` is actually dominated by the original lower
row when c_* is sufficiently small. The normalization is exact:
R_H has total mass one.

For the necessary restriction, on the annulus `H<=|w|<=2H`, restricting
the mixture parameter to u in [1,2] gives `R_H>=c H^(-d)`. An added
row `c_H R_H<=C_0 nu` therefore forces `c_H H^sigma<=C_1`.
The identity

    (H^sigma)'=c_H H^sigma/a

and the zero-width endpoint then give GSC7. This argument does not
depend on how the source was thinned or on the particular sufficient
choice of c_*.

The additional requirement `g=c_H/kappa_H<=1` is kept explicitly. Finite
quadratic clock alone is not asserted to imply this pointwise row
bound. Under that requirement the actual added density is at most
`lambda_* nu/2`, so the MAS/MQC strict TSC margin argument applies.

## 3. The cancellation has the right law and directed sign

The multiplicative whole-past likelihood gives the weighted-prior
source `c_H(r)(rho*R_H-rho)`. It is not the additive-CAP source from
the unweighted ordinary prior. Convolving this source with the
shape-a Gamma kernel gives its first contribution in GSC10.

In `D=partial_t-partial_r`, the width in the observation contributes
`-rho*partial_r Gamma`. Substitution of GSC3 cancels the two terms
separately for each tag. This takes place before applying a nonlinear
information functional, so it does not omit a posterior refit term.
The earlier protocol has no extra D-selection source because D keeps
L=t+r fixed, exactly as in MAS/MQC.

The full original row and the transport commutator do not participate
in this cancellation. The note correctly retains them and does not
postulate a finite first moment of a stable Gamma velocity kernel at
sigma<=1. The source/scale cancellation on smooth compact tests is
valid without such a moment. A global spatial-current interpretation
still needs its own justified cutoff or moment argument.

## 4. The quadratic clock is exactly the asserted Sobolev seminorm

From the deterministic source rate and tilt,

    int g^2 kappa_H
       =(a sigma)^2/c_* int H'^2 H^(sigma-2).

For `y=H^(sigma/2)`, the square of its derivative is
`(sigma^2/4)H'^2 H^(sigma-2)`, proving the constant `4a^2/c_*`
in GSC11. If this integral is finite, local absolute continuity and
the given zero endpoint extend y to an H1 function with y(0)=0.
Hence

    y(r)^2<=r int_0^r |y'|^2=o(r).

The small-o follows from absolute continuity of the integral of
`|y'|^2`; no pointwise differentiability at zero is being assumed.
This is strictly stronger than the capacity bound GSC7.

With g<=1 the compensated logarithm has an L2-convergent martingale
part and an absolutely summable correction
`sum(log(1+g)-g)`. This gives the strictly positive terminal
likelihood, while its second moment is bounded by exp(V). The linear
clock can diverge and no deterministic terminal floor follows. These
are the same hypotheses used by the actual MQC construction, not a
formal separation of an infinite compensator and product.

## 5. The example and final exclusion are correctly scoped

For `H^sigma=r/ell^b`, `ell=log(e/r)`, I obtain

    c_H=(a/r)(1+b/ell),
    kappa_H=c_* ell^b/r,
    g=(a/c_*)ell^(-b)(1+b/ell),
    |y'|^2=(1/(4r ell^b))(1+b/ell)^2.

Thus g<=1 on a sufficiently small initial interval and the quadratic
clock is finite exactly for b>1. Extending H constantly creates no
jump of the observation kernel; the derivative may have a step but
has no atomic part. The actual source turns off beyond that interval.

Finally, `H^sigma=o(r)` makes `H^sigma+r` asymptotic to r, so the
displayed BARE comparison bound remains nonintegrable. This is not a
claim that the actual signed current diverges, nor a restriction on
all conceivable observation families. No zero-copy pressure, omitted
physical face, or birth-to-descendant score transfer is inferred.

The original target and the signed transport payment remain open.
