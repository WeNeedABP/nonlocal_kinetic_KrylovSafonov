# Independent audit of the all-row full-interval obstruction

Date: 2026-11-18 UTC. Auditor: /root/product_current.
Candidate: notes/receiving_full_interval_nonpositive_cost_current_obstruction.md,
FIO28 version 1, git blob 9c61ca2a50d8eb0af13049b1a35395316123637e.
Verdict: **NO_GAP_FOUND in the stated one-time, full-stable scope.**

## Optimizer and Gaussian scales

For the three endpoint heights, differentiate the one-variable
decision objective between its three breakpoints. Its slopes are
-(p_n+p_f), p_b-p_n-p_f, p_b-p_f, and p_b. This reproduces all three
decisions in FIO4 and their permitted decision range.

The source losses in FIO6 follow directly. The true KKT masses obey
m_b t_b=Z_(b,n+f) and m_f t_f=Z_(b,f); equal-tail balance then gives
m_n t_n=Z_(b,n+f)-Z_(b,f). In particular the far tangent is not erased.

The far likelihood event is a half-space. At the blue receiver
h=A/4 its boundary distance is at least A/4 plus a fixed positive
margin for large A; at the near-red receiver h=A the complementary
distance is already a fixed positive multiple of A. Thus FIO10--11
hold with exponent 1/32, which is strictly stronger than the selected
L=exp(-A^2/64). The weighted far cost and tangent satisfy the stated
Gaussian Hellinger bound. The near blue/red probabilities and their
first two center derivatives are uniformly controlled. These facts
give E comparable to L, not merely an upper bound.

## All-mark receiving sublevels

At the blue source, lowering the height inside [0.5-L,0.5] changes
the old cost with slope P(E_m union E_f), uniformly positive on the
fixed local neighborhood. The O(L h^2) downward correction therefore
pays the complete paired center curvature. The height 0.5-L costs
only the far likelihood tail, and height 0.1 costs zero everywhere.
The even convex interpolation keeps the paired sublevel exactly.

At the near-red source, the local cost in [0.5,0.5+L] is
(v-0.5)P(E_b), so the analogous local correction works. Height 0.5
has zero old loss. On the positive large-mark side, even height 0.9
costs only E_f^c, uniformly exponentially smaller than the source
cost once h>=A. The asymmetric upward transition therefore stays
in the paired sublevel on every mark.

At the far source, both nonzero-loss decisions have thresholds below
0.8. The local height derivative is exactly P(E_b union E_m), and
the Gaussian half-space second derivative costs at most A^2 times
that probability. The O(A^2 h^2) correction on the 1/A scale pays it.
Interpolation to the universally zero-loss height is legitimate.

In each interpolation the SAME even interpolation parameter is used
at h and -h, and each endpoint PAIR is feasible. Convexity of the
two receiving costs consequently preserves A_j<=0. This detail is
essential and is present in the candidate.

## Original current and complete tails

With the paired generator convention, the material term is
-(1/2)m_j k_j t_j int D_j. This agrees with FIO19. The physical
receiving term is nonpositive for every positive auxiliary row.
For bounded rows, all integrals are ordinary absolutely convergent
ones at this smooth snapshot; if a wider row class permits an
infinite negative term, the sign is only stronger and no positive
infinite subtraction is needed.

The blue and near-red paired-curvature integrals are respectively
bounded by C(L+A^-sigma) and bounded below by c A^-sigma-C L.
The weighted far term is at most A^sigma times a Gaussian-small
overlap. Hence choosing ONE sufficiently large finite original
contrast before A grows gives the strict negative polynomial margin.
No auxiliary row size appears in this conclusion.

The unweighted squared-increment estimates in FIO22 also follow:
the blue and near profiles change only by O(L h^2) locally and by
O(1) only at marks of scale A; the far profile has scale 1/A but mass
exp(-A). This yields C(A^-sigma+L^2). The corresponding absolute
paired-curvature estimate is C(A^-sigma+L).

## Common-field and transformation scope

Distinct spatial slices make the three complete velocity profiles
compatible with one smooth field. The original material time jets
can be assigned on that common field at the snapshot; the candidate
does not claim a later-time solution. A free kinetic chart also
makes clear how a bounded smooth time extension can realize a
bounded material jet without treating v.partial_x as a bounded
ordinary time derivative.

The separate affine offsets of the active coordinates and thresholds
preserve every actual axis loss, scale the current and risk by s,
and leave the KKT tangents unchanged. Thus the near-cap rescaling
does not invalidate the counter. A nonlinear convex transformation,
however, has the extra original Bregman birth; the candidate
explicitly retains this as a separate obligation.

FIO28 therefore rules out the unrestricted instantaneous current
promotion, including a selector based on the full backprojected
physical cost. It does not establish occurrence in the actual
near-cap native investigation or on its fixed future strip, and
does not refute the authoritative regularity target.
