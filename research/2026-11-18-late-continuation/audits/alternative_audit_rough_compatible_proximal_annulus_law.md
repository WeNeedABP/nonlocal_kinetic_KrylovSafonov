# Independent audit: a full stable law for a nonsmooth compatible envelope

Date: 2026-11-18 UTC. Auditor: `/root/alternative`.
Reviewed source: RAP31 v1,
`../notes/native_rough_compatible_proximal_annulus_law.md`,
blob `c36219c1b3a1268f013533646b0dfad25025a5e7`.
Verdict: **NO_GAP_FOUND at the stated global bounded-classical scope**.

The complete source was read. I independently reconstructed the
finite-annulus route before its final writing and then checked the
written theorem against all its hypotheses. The exact CPB v2 and
FPR continuous-generator/pasting sources cited in RAP were reread
in full for FGP31 during this same run. PJL and VPJ are my sources;
their exact hypotheses and signs were checked again here.

## 1. No differentiable selector is hidden in the drift calculation

Bounded nonnegative h bounds the quadratic penalty of every true
minimizer by M. In free offsets a,d, this is a fixed compact offset
set independent of the center. The bounded classical first
derivatives therefore make each candidate locally, indeed globally,
uniformly Lipschitz in the center and time at this fixed stage.
The envelope inherits continuity and Lipschitz bounds without a
unique minimizing branch.

Along a finite free flight, U is absolutely continuous. At any
time where its directional derivative exists, every active smooth
candidate H lies above U with equality. The ordinary one-dimensional
derivative of H-U vanishes there. Hence the free-flow derivative
equals Th at EVERY active original contact. No source is assigned
to a mean, selector derivative, or completed point.

## 2. The finite-annulus source and full curvature constants

For each real velocity mark the literal candidate has the same
compatible penalty, so G>=0 and

    delta_w^2 h=delta_w^2 U+G_w+G_-w.

On |w|>r the q_U margin row gives the exact lambda A_U^(>r)/4
gain against any original k in [lambda,Lambda]. The original h's
deleted inner generator is bounded by its GLOBAL velocity Hessian
times r^(2-sigma). No envelope Hessian is estimated.

The reserve lambda A_U^(>r)/4+integral_(>r) kG dominates

    (lambda/8)[A_U^(>r)+A_h^(>r)(true contact)].

Replacing A_h^(>r) by its full value costs another uniform
O(r^(2-sigma)). Taking the minimum of R+lambda A_h/8 over genuine
contacts therefore yields RAP8 with the displayed simultaneous
center and original-contact curvature terms.

## 3. The intermediate laws and the sigma<=1 issue

The truncated intensity has finite total rate, and bounded-rate
thinning constructs a piecewise-free actual process. Its finite
mark law is increment even; compensation of bounded symmetric
inner annuli is zero. Large marks remain uncompensated in the
standard convention, so no first moment of their sizes is needed.

The chain rule is applied to bounded U on finitely many free-flight
pieces. The truncated U jump generator is bounded by a constant
depending on r. RAP8 thus bounds the positive free-flow derivative
by such a constant. The finite-jump path identity, bounded U, and
finite expected jump count then bound the negative free-flow
variation in expectation. This justifies the finite-law source
expectation even when sigma<=1 and E|C| need not be finite.

## 4. Exact full-law passage and the contact cost

Uniform upper stable-row small-bracket and large-jump estimates
give tightness; they do not require a lower bound on the deleted
inner rows. The full q_U row is continuous at every nonzero mark,
bounded and increment even. Compact smooth-test generators are
continuous and the truncation error is uniformly O(r^(2-sigma)).
The limit therefore has the EXACT full q_U martingale problem,
kinetic transport, and no extra Brownian covariance. It has no
fixed deterministic-time jumps.

The contact cost ell is lower semicontinuous: minimizing contacts
for converging centers stay in a common compact, their limits are
true contacts, and R and A_h are continuous. This is the correct
minimum orientation for Fatou. At each fixed rho>0, the truncated
center curvature A_U^(>rho) is bounded and continuous because U
is bounded and continuous and the outer mark measure is finite.

On a Skorokhod realization the paths converge at almost every
physical time. Fatou handles ell, ordinary bounded convergence
handles the fixed-rho center curvature and deterministic-time U,
and monotone convergence in rho recovers the full A_U. Thus finite
occupation of A_U is a conclusion of the actual-law budget, not
a prior pointwise regularity assumption at Maxwell corners.

The optional expression of ell by a Borel true-contact minimizer
uses the ordinary measurable compact-valued minimization theorem;
the compact graph and continuous receiver cost provide its stated
hypotheses. This selection changes neither the center law nor the
already proved cost estimate.

## 5. Exact limitations of this audit

The global source inequality, bounded h, bounded classical
derivatives, continuous nonnegative R, and compact entrance are
material hypotheses. I have not imported a local original source
box, an unbounded native barrier, a common two-color row, or an
overlap theorem. FGP31 is the separately proved finite-grid route
with honest local-source stops.

RAP v1 explicitly states a deterministic-time expectation budget.
An honest optional-stopping application can be obtained by also
passing the conditional finite-annulus inequalities against
bounded nonnegative past-cylinder tests, then proving the resulting
class-D supermartingale statement. That short extension was sent
to the source author, but is not silently included in this v1 audit.
In particular a first-record receiving budget must cite that
extension or supply its own stopping justification.

## Version-2 applicability: conditional source and full receiving gaps

The complete v1-to-v2 change was read. The exact reviewed v2 source
is blob `fb217c8fcd68b05fd27c8e870c62a6fc3f8f8e52`. The v1 audit
bytes are preserved under `../versions/`. Verdict remains
**NO_GAP_FOUND**, including the added Section 5.

For each finite-annulus law, multiply its source inequality over
[s,t] by a bounded nonnegative continuous function of finitely many
past states. Along the same Skorokhod subsequence these multipliers
converge at deterministic times, since the limit has no fixed-time
jumps. Bounded U handles both endpoints, while Fatou applies to
the nonnegative multiplier times the nonnegative costs. Continuous
past-cylinder functions determine the past sigma field; the usual
monotone-class extension and right-continuity then yield the stated
supermartingale in the augmented filtration.

Its absolute value over bounded stopping times is dominated by
M+(A+C_epsilon)T plus the terminal nonnegative cost. RAP4 already
pays the expectation of that cost. This proves class D and makes
RAP11 an honest optional-stopping consequence, with the literal
receiving U retained. The source hypothesis remains GLOBAL.

For the predictable Borel true-contact selection attaining ell,
RAP6 gives the nonnegative paired gap identity. On actual occupation
where A_U is finite,

    integral G nu <=(A_h+A_U)/2.

Positive compensation then bounds the stopped sum of all true
receiving gaps by q_+/2 times the integral of A_h+A_U. The same
RAP11 source budget bounds that integral by 8/lambda times its
right side. Thus the constant 4q_+/lambda in RAP13 is exact.
This is a structural multiple of one already paid budget, as
explicitly stated, and is not an independent additional reserve.

The selector is evaluated at the predictable sending state; the
actual marked receiver is used in U_post and G. A record acceptance
depending on the true mark and an independent own coin is compatible
with this positive compensation. A candidate receiving estimate
must still combine it with that record's honest U_post stopping
bound. No source is evaluated at a completed noncontact point.
