# Audit of the actual classical-solution steering interface

Date: 2026-10-26. Reviewer: `/root/independent_route`.

CANDIDATE_VERSION: `steering_classical_interface_20261026.md`, complete
SCI1--4, Git blob `764547c3adad09528467d3acd4cd30ac93844a29`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate worker review in the same
research run. I authored the RLM/RTC likelihood estimates invoked here,
but did not author SCI or the preceding SK/CB/LTA constructions. I read
the complete frozen SCI file, the authoritative target retained in
`checkpoint.md`, complete SK2--3, CB7, VM25.2, LTA1--5, and the complete
LTA audit. I reconstructed the process construction, exceptional-set
argument, exact exterior correction, and parameter order below. This is
written model scrutiny, not formal verification or expert certification.

SCOPE_CHECKED_AND_NOT_CHECKED: Checked the finite-perturbation actual
process and its independent product reference, qualitative occupation
absolute continuity, the essential-norm and measurable exterior-value
interfaces, the exact stopped tests for f and f^2, original ellipticity
constants, compact classical-test consistency, and fixed-l-first order.
The scope is the repository's local C1(t,x)/C2(v) classical domain with
compact-continuous derivatives and bounded measurable exterior data.
The audit does not broaden that convention to conditionally convergent
PV tests without local uniform absolute control. It does not re-audit
all OCG/FWP geometry, prove a uniform density bound, construct a limiting
raw measurable-generator process, or prove the target Holder estimate.

VERDICT: **NO_GAP_FOUND** in this auxiliary interface and stated scope.

ISSUES: No repair requested. The following details explain why the
apparently delicate exterior correction and essential-source use work.

## 1. Exact approximation and actual construction

For every positive epsilon, the coefficient

    k_epsilon=lambda+(k-lambda)1_{|w|>=epsilon}

is even and belongs to the exact original interval [lambda,Lambda].
Unlike a hard microscopic deletion, it retains lambda|w|^(-d-sigma)
at every nonzero increment. Splitting off the full additive lambda-stable
process leaves the finite proposal intensity
(Lambda-lambda)1_{|w|>=epsilon}|w|^(-d-sigma)dw. Its independent uniform
acceptance marks give exactly the remaining coefficient. The recursion
has finitely many proposals on every bounded interval and is measurable
for Borel state dependence. When Lambda=lambda the remainder disappears.
Symmetry cancels finite annular truncation drifts; no full first moment
of the stable process is needed. The additive cadlag velocity path is
bounded on compact time intervals, so its integrated position and each
finite update are well defined and nonexplosive.

Independent constructions have the required product reference. Each
coordinate has only countably many jumps, and an independent coordinate
has probability zero of jumping at any prescribed time. Conditioning on
one coordinate therefore proves the absence of simultaneous jumps. The
finite steering laws can be constructed with their bounded predictable
reset proposal rates, or by the already verified marked likelihood. For
fixed l the latter gives Q<<P, including the actual flags and stopping
functional. No claim that coefficients are spatially regular is used.

## 2. The last proposed jump argument

For fixed elapsed h>0, the additive kinetic characteristic exponent is

    lambda c integral_0^h |eta-r xi|^sigma dr.

After r=hu, continuity and compactness on
|A|^sigma+|B|^sigma=1 give a positive lower bound for the integral of
|A-uB|^sigma: a zero integral would force the affine function to vanish
identically. Consequently the characteristic function is integrable
in all 2d Fourier variables and gives a kinetic density.

Condition first on the entire independent finite proposal schedule and
all of its marks before h. Its last time q<h is deterministic under this
conditioning. The additive history through q and the updates based on
that history determine the state after q. Subsequent additive increments
are independent of both that history and the conditioned schedule. Their
positive-duration density therefore survives as an affine translate,
and then as a mixture. Rejected proposals must indeed be included; the
last accepted time would depend on the future coefficient/path relation.

Tonelli converts fixed-positive-time absolute continuity into occupation
absolute continuity. Restricting to the actual pre-stop occupation only
decreases a nonnegative measure. Product independence gives the joint
version if desired. Q<<P transfers the zero-occupation path property to
the controlled law even though its reset rule uses the other coordinate.
No density bound uniform in epsilon or in the random last-event age is
obtained or needed.

## 3. Essential representatives and the exact exit correction

