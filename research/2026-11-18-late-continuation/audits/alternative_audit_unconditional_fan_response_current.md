# Independent audit of FRC31: actual fan response and its transfer limit

Date: 2026-11-18 UTC. Auditor: `/root/alternative`.
Reviewed source: `notes/communication_unconditional_fan_response_current.md`,
FRC31 version 1, Git blob **c049b335bfb9e0eefb7c440a8d42b8ea8ff0c115**;
extended below to version 2, blob
**0160af071617e7290ebbe6492c7bc359d8d25603**.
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

## 6. Version 2: actual BPF response non-uniform-integrability

I read the complete added Section 7 and reread BPF31 v3, blob
`61d7cd74763a7cad02ebc896b4ed8b8d2f617fb8`. Its exact implicit
selector formula gives `2/3<=g_c<=2` and `g_x>=0`. Therefore

    K_r/K_(r+T/2)
      =[g_c(r)/g_c(r+T/2)] exp(integral_r^(r+T/2) g_x)
      >=1/3.

The first-half response is at least one quarter of J. Multiplying
that half by its weight at least 1/2 proves `W>=J/8` pathwise.

BPF's positive-probability Brownian event has a limiting endpoint
jump of size at least two at a parameter in a fixed strict interior
compact. For each fixed L, a measurably chosen rational interval of
length at most `1/(2L)` brackets that jump. At all sufficiently late
represented indices its endpoint difference is at least one. The
integral of the smooth nonnegative derivative J_n over that interval
is thus at least one, while its part with `J_n<=L` is at most one
half. The cos-squared prior has a fixed positive lower bound on the
compact containing these intervals. Fatou on the same Brownian
event proves a positive tail-expectation lower bound independent of
L. This argument uses only rational endpoint convergence; it does
not assume derivative convergence. The complete smooth finite-stage
parameter maps can be recovered from their rational values, so the
representation preserves the integrated derivative law. The bound
`W>=J/8` then proves non-uniform-integrability of W as claimed.

Finally, BPF's exact smooth envelope on its unchanged Brownian law
satisfies `d E D/dt=E Th+2b E(1-g_c)`. Here `Th<=0`, `D>=0`,
`D<=2C`, and `g_c>=0`. Integrating proves the uniform absolute
material-work bound in FRC26. Every finite-stage term is integrable;
the identity is not transferred from a stable process or a different
law. The source correctly notes that an opposite full-source bound
and a complementary native pair are absent.

Verdict for version 2: **NO_GAP_FOUND**. The new diagnostic disproves
deduction of response-weight uniform integrability from precisely
the listed one-field ledgers. It does not disprove direct domination
after averaging Brownian paths, endpoint overlap, or the native
two-field conclusion.

The original audit bytes, blob
`4948dfec30c4322de6f7fe8b52f502fd24b7076c`, are preserved in
`../versions/alternative_audit_unconditional_fan_response_current_v1.md`.
