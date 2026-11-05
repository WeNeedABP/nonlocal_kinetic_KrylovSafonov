# Independent audit of the direct doubled-contact bridge

Date: 2026-10-26. Reviewer: `/root/assignment_coupling`.
Result: **NO_GAP_FOUND within the conditional theorem's stated scope.**
Frozen source: `doubled_contact_global_cost_holder_bridge_20261026b.md`,
Git blob `45774409971e991c66729ac64f786010fd032b95`.
The complete source was read, with the exact original target and the
complementary GSC/SWI process bridge available for comparison.

## The premise remains genuinely extra

DCB requires a globally comparable positive cost and its negative
original-marginal generator inequality for EVERY pair of admissible
even kernels, in the target dimension. None of the finite sampled
profiles supplies that premise. The contact proof needs only one
instantaneous joint Levy measure at its contact, so it correctly avoids
assuming a Borel policy or an infinite-activity coupled realization.

The stated local smoothness and beta<sigma tail growth make its
compensated integral absolutely defined at any nonzero source.
If both marks are sufficiently small, the cost is C2 near that source.
If one mark is larger, the joint measure of that event is bounded by
the corresponding marginal tail. Large receivers use the marginal
beta moments. A jump landing at the origin needs only the continuous
value there, not a derivative at that receiving point.

## Essential norms and localization

The velocity cutoff is supported strictly inside the classical velocity
domain. Thus its product with the normalized solution is globally
bounded and smooth in velocity on compact time-space regions. At every
possible contact the cutoff is identically one on a fixed neighborhood;
its operator defect is a separated receiving tail, bounded by the
solution norm. No transition-region commutator involving an uncontrolled
solution derivative is used.

Clipping exterior representatives changes a joint Lebesgue-null set;
Fubini gives the original equation almost everywhere for the clipped
representative. The resulting extremal inequalities for the smooth
cutoff function extend from almost everywhere to everywhere because
both the transport derivative and the extremal integral are continuous.
Uniform compact Hessian bounds at small increments and bounded tails
justify that continuity. The pointwise selected even kernel then gives
a bounded source H0 at the contact. This uses the premise for all
admissible kernel pairs; it does not pretend that the original source
representative had its essential bound at every individual point.

The contact test has a positive value at the tested violating pair,
while its spatial/velocity penalties exclude all sources outside the
11/16 core and its time penalty excludes the initial endpoint.
Continuity on the remaining compact set gives an attained positive
maximum. A diagonal pair cannot give one. Thus all differentiations
occur strictly inside the classical region and away from the singular
cost origin. Velocity jumps keep the two positions fixed, so global
comparison in velocity needs no spatial extension of the solution.

## Contact signs and coordinate compensation

With Y=x0-x1 and W=v1-v0, the four gradient identities in DCB8 are
correct. The right-time-endpoint condition is also in the stated
direction: the left derivative of the test at a right-end maximum is
nonnegative, hence partial_t G0-partial_t G1>=-B_t.

The transport difference is therefore bounded below by

    -A W dot grad_Y F +v0 dot grad_x psi0
                         +v1 dot grad_x psi1-B_t.

For the jump comparison, the left side subtracts
grad_v G0 dot h(w0)-grad_v G1 dot h(w1). Inserting DCB8 leaves
exactly -A grad_W F dot(h(w1)-h(w0)) and the two ordinary cutoff
compensators. This verifies DCB10 with the original coordinate
truncations and the indicated physical marginal order. Joint central
symmetry is neither used nor needed.

Combining the selected equations and these upper/lower comparisons
gives 0<=A[W grad_Y F+J_Pi F]+C0. All localization terms in C0 are
bounded by fixed cutoff norms, the stable upper bound, and the bounded
contact velocities. No solution derivative or kernel regularity enters.
Positive contact implies A a rho^beta<2. Since beta<sigma, the negative
term is at least c(a/2)^((sigma-beta)/beta)A^(sigma/beta) in magnitude.
Taking A structurally large gives the contradiction. Reversing the
ordered pair and using the upper comparison for F yields the absolute
same-time estimate even when F itself is not reflection symmetric.

## Time comparison and dimensional scope

The same-time result already holds on the larger 5/8 phase box at
times above 3/8. Starting the later-time SCI path in the final 1/2 box,
stopping at velocity exit from 5/8, and taking h structurally small
keeps every nonexit spatial endpoint inside 5/8. The earlier time t1
is above 1/2. Thus DCB12 is used only where it was actually proved.

The selected even coefficient field has a pointwise bounded source
for the smooth cutoff solution. Replacing its microscopic part by
the SCI floor has error e_eta tending to zero for that individual
solution. This is a ONE-COORDINATE centered consistency estimate;
it does not assume a cutoff rate for arbitrary signed joint plans.
The actual stopped receiver is retained, including velocity overshoots.
Exit costs O(h), while stable maximal control gives the beta moment
C h^(beta/sigma). Position displacement costs h^(beta/(1+sigma)).
After eta tends to zero, the latter is the slower power, proving the
stated Euclidean time exponent. Large time gaps use boundedness.

The direct bridge therefore closes its conditional classical comparison
without the GSC implementation premise. An appropriate global cost
inequality, and its required dimensional scope, remain unproved. No
source repair or change of hypotheses was needed during this audit.