Interior continuity forces |f|<=M pointwise at each interior classical
point, where M is the essential bound. Clipping exterior values changes
only a joint Lebesgue-null set. For almost every (t,x) the receiving
section is null. On a compact interior source range, changed exterior
values are separated from the source velocity, so the corresponding
collision tail is absolutely convergent and is unchanged at those bases.
A Borel version of k can be symmetrized in w and clipped to the prescribed
interval. It agrees with k almost everywhere jointly; Fubini and local
second-difference integrability preserve the equation at almost every
source. Thus SCI does not rely on an invalid pointwise preservation claim.

The exceptional source set has zero actual occupation by section 2.
This pays the essential H bound from every starting point, including a
start in that exceptional set, since its elapsed-time-zero occurrence
has zero duration. The same principle pays the exceptional (t,x)
sections of the exterior clipping. The separated receiving-jump kernel
has a Lebesgue density in its receiving velocity. Tonelli for its jump
compensator therefore makes every joint exterior null set invisible to
the relevant exit receivers. This is not a density statement at arbitrary
stopping times.

MOST_FRAGILE_STEP_RECONSTRUCTED: Let tau be the actual common comparison
stop, and choose chi=1 on a neighborhood of all alive velocities. Extend
G=chi f with the indicated outer classical cutoffs, all equal to one on
the alive source geometry. On r<tau, G=f and their local derivatives
agree. The stopped classical jump formula applies to G. At a jump of
the observed coordinate which exits the chi=1 region, add the terminal
correction

    C_tau=(f-G)(t-tau,X_tau,V_tau).

All jumps with nonzero correction are necessarily exits; there can be
at most one such correction before the stopped path ends. Their source
and receiving ranges are separated, so the correction is a bounded
finite-rate marked jump integral. Its predictable compensator at an
alive base is exactly

    integral (f-G)(t,x,v+w)K_epsilon(t,x,v,v+w)dw.

Since f-G is zero at the source, this equals L_epsilon f-L_epsilon G.
Adding it to the stopped G formula gives precisely the drift of f.
A common stop caused by the other coordinate, a continuous exit, or an
interior observation uses chi=1 and has zero correction. The outer x,t
cutoffs are also one on the continuous exit geometry, and velocity jumps
do not change x or t. Hence there is no omitted outer-cutoff term.

Apply the identical procedure to chi f^2, with receiving correction
f^2-chi f^2. This proves the exact stopped square identity; equivalently
the corrected stopped f semimartingale has the actual receiving jump
increments, whose squares give the actual Gamma. For controlled laws,
the same construction includes each added finite channel; its receiving
compensator is equally explicit. There is consequently no permanent
O(M) tail source in the near-extremal gap or energy budgets.

## 4. Uniform compact consistency and order of choices

Only |w|<epsilon is changed by the approximation. At compact alive
sources these receiving velocities lie in a common interior classical
neighborhood. Evenness yields a centered second difference, bounded by
the local Hessian norm times |w|^2. Integrating gives

    |(L_epsilon-L_K)f|
       <=C(Lambda-lambda)||D_v^2 f|| epsilon^(2-sigma).

Since sigma<2 this tends uniformly to zero on the chosen compact. The
same statement holds for f^2. No derivative of k is required. For the
backward process, drift is -Tf+L_epsilon f, so its absolute value is
bounded by H plus this consistency error almost everywhere in actual
occupation. All exterior overshoots have already been accounted for
exactly, rather than estimated by a fixed error.

Prescribe a permitted delta bound with a positive consistency allowance,
choose l according to the geometric/likelihood estimate, and then choose
epsilon for this individual classical solution. The Hessian controls
only how small epsilon must be, while all geometry, original stable
bounds, and likelihood constants are independent of epsilon. A uniform
structural conclusion would therefore not inherit a Hessian dependence.
Because the full lower stable baseline remains, the deleted-receiver-ball
rules from the hard-cutoff alternative are unnecessary for this specific
implementation. No process limit is being taken or used implicitly.

SOURCE_AND_HYPOTHESIS_CHECKS: SK2--3 and CB7 provide the explicit process
and classical convention; VM25.2 uses the same coefficient replacement.
LTA1--5 and its full audit reconstruct a different admissible actual
approximation and, relevant here, the separated-receiver correction.
SCI's simpler replacement improves that construction's changed
ellipticity constants to the exact original constants. RLM/RTC supply
the fixed-l marked absolute-continuity transfer. None of these source
interfaces proves the missing same-record spatial estimate or the
subsequent full-target oscillation conclusion.
