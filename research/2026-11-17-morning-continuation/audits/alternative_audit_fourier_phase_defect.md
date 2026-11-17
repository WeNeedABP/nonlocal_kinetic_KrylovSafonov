# Independent audit of the exact Fourier phase defect

Date: 2026-11-17 UTC. Auditor: `/root/alternative_route`.
Audit result: **NO_GAP_FOUND**, within the candidate's explicit scope.

## Frozen statement and inspected inputs

FMD27 v1 is
`../notes/joint_current_fourier_phase_defect_and_robust_product_obstruction.md`,
blob **11759dc99ca0034c3011ae20ff501be28ac3d15e**. I read it in full.
The imported PFM27 v1, blob **9fcdd85a97f805e670c945fbc02c61395c7ac308**,
and SFM27 v1, blob **a1c899ff447bc315c504a12085d91cd1f0544b0b**, were
already fully read and independently reconstructed. My separate PFM audit
is `alternative_audit_positive_fourier_velocity_measure.md`, blob
**7e1ce017bc4b59ef5a9839bd1750ff13ce6fec32**.

## Reconstructed identity and estimates

With the candidate's convention

    exp(i phi) integral exp(-ikx) mu = alpha+i beta,

the real cosine test is alpha and the real sine test is minus beta.
For `c=phi'/k`, differentiating
`zeta sin(kx-phi) f_c` therefore gives respectively

    -zeta' beta(f_c),
    +zeta c' beta(partial_r f_c),
    +k zeta alpha(h_c),

plus the complete sine-weighted natural collision. Rearranging gives
FMD4 with precisely its signs. The velocity cutoff passage is legitimate:
`r f_c=h_c+c f_c` is bounded on the compact time support of zeta,
and the Cb2 natural generator bound is uniform. Both phase speed and
phase acceleration are finite on that support under the stated C2
premise. No derivative of the complex measure beta is assumed.

The bounds `|f_c|<=1/2`, `|partial_r f_c|<=1`, and the sharper
`|partial_r f_c|<=1-h_c` all follow directly from the rational
one-variable formulas. They yield FMD5 with the two retained defects.
The acceleration term disappears for constant carrier speed and both
defects disappear for an exact positive real Fourier measure, exactly
as stated; neither cancellation is available in the general case.

Using the ABSOLUTE signed-measure mass convention for total variation,
Fourier multiplication by a character and marginal projection are
contractions. Thus the imaginary defect, real Fourier difference,
and velocity-marginal difference are each bounded by epsilon(t),
without an omitted factor of two. Positivity of the template and the
ordinary positive-age spread give

    alpha(h_c)>=delta kappa_a-(1+delta)epsilon(t).

Insertion into the exact integrated identity gives FMD9. Rearrangement
under the uniform bound epsilon_* gives the displayed denominator in
FMD10, including the entire acceleration cost. For the literal highest
paired-product coefficient, substituting
`delta=b/[2(1+b)]` gives exactly `delta/(1+delta)=b/(2+3b)`, proving
the stated fixed-amplitude limit FMD11.

The final symmetry remark is also correct for the displayed template:
its density and base receiver are even in r, and the receiver has a
finite first moment. Its scalar spatial flux is zero. If that very
template solves the forward equation, its spatial marginal must be
constant in physical time. This does not impose reflection symmetry on
the general PFM/FMD hypotheses.

## Scope retained

This is an exact defect identity and a conditional total-variation
obstruction for one explicit positive-phase template. It does not give
small beta for an ordinary native law, convert weak convergence into
total variation, or bound phase acceleration from phase speed. A fast
accelerating phase, a large correction, and a velocity-dependent complex
phase retain their stated obligations. The proof includes the full
natural operator and does not create a projected kinetic law. It proves
no occupation density, native color overlap, or target Hölder estimate.
