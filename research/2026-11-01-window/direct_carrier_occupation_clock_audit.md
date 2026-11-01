# Independent audit: direct carrier occupation clock

Date: 2026-11-01. Auditor: `/root/direct_route/audit_ock`.

## Candidate version and scope

Audited `direct_carrier_occupation_clock.md`, Git blob
`d990ab8d3a02ae4d1b579035d2968f5393db38c5` (9,250 bytes; SHA-256
`b53eb605612a31477903037fa48ca8481a0ac8178ef9e03ca80196f7bf2c5860`).
The working file's Git blob digest was calculated directly and matches the
frozen identifier supplied for audit.

The local dependency `carrier_packing_dynamic_roughness.md` has Git blob
`a65d3428db8f15d79d22bf1f7a71acc778d20b2e` (10,828 bytes; SHA-256
`016e48ce2c31233e3c772a5015865edce89e29664f0c300a6e369cb7496d24ec`).
The audit read that dependency and reconstructed its predictable jump trace,
trigger intensities, short-time maximal estimate, and packing argument insofar
as they enter OCK. No upstream source or shared status file was changed.

Scope: the continuous-compensator zero-clock assertion; detection by the union
of all sufficiently small shells; predictability of tests using a previous
trigger's parameters; the common-null-set equality of roughness and positive
occupation; the low-noise return identity; transfer of CPK packing; and the
adaptive finite-cutoff bounds OCK9. This is an auxiliary lemma audit, not an
audit or proof of unrestricted kinetic Holder regularity.

## Verdict

**PASS as a conditional auxiliary lemma. No material gap found in the stated
claims.** OCK1--OCK9 follow under the actual-law, compensator, and occupation
assumptions explicitly inherited from CPK. In particular, the argument never
conditions the compensator formula on an arbitrary future event and never
replaces the future row or its law.

The result gives an exact event/occupation correspondence and quantitative
joint-event cutoff tails. It supplies neither a positive normalized return
amount nor an exclusion of arbitrary Borel hyperplane carriers. It does not
resolve the target theorem. The candidate states these limits accurately.

## Fragile-step reconstruction

### 1. A zero continuous clock cannot hide a later count

Take the first counted jump S strictly after tau, with S=infinity if none
occurs, and let

    T_epsilon = inf{t>=tau : A_t-A_tau>=epsilon} wedge H.

Here tau<=H, H is bounded, and A is continuous. Both S wedge T_epsilon and
T_epsilon are stopping times at or after tau, and

    A_(S wedge T_epsilon)-A_tau <= epsilon.

At S there is a counted jump, so on {S<=T_epsilon} the corresponding stopped
count increment is at least one. Bounded intensity and bounded H make N-A
integrable for optional compensation at these stops. Therefore

    P(S<=T_epsilon) <= E[N_(S wedge T_epsilon)-N_tau]
                       = E[A_(S wedge T_epsilon)-A_tau] <= epsilon.

On {N_H-N_tau>0, A_H-A_tau=0}, the threshold is not reached by H and S<=H;
hence this event is contained in {S<=T_epsilon}. Let epsilon decrease to zero.
If a_s<=C I_s and the I-clock is zero, its A-increment is also zero. This
proves the candidate's OCK1 and OCK2, including a possible count exactly at H.
A count at tau is correctly excluded. Absolute continuity of the clock is
more than is needed here; its continuity is the decisive endpoint property.

### 2. Lower activity detects every strictly positive clock

For a fixed shell l, set b_l=a_0 r_l^(-sigma), and let a_l(s) be the intensity
of its restricted count. Work on the stochastic interval (tau,H]. Set

    Q_t = integral_tau^(t wedge H) I_s ds,
    Y_t = exp(b_l Q_t) 1_{S_l>t wedge H},

with the constant value one before tau. This formula is interpreted as the
post-tau process; equivalently, restrict the count to (tau,H] from the outset.
The occupation clock is continuous. The first-count survival indicator has
predictable killing intensity a_l(s) while it is alive, so the finite-variation
drift of Y before H is

    exp(b_l Q_s) 1_{S_l>=s} (b_l I_s-a_l(s)) ds <= 0.

