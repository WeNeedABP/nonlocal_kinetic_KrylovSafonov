# Independent reconstruction of the matrix pressure entropy

Date: 2026-10-29. Reviewer: /root/receiver_trace, a separate running agent.
CANDIDATE_VERSION: root_matrix_pressure_entropy.md, Git blob
2cfd792ddee298a6fb368978e95f2f5f427ad6a4.
REVIEW_MODE_AND_ACTUAL_PROVENANCE: Direct algebraic reconstruction from the
actual mass/momentum/second-moment equations, followed by a check of the
Gaussian moment identities and local determinant interpolation. The
reviewer was not the author of the matrix note.
VERDICT: NO_GAP_FOUND in the stated auxiliary scope. The harmless
notation collision noted during review was repaired before this freeze.

## Scope checked and not checked

Checked MPE1--MPE4 in full, including all coefficients and noncommuting
matrix traces. Checked that the supplied positive determinant budget
has the correct unweighted block-moment form. Checked that no source
budget or unsmoothed-boundary conclusion is actually proved by these
identities.

The inherited Serre compensated-integrability theorem in PWI2 is used
as a previously sourced input. I read PWI's exact theorem statement and
application in this review; I did not independently reopen the external
paper or reprove that theorem. No claim of formal verification is made.

Not checked or supplied: general target-to-law construction, any actual
negative-determinant budget, third-moment flux payment, initial inverse
entropy bounds, Gaussian-boundary control, or higher-dimensional
binary-label exclusion.

## Physical covariance calculation

The mass and momentum equations give

    D_t p=-p div u,
    D_t u_i=-(1/p)partial_l(p Sigma_il).

Subtracting the derivative of p u_i u_j from the raw second-moment
equation yields

    D_t Sigma_ij=A_ij-(1/p)partial_l C_ijl
       -Sigma_il partial_l u_j-Sigma_jl partial_l u_i.

Contracting with Sigma^{-1} gives the displayed MPE2. The two
compression contractions are each div u, without any symmetry
assumption on grad u. For H=p^q(det Sigma)^(-κ),
κ=(q-1)/2, its conservative derivative has compression coefficient

    1-q+2κ=0.

This establishes MPE3 and fixes its source/flux signs. The compact
cutoff integral follows from integration by parts; the derivative
must act on the full product eta κ H p^{-1}Sigma^{-1}, as written.

## Most fragile step reconstructed: matrix heat traces

For a positive matrix Sigma(x), write

    B_l=Sigma^{-1/2} Sigma_l Sigma^{-1/2}.

The identity

    partial_ll log det Sigma
      =tr(Sigma^{-1}Sigma_ll)
                      -tr(Sigma^{-1}Sigma_l Sigma^{-1}Sigma_l)

uses cyclicity of trace, not commutation. Its last trace is exactly
tr(B_l^2). With the smoothed covariance heat equation this gives

    (partial_epsilon-Delta)log det Sigma
      =sum_l[2 ell_l tr B_l+tr(B_l^2)+2|b_l|^2].

Also (partial_epsilon-Delta)log p=sum_l ell_l^2. Therefore for
t=q-1 and κ=t/2,

    (partial_epsilon-Delta)log H
      =sum_l[q ell_l^2
          -t ell_l tr B_l-(t/2)tr(B_l^2)-t|b_l|^2].

Subtracting |grad log H|^2, where
partial_l log H=q ell_l-(t/2)tr B_l, gives

    -(partial_epsilon-Delta)H/H
      =sum_l[tq ell_l^2-t^2 ell_l tr B_l
          +(t^2/4)(tr B_l)^2+(t/2)tr(B_l^2)+t|b_l|^2].

Completing the first square leaves coefficient t^2/(4q) on
(tr B_l)^2 because q-t=1. Every term in MPE5 is therefore
nonnegative. The scalar specializations q=2 and q=3 also agree
with the independently reconstructed critical and IPR heat identities.

## Determinant production and interpolation

For q=1+1/d, κ=1/(2d), A>=cI, and positive definite Sigma,

    κ H tr(Sigma^{-1}A)
      >= (c/2)p^q(det Sigma)^(-3/(2d)).

The determinant powers in MPE8 cancel exactly:
(3/5)(1/d)+(2/5)(-3/(2d))=0. The p power remains q.

For the unweighted block moment matrix

    M=[[p,j^T],[j,P]],

the Schur complement gives det M=p^{d+1}det Sigma. Its row
divergence in spacetime is zero in the conservative interior by
the mass and momentum equations. The Gaussian spatial convolution
preserves those equations and positivity. Under finite moments and
the stated endpoint/cutoff control, the PWI2 theorem thus gives the
claimed positive determinant budget. Merely having a budget for a
Gaussian-velocity-weighted moment matrix would not suffice without
this unweighted application; the candidate correctly conditions its
statement on the necessary moments/divergence hypotheses.

Local weak L^q compactness and distributional convergence of spatial
convolution justify identifying the original projected occupation
density. No Markov property or phase density is needed for that step.

## Issues and repairs

The original draft used the symbol k both for the scalar (q-1)/2
and as the summed spatial index in partial_k C_ijk. The frozen
candidate repairs this by writing the scalar as kappa; the reviewer
checked the replacements and resulting file hash. No material gap
was found.

The final limitations are essential: a positive source and Gaussian
dissipation do not supply the inverse determinant estimate, and the
first-order physical-time/smoothing inequality propagates toward
larger smoothing. Neither missing point is hidden by the candidate.

