# Review of the kinetic Moreau collision budget

Date: 25 October 2026. Reviewer: root.

CANDIDATE_VERSION: MCB1--MCB4 and the stated scope in
`moreau_contact_budget_20261025.md`, frozen Git blob
`4ce786bebe89eeb2e6cb79a6a9273a148d2ffe5c`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Whole-source reconstruction by a
different agent from the author, with shared conversation context.
Root supplied some surrounding contact-transfer questions and received
the author's progress messages. This is not fresh-context independence,
formal verification, or external expert certification. I read the full
candidate and independently checked the matrix algebra, layer-cake
change of variables, logarithmic summation, and equation integration.

SCOPE_CHECKED_AND_NOT_CHECKED: Every numbered assertion MCB1--MCB4 for
the stated normalized bounded classical function and compact interior
centers. Later extensions with time in the envelope are not included.
No inverse contact-map estimate or Holder conclusion is reviewed.

VERDICT: **NO_GAP_FOUND in the complete stated auxiliary result.**

## Matrix and contact calculations

Writing beta=1+sigma/2 and gamma=1+sigma gives
c gamma-beta^2=beta(2-beta)/2=(1-sigma^2/4)/2>0.
Also c>1. Factoring the diagonal powers of kappa out of A and kappa A'
reduces their comparison to two fixed positive matrices. The inverse
velocity block is exactly c/((c-1)kappa). The linear continuation above
b retains this inverse-block formula and matrix monotonicity.

The bounded penalty cost confines every possible maximizer for kappa<=b
to the original classical region. Thus the arbitrary bounded extension
is never differentiated at a contact. On any scale interval bounded
away from zero the envelope is locally Lipschitz, including in time.
Differentiability in z makes its maximizing point unique. Differentiating
the cost yields y=z+A p and U_kappa=.5 p A' p. The time derivative equals
f_t at this contact, and the difference of the transport velocities is
p B A p. Direct block multiplication also verifies MCB1.6, including
both signs. No coefficient derivative occurs.

## Layer cake and logarithmic averaging

At the contact, averaging the two competitors y+(0,w) and y-(0,w)
cancels the linear penalty terms. The remaining difference Q_kappa-Q_h
is nonnegative; it is not estimated in absolute value. The positive
centered difference is at most C0 |w|^2/kappa. If it exceeds r, taking
h=4 C0 |w|^2/r gives h>4 kappa and U_h-U_kappa>3r/8.

The radial substitution rho^2=h r/(4 C0) changes
rho^(-1-sigma) d rho to a fixed multiple of
h^(-1-sigma/2) r^(-sigma/2) dh. Integrating r between zero and the
smaller of 4 and 4(U_h-U_kappa) gives exponent 1-sigma/2>0.
All uses of Tonelli involve nonnegative integrands. This proves MCB2
without an assumed continuity of the exterior data or radial kernel.

For V(l)=U_exp(l), monotonicity and oscillation at most two imply
integral_A^B [V(l+r)-V(l)] dl<=2r, also when r>B-A.
Jensen with q=1-sigma/2 gives L^(1-q)(2r)^q. The exponential
weight exp(-sigma r/2) is integrable on [log 4,infinity), so the
claimed C L^(sigma/2) bound follows. This is uniform at each center.

## Use of the full equation

The truncated extremal inequalities have continuous left sides in
the interior classical region. Their almost-everywhere validity with
the essential source bound therefore extends to every potential
contact point. The omitted tails have a fixed bound under the stated
normalization. This justifies both inequalities MCB4.2 without pulling
an exceptional base-point set back through a possibly singular map.

Block scaling gives
kappa^(sigma/2) |p B A p|<=C p A p<=C kappa p A' p.
Its logarithmic scale integral is at most C(U_b-U_a)<=2C.
The remaining transport term is the weak transport derivative of
Theta=integral_a^b kappa^(sigma/2) U_kappa d kappa/kappa.
It has magnitude at most 2 b^(sigma/2)/sigma before differentiation.
Since div_z(Bz)=0 and psi is compactly supported, integration by parts
gives exactly the T psi term in MCB4.1. Combining the first extremal
inequality with the positive-collision bound controls N. Only then
does the second extremal inequality control the absolute value of Tf.
Taking an absolute value of TU prematurely would be invalid; the
candidate does not do that.

All local Lipschitz and Fubini arguments are on a>0. The final bounds
are independent of that lower scale. The measure in MCB4 is center
Lebesgue measure, not image measure at the selected contacts. This
distinction is indispensable: the proof does not obtain a phase-space
occupation estimate or a bound on oscillation. Applying the construction
to -f gives the lower-contact counterpart with the same scope.

SOURCE_AND_HYPOTHESIS_CHECKS: Only elementary convex-envelope
differentiation, matrix algebra, Tonelli, Jensen, and weak integration
by parts enter the displayed proof. The original arbitrary measurable
increment-even coefficients enter through their extremal bounds. No
external kinetic regularity theorem is used. The full target remains
unresolved.
