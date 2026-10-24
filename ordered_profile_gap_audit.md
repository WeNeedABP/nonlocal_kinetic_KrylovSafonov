# Audit of the bounded spatial sign-complexity profile gap

**CANDIDATE_VERSION:** Complete `ordered_profile_gap.md`, OPG1–OPG3
and scope paragraphs, frozen Git blob
`271474f473e990ae40947655dc17272aad0308d9`.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE:** Separate written review by
`proof_route` on 2026-10-24. The candidate was authored by
`counterexample_probe`. The reviewer received the mechanism and the
requested delicate interfaces from root, read the complete frozen
candidate, and reconstructed its proof and the necessary FHG2/EP1
dependencies. This was a shared-context review, not a blinded review.
A separately delegated worker, `proof_route/ordered_sign_check`, read
the same frozen candidate and checked the synchronized waits, ordered
hold events, exact sign-complexity quantifier, and final energy
comparison; that subcheck independently reported NO_GAP_FOUND.
These are written mathematical checks, not formal verification.

**SCOPE_CHECKED_AND_NOT_CHECKED:** One spatial and one velocity
dimension, every fixed sigma in (0,2), every fixed ellipticity interval,
a fixed positive structural spatial interval I and receiving interval
[-1,1], global bounded classical profiles, a positive period bounded
above by P_max, and the stated global essential extremal sandwich.
The additional spatial sign-complexity hypothesis is required at every
phase and every real level, with the same finite N. The conclusion is
the displayed compact oscillation-squared bound by C e, with constants
allowed to depend on K, N, P_max and the structural parameters. No
temporal derivative, temporal degree, or lower period bound is added.
No conclusion is asserted for general profiles lacking the sign bound,
nonperiodic profiles, higher-dimensional order, or the unrestricted
target problem.

**VERDICT: NO_GAP_FOUND.**

**ISSUES:** No material correction is required in the frozen candidate.
The meanings of synchronization and the sign-counting condition below
are essential to its validity and agree with the text.

## 1. The FHG contact argument has no temporal-degree dependence

The invoked version is `finite_harmonic_gap.md`,
`c87e9c45d3ef9e5573bce4729663128de0555998`, FHG2. The reviewer read
the complete file and its existing scoped audit, then checked the
following independent-of-degree portion directly.

For a general profile in OPG's stated regularity class, local compact
velocity Hessian bounds control small second differences, and global
boundedness controls large increments. Dominated convergence makes
both extremals continuous in phase and the base variables. Thus the
almost-everywhere sandwich extends to every point. The clipped convex
combination of the two even extremizing coefficients is measurable and
realizes an operator with

\[
 |(-\partial_q-B+L_k)U|\le e.
\]

It may depend arbitrarily on q; no autonomous realization is assumed.
Periodicity of U and its derivatives gives a periodic realization.

For `0<p<min(1,sigma)`, the coercive Lyapunov function
`Phi=(1+(X+V)^2+V^2)^(p/2)` satisfies the uniform generator upper bound
`A Phi<=C0-c0 Phi`. Contacts of `U-e Phi` and `-U-e Phi` exist because
the phase circle is compact and the penalty is coercive. At each
contact the generator is nonpositive, which places the contact base
point in one fixed compact K0 for `0<e<=1`. This uses no bound on the
periodic derivative. The values at the two contacts satisfy

\[
 c_+-c_-\ge\operatorname{osc}_{q,z\in K}U
                 -2e\sup_K\Phi.
\]

After a fixed comparison rectangle and finite horizon are chosen,
replace the coefficient by lambda below a sufficiently small individual
cutoff. The resulting process has a full additive stable baseline and
only finitely many residual proposals on the chosen horizon. Its
collision error on the rectangle is at most e. Uniformity on the whole
phase circle is legitimate for each individual classical profile even
when its temporal derivatives are large. The cutoff, unlike the final
constant, may depend on that profile.

At the upper contact, put `Y=c_+-U` along the process stopped at exit.
Global contact gives `Y>=-e Phi` and boundedness gives `|Y|<=2`.
Dynkin and the stopped Lyapunov bound imply `E Y^2<=C_T e`. The
identity

\[
 A(c_+-U)^2=\Gamma(U)-2(c_+-U)AU
\]

then gives `E integral Gamma<=C_T e`. The same integral is the
quadratic bracket of the U martingale, so Doob's inequality supplies
the maximal squared-deviation bound in OPG2.2. Applying the argument
to -U gives the lower-contact bound. Exit overshoots are retained in
the stopped Lyapunov estimate; localization is justified using a
higher moment exponent still below min(1,sigma). The constants have
no temporal-frequency or derivative dependence. This is precisely
the part of FHG2 that OPG uses; finite temporal degree is absent from
its proof.

For a bounded base velocity |V|<=R and v' in [-1,1], the full lower
stable bound and Jensen give

