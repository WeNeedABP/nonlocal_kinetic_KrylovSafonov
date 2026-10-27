# Independent review of spatially modulated periodic receiving codes

Date: 2026-10-27. Reviewer: /root/near_local_audit.
Candidate: spatially_modulated_periodic_receiver_bound_20261027a.md,
frozen hash 03aef625bb8828ccaa25ea8970eb18efb772264f.

Verdict: NO_GAP_FOUND in SPM1--3 under its stated SR0 input and
spatial Lipschitz modulation hypothesis. The complete candidate was
read, and the exact SR/PRD/CSO scopes were checked in the preceding
independent reviews.

The localized Fourier estimate follows from
delta^eta integral |chi_hat(r)| |delta kappa+r|^(-eta)dr.
For |delta kappa|>=1, splitting near the origin and near
-delta kappa gives C|kappa|^(-eta); eta<d makes the latter
singularity integrable. Schwartz decay pays the tail. Thus the
constant really is uniform in localization scale and center.

On one partition piece, the phase error is at most C A delta.
Circular interval enlargement/erosion supplies pointwise upper
and lower templates, each of at most J components and with a
phase-mean error C J A delta. Their nonzero Fourier coefficients
are at most C J/|n|. The localized SR bound sums these errors at
C J K^(-eta) per piece, while the constant-mode errors sum using
the partition of unity to C J A delta. This gives
C J[A delta+delta^(-d)K^(-eta)] without an extra time-refresh cost.
The local comparison centers can be chosen in the intersection
of each relevant support with the alive spatial ball, so the stated
Lipschitz neighborhood suffices.

For D=1+A with D^d<=K^eta, the proposed
delta=(K^(-eta)/D)^(1/(d+1)) satisfies
K delta>=K^(1-eta/d)>=1 and delta<=1. The two errors have the
displayed common scale. In the complementary regime the trivial
bounded-integrand estimate pays the minimum with one.

Finally, applying this same phase-mean comparison to both laws
leaves PRD's convex combination
(1-p_bar)S_++p_bar S_-, at least min(S_+,S_-).
The original receiving errors, survival factors and SAC deficits
are unchanged. This proves the stated conditional separation
obstruction for the SAME modulated decoder.

The small-debit condition is explicit and restrictive:
J(1+A)^(d/(d+1))K^(-eta/(d+1))->0 in its nontrivial range.
Spatial phase gradients comparable to K and arbitrary
position-dependent duty cycles remain outside it. No identification
of a general solution color with this decoder class, nor general
projected common-mass theorem, has been inserted.
