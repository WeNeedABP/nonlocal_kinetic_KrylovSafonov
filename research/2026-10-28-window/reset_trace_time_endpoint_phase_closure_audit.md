# Independent audit of phase-envelope closure with time-dependent endpoints

Date: 2026-10-28. Reviewer: `/root/reset_trace`. Frozen source:
`counterexample_probe_time_endpoint_phase_closure.md` (TPC), blob
`370cfc709fa12e2b428d088f91da293e5870ca27`.

Verdict: **NO_GAP_FOUND in TPC1--TPC6 as a classical-sequence closure
lemma**. This reviewer and the author independently derived the active-
shift derivative mechanism in discussion. The source includes the
receiving-radius precision and optional BV observation identified during
that discussion. The separate temporal regularization theorem TET was
written by this reviewer and is not certified by this audit of TPC.

## 1. Good time sections and active shifts

Fubini gives the original inequality at almost every time and almost
every phase point. At such a time, the truncated restricted extremal is
continuous in phase because its endpoint functions depend only on time
and increment and the receiving values have local classical jets.
The near-zero integral is dominated by the compact Hessian bound. Thus
the a.e. phase inequality extends to every phase point with the paid
large-receiver tail. For inputs with expanding, rather than globally
classical, receiving regions, the frozen source correctly chooses an
available radius R_n tending to infinity and absorbs its vanishing
C M R_n^-sigma error into H_n. A fixed-n passage to infinite receiving
radius is not used in that situation.

The phase-only translate (t,x,v)->(t,x+beta+tc,v+c) preserves T, keeps
the same time section, and leaves every velocity increment unchanged.
Consequently the original deterministic time endpoints are unchanged.
Near an active minimizing shift, the infimum envelope lies below that
single translated classical function plus a constant and agrees at the
base. At a differentiability point their first derivatives agree; the
extra c dot grad_x from time differentiation combines with v dot grad_x
to give the original transport at v+c. The same competitor at both
receivers gives delta_w W^-<=delta_w u_n for every w. Monotonicity of
the lower integrand gives the claimed lower inequality. Supremum
envelopes give the reverse comparisons and the upper inequality.

The active phase point cannot fall on an unpaid spatial exceptional set,
because that set was removed at each good time before shifting. No
extension to exceptional time sections is claimed. Local classical jets
give time Lipschitz continuity for each fixed n on each relevant compact,
which is enough for almost-everywhere first differentiability; the
constants may diverge with n. No full time-space Alexandrov theorem
for the limit is invoked.

## 2. Integrability and phase-only smoothing

The endpoint expression of the penalty has uniformly bounded phase
gradient and Hessian on the fixed shift ball and bounded time interval.
The resulting phase Lipschitz and semiconcavity/semiconvexity constants
are independent of n and absolute velocity. At almost every phase point
of each time section, Alexandrov's phase expansion makes the centered
velocity integral finite. Joint almost-everywhere differentiability and
Fubini supply the points used in the preceding active-shift calculation.

Uniform local total variation of the phase Hessian measure gives
`int_K |delta_w W_n| <= C |w|^2` for small w. The constants follow from
the common phase semiconcavity and Lipschitz bounds on a larger compact.
Integrating in w and time gives a uniform local L1 bound for the full
collision operator; boundedness pays large increments. Therefore the
a.e. inequalities are genuine distribution inequalities despite the
absence of a uniform bound on the transport derivative. In fact the
one-sided inequality controls one sign of partial_t W_n in L1, and
bounded endpoint values control its other sign after time integration,
as the source's optional BV refinement observes.

Mollification in phase alone leaves the time endpoints fixed. Its
transport commutator has absolute value at most C L_epsilon delta.
The concave Jensen defect is the endpoint gap times
`E(delta W)^+-(E delta W)^+`. Uniform phase semiconcavity bounds it by
C min(C_epsilon|w|^2,L_epsilon delta), so its stable integral tends to
zero as delta tends to zero at fixed epsilon. The supremum/upper case
uses the corresponding semiconvex bound. This is precisely the valid
one-sided JSR mechanism, without an unproved time-envelope step.

## 3. Distributional weak-star closure and growing profiles

At fixed envelope and phase-smoothing parameters, optimizing shifts stay
in one compact set. Local uniform convergence of the original inputs
therefore gives local uniform convergence of the envelopes, their
phase mollifications, and every fixed phase derivative of the latter.
Test the inequalities against a compact nonnegative smooth function
of time and phase. The small increment piece is uniformly paid by the
fixed C2 bound, the large piece by the common M bound, and the middle
piece converges by weak-star endpoint convergence in (t,w) after
integrating the phase test. Its coefficient test is a fixed L1 function.
The transport term passes distributionally by local uniform convergence.
No time derivative convergence or pointwise coefficient convergence is
needed. The order of limits n, increment cutoffs, then phase approximation
parameters is valid.

For STF profiles, first clip at a fixed large radius on a smaller strip.
The common bound becomes C R^alpha and the source debit is
C R^(alpha-sigma)+o_n(1), including the separately paid original
exterior tail. The bounded lemma is applied at that fixed radius;
its debit is retained for the later large-box estimate. It need not
vanish before that estimate is used. Local phase/time continuity of
the limit and fixed phase convolution give the claimed time continuity
of all phase jets.

The output is exactly a pair of phase-smooth distributional one-sided
barriers. It is not a pointwise patched-viscosity sandwich for an
arbitrary measurable time representative. The source explicitly leaves
temporal regularization, the final classical construction, and any
resulting time-dependent regularity theorem to the separate TET step.
