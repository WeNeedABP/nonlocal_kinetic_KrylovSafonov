# Independent audit of VCE34

Date: 20 November 2026. Auditor: `/root/kinetic_mollification`.
Candidate: `notes/duality_velocity_convex_envelope_kinetic_source_countertest.md`,
exact **e0873efc0dbc2d4b43f838bd0aa755e733722111**.
Verdict: **NO_GAP_FOUND in the stated auxiliary countertest.**

I read the complete candidate and independently reconstructed its
constant-semigroup calculation. This audit does not re-audit the older
CFL/VPE sources cited for context; the candidate's example is direct.

For f(x,v)=2-cos(x)exp(-v^2), both v partial_x f and the complete
stable velocity action are bounded. The latter follows from a bounded
second derivative on small marks and a bounded test on large marks.
Dynkin therefore gives ||P_hf-f||_infinity<=h||Af||_infinity for this
specific test. The time sign in H=P_(T-t)f is correct, giving the
exact source-zero equation (partial_t+A)H=0.

At zero remaining time, the velocity infima at x=0 and x=pi are 1
and 2. The uniform semigroup bound preserves this nonconstancy at
small positive lag. Near x=pi/4, the original minimum at v=0 is
strict, has positive second derivative, and has a positive gap
outside a fixed small velocity ball. The same uniform bound traps
all new minimizers there. Differentiating the explicit kinetic
representation uses h partial_x+partial_v for an input velocity
derivative. Bounded smooth derivatives and Levy continuity justify
uniform convergence on compacts. Strict convexity and the implicit
function theorem then give the stated unique smooth minimizer and
positive spatial derivative of its value.

Every global convex minorant of a bounded-above velocity function is
constant. More generally the same conclusion holds under sublinear
upper growth, since a nonzero supporting affine slope would violate
that growth on one ray. Thus both displayed global velocity convex
envelopes are precisely the velocity infima. Their kinetic source
contains the genuine v partial_x m term and cannot inherit a finite
global upper source bound when partial_x m is nonzero.

The optional smooth sublinear coercive P is nonnegative and zero on
the minimizer ball. It therefore leaves the relevant infimum and its
spatial derivative unchanged. Its complete stable action is bounded
by the original small-mark second derivative and large-mark beta-Holder
estimate, with beta<sigma. This verifies the coercive variant without
adding an unrecorded drift or tail truncation.

The example is smooth and has a constant admissible row. It disproves
the particular operation 'take the global velocity convex envelope and
retain the same kinetic source.' It does not disprove the target or a
dynamic finite-tree construction with its actual matched transport
and receiving costs retained.
