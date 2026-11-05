# Independent reconstruction of the limiting spatial-label theorem

Date: 2026-10-27. Reviewer: `/root/fresh_noise`.
Verdict: **NO_GAP_FOUND** in the exact scope of the frozen source below.
This is an auxiliary compactness theorem. It does not resolve the original
all-order Hölder problem or exclude the limiting measurable partition.

Frozen source:

- `limiting_spatial_label_partition_20261027a.md`, blob
  `fc5d60fc9df3e06617f88ccbd0804a31ef7549d0` (LSP).

Dependencies read or independently reconstructed:

- MRP, blob `24bf43568433987c8b6f000bae1ca60d227d8b25`, with this reviewer's
  full audit `sharp_profile_martingale_realization_independent_audit_20261027a.md`.
- TCR, blob `ccecb74f87b8266b7c765b329549250ba84bb4ab`, authored by this
  reviewer and independently audited by the LSP author.
- NBM, blob `fb6d9edbeccc4dc30efbe578a274903e74ef5add`, authored by this reviewer;
  the spatial classification in LSP is nonetheless proved in full there.
- `direct_same_time_contact_overlap_reduction_20261027a.md`, including the
  exact raw normalization, cap-time receiver purity, and spatial separation.

The reviewer and author discussed finite-channel removal and the consequence
of conditional state averaging after spatial label visibility. This is a
separate reconstruction in shared context, not blinded review.

## LSA1. The globally positive finite channel

For J(w)=a(1+|w|)^(-d-sigma), a<=lambda/2, integrability at both zero and
infinity is immediate, and J<=lambda nu/2 pointwise. Marking all countably
many jumps is legitimate: on increasing annuli it is ordinary finite-rate
marking, the selected compensator converges monotonically to J(w)dw dt,
and the total expected selected count is qT<infinity. Thus only finitely
many selected jumps occur almost surely, even though the original process
has infinitely many small jumps.

The bounded no-selected-jump density exp(qt)1_{L_t=0} is a true martingale.
Its likelihood preserves the complete initial tagged law. The product-rule
proof in TCR identifies the remaining compensator as K-J under the new law;
no independence of future controls from the selected process is required.
Symmetric truncation has no new drift because the truncated first moment
of J is zero. The divergence of its full first moment when sigma<=1 causes
no difficulty. The field b is bounded, so its J-compensator is integrable.

The exact binary deficit r=I+(1-2I)b gives the discounted receiver identity.
Retaining its nonnegative terminal value yields FIRST-order O(alpha), not
sqrt(alpha). Removing the discount costs only exp(qT), fixed in alpha.
Consequently the same law, with the same J and mean m, works at all velocity
cutoffs R. This feature is essential to the subsequent optimization.

## LSA2. Receiver averaging and the logarithmic classifier

On |v|<=R and |a_receiver|<=1, the common lower bound
J(a_receiver-v)>=a(2+R)^(-d-sigma) proves the localized receiver deficit.
For binary I, averaging commutes with absolute deficit exactly; no Jensen
loss is introduced. The global sharp spatial modulus of m follows by
averaging the same-velocity comparisons of the original field b.

The two threshold cores have separation

    [ (1-2epsilon) exp(-C_1 alpha) ]^(p/alpha)
          >=exp(-pC_1-4p epsilon/alpha).

The nearest-core estimator is Borel. One direct verification uses continuity
of m, exhaustion of the receiver variable by compact balls, and projection
of a closed set with compact receiver sections. Empty-core conventions are
measurable and give the claimed implication on the good classification event.

The bad event is bounded by three terms: localized deficit divided by
epsilon; actual velocity tail R^(-beta); and Gaussian displacement beyond
one third of the core separation. With epsilon=alpha s/(16p), the latter
is at most C exp(-3s/4) by the Gaussian first moment. The stipulated range
alpha s<=p puts epsilon<=1/16, within the earlier threshold range.

Optimizing (1+R)^(d+sigma)/s+R^(-beta) at
R=s^(1/(d+sigma+beta)) gives precisely

    theta=beta/(d+sigma+beta).

The observation is only a static information test. No derivative of its
Gaussian variance enters a physical balance, so no artificial Gaussian
Fisher-information charge is being omitted.

## LSA3. Actual tagged path/control compactness