Thus Y is a nonnegative supermartingale. For each fixed l it is bounded above
by exp(b_l T), since I is an indicator and the horizon is bounded; localization
also suffices. Optional sampling, including conditioning on F_tau, gives

    E[exp(b_l Q) 1_{S_l>H} | F_tau] <= 1.

It follows for every deterministic q>0 that

    P(S_l>H, Q>=q | F_tau) <= exp(-b_l q).

If no shell counts and Q>=q, this event belongs to {S_l>H,Q>=q} for every l.
Because r_l decreases to zero, its probability is at most arbitrarily small
exp(-b_l q), and hence zero. No independence or monotonicity across l is used.
The union over q=1/m handles all Q>0. Conversely, a count together with Q=0
has probability zero in each shell by the preceding zero-clock argument; a
countable union over shells completes the equivalence.

The bounded intensity required for the zero-clock argument holds separately
for each fixed shell. There is no attempt to treat the infinite union as a
finite-rate counting process.

### 3. Post-stopping-time parameters give predictable tests

The spacetime path z_s=(s,X_s) is continuous and adapted. Hence it is
predictable, and Borel functions of z_s, including 1_E(z_s), are predictable.
V_(s-) is predictable. The affine-plane parameters at a trigger tau are
F_tau-measurable. For any F_tau-measurable parameter U, the process that
reveals U on {s>tau} is predictable: this follows first for bounded elementary
functions of U from adapted left-continuous processes and then by a monotone
class argument. The stochastic interval indicator 1_{tau<s<=H} is also
predictable.

Consequently the restricted integrand in OCK4, extended arbitrarily off E,
is predictable on (tau,H]. Its use of z_tau, n(z_tau), and c(z_tau) does not
require those parameters to be F_(tau-)-measurable. Excluding tau itself is
essential to this formulation and is done consistently throughout OCK.

At a later time s the l-trigger's angular mark test uses n(z_s), which is
predictable. Integration over the annular cone gives the uniform two-sided
intensity bounds b_l I_s<=a_l(s)<=a_1 r_l^(-sigma) I_s. They remain valid
after restricting by the F_tau-dependent distance indicator.

### 4. Equality of D and positive occupation, on one common event

For a fixed j-trigger tau, choose I as the full indicator in OCK4 and let
H=tau+h_j. CPK's interior time restriction and h_j<=eta ensure H<=T.
The occurrence of a restricted count in any shell is exactly the definition
of D_(tau,j): a later actual trigger, in the specified time window, whose
plane distance from z_tau exceeds r_j/8. The preceding clock-detection result
therefore proves

    D_(tau,j) = {R_(tau,j)>0} almost surely.

For each fixed shell j its finite-rate trigger process can be enumerated by
stopping times. Apply the result to each member of that enumeration, on its
event of existence, then take a countable union of null sets over j and the
enumeration index. This proves the candidate's simultaneous assertion.
There is no claim about all possible stopping times on one universal null
set, and none is needed.

### 5. Low-noise identity and the inherited packing bound

CPK's occupation premise is a nonnegative random integral with expectation
zero, so outside one pathwise null event the incoming-velocity graph identity
holds at Lebesgue-almost every time. A cadlag path has only countably many
jumps, so using V_(s-) instead of V_s in that integral is legitimate.
CPK's separate compensated trace argument supplies the graph identity at
every actual incoming trigger, including the source trigger tau.

At a j-trigger, the outgoing residual relative to its source plane is at
least r_j/2, and |V_tau|<=B+1. On G_(tau,j), every later left limit in the
window is within r_j/8 of V_tau. At an E time s with a valid graph trace,
plane distance at most r_j/8 would imply

    |n(z_s).V_(s-)-c(z_s)| >= r_j/2-r_j/8-r_j/8 = r_j/4,

after choosing the common sign of n(z_s),c(z_s) attaining the quotient
distance. This contradicts its zero graph residual. Thus at almost every
later E time the distance exceeds r_j/8. Restricting to |V_(s-)|<=B proves
OCK6. The same pathwise Lebesgue-null time set works for all trigger windows.

