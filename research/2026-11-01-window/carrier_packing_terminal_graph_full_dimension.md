# The actual terminal velocity graph can carry full-dimensional measure

Date: 2026-11-01. Author: `/root/carrier_packing`.
Status: direct quantitative refinement of the audited JFG construction.
This concerns its single terminal time, not positive-time occupation.

## FDM1. An additional harmless frequency choice

In `root_common_field_terminal_velocity_graph.md`, every requirement on
k_n is an eventual lower bound after all earlier data are fixed.
Impose additionally k_n>=exp(n^2). This changes none of the positive-row,
actual-law, terminal graph, or mutual-comparison arguments.

Write mu_R for the limiting probability Riesz product on the two-torus,
with factors 1+epsilon cos(k_j y-v), and mu for the actual terminal
torus law. The audited comparison is c_* mu_R<=mu<=C_* mu_R.

## FDM2. Weighted squared Fourier mass

Every nonzero Fourier coefficient of mu_R corresponds to a unique
finite sequence alpha_j in {-1,0,1}, with

    (k,l)=sum_j alpha_j (k_j,-1),
    |muhat_R(k,l)|=(epsilon/2)^(number of nonzero alpha_j).

Uniqueness follows from k_j>4 sum_(i<j)k_i+4, applied also to the
difference of two representations, whose digits belong to {-2,...,2}.
If j is the largest nonzero index, |k|>=3k_j/4. Summing the squared
coefficients over all representations with this largest index gives
exactly

    2(epsilon/2)^2 [1+2(epsilon/2)^2]^(j-1).

Therefore, for every eta>0,

    sum_(k,l) (1+k^2+l^2)^(-eta/2)|muhat_R(k,l)|^2
       <=1+C_epsilon sum_j exp(-eta j^2)
                              (1+epsilon^2/2)^(j-1)<infinity. (FDM1)

This is a direct sum over coefficients, not an inference from absolute
continuity or the dimension of the supporting graph.

## FDM3. Finite energies and the meaning for the graph

The torus Bessel kernel with Fourier coefficients
(1+|m|^2)^(-eta/2) has the nonnegative heat representation

    Gamma(eta/2)^(-1) integral_0^infinity
          t^(eta/2-1) exp(-t) p_t(z) dt,

where p_t is the torus heat kernel. For dimension d and 0<eta<d,
the small-time Gaussian bounds, or directly the periodized Gaussian,
show that this kernel is comparable near zero to
distance(z,0)^(-(d-eta)), with bounded corrections away from zero.
Tonelli and the heat Fourier series identify its mu_R energy with
the weighted Fourier sum in FDM1.

Consequently mu_R, and by bounded comparison also the actual mu, has
finite alpha-Riesz energy for every 0<alpha<2. Its spatial marginal
has the analogous property for every 0<alpha<1: its Fourier
coefficients are precisely muhat_R(k,0), so the required one-dimensional
weighted sum is a subseries of FDM1 with eta=1-alpha.

Finite alpha-energy forces every full-measure Borel supporting set
to have Hausdorff dimension at least alpha. One elementary verification
is to restrict to the positive-measure sets on which the finite
potential is bounded: each such restriction obeys a ball bound
nu(B_r)<=C r^alpha, and the Hausdorff covering inequality follows.
Letting alpha approach the ambient dimension proves:

* the singular terminal spatial marginal has dimension one;
* the exact terminal graph measure has dimension two.

These conclusions hold locally for the real terminal law as well:
restriction to finitely many fundamental cells and projection to the
torus preserve the relevant upper energy comparisons.

In fact the terminal decoder has no positive-exponent Holder
restriction of positive terminal spatial mass. More explicitly, for
every alpha>0 there is no positive-mass spatial set on which the
circle-valued b is alpha-Holder. To see this, restrict a hypothetical
such set further to one coordinate arc of the circle, keeping positive
mass. Its lifted velocity graph is alpha-Holder (replace alpha by
min(alpha,1) if necessary). Covering x by intervals of length delta
and its vertical oscillation by O(delta^(alpha-1)) squares shows that
this graph has Hausdorff dimension at most 2-alpha<2. But every
positive-mass restriction of mu retains finite beta-energy for every
beta<2, a contradiction. Lusin continuity on large compact sets
remains possible; no power modulus follows from it.

Thus a spatially singular law, exact conditional velocity decoding,
and full Hausdorff dimension coexist within one actual common-field
kinetic law with a fixed stable lower floor. Projection power bounds
or positive-dimensional conditional residual fibers alone cannot
exclude the one-terminal-time decoder. None of these energy facts
creates graph occupation on a positive-measure set of times.

