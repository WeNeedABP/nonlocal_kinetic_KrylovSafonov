# Independent audit of the IRA amplitude age and ground forces

Date: 2026-11-14 UTC. Auditor: /root/repo_setup.
Source: `notes/ira_amplitude_bit_risk_keeps_its_age_and_ground_forces.md`,
IAG version 2, exact Git blob
`307e76b86c07e61a57a6605420b1705007251734`.

Verdict: **PASS at its stated exact-interface scope.** No correction
requested. The note neither closes the native current nor asserts that
the age force is intrinsically unpayable.

## Exact checks

1. IAG1--6 keep tau, z, the actual population, Gaussian sample, and
   coefficient labels fixed while varying a. The output channel shifts
   F by tau w. Integration by parts gives L_0K_a=-p_a/a+H_a with a
   positive H_a; the upper boundary vanishes. Applying the complete
   product rule to K_a(y)k(W) gives precisely the displayed terminal
   commutator and the negative age-bulk force.

2. IAG7--12 use all four forced moments. Direct differentiation of
   J_Q=int[(1-2u)w+u^2v] gives both the complete conservative RQB part
   and the forcing
   (1-2u)F_w+u^2F_v-2c(F_n-uF_p). The equivalent latent test is exactly
   Q(I-u)^2-2c(I-u). The posterior-response term and every sign agree.

3. The high-contrast scalar sign witness IAG13 is correct. At color
   one the test equals (1-u)^2[Lambda-2u(Lambda-lambda)]; at color zero
   it is positive. This only proves that pointwise positivity of the
   age kernel does not determine the test's sign. The source correctly
   avoids a stronger integrated or native conclusion.

4. If z also varies as log(A tau_*/a), differentiating 1/z gives the
   additional kernel force K/(a z). Its posterior-response part
   integrates to zero, leaving exactly J_Q/(a z). The stated fixed-z
   convention therefore has not silently imported that normalization.

5. IAG14--16 were reconstructed term by term. At fixed F the physical
   velocity increment changes g(V) and K(W-V), leaving k(W) fixed.
   An output increment changes K and k, leaving g(V) fixed. The two
   incoming differences and cancellation of the outgoing term give
   IAG15 exactly. The reverse-current difference in IAG16 has the
   displayed minus sign. Original parent coefficients and symmetric
   cutoffs are retained.

6. The finite-upper-age scalar calibration IAG18--21 is correct.
   The upper face p_(b_*)/b_* belongs to U, and the likelihood mass is
   finite. Directly C_Q=B_lower-P_U, hence C_Q-B_lower=-P_U<=0.
   Since rho<=|I-u| and |c|<=(Lambda-lambda)rho, the complete forcing
   is bounded by C_Q^*P_U. Substitution into the forced identity gives
   IAG21 with denominator 1+C_Q^*/2 and the exact remaining density
   cross. No small-contrast hypothesis is needed for this algebra.

7. IAG17 is the actual characteristic potential from RBE: it includes
   the combined sigma+1 lower face, physical gK action, terminal k
   dilation, and the negative 1/(tau z) normalization. A fixed-snapshot
   auxiliary derivative is correctly distinguished from differentiation
   along a=A tau, where population, ballistic map, normalization,
   sources, and the merely measurable coefficient label also vary.

8. The full-mark limitation is real and correctly stated: q_w can vary
   with w, while the auxiliary derivative for one Q differentiates all
   channels. This audit does not identify that diagonal sum with one
   derivative, equate the output and physical channels, or reuse an
   already spent RKR negative form.

## Legality and limits

At positive floors the likelihood is finite because the actual terminal
weight is retained. The paired-small and complete-large kernel terms
are meaningful in the stated finite-cutoff/combined-limit convention.
The ungrounded scalar example explicitly retains a finite upper age,
so it does not assign finite total mass to the unconfined K_a kernel.

The audit confirms the exact formulas and conditional scalar payment.
It supplies no new receiving trace, coefficient derivative, feedback
population, or target theorem. Sources, upper faces, and amplitude versus
physical-time endpoints must still be kept in any subsequent use.

Audit provenance: the auditor authored RQB/DSF and independently derived
the basic K_a product defect while the IAG author wrote the full interface.
The auditor also pointed out the direct scalar identity C_Q-B_lower=-P_U.
The present audit checks the author's complete assembled v2 against those
identities; it does not misrepresent shared dependency work as independent
discovery of every ingredient.
