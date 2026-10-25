# Root review of the storage and feedback-excursion probes

Date: 25 October 2026. Reviewer: root.

CANDIDATE_VERSION: US1--US3 in `uniform_switching_20261025.md` and
FE1--FE3 in `feedback_excursion_20261025.md`. The complete US source at
this review is recorded by the hash appended below; the FE source is
`6f3ae98d54ccb257ee4d9e84dcf21deb4d69fb20`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Root whole reconstruction of the named
mathematical sections. The US/FE author is a separate agent. Root supplied
the feedback-manifold question and read progress messages, so this review
does not have fresh-context independence. I read all of US1--US3 and all
of FE1--FE3, checked the algebra and construction scope, and inspected the
stated scalar reset/doubling mechanism. This is not formal verification.

SCOPE_CHECKED_AND_NOT_CHECKED: The exact smooth finite-moment identity,
the actual constant-full-stable instantaneous diagnostic, and the complete
pure-excursion and entrance-hazard calculations. The finite-grid numerical
experiments are outside this verdict. No UTA estimate, feedback coupling
through its singular manifold, or full-target conclusion is checked.

VERDICT: **NO_GAP_FOUND in the named auxiliary mathematical claims.**

## US reconstruction

For positive smooth m and theta, mass conservation gives D_t log m=-u_x.
The pressure equation with p=m theta gives

    m D_t theta = A-c3_x-2m theta u_x.

Subtracting twice the logarithmic mass equation cancels compression
exactly. Integrating the mass-weighted material derivative over the torus
leaves integral A/theta - c3_x/theta. Integration by parts gives the
displayed sign -integral c3 theta_x/theta^2. No derivative of k appears.
The stated finite second jump moment is needed for this polynomial model;
the proof does not silently apply it to the full stable tail.

For the actual full-kernel diagnostic, integration by parts three times
gives the stated moments of rho_1=-b''' and rho_2=b''. Their zeroth and
first moments vanish, their only relevant nonzero next moments are
integral v^2 rho_2=2 integral b and integral v^3 rho_1=6 integral b.
The supports lie where rho_0 has a positive minimum, so one fixed positive
epsilon makes all initial densities nonnegative, independently of n.
Their total mass is one and theta remains uniformly positive.

The derivative theta_x=-epsilon a n sin(nx) makes the signed heat flux
equal to positive c_* n. Periodicity makes the remaining integral
independent of the positive integer n. Reversing the odd perturbation
changes this sign and no positivity or moment bound.

For compactly supported smooth tests equal to 1,v,v^2 on the initial
velocity support, the initial transport fluxes are exactly the ordinary
next moments. Their collision sources are bounded uniformly in n because
the full stable operator on each fixed bounded smooth test is bounded:
split the centered-difference integral into a Hessian-controlled small
part and a bounded tail. The logarithmic entropy's partial derivatives
with respect to its three tested moments are uniformly bounded at the
initial data. Thus these source contributions are O(1), whereas the
transport term is exactly the calculated signed c_* n. Fixed-n local
continuity keeps the tested moments in the domain of the logarithm when
taking the initial derivative. The explicit additive stable kinetic law
justifies that derivative. This proves the claimed instantaneous
diagnostic and does not control or refute its time integral.

## FE reconstruction

At level 2^n d the probability of being reached before absorption is
2^(-n), and the total event rate is
2 c_sigma lambda a^sigma |2^n d|^(-sigma). Their product with
|2^n d|^p gives exactly FE1.2. There are N=ceil(log_2(R/|d|)) levels
before the exit. Therefore the exit probability is exactly 2^(-N),
between |d|/(2R) and |d|/R with the displayed strictness. Geometric
summation gives all three cases of FE1.3, including the logarithmic
endpoint. The linear first-area dependence on |d| is real; replacing it
by an entrance-size power 1+sigma uniformly in R would omit the rare
large doubling sequences.

Integrating these pure-excursion costs against the residual envelope is
also literal: for first area the integrand is proportional to w^(-sigma),
and for duration it is w^(-1) below order one, w^(-1)log(R/w) at order
one, and w^(-sigma) above it. These establish precisely the stated
divergences. The candidate explicitly does not identify interacting
residual excursions with an independent sum.

Away from X=0, if r=|X|^(1/(1+sigma)) and Xdot=V, then

    d[sign(X)r]/dt = (1/(1+sigma)) r^(-sigma) V.

Substitution of V=q-b sign(X)r proves FE3.1. On q=0 its value is nonzero
for X!=0, and the ordinary no-event flow has |q(t)| proportional to t
at entrance. Integrating |q(t)|^(-sigma) proves that the proposed ordinary
next-event construction has no positive first waiting time for sigma>=1.
It does not exclude a process built by a different entrance construction.

At nonzero q the small-power jump estimate and the explicit deterministic
drift give FE3.2. For X>0 on the adverse side q<0, the ratio of the
positive drift to the negative reset term is

    (bp gamma/kappa) (b+z) z^(sigma-1),  z=|q|/r.

This proves the stated near-manifold distinction at orders above and
below one. It supplies neither a boundary law at q=0 nor a whole-state
contraction. The exact target remains unresolved.

SOURCE_AND_HYPOTHESIS_CHECKS: The scalar reset/doubling marginals and
small-power sign are the explicit formulas in SCP2--SCP3, already
reconstructed in `phase_capture_audit_20261025.md`; no sticky continuation
from that scalar theorem is imported at a moving feedback target. No
nonstandard external theorem is needed in these calculations.

US source at review: `b1d59eb8277cc8278bc98f6d799eccb31d6ef50a`. Only US1--US3 are covered; later numerical material is excluded.
