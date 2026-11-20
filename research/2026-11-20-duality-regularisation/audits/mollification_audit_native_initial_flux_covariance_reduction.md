# Independent audit of the native initial flux-covariance reduction

Date: 20 November 2026. Auditor: `/root/kinetic_mollification`.
Candidate: `notes/challenge_native_initial_flux_covariance_source_reduction.md`,
exact **5a8c9cc48e6fa57240c0f78e67c4f281c15ca5ee** (RCP34).
Result: **NO_GAP_FOUND in the declared source reduction and integrated
vanishing-error scope.** The remaining phase-mixing covariance is
not paid by this audit.

The candidate was read in full. Its exact SFG, TCM and SDP v2 inputs
were previously read or derived by this auditor. The actual FFD
diagonal was also read in full, including its separate native source
and passive-feature errors.

## 1. Source and pre-observation carrier

The physical constant branch is reserved before the residual finite
flux is formed, avoiding a second allocation of the baseline. For
the passive-to-field difference delta=I-g, conditional Cauchy--Schwarz
and N_R<=C J_R give C4, with integrated source mass Z_R e(t).
The deterministic receiving-field differences in C5 use the literal
original source rows and the complete receiving energy. The scalar
potential version follows from J_R^2/K<=C R^2 J_R, exactly the same
pointwise comparison as the matrix version. Since F_R/rho_R is
bounded, subtracting the scalar discrepancy times this ratio proves
C3 with both displayed terms and no hidden passive-label substitution.

## 2. Exact decomposition and observed norm

Substituting F_(1,R)=C_R+b_R F_R gives C7 identically. The second
term is a covariance on the receiving prior rho_R; it is not C_R.
Jensen for the common convolution sends the weighted square norm
of C_R to that of K_h C_R, proving C8 even if the spatial marginal
before observation is singular.

SDP gives m_h<=C Z_R f_h and the fixed-original-colour Hessian
estimate. Their weighted Cauchy--Schwarz with C3 has source factor

    R sqrt(Z_R) h^(-2/sigma)
                 =C varrho^(2-sigma/2)h^(-1/2),

and passive-comparison factor

    Z_R h^(-2/sigma)=C varrho^(2-sigma)h^(-1).

These are exactly C9. No differentiation of R(h), A_R or b_R occurs
in this step, so the moving-flux issue is not hidden in a fixed-tag
Pearson assertion.

## 3. Age integration and actual native vanishing

Cauchy--Schwarz against wD/h gives W=int w dh for the original
source and J=int w dh/h for the passive-feature error. This verifies
C11 and its distinct age costs. The second physical-time
Cauchy--Schwarz retains the actual source measure.

The substitution h=2u proves the exact weighted identity C12. Its
coarse-strip coefficient is (1-2^(-delta))/delta<=log 2; the fine
strip is nonpositive. Thus C13 uses the actual colour risk and the
single existing age bulk. It is not an additional reserve.

For g=sqrt(F(u_1)), the original scalar Bregman pays the entire
receiving energy for every p>0. The passive error is bounded by the
corresponding FFD field error because
|I-sqrt(F)|^2<=|I-F| for I in {0,1}. On the displayed FFD diagonal
the age factors are powers of m=log L, whereas p and alpha^p decay
as powers of L. Both C11 terms therefore vanish with the stated
classical-index-first order. Physical exits remain separate.

The proof leaves exactly V_R,h, the bounded coefficient/colour
mixing covariance on rho_R, along with its moving-radius and physical
tail/transport obligations. TCM's zero-source example is consistent
with this remaining term. No unrestricted target claim follows.