The stable upper bound gives uniform beta moments of the path supremum by
the small-jump L2 estimate and the large-jump beta-moment estimate. Transport
then supplies the position moment. The bounded likelihood also preserves
the original moment estimates. The stopping-time increment estimate follows
from the same jump split and proves Aldous tightness.

Keeping I and the relaxed even multipliers in the joint limit is necessary.
The weak-star multiplier set on the finite measure
(1 wedge |w|^2)nu(dw) is compact metrizable. The compactness passage from MRP4
uses joint continuity of the controlled generator on smooth compact tests
and atomless time marginals for the control measure. The small-jump second
moment bound C epsilon^(2-sigma) excludes an extra Brownian velocity part.
No convergence of the pointwise state-dependent kernels is assumed.

The resulting position is continuous and satisfies X'=V (or its reflected
version). Evaluation of the position at every fixed time is therefore a
continuity point of the path convergence, even if the velocity jumps at
that time. Initial label masses remain bounded below by p_*.

## LSA4. The nonlinear positive-noise risk really passes to the limit

For fixed r>0, gamma_r is bounded continuous. Tagged state convergence at
each fixed t gives pointwise convergence of

    p_(n,i)(t,y)=E[1_{I_n=i}gamma_r(y-X_t^n)]

to its limiting counterpart, for every t,y. These nonnegative functions
have converging total masses T P(I_n=i). Scheffe's lemma therefore gives
L1 convergence on the FULL time-space domain. There is no unproved density
claim for the unblurred occupations and no compact-space truncation loss.

The exact binary Bayes-risk integrand is H(a,b)=ab/(a+b). Its partial
derivatives b^2/(a+b)^2 and a^2/(a+b)^2 lie between zero and one, so it is
Lipschitz in the sum norm, including by continuity at the origin. L1
convergence therefore passes the integrated risks. For each fixed s, the
condition alpha_n s<=p eventually holds, giving the claimed logarithmic
risk bound for the limit at every fixed positive noise level.

Weak convergence of arbitrary spacetime occupation measures would NOT
justify this step with time revealed exactly. Here it is the continuous
position component of actual path convergence that supplies fixed-time
convergence and hence Scheffe convergence. The source explicitly identifies
this distinction.

## LSA5. Zero-noise visibility and the common forward coefficient

Let U be uniform observation time, independent of the path. Data processing
gives R(0)<=R(r). For the reverse limiting inequality, bounded continuous
functions are dense in L2 of the finite law of (U,X_U). Approximate the
optimal conditional mean by such functions and use them as estimators at
(U,X_U+rG). Dominated convergence proves R(r)->R(0). Since the logarithmic
bound tends to zero, I is almost surely a Borel function of (U,X_U).
Selecting a binary Borel version yields the stated dt tensor Q assertion.

The tagged occupations are then carried by disjoint measurable moving
spatial sets. Their positive masses remain T P(I=i). The statement is
correctly made only for almost every observation time, not for every time
simultaneously along every path.

The common coefficient assertion also follows. Conditionally average the
predictable multiplier under dt tensor Q given (t,Z_t), using the finite
reference jump measure to form one joint Borel density. Bounds and evenness
are preserved. Since I is already determined by (t,X_t) at occupation-almost
every base point, inserting 1_{I=i} leaves that conditional average unchanged
on the corresponding tagged support. Thus both tagged phase marginals solve
the same weak forward equation. The conclusion does not identify conditional
path laws with one Markov transition family and supplies no uniqueness.

## LSA6. Application and remaining scope

DSC3 gives the needed compact initial receiving fibres at the RAW same-time
anchors, with O(alpha) endpoint deficit and structural positive spatial
separation. MRP realizes the original continuous sharp field on the whole
finite horizon; clipping retains its exact modulus and supplies the paid
continuous BV source. These are exactly LSP's family hypotheses. The initial
positions have a convergent subsequence, and the common initial velocity
law survives in the limit. No uncontrolled TVA approximant seminorm or
future-time extension is used at this interface.

Accordingly, target failure implies the actual limiting spatial-label
partition asserted by LSP. Excluding that partition is still a new theorem
to prove. Topological full support, conditional state averaging alone, and
the existence of two mutually singular forward solutions do not supply an
automatic contradiction. Treating the Borel label as differentiable or
assuming a strong Feller property would import precisely missing regularity.
