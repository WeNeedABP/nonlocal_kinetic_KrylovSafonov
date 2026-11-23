# Independent audit of JPS36

21 November 2026 UTC. Reviewer: `/root/height_particles`.

Candidate read completely and frozen for this review:
`../notes/current_two_receiver_product_and_separable_partner_gap.md`,
blob `c95ec5f2d758034032c85df4e3b65d2586024abd`.

**Verdict: NO_GAP_FOUND in the declared actual-channel, scalar, and
separable-individual-height scope.** This is not a proof of a normalized
copy-tail payment or of the mathematical target.

## Provenance and independence

The reviewer authored PCE36, an antecedent of J12/J22, and earlier
independently audited EGB and SRJ. Those are declared inputs rather than
new independently authored claims in this review. The constrained pair
minimum, partner Jensen/KL calculation, and averaged-channel conditioning
in JPS were reconstructed directly here. Root supplied the averaged
individual-potential suggestion; the reviewer did not co-develop it.

## 1. The actual two alternatives and fixed-total minimization

The two physical jumps in J1--J3 are alternatives on the independent
product law. Coupling their own actual receiving kernels at the same u
only adds compensator integrands. For an actual pair potential U=S+eta P,
the unchanged companion and P_post>=0 give
u_0+u_1>=Y_0+Y_1+S>=L_nat+S. No simultaneous physical jump or changed
original row is required.

For fixed total q, differentiation of
exp(eU+A_0-eu_0)+exp(eU+A_1-e(q-u_0)) on 0<=u_0<=q gives
u_0=(q+(A_0-A_1)/e)/2. Clipping this point to the interval produces
exactly both branches of J6, including the endpoint branch that assigns
all q to the larger A. The Jacobian or normalization of a source law
does not enter this scalar calculation.

Adding e(q-2U)-2 yields the convex infimal-convolution value G(q).
Its unconstrained minimizing total is the sum of the two independently
clipped scalar optimizers. Thus restricting q>=M gives G(max(M,q_*)),
as in J8. When both individual optimizers are strictly positive, every
larger total stays in the equalizing branch; direct substitution gives
2(exp(-Delta/2)-1+Delta/2). The sending subtraction S+2eta P in J11 is
necessary and is retained. A large positive product likelihood can make
the native constraint inactive.

## 2. The true receiving-power source

PCE's source is the actual (1+U_post)^b reward under each original
common subchannel, hence after division by exp(-eU)K it is precisely
eta e times the displayed sum. For 0<b<1,
(1+u_0)^b+(1+u_1)^b>=(2+u_0+u_1)^b. Apply the fixed-total lower
bound before minimizing in q. This proves J13. Its right side is at
least eta e(2+M)^b because G(q)>=G(q_*); it need not be attained at M
or q_*, and the candidate correctly makes no exact-minimum claim.
The common channel rate remains in every later integral.

## 3. The separable individual boundary and partner entropy

For fixed own sending/receiving records, the own increment U_0'-U_0
is constant with respect to the opposite-parent posterior. Therefore
averaging the actual receiving expression first gives exactly the
single ratio rbar in J17. The boundary is U_0'>=0. Replacing it by a
nonnegative PAIR-height boundary would weaken and change this argument;
the candidate does not make that replacement.

The correction c_Q in J18 is exactly f(A)-A, including the boundary
A=-Q. Since dP_a'/dP_a=r_b/rbar,
log rbar-E log r_b=KL(P_a||P_a'). Inserting the two c_Q terms proves
J19 whenever the signed pieces are integrable. The nonnegative
minimization difference itself is well defined more generally: f is
bounded below by -1-Q, while its positive part is controlled by log_+ r
and E r=rbar<infinity. The candidate's localized/extended formulation
does not assign an infinity-minus-infinity expression a value.

Concavity in r of the scalar infimum proves the nonnegative sign
independently. Under the stated lower-likelihood condition all c_Q
terms vanish, so J20 is exactly KL. No global KL lower bound survives
without its boundary corrections. The posterior in this identity is
the actual opposite parent, not a new observation-noise variable.

## 4. Averaging a channel against an opposite original law

At a fixed own record, every pair subkernel is dominated by the same
own original physical row. Averaging against a probability preserves
that domination. For the future-count norm, an own stopping time is
also a stopping time in the independent product filtration. First apply
the uniform pair conditional count bound there, then average the
independent opposite path conditional on the own history. This proves
the claimed own stopping-time count norm. It does not condition the
own physical path on a future selection event.

The resulting PCE potential is original-own-adapted and therefore
preserves the separability used in J17. Its source contains the
unweighted original opposite marginal in J22, however, not the
current kernel/height posterior. Jensen applied to
F/(dP_a/dmu_j) gives J23, with any mass outside the support of P_a only
improving the lower bound. This shows the possible exponential rarity
price and does not pay it.

## 5. Scope retained after review

The candidate preserves the full actual row while restricting only
nonnegative excess and specified source terms to the genuine common
channel. It keeps true own and pair post-heights distinct. Time-varying
weight derivatives, copy terms, and real exits are explicitly outside
these instantaneous identities.

The remaining chronological problem is genuine: the KL comparing
pre-mark and post-mark opposite posteriors does not automatically pay
the KL comparing the pre-mark posterior to the unweighted opposite law.
No overlap lower bound, relative copy-tail bound, or target regularity
conclusion is added by this audit. No edits were requested.

Fixed authorized research window: 2026-11-21 07:31:32--17:31:32 UTC.
