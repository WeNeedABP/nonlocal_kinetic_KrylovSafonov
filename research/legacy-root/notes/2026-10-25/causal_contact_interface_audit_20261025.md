# Review of the causal envelope and its nonlocal fiber interface

Date: 25 October 2026. Reviewer: root.

CANDIDATE_VERSION: CCE1--CCE4 in `causal_concave_envelope_20261025.md`,
frozen `a8e05967a60e1445c4d611c3e30fcb98b4a2068f`; and complete CNC1--CNC4
in `causal_nonlocal_contact_interface_20261025.md`, frozen
`ced858db1684c7b93219abd050586c2ef9523382`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Root whole reconstruction of both
sources, written by a separate agent. Root proposed the geometric
product benchmark and corrected an initially overbroad interpretation
of the low-exponent obstruction. The dynamic-envelope idea originated
in discussion with the backward-coupling worker. These dependencies and
shared context preclude a fresh-context independence claim. This is not
formal verification or external expert certification.

SCOPE_CHECKED_AND_NOT_CHECKED: The finite-tree envelope, its continuity,
smooth complementarity, local comparison, subcritical obstruction, and
the full stated smooth conditional nonlocal fiber bound. The critical
logarithmic example in a separate file is not included. No nonsmooth
Monge--Ampere measure, geometric finite-exponent estimate, or Holder
theorem is checked.

VERDICT: **NO_GAP_FOUND in these stated auxiliary scopes.**

## Finite-tree construction and complementarity

Backward waiting and finite barycentric splitting preserve the claimed
bound, initial trace, spatial support and terminal mean velocity.
Prepending either operation gives precisely the causal or concavity
constraint. Induction from terminal leaves proves minimality against
every admissible majorant. At an extreme boundary velocity all children
with nonzero weight must have that same velocity, so the zero boundary
trace is preserved.

For interior velocity continuity, the affine map S in CCE2 fixes the
required barycentric root, preserves all splitting identities, and maps
the closed ball into itself. Each waiting displacement changes by at
most its duration times 2R delta. Summing along a branch costs at most
2RT delta, independently of tree depth. The uniform modulus of the
compactly supported continuous obstacle then gives continuity, with the
reverse comparison obtained by reversing the two interior roots.
Time translation followed by trimming branches at time zero has only
uniformly small rewards on the trimmed branches. The displayed terminal
mean estimate at an extreme velocity proves the boundary trace.

The least envelope is continuous and satisfies its inequalities
distributionally as well as along lines. On a smooth open region where
the obstacle gap, T Gamma and the smallest eigenvalue of -Gamma_vv
are all strictly positive, a sufficiently small smooth compact bump can
be subtracted while preserving those inequalities. Outside its support
nothing changes. This proves exactly the smooth off-contact
complementarity; it does not define its product on nonsmooth sets.

At a smooth local-diffusion contact, the original Hessian is no greater
than the envelope Hessian and the transport derivatives agree. AM--GM
applied to T Gamma and the d eigenvalues times lambda gives CCE3.1.
The stated nonlocal warning is correct.

In CCE4, chi'_n>=n chi_n and |grad rho_n|<=1 give the causal sign.
The smooth positive-part approximation vanishes near the spatial
boundary and has amplitude approaching one at the peak. The product
is bounded by C n exp[-c n(1-t+|x|)] with constants adjusted for the
fixed exponent. Its q-th power integrates to O(n^(q-d-1)). Thus the
construction excludes q<d+1, and makes no assertion for larger q.

## Nonlocal source and gradient-image calculation

At a positive contact in B_r, all receivers are dominated by Gamma's
zero extension. For its central velocity the only positive centered
differences occur in the stated thin annulus. Comparing their upper
bound with the fully exterior negative tail gives
Lambda P <=(lambda/2)N_far <=(lambda/2)N.
Therefore M^+Gamma<=-lambda N/4. Contact transport equality and the
upper extremal inequality prove g>=T Gamma+lambda N/4.

The source is projected. For almost every (t,x), the smooth obstacle's
velocity-continuous extremal inequality holds for every velocity after
extending from its almost-everywhere set. Thus no exceptional source
fiber is evaluated in the subsequent a.e. spacetime conclusion.

For a=kappa R, the ball B_(4a)(v0) is strictly inside B_R. Its centered
negative differences are the sum of the two nonnegative supporting-
plane deficits W. Symmetry gives the factor one half in CNC3.1.
Removing the radial weight costs C a^(d+sigma). Jensen on B_a(y)
then bounds W on B_(3a)(v0), and convex secants bound its gradient on
B_(2a)(v0). This latter ball contains B_r. The resulting gradient image
of Gamma(B_r) lies in a ball of radius C a^(sigma-1)g.

The area formula gives its volume as the integral of the Hessian
determinant, without positive-Jacobian multiplicity: equal gradients
of a differentiable convex function force affinity on the intervening
segment, inconsistent with a positive definite Hessian at either
endpoint. The zero-determinant set contributes no determinant integral.
This verifies CNC3.3 with the exact R power.

Smooth complementarity removes all noncontact velocities from Q.
At a zero-valued interior contact, nonnegativity and differentiability
give zero transport derivative. Every remaining contact lies in B_r,
where T Gamma<=g. If at least one such contact exists it bounds the
entire relevant gradient image as above; otherwise J is zero. Thus

    integral_(B_R) (T Gamma)det(-Gamma_vv) dv
       <= C R^(d(sigma-1)) g^(d+1).

This is a full-fiber bound; replacing B_R by a central subball in a
geometric theorem would lose flat-center envelopes. The small support
of the obstacle is essential for the reduction of the full integral to
central contacts. The conditional smoothness of Gamma is also
essential here. Neither a nonsmooth passage nor a geometric height
estimate has been supplied by these calculations.

SOURCE_AND_HYPOTHESIS_CHECKS: The tail comparison is the explicit CFM
calculation, independently reconstructed here. Other ingredients are
finite-tree induction, convexity, AM--GM and the ordinary area formula.
The exact target's kernel hypotheses are preserved at the nonlocal
contact interface, but the localized obstacle and smooth envelope are
additional auxiliary conditions, not conclusions for arbitrary f.
