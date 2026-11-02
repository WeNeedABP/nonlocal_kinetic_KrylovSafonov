# Independent audit of the state coefficient for the focal inverse clock

Date: 2026-11-02. Auditor: /root/rank_source.
Source: `direct_focal_clock_state_closure.md`, frozen
9dc315e88a3cfe07050297bd4f02e9b47810d531.
Verdict: NO_GAP_FOUND in the selected extreme-law scope, conditional
on the already audited FSI/PSC/SEB and EOS inputs.

The uniform level is revealed independently at time zero. First
hitting it after a specified actual source is a stopping rule; retaining
only a hit strictly before the actual cohort exit is measurable at
that hit. Levels at either endpoint have zero sampling probability.
Strict increase of the continuous level path gives its continuous
Lipschitz inverse, and Fubini pays inverse differentiability at the
sampled level.

The left inverse quotients are past measurable. At an interior hit,
right continuity of the actual velocity and the open stopped band
give a nonzero future interval still inside the cohort. The right
inverse quotients can therefore be read from the deterministic chart
and the actual future phase segment alone. Their common limit is
independent of the earlier source index and earlier cohort age cap.
Clamping the future version to [0,1/b] gives the bounded common
variable required by EOS.

Conditional independence of that future version and its past version
given (t,X,V) makes its conditional variance zero. Mixing countably
many source indices and bounded integer level windows in the same
legally enlarged filtration gives a single Borel coefficient on the
whole actual level occupation. This step requires neither ambient
differentiability of the spatial chart nor an ordinary-time density
for the level occupation.

The identity for the crossing share follows by substituting the
inverse Radon--Nikodym derivative in dy=(V+G)dt+dN. The optional time
change then gives exactly the drift W a and jump compensator a k^f.
Its source and exit terms have the signs stated in FCS11--12. The
whole graph constrains only p=a rho, because it is an ordinary
physical-time statement.

The retained limitation is material: the state speed can be zero,
and the ambient formula q/(c+W-Q_t) is not established on a singular
occupation. One additional actual-path property is available without
any new theorem: the inverse physical clock is strictly increasing,
so its nonnegative speed cannot vanish almost everywhere on an
entire nonempty level interval traversed before exit. It can still
vanish on a positive-measure set with no interval. This distinction
does not by itself prove active-occupation absolute continuity.
