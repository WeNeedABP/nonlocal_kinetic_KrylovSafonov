# Independent audit of the full-ball original fiber observation

Date: 2026-10-26. Reviewer: `/root/flatness_all_dimensions`.

CANDIDATE_VERSION: `linear_fiber_deficit_observation_20261026.md`, frozen
Git blob `46e75c748cd18c5b2c2212a035d919add418e4b9`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate actual LLM worker with inherited
parent context. The complete source was read and the new baseline,
drift, compensator, and contact-exponent arguments were independently
reconstructed. This reviewer previously audited the complete SOR and
RCA inputs and authored WFC, which has its own separate review. This
is shared-context mathematical scrutiny, not formal verification or
a fresh-context expert review.

SCOPE_CHECKED_AND_NOT_CHECKED: LFD1--5 under the exact actual-law,
classical-test, source, and stopping hypotheses inherited from SCI,
SOR, RCA and WFC. The contact conclusion remains conditional on its
displayed negative-transport budget. No spatial upper comparison or
unrestricted Holder conclusion is certified.

VERDICT: NO_GAP_FOUND at the frozen source.

## Full receiving channel and explicit baseline

At every alive velocity |v_i|<3/4, a receiver u in B_(1/2) has
|u-v_i|<5/4=D. The chosen q satisfies

    q/|B|<=lambda D^(-d-sigma)/8,

so the uniform common receiving channel lies below K_i/8. The radial
finite density p=(q/|B|)1_(|w|<=D) dominates j_c(v_i+w), and is at
most lambda |w|^(-d-sigma)/8 wherever it is nonzero. Therefore

    a=lambda nu-p>=7lambda nu/8

is a nonnegative even, state-independent Levy density. Its finite
subtraction from the full stable measure changes the characteristic
exponent by at most 2 integral p. This gives a positive-time kinetic
density after integration along the affine Fourier trajectory, with
exactly the same integrability argument as SCI/SOR.

The independent finite remainders are

    (K_epsilon-lambda nu)+(p-j_c(v_i+w)).

Both summands are nonnegative. The first vanishes below epsilon and
has a finite stable-tail dominating proposal rate; the second is at
most p. Hence interlacing two independent additive a noises, the
finite remainder proposals, and the independent common clock gives
an actual coupled law. Turning j_c off outside the source comparison
region preserves this decomposition in a global extension. The
sum in each marginal is exactly K_epsilon, not merely a comparable
kernel with a changed PDE drift.

Conditioning on complete proposal schedules and independent input
marks leaves an independent positive-duration additive pair after
the last proposal. The unrestricted continuation consequently has
fixed-positive-time densities and occupation absolute continuity.
Restriction to pre-stop occupation is valid; no terminal density
at the random comparison stop is inferred. Independent thinning for
reserved labels does not change the physical law. RCA's bounded
mean-one likelihood then preserves the needed occupation-null sets
under Q. Thus the essential-source and exact exterior-value stopped
test arguments apply without any new limiting process theorem.

## Steering geometry with both removed finite channels

The reserved steering density is at most K_0/4, while the full common
channel is at most K_0/8, so the reserved channel fits inside the
first-only original channel. The same reserved-first-event flag and
pointwise likelihood product used in RCA are available.

In the no-common auxiliary law the ordinary small-increment drift
is the negative first moment of the removed finite densities. At a
threshold a<=e, the common density contributes magnitude at most aq,
and the active reserved density at most a b_k. Their cumulative
contributions are at most a/8 for coordinate 0 and a/16 for coordinate
1, using qT_star<=1/16 and RCA's disjoint-stage rate bound.

The ordinary compensated martingale brackets and large-jump rates
are still bounded by the original stable upper bounds. A martingale
displacement at most a/2 from the interval start, together with the
new drift, gives an actual ordinary displacement at most 5a/8<a.
From an intended reset time to a later time in the same interval,
the two-endpoint martingale bound plus drift is at most a+a/8<2a.
These are the same allowances used by the deterministic OCG/FWP
estimates, including their reset-relative velocity bounds. No new
probability loss beyond RCA's factor-four noise bounds is necessary.
Thus the no-common tube event retains probability at least 1/8.