\[
 \Gamma(U)(q,X,V)
 \ge c_R\int_{-1}^1|U(q,X,v')-U(q,X,V)|^2\,dv'
 \ge c'_R|g(q,X)-U(q,X,V)|^2.
\]

The possible coincidence v'=V causes no problem; the kernel is
singular upwards there and the diagonal has zero receiving measure.
The actual cutoff retains lambda at small increments, so this is a
full lower bound for its Gamma, with constants independent of the
cutoff.

## 2. The waits synchronize phase, not physical elapsed clocks

Choose a phase q0 modulo P. For each copy, the deterministic wait w_j
in [0,P) is the representative of `q_start-q0` modulo P. Hence, after
its own wait and a common steering duration T_s, its phase at hold
time t is `q0-T_s-t` modulo P. The literal starting phases may differ
by an integer multiple of P, which has no effect on U, g, or the
periodic coefficient. The proof claims no joint fixed-physical-time
transition comparison between differently waited copies.

Uniform waiting success follows from the same Lyapunov function. Stop
on leaving a large compact rectangle and at time w_j. Its expected
Phi is bounded by `sup_(K0) Phi+C0 P_max`. Since Phi is coercive, a
sufficiently large fixed rectangle makes the chance of leaving it
before the wait ends at most one half, uniformly over initial contact
states and phases. The rectangle can subsequently be enlarged to
include the steering and hold paths. This establishes a complete
compact-path waiting event, not merely a terminal-state bound.

From every state in the waiting compact, a common fixed steering
duration can reach each prescribed small neighborhood inside I_j with
positive uniform probability. The two-jump control map from EP1 is
invertible at two separated proposal windows. Strict target margins,
compact input states, and a finite cover give uniform control windows
and a measurable actual success event. The relevant frozen support
dependency is `evolving_profile_probe.md`,
`b17369df0bf529857f873a6aa6822b0b2318f08a`, EP1. Its linear OU
geometry and conditional small-noise argument work with the full
stable baseline used here: the latter contributes the same finite
small-jump quadratic variation bound.

At each target center, choose a bounded velocity and a sufficiently
short common positive hold time so that the deterministic OU path
stays strictly inside its assigned I_j. The finitely many intervals
have positive gaps, so all margins can be chosen together. Prescribe
the required finite large-proposal configuration and exclude other
large proposals over this stage. Conditional on that independent
configuration, the smaller accepted jumps remain centered by evenness
and have a uniform maximal second-moment bound. A sufficiently small
fixed splitting radius gives positive conditional probability that
their OU convolution stays within the selected margins. Nothing is
assumed about a compensator after conditioning on the final successful
path event.

Combining wait, steering and hold through conditional restart gives
`P(E_j)>=p_*>0`, uniformly over all profiles and their actual realizing
kernels. The full horizon is at most
`P_max+T_s+T_h`. Each copy has its own independent drivers, including
copies from the same upper or lower contact. Thus the actual events
are independent and their joint probability is at least `p_*^(N+2)`.
Different phase-dependent coefficient values along different paths
do not affect this independence: each is a separate copy of the same
deterministic time-phase Markov specification.

## 3. Exact ordered-sign quantifier and the energy comparison

The hypothesis forbids N+2 strictly ordered points with nonzero,
alternating signs relative to any one level at any one phase. The
argument uses exactly N+2 copies and the particular level
`c=(c_++c_-)/2`. If Delta=`c_+-c_->0` and all odd receiving averages
lie within Delta/4 of c_+, while all even ones lie within Delta/4 of
c_-, their signs relative to c are strictly alternating. There is
no equality or plateau issue. All positions lie in their disjoint
ordered I_j, and all phases agree modulo P. This contradicts the
literal hypothesis for that phase and level.

It follows on the joint success event, at every hold time, that

\[
 \sum_{j=1}^{N+2}|g(q_j(t),X_j(t))-c_j|^2
       \ge\Delta^2/16.
\]

This is a deterministic pointwise lower bound. In particular the
proof does **not** turn a small expected or integrated squared error
into simultaneous pointwise closeness. Integrating the lower bound
and multiplying by the joint success probability gives
`T_h p_*^(N+2) Delta^2/16` as a lower bound for the expected restricted
sum.

For each individual copy, its successful hold lies before its own
exit time and within its complete contact-energy horizon. Pointwise
there,

\[
 |g-c_j|^2
 \le2c_R^{-1}\Gamma(U)+2|U-c_j|^2.
\]

Consequently the expected hold integral restricted to E_j is at most
`C(1+T_h)e` by OPG2.2. For the expectation restricted to the joint
event, discard the other success indicators; no independence between
an individual error and its own event is needed. Summing gives the
upper bound `C(N+2)e`. Comparing the two sides proves
`Delta^2<=C e`.

If e is not small relative to the desired compact oscillation nu,
boundedness directly gives `nu^2<=C_K e`. Otherwise the contact-value
inequality gives Delta>=nu/2, so the same conclusion follows from
the preceding comparison. The case e>=1 is trivial by boundedness.
For e=0 apply the positive-error argument to every e'>0 and let e'
decrease; only the profile-dependent cutoff changes, while the final
constant remains fixed.

## Exact limitations and source checks

A monotone g at each phase satisfies the stated sign condition with
N=1, whether its direction or shape changes with phase. A finite
crossing count must hold uniformly for every level and every phase;
controlling only the zero set, selected phases, or an average number
of crossings would not supply the contradiction. Conversely the
condition permits plateaus because the forbidden signs must be
nonzero. The receiving average g, rather than U at a selected velocity,
is the function to which this assumption applies.

The full target imposes neither this order condition nor global
periodicity/profile bounds. The claim is therefore a checked
obstruction to the specified moving-front construction class, not a
Hölder theorem for the original arbitrary kernels. The review used
the exact local process, Lyapunov, and energy identities above; it
did not invoke an external regularity theorem or an autonomous
realization of a phase-dependent profile.

**MOST_FRAGILE_STEP_RECONSTRUCTED:** Independent processes with
different deterministic waits yield synchronized phase observations,
and the strict sign hypothesis forces a pointwise lower bound on a
sum of errors. Unconditional contact-energy bounds control the
expectation of that same sum after restricting to the positive
probability joint event. No invalid L2-to-pointwise inference or
conditioned-compensator argument enters this step.

**SOURCE_AND_HYPOTHESIS_CHECKS:** The procedure hash remains
`64805277286a091ae28f0cbea6b485e5fb8ce8d3`; SUMMARY-first recovery was
used. The frozen candidate was not edited. The target is unchanged
and remains unresolved.
