# Independent audit of VCP32 v1.1

Date: 19 November 2026 UTC. Auditor: `/root/alternative`.

Candidate: `notes/receiving_velocity_proximal_finite_domain_paths.md`,
Git blob `2cf0556cd4aa8f9ec357dc1e27e8d71b5031173a`.

Outcome: **NO_GAP_FOUND at the stated scope.** This audit concerns the
actual fixed-stage path construction and its native finite-fiber
consequences. It does not promote an exceptional crossing to an
occupation comparison or prove the target theorem.

## Source and path construction

I read the complete candidate, including the version 1.1 assumptions
that the reserve R is continuous and the receiving-growth bounds give
locally uniform full-tail domination. The original EPI32, LRS32, and
VPE32 statements used in this argument had already been read in full
in this continuation. VCP states independently the hypotheses needed
for its actual deterministic construction; no uninspected stochastic
selection theorem is needed.

At a true velocity minimizer, the two competitor inequalities at v+w
and v-w give `(delta_w^2 h)_- <= 2b|w|^2`; nonnegativity gives the
independent bound `2h(v)`. Splitting the radial integral at
`sqrt(h(v)/b)` proves the displayed full-tail bound, including its
constant. Adding `(lambda/4)A_h` to the original source leaves
`-(lambda/4)P+(Lambda/2+lambda/4)N`, so VCP4 has the correct sign and
coefficient. It retains the original, not the projected, receiving
curvature.

The Euler step uses a fixed original velocity competitor throughout
one straight flight. At a fixed classical stage, local compactness of
the minimizing velocities follows from the nonnegative height and the
quadratic penalty. The first-order remainder is then uniform on the
stopped compact set. It is therefore legitimate to apply the original
source before passing to a Young measure. The full curvature cost is
continuous on this compact set: its inner tail is uniformly bounded
by the local velocity Hessian, its bounded annuli by continuity, and
its outer tail by the stated uniform receiving-growth bound. The same
argument uses the newly explicit continuity of R. The closed contact
graph identifies the limiting Young measure's support.

The discrete height plus accumulated positive cost satisfies the same
sublinear integral inequality as its limit. Its Bihari bound confines
the contacts and removes the provisional height stop. The spatial
bound follows by integrating the bound on the contact velocities.
Neither the mean velocity nor an arbitrary solution of the convexified
inclusion is substituted for an original contact in the source. The
candidate correctly claims existence of one path/measure pair.

## Native limit and almost-everywhere fibers

The recovery sequence in VCP9 uses the already fixed simultaneous
spacetime Gamma limit. Its velocity penalty tends to zero at fixed b,
so the entrance cost is the exact finite original value. Uniform path
and contact compactness follow from the source bound before taking the
native limit. For any fixed path time, compactness of a chosen true
minimizer and the Gamma lower bound give VCP10. Letting this auxiliary
subsequence depend on the time does not change H or the limiting path.

For VCP12 I checked the varying-integrand passage. Uniform path
convergence implies `X_n(s_n) -> X(s)` whenever `s_n -> s`. The joint
Gamma lower bound therefore applies to every converging contact and
mark sequence. The winner measures have the same time marginal, and
the mark measure outside any fixed radius is finite. Nonnegative
Fatou/Portmanteau on compact sets, followed by increasing compact and
mark limits, gives the asserted receiving integral. No signed tail or
pointwise convergence of the prelimit fields is used.

Taking countably many radii tending to zero yields a common set of
full path-time measure. For a time in that set, one retained winner
has a finite translated receiving integral at every such radius. The
translated receivers exhaust velocity space up to one point, proving
that the exact original velocity fiber is finite almost everywhere.
This is stronger than merely finding one finite velocity, but remains
an almost-everywhere path-time conclusion.

## Limits of the conclusion

The candidate keeps the steering entrance term
`b|v_0-a|^2` when the known finite velocity is not a. It also keeps the
`C s^(1+1/sigma)` displacement contribution that does not vanish as b
increases. These qualifications prevent a free arbitrary-speed
steering conclusion.

A single transverse crossing can lie in the exceptional time set of
either path. The native logarithmic separation bound is integrable
near such a crossing, and the displayed finite curvature ledger alone
does not eliminate it. The final paragraph correctly retains an
occupation-dominated crossing family or a stronger off-contact argument
as a remaining obligation.
