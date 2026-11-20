# Independent audit: lower-reference Doob ledger with true contact potential

Date: 19 November 2026 UTC. Reviewer: `/root/kinetic_mollification`.
Candidate read completely: `../notes/duality_lower_reference_doob_contact_ledger.md`,
Git blob `206af0f133baba6efee7659c496d7d5bc6e9cfee`.
Complete analytic input LC `2a172912cb70fa9ffb7fe7673eddb36bd0008b90`
was authored here and independently audited at
`ed99e59fb8a840d5da04ac9770dfb24134199952`.
The complete current upper-reference normalization/source companion
`f703ca48fd31206e10fc6d41f8283c43878b4954` was also read; the proof
below checks the path-dependent-potential variation directly rather
than assuming it from a deterministic integrating factor.

## Verdict

**NO_GAP_FOUND in the fixed-stage actual-law, true-stop and forward
entropy scope.** The actual contact potential is retained on the
same changed law. No new common-component estimate follows merely
from this entropy direction.

## Reconstruction

The bounded nonnegative potential V=kappa S+E_cont is progressively
measurable along the explicit constant-ell reference. The constant-row
weak source input implies that h plus its potential compensation minus
the nonnegative h R_exp integral is a submartingale at every restart.
The finite-variation product with exp(int V) therefore gives precisely
the two submartingales in Section 2. Approximating the bounded potential
in the reference occupation measure is legitimate and does not change
the selected contact population.

H is bounded above and strictly below by deterministic positive
constants on the fixed interval. Its Doob--Meyer increasing process is
continuous: the reference filtration is quasi-left-continuous, the
deterministic field h is continuous, and the path potential is a time
integral. The domination `dA>=H R_exp dt` follows from uniqueness of
the predictable finite-variation part.

With C=int dA/H_-, integration by parts gives
`d(H exp(-C))=exp(-C)dN`. Thus D is a positive local martingale and its
deterministic upper bound makes it a true bounded martingale. Its
jump ratio is exactly h(receiver)/h(sender); the integrating factor
and C are continuous. L5 and the asymmetric velocity drift L6 follow.
The drift integral is absolutely convergent because W is Lipschitz
at this fixed stage, so the integrand is O(|w|^2) at zero. The row
ratio is bounded above and below, and its relative square action has
an integrable deterministic core/tail envelope. The stated direct and
inverse likelihood constructions are therefore available in this
fixed-parameter scope. The physical path identity X'=V is unchanged.

Adding a bounded nonnegative majorant delta V changes H to
`exp(int delta V)H`, changes its increasing part by the corresponding
product rule, and changes C to `C+int delta V`. D is unchanged. Thus
using the sharper potential does not retrospectively change the law.

At an honest bounded stopping time theta, the logarithm of D is the
one displayed before L7. Bounded D implies finite forward relative
entropy: D log D is bounded above and bounded below by -1/e. The exact
logarithmic identity then also gives integrability of C under Q.
Taking Q expectation and using C>=int R_exp yields L7. Dividing by
kappa gives L8, with the exact cancellation

    kappa^(r-1) min(kappa s,1)^(1-r)
                           =min(s,1/kappa)^(1-r).

The source, selected original contact height, full receiving reserve,
stopped value, and entropy all belong to this same Q-law. In particular
there is no independent contact sample, no terminal conditional cohort,
and no later continuation hidden in the stopped entropy.

For the coarse corollary, the active contact satisfies s<=U=W. The
active indicator and concavity of x^(1-r) bound the stopped source
term by the stopped expected height to that power. Including the
nonnegative reserve before the Bihari step gives L9 with the standard
factor r. This is a weaker consequence of L8, as the candidate says.

## Remaining boundary

The new potential can be substantially smaller when the penalty
accounts for most of U while the TRUE contact height is small. No
estimate asserting that this happens on a sufficient communicating
cohort is proved. The alternative generic cap and Bihari bounds retain
the known parameter tradeoff. The unrestricted exact target is open.
