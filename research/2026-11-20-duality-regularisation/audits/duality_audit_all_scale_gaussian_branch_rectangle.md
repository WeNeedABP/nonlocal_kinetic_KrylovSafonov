# Independent audit of AGR34's all-scale Gaussian branch and signed rectangle

Date: 20 November 2026. Auditor: `/root/duality_bridge`.
Audited candidate: `notes/challenge_all_scale_gaussian_branch_rectangle.md`,
exact blob **ab02305b2aeab71aa59700ce6caee519ec0631a6**.
Verdict: **NO_GAP_FOUND in the augmented-law construction and finite-classical,
finite-cap, positive-lag signed rectangle, with the localization and source
conventions stated in the candidate.** The strict history payment is not
proved by this result.

## Sources and finite identities

I read the complete AGR34 candidate. Its ULR input
**36798783f02a22e0aa7a5b01676a3ffd028d6bb5** was previously independently
audited in **827a669af671199bd027b1f726bf206a37938ad9**. I also read the
complete exact LHG identity **57504e3a27bd5c1baf718f14810979e324f1e0bf**
and checked its scalar expansion directly. The finite-cap HC source
**5352fbe7d36674c77cd31754d1a9e06c1c580301**, actual KW/germ source
**9bfb5918afe47d56e99dd4c26581d91708f5ecf4**, and signed V18 source
**b4f1effbab70812ee7018ccef8cd7cf6eda44092** have the stated scope.
SLR5 explicitly uses the TRACE convention
`kappa_s=tr[D^T(2C_s)^(-1)D]`; AGR10 inherits this convention. If the
scalar isotropic leverage is used instead, the usual dimension factor
must be restored.

## Original endpoint law and residual ellipticity

The centered Gaussian density ratio is bounded pointwise by
`(c_+/c_-)^(d/2)`. The chosen c is at most half the certified common
Gaussian floor, so

    0<=c dG_Q/dP_(z,Q)<=1/2,
    P_(z,Q)-cG_Q>=P_(z,Q)/2.

Dividing by 1-c and by the SAME gamma_theta gives AGR4. The transported
variance theta/Q is not changed, and the residual remains normalized,
even and uniformly bounded above and below relative to that Gaussian.
Thus the inherited SDR or PMG construction applies to the actual
residual conditional endpoint, with changed structural constants.
No assertion that theta itself is an exogenous stable clock is made.

## The two branch drivers and conditioning

Conditional randomization of the ORIGINAL endpoint gives exactly
AGR6. The marked point process which keeps full w only on G and keeps
only Q on R has the deterministic compensator AGR7 relative to the
actual augmented past. On every finite collection of finite-rate bands,
the usual counting exponential therefore identifies its conditional
Laplace functional, including independent future increments. The
countable band exhaustion supplies the sigma-finite statement. This is
stronger than merely identifying separate expected jump counts and is
what licenses independence of the two branch drivers.

Residual endpoints themselves need not be independent of the Gaussian
driver. The candidate correctly avoids that assertion. They can respond
to its past through the original state and coefficient selector.

For a finite-band residual-clock cylinder, its conditional-expectation
martingale has jumps only at R atoms, because future increments of the
branch driver are independent of the actual past. A compensated
Gaussian endpoint martingale has jumps only at G atoms. The marked
Poisson drivers have no common atom times, so their quadratic
covariation is zero. Localization and the product formula preserve the
Gaussian compensated identity under these bounded clock tests. A
monotone-class argument then permits the full residual clock. This
argument applies to predictable test integrands with retained physical
history, not only to unmarked jump counts.

Likewise, future residual Q increments do not depend on the endpoint
at the distinguished current R atom. Disintegrating the original
marked identity therefore retains its actual residual endpoint row
under inserted-atom Palm conditioning. Its rate is `(1-c)nu_a`, and
its incoming history remains the one from the augmented original law.

## All-scale passage and the signed original source

The cleanest implementation keeps the full residual source/observer
clock and exhausts only the Gaussian physical generator by finite
Q-bands. For each finite band the identities AGR11--12 are ordinary
integrable signed identities. The source sum is exactly
`cG+(1-c)R=P`, tested in one common base observer; hence the physical
height derivative cancels against the full original generator once.
The nonnegative R_Q is the remainder inside that same action, not a
second use of the bridge or scalar curvature.

At a fixed finite cap and positive lag, compact pre-parent localization
makes the Gaussian-observed log-odds and their first two velocity
derivatives bounded globally in output. Indeed the common Gaussian
score is an affine output term plus a conditional mean of a bounded
latent center; the affine term cancels in the log-odds, and conditional
center covariances bound the derivative of that difference. The cap
also bounds T_i above and below uniformly. Consequently the cosh
increment in N_Q is bounded by `C min(|w|^2,1)` and

    N_Q<=C min(Q,1).

The analogous signed height mean has its ordinary even second-order
small-increment cancellation on the compact source neighborhood.
Outside that neighborhood its bounded cap and the Gaussian tail give
an exponentially small small-Q remainder. Since a<1, the small-Q
integral of Q nu_a(dQ) is finite. The large-Q rate is finite and uses
only bounded capped quantities. These statements justify the full
Gaussian signed action before monotone passage of its nonnegative
N_Q and R_Q decomposition. Their constants can depend on finite j,
cap, source localization and positive lag; uniform native control is
supplied only by a subsequently justified signed estimate.

The residual graph and its future observer remain exact, including
full marks at actual source-box exits. The honest residual-clock stop
keeps the entire crossing mark. Its probability tends to zero, while
finite-cap removal secants pay its entropy; no nonexistent finite
first moment of the complete stable clock is used. Positive-lag
intrinsic Gaussian floors and inverse moments are unchanged except
for the structural intensity factor 1-c.

## Resulting scope

The inherited characteristic boundary identity consequently gives
AGR14 with both all-scale Gaussian physical reserves, no artificial
large-mark cutoff, and no finite residual loss c_res. The physical
source, residual Palm source and Gaussian branch action are all on
one augmented original law. Their carriers are different in the
precise way the candidate states.

In particular this audit does NOT identify a residual operational
population with a physical Gaussian population, commute a rough
residual row through the observer, or charge an inverse-age weighted
history to an unweighted physical source. Proving that comparison is
the remaining substantive step. The all-scale branch law makes the
needed Gaussian scales available but is not itself the strict gate.
