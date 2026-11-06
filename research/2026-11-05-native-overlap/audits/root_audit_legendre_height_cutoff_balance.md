# Independent audit of the Legendre height cutoff balance

Date: 2026-11-06. Auditor: /root.
Candidate: ../notes/receiving_geometry_legendre_height_cutoff_balance.md.
Frozen blob: 90a59a0213d814fed1ccface49a9ebee22a56a9e.

Verdict: **NO_GAP_FOUND in the smooth exact identities and instantaneous
sign calibration.** No integrated signed debit or native propagation bound
is proved here.

The complete candidate, GCF1--12, the ESC proof/audit, and the exact GSE
variational identity were inspected. GCF7 has zero reaction for J even
when the original source is nonzero: its full center drift includes the
transport covariance and is precisely the pullback of constant-mean free
transport. This geometric fact is essential. A center drift with that
term removed would not justify GLC2.

Along the full pullback flow the mean u stays constant. Applying the
ordinary chain rule to Phi(t,x,beta(t,x,c)) therefore gives GLC1 directly
from the fixed-mean equation. Multiplying by J and using GCF7 proves GLC2
without an omitted Jacobian reaction. ESC uniformly confines every
finite-height support in center coordinates, so a cutoff equal to one
on that support removes the infinite-center face legitimately. Physical
space, time, and height-level terms remain.

For the nondivergence mixed derivative operator, differentiation of
psi(Phi) gives exactly one term
psi''(Phi) grad_x Phi dot Sigma grad_u Phi. Its two gradients are
different; positive definiteness of Sigma does not give a sign. No
derivative of Sigma is introduced in this nondivergence chain rule.

The calibration uses one fixed constant even stable row and a genuinely
bounded classical free-transport field. Its velocity Fourier frequency
is N(t-t_*), so its collision has uniformly bounded magnitude after
multiplication by N^(-sigma). At (t_*,0) the whole velocity fiber is
constant, its collision vanishes, and its spatial derivative is the
constant plus or minus N^(1-sigma). The envelope theorem consequently
gives that same derivative for Phi. For a compact even prior the
constant-field Phi has second mean derivative theta/Sigma-2b; choosing
b small makes it positive and gives Phi_u(u_*)>0 at a fixed positive
mean. Both signs and the divergent instantaneous magnitude in GLC5
follow at the same bounded height. Subtracting a time-only minimum does
not change either gradient.

This example addresses the sign and size of a finite-index level term.
It neither supplies complementary sharp native fields nor shows that
their complete signed spacetime integral diverges. The candidate keeps
these limits explicit and does not infer a target counterexample.