The common clock has fixed rate q, independent of the auxiliary
construction. Its first event in the window succeeds throughout
that good tube event. Both receivers are inside B_(1/2), positions
are continuous at the event, and the common terminal jump is retained
in the actual PDE comparisons. This proves the stated positive success
constant. The no-common auxiliary law is used only for this geometric
calculation; it is not substituted for an original PDE test law.

## Exact observation measure and linear fiber deficit

The pre-observation measure has density q times the predictable
alive/no-earlier-common-event and spatial-proximity indicators against
actual pair occupation. Its mass is the compensator expectation of
the single successful common event, hence exactly its probability
and at most one. The uniform receiving mark has conditional density
H_U=1_B/|B|, independent of the pre-event pair state.

For each nonnegative physical gap, its common receiving compensator
therefore gives exactly

    integral mu_l(drecord) integral H_U(u) g_i(S,X_i,u)du
       = E_Q[1_success g_i(S,X_i(theta),U)].

The value on the right is the actual POST-JUMP terminal label of that
coordinate. RCA's unrestricted path-law domination bounds the low
terminal gap by A_l delta. Coordinate 1 retains its original marginal
generator under Q, giving high gap at most delta. Restriction to
success only decreases these nonnegative quantities. No optional
stopping identity under the restricted measure is invoked.

Multiplying by |B| proves the full receiving-fiber deficit estimates.
For a record-dependent nonnegative receiving weight dominated by
C H_U, pointwise domination before integration gives the same bound
with factor C. The mark density has no holes, so there is neither a
deleted-volume term nor a Cauchy-Schwarz energy square root. Both
spatial marginals retain the same actual clock and paired proximity.
Subtracting the two gap integrals from the measure's mass proves
the signed fiber lower bound LFD3.5.

## Velocity contacts and quantitative threshold

For centers in B_(1/4), the radius-1/8 quadratic optimization has its
maximizer within radius 1/16 of its center. A contact ball of radius
1/16 lies inside B_(3/8), hence inside the full receiving ball B.
WFC1's local deficit is therefore bounded by the full epsilon_i in
LFD3.4. Its pointwise original-PDE estimate uses the original classical
kernel, while the sampling measure comes from the actual approximating
controlled law; these two roles are correctly distinguished.

Integrating WFC1 and applying Holder gives exactly

    C Z_i+C Z_i^theta (1+H_src+a_pen+B_i)^(1-theta),
    theta=sigma/(d+sigma).

At l=L^(-a), 0<a<1, the likelihood product has log A_l=o(L), so
Z_i<=exp[-L+o(L)]. For 0<=b<sigma/d, the hypothesis
B_i<=exp[bL+o(L)] makes the nonlinear exponent
-theta+(1-theta)b strictly negative. The lower restriction b>=0
correctly accounts for the fixed constant and penalty terms. Thus
the claimed improvement from sigma/(2d) to sigma/d is valid.

This last estimate does not pay the contact transport. The selected
velocity can differ from the actual path velocity, and the resulting
spatial-gradient discrepancy remains unbounded by the fiber-value
identity. The candidate explicitly retains that unresolved premise.

Frozen dependencies reviewed in the earlier complete audits: SOR
`654fa6062df76f8c2486359953d6faf76ab69f91`; RCA
`bc268b6cbbb06277f555b181587954994c9e4719`; SCI
`764547c3adad09528467d3acd4cd30ac93844a29`. WFC1--3 were separately
reviewed at their recorded frozen versions; the subsequent unchanged
pointwise contact argument is the one used here.

ISSUES: No material issue found. The new conclusion is full weighted
fiber smallness on one actual common observation measure, linear in
the near-extremal gap. It remains a weighted statement at the actual
positions and supplies no collision-flux estimate at intervening
positions or uniform spatial translation modulus.
