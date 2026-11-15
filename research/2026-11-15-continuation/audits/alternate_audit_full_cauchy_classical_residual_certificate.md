# Independent audit of the full Cauchy residual certificate

Date: 2026-11-15 UTC. Reviewer: `/root/independent_route`.

## Exact versions and verdict

Candidate FRC v1:
`../notes/lag_full_cauchy_band_symbols_and_explicit_classical_residual_certificates.md`,
Git blob `6508ef887a26c8968c6ba816abef4df6be1ad61a`.
Certifier:
`../code/lag_full_cauchy_fourier_residual_certificate.py`,
Git blob `f82b53607d2d8549cc31904563852b8c3db4ddef`.

**Verdict: CHECKED / NO_GAP_FOUND in the full analytical statement,
the implemented exact interval bounds, and the two material calibration
certificates.** This verifies the residual of the explicitly supplied
finite functions. It does not certify convergence of the kinetic grid
experiment, a uniform-in-complexity Holder theorem, or a countersequence.

The reviewer read the entire note and code. The review is a separate
reconstruction; the parent had supplied the proposed full-band identity
to the author, but the reviewer did not implement this certifier. HHC's
scope had been discussed jointly and was reopened separately in full,
together with its complete-closure audit, for the concurrent HSC review.

## Analytical reconstruction

The sum over all physical translates gives
J_R(w)=pi^2 csc^2(pi w/(2R))/(4R^2). Its complex-variable proof has a
bounded entire periodic difference after removal of the common poles;
both terms tend to zero up and down a vertical fundamental strip.
There is no omitted tail or point-mass correction. After even pairing,
the change theta=pi w/R gives precisely

    S_b(m)=-(1/R) integral_band
                    sin^2(m theta/2)/sin^2(theta/2) dtheta.

The finite squared-geometric-series expansion yields FRC4, with the
factor 1/R and normalization 1/pi as stated. Summing over theta in
[0,pi] gives -pi |m|/R. The zero mode vanishes. Multiplication by q_b
occurs AFTER application of this band multiplier to f; the ordinary
frequency convolution in the implementation has this sender order.

For the positive cardinal Fejer formula, summing the shifted kernels
annihilates every nonconstant frequency because |k|<n. Hence sum W_j=1,
while evaluating at the interpolation nodes gives exactly the Kronecker
delta. Positivity follows from the square representation. The stated
DFT coefficient normalization and both triangular frequency weights
are correct; negative indices use the same residue class but remain
distinct physical frequencies. Tensoring with Bernstein weights
preserves the entire coefficient box, not merely sampled positivity.
The displayed derivative, product and degree-elevation coefficients
are the standard finite polynomial identities and are used without
aliasing in the code.

FRC11 is a power-series truncation of arcsin. Since R>2, the argument
pi v/R stays in (-pi/2,pi/2) for every actual equation velocity |v|<=1.
The coefficients beta_n are positive and decreasing. Bounding the
remaining powers geometrically proves FRC12. Expansion of sin^(2n+1)
has exactly the stated imaginary Fourier coefficient, including its
sign. Thus the final added error is epsilon_J times the x-derivative
norm; physical v transport has not been replaced by a periodic drift.

The coefficient norm, the localized grid plus derivative remainder,
and the pointwise oscillation bound are all one-sided in the needed
directions. The residual grid covers a whole spatial period and the
actual interval [-1,1] in v. No temporal grid is used: taking the
maximum over every Bernstein coefficient controls all t in [0,1].
The exact residual defines a bounded measurable source for a globally
bounded, smooth classical f with every receiving velocity retained.
Consequently FRC15 follows from the target seminorm, and FRC16 retains
the necessary fixed structural tuple and every-positive-exponent scope.

## Arithmetic and reproducibility

Integer endpoint addition/multiplication/division round outward.
For division, extrema of a rational rectangle with a denominator of
one sign occur at its corners. The complex norm bound uses an integer
square-root ceiling at the correct dyadic scale. Machin's formula is
enclosed by exact rational alternating arctangent remainders. Rational
argument reduction for sin(pi r) is exact; the interval Taylor sum
and symmetric next-term remainder enclose the true first-quadrant
sine. The interval band symbol may be intersected with (-infinity,0]
because its independently proved integral is nonpositive. All products,
frequency sums and Bernstein transformations retain their finite
supports without modular wrapping.

The input parser preserves decimal values as exact rationals and
checks conjugate symmetry of direct Fourier input. Bounds for positive
nodal input use the underlying exact positive interpolant. Printed
decimals round in the asserted direction; integer endpoints are the
authoritative certificate data. The Euclidean distance is rounded
upward and the oscillation downward, in the correct direction for
a target lower test.

I reran the self-test and independently recomputed both saved profile
certificates; every recomputed field agrees exactly with the supplied
certificate. I also checked signed rational arithmetic on an explicit
family of positive/negative non-dyadic inputs and denominators, using
exact Fraction comparisons against each enclosure. No floating-point
estimate was used to establish these arithmetic checks.

Material source/input/certificate bindings checked:

- Self-test result: `2dc7be6bceb27523c1e366387e0936b799fa53e0`.
- Eigenmode input/certificate:
  `d121cd7f318d8a167c1acb047ac9c4e540543103` /
  `c5712cf5201614742e4cdf9ae6ab78e83b419b89`.
- Two-band input/certificate:
  `e58a31d5c0b609f7fc9ce6bb7d2ce2bc398ce6de` /
  `30c26ffc1f954dc426f3eac1a7dcd4fa3f68a540`.

The exact eigenmode identity is
h=(P_8'+(pi/4)P_8)cos(pi v/4), with the input's Bernstein levels
representing the stated Taylor polynomial. For the two-band profile,
S_1(1)=-pi/16 and S_2(1)=-3pi/16, giving the stated
[pi/2-(pi/8)cos(2pi x)]cos(pi v/4) and exact norm 5pi/8.

## Independent nonzero-transport calibration

The two author calibrations have f_x=0. To exercise the physical
transport correction and the positive nodal branch, the reviewer
additionally defined

    f(t,x,v)=t sin(2pi x),
    h(t,x,v)=sin(2pi x)+2pi t v cos(2pi x),

with one nonconstant positive tensor-Fejer/Bernstein band coefficient
and one constant coefficient, both in [1,3]. Every collision term
vanishes since f is velocity independent. The actual source norm is
sqrt(1+4pi^2), while the certifier gives the valid upper bound
7.29907690124881299488581. At t=3/4, v=0 and x=0,1/8 it gives
oscillation at least 0.530330085889910643300633, consistent with the
exact value 3sqrt(2)/8. This is an additional check, not a proof by
sampling of FRC's general estimates.

Complete definitions/results:
`../results/alternate_frc_transport_fejer_audit_input.json`,
blob `bfc95a7c182dc80e6dfa6249fb120258ef522bfe`, and
`../results/alternate_frc_transport_fejer_audit_certificate.json`,
blob `b32d94ca62830aa3d688f9f185105bbd1a9a84f4`.

No unresolved mathematical correction is required in FRC v1. Its
fixed-band HHC limitation and absence of a continuum evolution
certificate remain essential parts of the accepted conclusion.
