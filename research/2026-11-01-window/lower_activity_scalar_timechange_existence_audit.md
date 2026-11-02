# Independent audit of the scalar kinetic time-change construction

Date: 2026-11-02. Auditor: `/root/lower_activity`.
Source: `root_scalar_kinetic_timechange_existence.md`, STC1--3,
read in full on this date. Verdict: **NO_GAP_FOUND** under its stated
continuity-in-D hypothesis. No singular Lyapunov assertion is audited here.

For fixed y, b(.,y)=y/a(.,y) is continuous and globally bounded by
|y|/lambda. Its infimal convolutions are jointly Borel because the
infimum can be restricted to rational points. They are globally
n-Lipschitz, increase with n, stay within the same bound, and
converge locally uniformly in D to b(.,y). The last assertion follows
from continuity plus the global bound, or Dini on each compact set.

The pathwise Picard solutions are adapted because every iteration
uses only the stable driver up to the current time. Scalar ODE
comparison applies to the ordered right-hand sides even though
they need not be monotone in D. Their solutions therefore increase
with n. The common pathwise Lipschitz and range bounds yield a
continuous limit and uniform convergence on finite intervals.
For each fixed time on each driver path, local uniform convergence
of the coefficients at that fixed Y value gives convergence of
their values along the approximating D solutions. The integrable
pathwise |Y|/lambda bound then passes the ODE by dominated convergence.
No future-dependent subsequence or Peano selection is used.

The clock integral is continuous, adapted and strictly increasing
with deterministic slope bounds. Its inverse is a bounded stopping
time at every fixed physical horizon. Absolute-continuous change of
variables gives D'=Y exactly. Standard predictable compensation
under this bounded time change gives rate a(D_t,Y_(t-)) for the
stable jump measure. The Borel coefficient evaluated at the left
limit is predictable; replacing post by pre values changes only
pathwise countably many physical times and hence not the dt clock.
Symmetry preserves the zero truncation drift.

The same-tail hypothesis in the proposed continuous angular feedback
indeed makes b continuous through D=0 for every fixed nonzero Y.
At Y=0, b is zero and its magnitude bound supplies continuity at
the joint origin. This continuity hypothesis is material: arbitrary
Borel positive coefficients in a scalar time-dependent ODE would
not by themselves justify the infimal-convolution limit. The source
states the required hypothesis explicitly and satisfies it for the
specified feedback class.

Thus the lemma constructs an actual adapted weak kinetic law with
the claimed row, including the bounded-jump-driver variant. It does
not prove uniqueness, a phase-origin hitting theorem, or a generalized
Ito formula for a singular candidate potential.
