# Independent audit of the balanced angular-reference remainder test

Date: 2026-10-30. Reviewer: /root/scalar_defect.
Reviewed source: current_balanced_selector_radial_remainder.md,
70a99481c1eaa9c1078292bde978737705a74529.
Result: NO_GAP_FOUND in the finite canonical-field construction and
its stated global remainder tradeoff.

I read the full BSR source and reread its exact inherited inputs AHE
bb5dd8a68045c68edd1230d1c2add19aca887eea and MCI
c574a5832b4e02b3e6f9dd3d25353de359333894 from the pinned repository
source. LSF and SRA were read fully in my immediately preceding SRA
audit, scalar_audit_selector_reference_action.md,
1ac4e8ec9d6d871e7472375aac42815cae13bf49. I did not originate BSR's
balanced canonical-field proposal.

AHE2 does indeed permit a bounded arbitrary predictable angular field
separately from the bounded Hilbert factor and deterministic mark term.
The source correctly distinguishes that reference class from SRA4's
narrower literal decomposition. MCI already uses balanced Hadamard
averaging against free angular and deterministic terms, so BSR's
inheritance credit is accurate.

LSF4 realizes all finite sign patterns. Taking the N rows of [H,-H]
with 2N frequencies, then their two opposite spatial branches, gives
exactly the 2N by 2N matrix

    S=[[H,-H],[-H,H]],       q=m+a S.

The strict ball dominance verified in the SRA audit persists on the
scaled balls E_j=eta_j^-1 B(pi e1,c). Their logarithmic measure is the
same positive c_d. More strongly, their normalized angular marginals
are identical: dilation changes radius only and preserves |w|^-d dw.
Thus averaging any A(z,w/|w|) gives a row constant, while averaging d(w)
gives a column constant. No regularity or factorization of A is used.

Jensen and disjointness give sum_j |e_ij|^2<=B/c_d for each averaged
residual row. The Hilbert factor norms are unchanged by the normalized
mark averages. Fubini permits simultaneous good state choices for an
almost-everywhere decomposition on the finite open patches.

Every row and column of S sums to zero. Since S is the tensor product
of [[1,-1],[-1,1]] with H, its operator norm is 2sqrt(N), its Frobenius
norm is 2N, and sum S_ij^2=4N^2. Pairing with S cancels m and both
free reference terms. The Hilbert contribution is at most
4N^(3/2)Gamma, and the residual contribution is at most
2N sqrt(2N B/c_d). Division by 4N^(3/2) gives exactly

    Gamma+sqrt(B/(2c_d))>=a sqrt(N).

All numerical factors and powers in BSR2.3 therefore agree with the
reconstruction. The effect is radial: the tested cells have identical
angular distributions, so arbitrary angular state dependence cannot
alter the balanced pairing.

The result remains a finite-field, global-budget diagnostic. Its
canonical fields have the sharp anchors and small pointwise curvature,
but no original ancient PDE or actual occupied state patches. MCI's
separate actual prelimit construction may lose its implants in the
inner topology, as BSR explicitly records. Neither result disproves an
after-limit, scale-selected, or actual-occupation budget. No conclusion
against AHE itself or the unrestricted target is licensed by this audit.
