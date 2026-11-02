# Independent audit of the positive rank collision measure

Date: 2026-11-02. Auditor: `/root/lower_activity`.
Source: `carrier_packing_positive_rank_collision_measure.md`, blob
`13691131583671728a8b8c8d0ba4ce39eae9c046`.
Verdict: **NO_GAP_FOUND** in PRC1--6 in the stated BLT scope, with
the separate bounded-jump finite-moment premise retained for PRC5.

The current Xi is a finite signed measure because E TV(R)<infinity.
Its zero base projection follows from the BV chain rule and uniform
rank marginals, and hence is a Borel measure identity, not only a
formal smooth-test statement.

For PRC1, put D_delta=R_delta-R. It is continuous BV with deterministic
uniform norm O(delta^beta). The bounded smooth process phi(t,R,V)
has drift phi_t dt+phi_m dR+L_K phi dt and an L2 martingale. Indeed
bounded velocity derivatives and bounded phi bound its jump square
integral by C integral min(|w|^2,1)K(dw), even with sigma<=1 tails.
Integration by parts against D_delta makes its expected endpoint
and finite-variation terms O(delta^beta); the bounded predictable
martingale integral has mean zero. This pays the smooth-test transfer
without requiring uniform integrability of TV(R_delta).

Symmetric spatial smoothing then permits exact exchange of the two
independent copies. On the tube the two ranks differ by at most
C delta^beta. BLT's uniformly integrable linear tube pays replacing
the second rank by the first in a Lipschitz test. The remaining
integrand for psi>=0 and increasing eta is

    psi(t,R)(V-V')[eta(V)-eta(V')]>=0.

This proves the stated velocity-order positivity of Xi.

The signed disintegration is also exact. With nu the base projection
of |Xi|, its velocity fibers have mass zero and total variation at
most one. Increasing smooth approximations to upper half-lines first
give nonnegative rational tails. Continuity of finite signed-measure
tails extends the conclusion to every real threshold outside one
common nu-null set. Their jointly Borel tail function c is nonnegative,
BV in velocity, bounded by one, and tends to zero at both infinities.
Its derivative is -xi. Therefore M=c nu dv is a positive locally
finite measure and Xi=-partial_v M, with the sign used in PRC4.

Ito for (R,V) gives

    partial_t Gamma+partial_m Xi=L_barK^* Gamma,
    integral phi_t dGamma+integral L_barK phi dGamma
                                  +integral phi_(mv)dM=0.

Disintegration of the actual row on finite annuli preserves its
evenness and bounds Gamma-almost everywhere. No closed-state Markov
law or independently continued physical trajectory is required.

For PRC5 the clipped identity eta_N has |L_K eta_N|<=C/N under
the bounded-jump premise, since its second derivative is O(1/N).
Its actual product identity converges by first-moment domination
of endpoints and time terms. For any nonnegative smooth compactly
supported base test psi, choose a bounded primitive phi with phi_m=psi;
it need not vanish at m=1, since Ito is being applied to actual ranks.
The increasing derivatives eta_N' then allow monotone convergence
on the positive M, proving integral M(dv)=Pi. This argument does not
assume in advance that integral |V|d|Xi| is finite. That distinction
is useful when treating unbounded velocity exhaustion.

Finally, support of the finite signed Xi on the SAME ordinary Borel
graph would force Xi=0 by injectivity of its base projection; the
stated conditional closure is valid. Such support is not implied by
Gamma being monokinetic. The graph identity is only in ordinary
occupation, while Xi integrates against rank variation. PRC explicitly
retains that missing transfer, and none of its positive velocity-density
conclusions removes it by itself.

## Appended actual-meeting formula

PRC7 in source blob `5a9d1a6338849db766efba73fdbe0d6074f04e1a`
also passes independent audit. LPC excludes tangencies and BLT makes
the actual pair meeting count integrable. The pair order indicator is
therefore a BV path whose derivative is the signed meeting-count
measure. Conditional BV Fubini gives its first-path average as dR.
At deterministic times its conditional value is exactly the rank by
spatial non-atomicity; distributional uniqueness and the continuous
rank version fix the identity on the strip.

Testing this signed-measure identity by a bounded first-path Borel
function is legitimate under the integrable count bound. Exchanging
the two copies at each meeting uses their exactly equal ranks and
gives PRC9, with its factor 1/2 and sign(Y).

The interval-in-velocity measure in PRC10 has derivative -Xi, since
sign(Y)[phi(V)-phi(V')]=integral_(min(V,V'))^(max(V,V')) phi'(v)dv.
It is locally finite and its conditional velocity density tends to
zero at both infinities by dominated convergence against the finite
meeting-count measure. To compare it rigorously with PRC3, disintegrate
both over the sum of their finite base control measures. Their density
difference has zero velocity derivative and is therefore constant on
each fiber; the vanishing tails make that constant zero. This proves
the asserted equality without a hidden weak-tube defect or an assumed
absolute continuity of the meeting base measure.

In finite-moment scope, its velocity integral is exactly
one half the expected sum of |V-V'| at the actual meetings, with the
same time/rank location. The ordinary graph identity still has not
been transferred to the two crossing velocities.
