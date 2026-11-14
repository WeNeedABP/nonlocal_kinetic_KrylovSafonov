# Independent audit of exact velocity-fiber transport

Date: 2026-11-14 UTC. Auditor: /root/covariance_gate.
Verdict: **PASS within the stated conditional-moment and trace scopes.**

Audited source: `../notes/conditional_velocity_fiber_dispersion_and_exact_transport_coercivity.md`,
FVC version 1, exact blob
`51672f7ed7c6f88610ddb4c0b660290f45356397`.

The absolute optimized cost is attained at every median of p.V.
Its integrated-tail formula uses the distribution function only
up to a Lebesgue-null set of atom locations. The centered bounded
dual is exact: the sign relative to a median can be balanced on
the median atom, and its pairing equals the absolute deviation.
The independent-pair inequalities follow in the two stated
directions from the triangle inequality and from averaging a
random candidate center. The seminorm, kernel, continuity, and
fixed-law positive minimum conclusions then follow as written.

For squared cost, completing the square gives the exact conditional
covariance matrix. The rare-tail example has variance one and
absolute median deviation sqrt(epsilon), so it correctly separates
squared coercivity from a uniform absolute estimate. The slab and
two-sided-mass sufficient conditions give their lower bounds
directly, even when the corresponding extended moment is infinite.
The bit witness in FVC9 has zero mean, absolute value at most one,
and covariance exactly min(pi_0,pi_1)(m_1-m_0), with its stated
directional limitation.

Disintegration over the exact (t,x) fiber makes the transport
inequalities pointwise algebra. They do not require differentiating
a population density or choosing a globally consistent minimizing
time derivative. A common spatial field has zero action under
every conservative velocity jump generator, including its canonical
velocity drift, so the displayed transport is indeed its full
kinetic generator. At a literal product birth, the positive fixed
Student receiver supplies structural mass in the two indicated
balls in every direction. The resulting spatial coercivity is
valid, conditional on actually having the full-generator source
trace. No value approximation is used to invent that derivative
trace or to propagate the product fiber.

Finally, CGL and CGQ prove their residual projection and likelihood
bounds on each parent and each graph branch before mixing colors.
Restricting to one branch therefore preserves the same all-age
all-phase likelihood-spread conclusion. Its exact velocity given X
is nevertheless a point mass, so both conditional covariance and
absolute fiber dispersion vanish. The separation in FVC17--18
is thus a direct proved corollary, with compact support and every
phase moment finite. The two-branch equal-weight fiber instead
has median deviation D|p|/2 and variance D^2/4, recovering SGL's
transport lower bound exactly.

No correction is required. The source distinguishes exact spatial
fibers from blurred phase posteriors and retains the missing
actual source-generator trace. It makes no native-law or target
counterexample claim.

Exact-source rebind: the source author clarified only FVC6 by placing
the square explicitly INSIDE the expectation. The displayed covariance
identity and its proof were audited with that intended interpretation;
no mathematical argument or other source formula changed.
