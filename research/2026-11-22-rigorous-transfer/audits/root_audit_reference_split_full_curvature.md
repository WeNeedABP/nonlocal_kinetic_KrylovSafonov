# Independent audit of the strict reference split

Date: 22 November 2026. Reviewer: /root.
Source: ../notes/contact_reference_split_full_curvature.md, exact Git blob
5b30322cc0c29f2ae901409793bec59a200ff585.
Outcome: **NO_GAP_FOUND in the stated finite stable/contact-law extension.**

The inherited construction is VCR35 exact
dad8a999edbd182351d28f9c40f3757328e8672c; the full-curvature comparison is
consistent with BCR35 exact 2b5640f82696ff83b0d2f52d53e42b67548c7278,
independently reviewed in challenge_audit_ballistic_full_curvature_and_maximal_tag.md.
This review reconstructs the additional split and ledgers, and does not
substitute an assertion of uniform source regularity.

For c=kappa*lambda with 0<kappa<1, pairing each even increment gives
(L_k-L_c)G <= (Lambda-c)P-(lambda-c)N. Thus R1 retains both the full
original birth and a strictly positive multiple of full negative
curvature. Unlike the purely ballistic variant, every positive-age
between-reset segment has the constant kinetic stable density. Its
stopped occupation is dominated by that segment occupation. This justifies
the a.e. original source inequality without evaluating its representative
at singular reset times.

Only the positive curvature is replaced by its finite receiving truncation
for the near-contact modulus. Its omitted tail has exactly the displayed
R^(-sigma) debit; N, original birth, energy and exit values remain full.
The growing-q calculation and conditional mean contact gain give R5 at
bounded honest stopping times. Jensen applied to the live subprobability
gives R6; R7 and R8 then follow with the factor (lambda-c)^(-1) retained.

The signed identity R9 has both favorable terms: growing q contributes
-v_q int(1-G)/q, and the reset means contribute minus their full gains.
Combining its upper bound with (A_cG)_- <= A*alpha+(Lambda-c)P gives
R10. Subtracting L_cG costs at most c(P+N), proving R11. No hidden
two-sided original source bound is needed.

For G^2, the continuous generator contributes Gamma_c(G), and each reset
contributes its feature square in addition to 2G times its nonnegative
mean gain. Also 1-G^2 >= 1-G and <=2(1-G); these facts justify the
doubled constants and unchanged favorable q term in R12. The optional
first-loss ledger proves R13. The reset increments are conditional-mean-zero,
so their square sum, the exact additive coupling and Doob give R14.

The result is scoped correctly. Vanishing reset variance does not transfer
a changing native field to the unmodified reference. All curvature,
material and maximal-tag estimates hold on the actual hybrid. A theorem
using that entire package to prove communication is still missing.