For completeness, CPK's low-noise bound uses the actual conditional large-mark
rate and the compensated small-mark martingale after tau. The stable upper
bound gives costs C h r^(-sigma) in both the large-mark estimate and the L2
maximal estimate; evenness removes annular compensation drift. No independent
future dynamics are inserted. On G intersect D-complement, the incoming jump
trace and the same residual estimate forbid every subsequent trigger in the
window. Therefore these selected half-open trigger windows are pairwise
disjoint. Their total length is at most T. Enumeration, conditional maximal
estimates, and Tonelli give CPK12. Substituting the simultaneous event equality
above gives OCK7, and convergence of its nonnegative summands gives OCK8.

### 6. OCK9: adaptive clock bounds and endpoint handling

For fixed J<=L the shells are disjoint, so their aggregate restricted count
is still simple. Since r_l=4^(-l)r_0, summing the intensities gives

    a_0 r_L^(-sigma) I_s <= a_[J,L](s)
      <= [a_1/(1-4^(-sigma))] r_L^(-sigma) I_s.

Thus one can take c=a_0 and C=a_1/(1-4^(-sigma)), uniformly in J and L.
Let S be the first aggregate count and, for epsilon>0, stop at

    U_epsilon = S wedge H wedge inf{t>=tau: Q_t>=q+epsilon}.

Continuity gives Q_(U_epsilon)<=q+epsilon. On {N_[J,L]>0,Q<=q}, the clock
threshold is not reached before H and the stopped count equals one. Optional
compensation, conditionally on F_tau, yields

    P(N_[J,L]>0,Q<=q | F_tau)
       <= C r_L^(-sigma)(q+epsilon).

Let epsilon decrease to zero. This explicitly handles possible clock plateaus
and equality endpoints without requiring that a hit at clock q occur before
the first count. Applying the survival supermartingale of step 2 with
b=c r_L^(-sigma) proves

    P(N_[J,L]=0,Q>=q | F_tau) <= exp(-c r_L^(-sigma)q).

Multiplication by an arbitrary F_tau event justifies the conditional forms.
Enumerate the source j-triggers, multiply by their F_tau-measurable existence
events, sum, and divide by E N_j to obtain the normalized j-trigger Palm
versions. The denominator is finite and positive by CPK4. A separate delegated
check of OCK9 reached the same conclusion.

## Limits and nonmaterial clarification

OCK9 consists of **joint-event bounds at deterministic q**. It does not bound
P(N>0 | Q<=q), assert a Poisson law conditional on the realized adaptive Q,
or give a pathwise comparison of a detection scale with Q^(1/sigma). The
candidate limits its scale interpretation to the two displayed tail senses,
which is adequate. Retaining that qualification is necessary in later uses.

Likewise, OCK8 concerns R>0, not a lower bound on R/h_j. Infinite lower jump
activity detects arbitrarily small strictly positive occupation. It cannot
turn that event assertion into a quantitative occupation-mass estimate.
The candidate's explicit separation of those assertions is correct.

No repair to the candidate is required for the audited auxiliary claims.
This audit is a written mathematical reconstruction, not formal verification.

## Subsequent version and additional result

Later on 2026-11-01 the OCK author added a historical postscript in OCK5,
producing blob `2c715b668e0abf08ef4c7c0d30a0ceaf0dd04465`. Removing that
one paragraph exactly reproduces audited blob
`d990ab8d3a02ae4d1b579035d2968f5393db38c5`; OCK1--OCK9 are unchanged.
The original scope and PASS verdict above therefore remain applicable to
those claims.

The separate `direct_palm_carrier_return.md` lemma, independently audited
in `direct_palm_carrier_return_audit.md`, now supplies a normalized carrier
return fraction tending to one for a fixed law, carrier, and a. Together
with OCK6 it gives liminf Pi_j(R/h_j)>=1-C_0 a. Thus the absence of a
normalized mass estimate is a limitation of OCK alone, not of the enlarged
collection of auxiliary results. The additional proof still does not supply
a rate at the plane-distance threshold r_j/8 or resolve the target theorem.
