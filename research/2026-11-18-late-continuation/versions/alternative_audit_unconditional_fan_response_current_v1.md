# Independent audit of FRC31: actual fan response and its transfer limit

Date: 2026-11-18 UTC. Auditor: `/root/alternative`.
Reviewed source: `notes/communication_unconditional_fan_response_current.md`,
FRC31 version 1, Git blob **c049b335bfb9e0eefb7c440a8d42b8ea8ff0c115**.
Verdict: **NO_GAP_FOUND at the stated smooth actual-fan scope**. This is
not an audit of a rough response-weight transfer or a native overlap
theorem; both remain unproved in the source.

## 1. Actual independent coordinates and responses

I reconstructed the calculation from the actual equation
`C_t=Z+sqrt(2)a B_t`, `X'_t=g(t,X_t,C_t)`. The prior in FRC2 has mass
one, vanishing endpoints, `E zeta^2=pi^2/R^2`, and `E[Z zeta]=1`.
For fixed Brownian path, differentiating the entire center path in Z
gives `J=integral K_r dr`. For the independent Gaussian coordinate
`Y=B_T`, with its residual Brownian bridge held fixed, the center
derivative is `sqrt(2)a r/T`; hence the endpoint response is
`sqrt(2)a Q`. The two integrations by parts in FRC7 therefore have
the same `phi_c` term and the displayed different spatial responses.
The noise-increment response in FRC6 correctly integrates all later
center times. No instantaneous-response substitution is used.

Subtracting the two actual input identities gives the distributional
derivative of the positive measure `m_W=E[W delta_X]`. Its variation
is at most `E|xi-zeta|`, bounded by the stated square root because
Z and the Brownian terminal coordinate are independent. At the
imposed smooth-flow integrability level, `EJ=E[zeta X_T]` follows
by truncation; alternatively bounded first derivatives directly
bound J. The BV compactness argument identifies a global integrable
BV density for m_W. Its supremum is bounded by its total variation.
This conclusion concerns the weighted measure, exactly as stated.

## 2. Positive response mass

From the actual velocity moment, the endpoint error has L2 norm at
most `TM`; Cauchy with the prior score proves FRC14. For the late
increment `Y_delta=B_T-B_s`, its regression coefficient at time r is
`(r-s)/(T-s)` when r is after s. Gaussian integration by parts thus
gives exactly `sqrt(2)a E integral_s^T (r-s)K_r dr`.

The independent future increment has zero covariance with the part
of `X_T-x_*-TZ` accumulated before s. For r after s, adaptedness
replaces the increment by `B_r-B_s`; therefore the opposite bound is
`M integral_s^T sqrt(r-s)dr`. With `s=T-2epsilon`, the factor is
`4sqrt(2)/3`. The displayed late-response estimate, choice of
epsilon, and lower bound on EW follow without any derivative bound
on g_x uniform over a family. The conditions `R/M` large and `M/a`
bounded give a uniform positive response mass at fixed T.

The M=0 sentence is a harmless degenerate conditional calculation;
in the nondegenerate globally smooth bounded-derivative class the
simultaneous identities themselves generally exclude that case.
No result relies on realizing it.

## 3. Native inputs and exact transfer limitation

The winner inequality gives FRC19 with the factor `4a^2t` from the
Brownian center. The cos-squared prior is bounded by twice the
uniform probability density on the same interval. Thus the stated
SOF/BSC finite-radius seed and height inputs give `M/a` bounded and
`M/R` tending to zero for `sigma/2<gamma<1`. Smooth selector and
flow assumptions are still imposed separately; they are not
silently derived from those native estimates.

I checked the sufficient transfer claim by truncating W at L.
At fixed L, the response submeasure is at most L times the actual
endpoint law, and this domination passes under weak convergence.
Uniform integrability of W controls the remainder uniformly; with
endpoint tightness it also prevents loss of response mass at
infinity. The limiting response is consequently absolutely
continuous with respect to the limiting actual endpoint law. The
source does not infer this uniform integrability from its BV bound
or from a bounded mean of W. It also does not infer overlap between
the absolutely continuous components of two different laws.

## 4. Proposed entropy cancellation

Writing `p=D_c`, the exact identities are
`J'=1-(partial_Z p)/(2b)` and
`partial_Z D=D_c+J D_x`. Integration by parts gives

    E[(partial_Z p)/J]
       =E[zeta p/J+p (partial_Z J)/J^2],

which proves FRC21 with its stated signs. Applying the same prior
integration to `(partial_Z D)S` gives FRC22 because
`partial_Z S=S_c+J S_x`. The two resulting remainders are different;
no cancellation or future-conditioned independence is available
from these identities alone. The additional positive-density,
smoothness and integrability assumptions in this section remain
explicit.

## 5. Scope retained

FRC31 supplies a positive BV response current for a genuine smooth
actual fan and a quantitative nonvanishing mass bound. It does not
prove response uniform integrability, an unweighted density bound,
rough native transfer, complementary-field overlap, or the target
Hölder theorem. The source states each of these limits correctly.
