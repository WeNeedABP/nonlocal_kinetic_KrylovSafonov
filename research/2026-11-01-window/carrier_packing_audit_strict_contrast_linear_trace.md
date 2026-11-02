# Independent audit of the strict-contrast linear endpoint

Date: 2026-11-02. Auditor: `/root/carrier_packing`.
Source: `lower_activity_strict_contrast_linear_trace.md`, blob
`0e97143ce951f3a614f8d8aa25354d1f3c0bee39`.
Result: **NO_GAP_FOUND** in SCL1--6, at their stated strict-contrast,
buffered-source scope.

The positive margin lambda P_sigma-Lambda N_sigma supplies a lower
bound c q for the entire small-q interval. The absolute even curvature
is O(q), including its integrable logarithmic singularity at the
unit mark; the odd curvature is O(1). After the positive stable test
convolution, q-sigma remains in a compact subset of (-1,0), so both
absolute Fubini and the negative-power comparison have uniform
constants. The cosine coefficient retains its factor q in the time
derivative estimate. The two integrations by parts have exponent
kappa-q in a compact subset of (1,2). Thus one b and one multiplier
M_*/q do indeed work throughout the small-q interval.

The logarithmic potential has the required lower bound using only a
bounded stable density and its O(|z|^-2) tail. In the large-|y|
argument the discarded positive logarithmic contribution is bounded
below by zero, while the negative contribution is uniformly bounded;
the loss O(log|y|/|y|) on the retained mass is harmless. The fixed
q'<sigma moment pays the upper endpoint. Subtracting M_*/q before
estimating second differences gives the stated all-mark error bound,
including tiny projected marks. A finite error measure is used here
with the uniform total-mass and q'-moment bounds furnished by the
actual cutoff construction.

At positive a the profile is smooth in velocity. Whole-profile
spatial convolution holds the current actual row fixed, which is
legitimate because the inequality was established for every row in
the class. The interface source is nonnegative: the smoothed odd
power has the sign of Y. Letting a decrease to zero at fixed q and
spatial convolution width, followed by q decreasing to zero, requires
only Fatou and the uniform renormalized endpoint/error bounds.
Buffered spatial PTC pays every translated negative logarithm.

The stopped logarithmic argument, the BLT independent-copy Fubini
argument for BV ranks, and the finite projected-cutoff error each
retain their hypotheses. The same contrast ratio survives projection.
The source correctly excludes equality in the contrast threshold,
does not claim a conditional linear estimate from a joint-origin
source, and does not transfer ordinary graph identities to rank
variation times. This is a stronger actual trace theorem, not a
resolution of the arbitrary-carrier Holder problem.
# Addendum: critical joint potential

The SCL7 append in source blob
`476e57c8dbe7aa5f79b477a3cffac7e2392c3e4f` also passes. Increasing
the fixed numerator M_* retains c S^(q-sigma) with a coefficient
uniform in small q. This is nonnegative and locally integrable in
the spatial convolution variable. The same renormalized endpoint
and finite-error estimates pay its ordinary time integral uniformly
before passing through smoothing and q limits by Fatou. The limit
is precisely S^(-sigma), rather than the stronger pure spatial
potential from the shifted angular barrier. The distinction and
the remaining source-trace gap are correctly stated.

# Addendum: the negative-power extension

The SCL8 append in source blob
`3a5d3596c507e971aae4a8fac494ee7020d97021` passes independent
reconstruction. The lower Pucci coefficient must be applied to
d_q/q itself when q<0, and the source does this correctly. Its limit
is the same strictly positive logarithmic margin. Requiring
q>-min(sigma,1-sigma) gives both q-sigma>-1 for the positive stable
test convolution and kappa-q<2 for the derivative estimate, as well
as the D-convolved C1 regularity. The nonpositive potential has the
same positive interface source. NPT's negative initial-moment and
finite-error argument applies with the stated additional PTC
restriction. No sign reversal, unregularized Fubini defect, or
unpaid terminal moment was found. The stronger strict-contrast
statement remains a proper source/trace result.

# Addendum: arbitrary scalar amplitude contrast below order one

SCL9 in source blob `96fabb6e354d21de418eb3f8dc6688de0f1baf9b`
passes independent reconstruction. The Abel-regularized Fourier
constant c(q)=-2 Gamma(1+q)sin(pi q/2) is positive for -1<q<0.
For sigma-1<q<0, multiplication by -|xi|^sigma gives exactly
-c(q)/c(q-sigma), negative before division by q and positive
afterward. Its normalized limit is pi/c(-sigma)>0. Both power
exponents are locally integrable, and the pointwise generator is
absolutely defined away from zero, so the stated positive stable
test convolution is legitimate. Second-difference domination gives
the same limiting margin from the positive side.

Every actual scalar multiplier a_t>=lambda preserves this signed
positive operator, irrespective of Lambda/lambda. The fixed small
transport scale and even multiplier then pay the same two-sided
small-power construction, conditional inverse potential, and
exponential count inputs. The scalar premise, finite large-mark
error payment, fixed isotropic projection, and exclusion of
arbitrary mark dependence are all retained. This is a valid wider
proper-class result for every 0<sigma<1.

