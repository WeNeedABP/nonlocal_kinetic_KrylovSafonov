# Root audit of the quadratic-shear envelope probe

Date: 3 November 2026. Reviewer: /root.
Source: counter_quadratic_shear_envelope_probe.md,
89e221ac6b17802de1bcc59cd37ce342ae888d89.
Verdict: NO_GAP_FOUND in QSE1--5 as an exact contact calculation and
an obstruction to DISCARDING its receiving slack. It is not a theorem
that no sharper envelope argument can work.

Comparison with v=0 gives A|v|^2<=2M at every optimizer. Under Ar^2>8M,
the optimizer is strictly within the half-radius ball and retained
receivers with |w|<=r/2 stay in the original envelope domain. Differentiating
the joint contact at fixed y gives f_vj=2v_j(phi_yj+A) for the upper
envelope, with the opposite penalty sign for the lower one. At a past-time
upper contact, the left time derivative of the touched difference is
nonnegative, giving the displayed Tf>=phi_t+v.grad phi. The lower contact
has the opposite inequality.

The exact receiving argument is x+(v+w) squared coordinatewise, hence
z_v(w)=2v odot w+w odot w. The envelope comparison proves R_+>=0 and
R_->=0 with exactly the signs in the source. Their first derivatives at
w=0 vanish by the contact identities, giving individual O(|w|^2)
integrability for sigma<2. Increment-even pairing cancels the penalty's
linear mark term; the positive quadratic penalty and the negative upper
slack remain, as in QSE6. Both reverse correctly in QSE7.

The source first bounds the TRUE outer tail and extends only locally
continuous inner extremal inequalities to the contact. Its auxiliary
pointwise row is therefore legitimate even if h was specified only
essentially and the true exterior is merely bounded. It is not silently
sampling an arbitrary Borel h on a null fiber.

The exact radial integral of |w|^2 nu over the retained ball gives QSE8.
The tail and penalty costs are M r^(-sigma) and A r^(2-sigma).
Choosing r^2 comparable to M/A under the strict pinning constraint
gives M^(1-sigma/2) A^(sigma/2), with no vanishing pinning gain.
For f=phi=0, the upper slack equals A|w|^2 and cancels the penalty
exactly, so this is correctly identified as a cost of relaxation,
not a lower bound on actual forcing.

At any nonzero optimizer velocity, a cone in a nonzero component gives
|z_v(w)|>=c|v_j||w| for sufficiently small marks. Its first absolute
moment diverges for sigma>=1, including the logarithmic endpoint.
The even compensated operator still exists. It is simply outside QSH's
finite-variation positive-orthant hypothesis. The different upper/lower
optimizers, transport terms and unboundedly large relaxed error have not
been combined into an unproved equation for one scalar envelope.

The calculation therefore correctly records the precise limits of this
probe. The unrestricted target remains unresolved.
