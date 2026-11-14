# Independent audit of the joint Cantor-color diagnostic

Date: 2026-11-14 UTC. Reviewer: /root/covariance_gate.

Exact sources read:

- JCM v1, `../notes/product_cantor_joint_phase_color_diagnostic_and_scope.md`, blob `dd3ba871597acf14c43e7aa2a6d3c5fc74f830b1`.
- Code, `../notes/product_cantor_joint_color_matrix_probe.py`, blob `2426d630ff58227b6fa254f254774573f7477f80`.
- Main output, `../notes/product_cantor_joint_color_matrix_probe_results.json`, blob `cb9c75194a87a998a2cab0a1efb390347afbb1a5`.
- Refinement, `../notes/product_cantor_joint_color_matrix_probe_refinement.json`, blob `2aa36e6b037cd2ef6da1cebb5405fd764d9d1e82`.

Result: **PASS as a reproducible, limited numerical diagnostic with
the stated scope.** This audit does not certify the Fourier or age
quadrature, prove a uniform amplitude bound, or supply a native-law
counterexample.

## Exact modeled experiment and matrix normalization

The prefix formula enumerates each fair-sign Cantor prefix exactly
once. The unobserved tails have the common residual characteristic
function phi_b(b^(-n)t). The code multiplies both spatial and h-scaled
velocity residual factors, then the complete periodized Cauchy
multiplier exp(-kappa h^2|2pi k|) and the correct translated phase.
Thus the modeled input is the infinite Cantor product with a finite
cylinder label, not an atomic-prefix replacement. The cosine product
has an explicit numerical stopping rule; it is not claimed to be
an exact finite representation.

The inverse-FFT normalization gives each conditional periodic density
mean one. With equal cell mass 1/n, the total density is the arithmetic
mean and the matrix has exactly the factor 1/n^2. For the exact
continuum matrix, amplitude data processing gives positive
semidefiniteness and the constant-vector null direction. This proves
the binary spectral inequality in JCM2. The code's sign-flip gain
-4s_j(As)_j+4A_jj is the correct change of s^T A s. The search uses
one final vector for all ages; it does not optimize a separate color
at each observation scale.

## Saved-output reconstruction

I loaded every saved main and refined matrix and recomputed its
binary quadratic value, largest-eigenvalue bound, constant-vector
residual, and minimum eigenvalue. Main c^T A c values matched the
saved sign-vector values within 2.8e-17; numerical spectral bounds
matched within 4.2e-17. Recomputed smallest eigenvalues were within
7e-18 of zero, consistent with roundoff and with the source's saved
eigensolver diagnostics.

The main age intervals are exactly [3^(-4),0.12] for all base-three
cases and [4^(-3),0.12] for all base-four cases. The displayed binary
values and spectral bounds agree with the JSON. Keeping each
ORIGINAL selected binary vector against the refined matrix gives

    (3,4,2): 0.07427874773976817,
              absolute change 6.628278481635164e-11;
    (4,3,2): 0.08864937753691489,
              absolute change 5.493518862031976e-9.

These reproduce the reported comparisons. All saved conditional
kernel minima are positive, including the refined minimum
0.000479483000379588, so the clipping instruction was inactive.
The maximum main base-three grid is 65536. No discrepancy required
an additional expensive FFT rerun, and none was performed for
this audit.

## Mathematical and numerical scope

The two refinement calculations address those two fixed colors.
They do not certify all matrix entries, all possible label vectors,
the continuum Fourier tail, or the log-age quadrature. A local
binary search need not attain the optimum. The numerical spectral
bound applies to the computed matrix, as the source explicitly
states. Positivity and constant-vector checks are internal
consistency checks rather than proof substitutes.

The finite cylinder supports are separated, so a bounded smooth
phase function can have the stipulated constant plateaus on them.
Small compact smoothing can remain in those plateaus, and ACP's
all-scale likelihood estimates apply to the resulting product
priors. This does not remove the numerical quadrature error.

The noiseless real outputs remain in [0.276,0.724]. A full Cauchy
tail bound therefore pays the real-versus-periodic coupling error
by C h^2 at each age, with a bounded dh/h integral. This is enough
to transfer a genuine divergent-growth theorem if one were proved;
it does not identify the small finite periodic numbers with their
real-line counterparts. The stated absence of an identified growth
mechanism is an observation about these tests only.

The review was independent of the code's implementation and search.
The reviewer used the saved matrices for a narrow arithmetic
reconstruction and retained every stated frozen-prior limitation.
