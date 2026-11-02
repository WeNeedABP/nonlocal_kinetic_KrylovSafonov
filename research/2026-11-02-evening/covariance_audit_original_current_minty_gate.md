# Independent audit of the direct original-current Minty gate

Date: 2 November 2026. Auditor: `/root/covariance_tests`.
Source: `entropy_original_current_minty_mass_gate.md`, OMG1--6,
frozen blob `09f8b7971e4b8f220395d020217fd1d86e37bda0`.
Verdict: **NO_GAP_FOUND in the conditional lifting reduction and the stated
nonkinetic convex-current countercalibration.** The actual stable-row gate
is not proved or refuted.

## Conditional current calculation

For an injective smooth chart map, multiplication by a bounded nonnegative
scalar B multiplies the pushed polar magnitude at its unique preimage by B.
The mass inequality therefore needs no derivative of B. If BT is already
normal, its zero-current boundary pushes with no larger total variation
on a compact target after the stated common-preimage localization. This
does differ from multiplying an old limiting lift after projection.

The old martingale and X'=V give the distributional Hessian

    D2 U_e=E g_e(x-X)[[V^2,-V],[-V,1]].

Multiplication by the characteristic vector (1,V) yields
E'[g_e(X-X')(V-V')(-V',1)], with precisely one relative-velocity factor.
The independently computed rank derivative is

    d F_e(t,X_t)/dt=E'[g_e(X_t-X'_t)(V_t-V'_t)].

Hence the second component of the pushed vector is V plus this derivative.
On the bounded-velocity threshold sector above all velocities the indicator
is one and the hinge source vanishes. The whole graph eliminates averaging
of different characteristic directions at a single physical point; chart
injectivity prevents later cancellation between distinct physical points.
The mass lower bound by expected rank variation minus E integral |V| follows.
This verifies that the old unmollified-current estimate is stronger than the
weighted two-copy crossing estimate supplied by the synchronized observation.

## Martingale stream calibration

The displayed oscillatory positions satisfy
phi_(n+1)-phi_n=(-1)^n 4^(-n)=v_n l_n. The exit probability
q_n=3/(2^(n+1)+1) solves
(1-q_n)v_(n+1)+q_n w_n=v_n exactly. Every q_n is below one and their sum
is finite, so the never-exiting stream has strictly positive probability.
All velocities remain in [-1,1]. Bounded martingale convergence pays the
accumulation time, and martingale square isometry bounds the expected total
bracket by one. Each individual path also has bounded variation: the
continuing velocity changes are summable and at most one exit jump occurs.

The Cantor digit law is nonatomic, compactly supported and singular. Matching
the first k digits has probability 2^(-k) and leaves a tail of order
4^(-2^(k+1)); there are order 2^k successive oscillation amplitudes above
that tail. The corresponding correlation sum therefore diverges.

For a singular law carried by a Lebesgue-null K, Fubini gives mu(K+d)=0
for almost every shift d, so almost every nonzero translate is mutually
singular to the original law. The scale a avoids the exceptional sets for
the countably many constant same-velocity stream displacements. Distinct
velocity displacements are nonconstant affine functions on each interval,
and the same conclusion follows for almost every time by a change of
variables. Coincident streams have equal velocities. Countable
disintegration therefore provides the asserted whole ordinary Borel graph.
The common translated nonatomic law also supplies the uniform spatial CDF
modulus, while bounded path speeds give joint time-position continuity.

Along the surviving path, the static half of the mixture contributes
F_mu(Y+phi)/2. Each exited stream contributes a function that is constant
before its exit and monotone afterwards, because its exit velocity is +/-1
and all surviving velocities have absolute value at most 1/2. The total
variation of these weighted corrections is at most their total mass.
Successive opposite oscillation endpoints bracket
[-|phi_(n+1)|,|phi_(n+1)|]; averaging the CDF increments thus dominates
the divergent difference-correlation sum. A bounded-variation correction
cannot cancel the infinite variation, and the survivor has positive mass.
Taking finitely many endpoints before sending the observation width to zero
rigorously proves the divergent liminf of the smoothed expected variation.

## Convexity, regularity clarification, and scope

The Hessian formula remains valid across deterministic branching times:
the conditional mean velocity jump is zero and X is continuous, so there
is no extra first-momentum drift atom. The matrix-valued measure is
positive semidefinite and U is jointly convex.

One clarification was requested and is included in the frozen source.
Spatial smoothing does not make the potential C2 in time across the
branching times. It gives locally C^{1,1} U_e and a locally Lipschitz
injective Minty map, with the displayed differential identities off the
countable exceptional time set. That set carries zero ordinary current.
The Lipschitz current/curve pushforward therefore gives the same mass bound.
All paths and chart gradients stay in common compact regions, so the
divergence is a genuine local mass obstruction rather than escaped mass.

The calibration's jumps have atomic times and are not increment-even. It
retains finite total bracket but not the original stable row's diffuse
bounded bracket density. It therefore refutes only an automatic geometric
transfer based on the listed weaker premises. OMG states this limitation
explicitly and leaves the actual source-specific gate open.
