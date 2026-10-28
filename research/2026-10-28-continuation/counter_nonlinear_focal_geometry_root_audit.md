# Root audit of nonlinear focal geometry

Date: 2026-10-28. Reviewer: /root.
FROZEN_SOURCE_GIT_BLOB: b4ab23a6aa08ded5f4a084b6e9e8d3825de3c646
VERDICT: NO_GAP_FOUND in the stated one-dimensional scopes.

The reviewer read the entire source and checked each proof independently.
The NFG2 construction requires strict contrast lambda<Lambda, because its
smooth coefficient must remain inside the prescribed interval near a_0.
This was missing from the original version and is now explicit. The other
three assertions do not require strict contrast.

NFG1 splits the actual jump measure at a fixed small delta. The far part
has finite intensity even if the transformed jump size is unbounded. The
near part is controlled by differentiability, and the order of limits is
correct. Zero image jumps are ignored. A lower stable tail of the original
order is incompatible with the displayed vanishing normalized tail.

For NFG2, differentiation under the remote-support integral gives exactly
-(1+sigma) integral eta(u)|u|^(-1-sigma)du. The quotient defining a(v)
has a smooth removable singularity at zero and stays strictly between
lambda and Lambda on a sufficiently small neighborhood. The inverse
additive clock produces the actual generator a(v)L_0. Before the exit,
the generator of x+psi(v) vanishes; at the exit X remains continuous and
psi is bounded, so the stopped local martingale is bounded on each fixed
time horizon. Its nonzero transformed jumps have finite intensity, since
they must reach the remote support of psi. This does not erase their
compensating drift, and does not create a stable operational clock.

NFG3's right-essential support E^+ is a deterministic Borel set, expressible
using positive integrals of 1_E on every right interval of rational length.
E minus E^+ is null by Lebesgue differentiation. On a single full-probability
path event, right continuity upgrades almost-everywhere vanishing on E to
vanishing at every time in E^+ before the terminal endpoint. The annular
jump count therefore is zero, and its predictable compensator is exactly
the stated nonnegative receiver integral. Stable positivity and continuity
give every receiver velocity; full spatial support and a countable dense
receiver set give every x. No conditioning on survival occurs.

For NFG4, after the first receiver argument the whole velocity generator
vanishes, including remote jumps. At density points of the full-measure
time subset, differentiability in t makes the temporal derivatives of
F(t,x,v)-F(t,x,v') zero. Continuity and countable dense sets justify the
simultaneous identities. Thus the actual zero-drift hypothesis becomes
the continuous identity F_t+v F_x=0 along the law. Applying NFG3 again and
varying v forces both derivatives to vanish. The assumed actual drift,
integrability and full-branch focus are essential; none follows merely
from positive focused mass. These results do not establish arbitrary
Borel spatial-label rigidity or a counterexample to the saved target.
