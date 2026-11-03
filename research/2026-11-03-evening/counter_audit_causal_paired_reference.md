# Independent audit of the causal paired-curvature reference

Date: 3 November 2026. Auditor: `/root/counterexample`.

CANDIDATE_VERSION: `root_causal_paired_curvature_reference.md`, Git blob
`d2ab65f0e4fd79cb4ad9adb73202c59755bde00e`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: independently reconstructed all six
sections from the frozen source. The reviewer is a separate live agent;
this is mathematical scrutiny, not formal verification.

SCOPE_CHECKED_AND_NOT_CHECKED: checked the whole-space uniformly bounded
classical test formulation, shared deterministic additive-control
construction, weak-star passage, sharp frozen signed algebra, dual Dynkin
identities, and sublinear error bound. Actual state-dependent laws are an
explicit premise. The local stopped/source interfaces and the original
profile-energy payment are explicitly NOT supplied by the candidate and
are not asserted in this audit.

VERDICT: **NO_GAP_FOUND in the stated auxiliary scope.**

## 1. The additive control exists without a nonlinear fixed-point premise

Each time-grid choice is a Borel even mark function because the supplied
profile is continuous and its second difference is even. The coefficient
stays in [lambda,Lambda]. Once that deterministic coefficient is fixed on
a grid interval, its additive symmetric jump process and integrated
position are explicit independent-increment constructions. The initial
laws remain unchanged and share the same coefficient.

A direct uniform time-continuity estimate can be obtained by fixing a
velocity error epsilon, splitting marks at epsilon/2, and combining the
large-mark count bound C h epsilon^(-sigma) with the compensated small-mark
second moment C h epsilon^(2-sigma). The resulting increment probability
is at most C h epsilon^(-sigma), uniformly in the grid and in the starting
time. The same split on a finite horizon gives a uniform tail bound for
the path velocity supremum. Position increments are bounded by the time
increment times that supremum. These estimates, compact initial support,
and Arzela-Ascoli in bounded-Lipschitz distance yield uniformly narrow
convergence of a subsequence of both probability-law curves. This is an
explicit justification of the candidate's tightness/equicontinuity claim;
no regularity of a rough state-dependent semigroup is used.

The control measure dt (1 wedge |w|^2) nu(dw) is finite because
0<sigma<2 and T<infinity. Its L1 space is separable, so bounded controls
have a weak-star convergent subsequence. Positivity, upper/lower bounds,
and evenness pass to that limit. For each fixed time and phase-frequency
pair, the characteristic-exponent test divided by the control-measure
weight is bounded and integrable. Weak-star convergence therefore gives
exactly the exponent in PCR3 for the limiting control. This identifies
both limiting laws with one shared additive reference. The initial factor
exp(i xi.x+i(eta+t xi).v) and the noise frequency eta+(t-r)xi have the
correct streaming signs.

## 2. Most fragile step: delayed curvature and the bang-bang limit

On a compact mark annulus, the functions delta_w^2 U(t,z) form a uniformly
bounded and equicontinuous family on compact phase sets. Uniform tightness
controls the complements of those phase sets. Uniform narrow convergence
then gives uniform convergence of their law integrals. The grid delay
introduces no extra term: time continuity on the compact set and uniform
bounded-Lipschitz continuity of the law curves make it vanish. The full
phase first-derivative bound also supplies a global uniform Lipschitz
bound in z for this test family. Thus the delayed A_j^n converge uniformly
on every compact time/mark annulus to the stated A.

The pointwise discrete inequality (a_n-b) A_j^n>=0 is valid for every
bounded comparison b in [lambda,Lambda], even if b is not even. Strong
convergence of A_j^n and weak-star convergence of a_n pass that inequality
after multiplication by an arbitrary bounded nonnegative annular test.
Taking b=lambda and b=Lambda forces a=Lambda where A>0 and a=lambda
where A<0. At A=0 any allowed limit is acceptable. This does not rely on
pointwise convergence of the discontinuous sign function. The common
min(|w|^2,1) envelope pays both excluded mark ends when needed.

## 3. Signed algebra and exact comparison signs

For the signed measure g=delta_w^2 U (q_1-q_0), write its Jordan masses
P,N, so A=P-N. The state row bounds give B<=Lambda P-lambda N. If A>=0,
a=Lambda and hence B-aA<=(Lambda-lambda)N; if A<0 the same calculation
with a=lambda gives (Lambda-lambda)P. Equality at frozen g is obtainable
by choosing the upper coefficient on its positive part and the lower
coefficient on its negative part. The even increment convention is
compatible with that frozen choice. Formula PCR5 is precisely the
Jordan identity P+N=integral |delta_w^2 U| d|q_1-q_0|.

The two Dynkin calculations have the displayed signs. Under the
reference law, the material generator of U is (L_a-L_k)U. Under the
actual law, the material generator of the additive backward continuation
u is (L_k-L_a)u. Consequently both calculations yield

    d_i=E_(eta_i) U(0)-E_(q_i(T)) f.

Subtracting gives D=(1/2) integral (B-aA). A terminal common component
of mass m gives

    m <= E_(q_0(T)) f+E_(q_1(T))(1-f)
      = epsilon_0+epsilon_1+D,

and therefore PCR8. Actual and reference occupation laws are not
interchanged in this calculation.

The global test envelopes make all jump integrals finite. Although
velocity can have no first moment when sigma<=1, no separate integral
of v.grad_x U is needed: the combined time/transport derivative is
bounded through the profile equation. One can apply stopped Dynkin
first and then use bounded test values and bounded combined-generator
terms. The reference continuation has the required full-phase
derivative bounds because its phase flow is affine in the initial
phase on a fixed horizon. Thus no unmentioned first-moment assumption
is introduced.

## 4. The final differential inequality is genuinely sublinear

The positive Jordan part obeys

    P <= integral (delta^2 U)_+ dq_1
          +integral (-delta^2 U)_+ dq_0 <= 2e,

using 0<=U<=1. Independently it is at most 2H|w|^2 from the velocity
Hessian envelope. Splitting the radial stable integral at sqrt(e/H)
gives exactly C H^(sigma/2) e^(1-sigma/2), with the zero cases understood
by the actual zero integrand. The derivative of e is the same signed
contrast integrand as in PCR7. Its exponent 1-sigma/2 is strictly
below one, so the note correctly refuses a Gronwall/Osgood closure.
The Hessian factor is also not a structural target bound.

## 5. Scope, sources, and remaining obligation

No external theorem is required beyond the explicitly constructed
additive process, elementary tightness/weak-star arguments, and the
bounded classical-test Dynkin formula. The independent reconstruction
above verifies their hypotheses in the candidate's precise formulation.
The exact target has only a local classical solution and does not
supply the global extension, actual reference-occupation replacement,
or stopped-boundary continuation. PCR6 retains these interfaces instead
of hiding them.

The remaining load-bearing claim is an original-energy bound for
integral min(P,N), or another paid signed cancellation. The existence of
the causal extremizing additive reference, by itself, does not provide
that claim or resolve the unrestricted Holder estimate.
