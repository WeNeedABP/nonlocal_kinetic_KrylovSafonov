# Parent reconstruction of stable-scale velocity-tube tracking

CANDIDATE_VERSION: block_reset_tube_tracking_20261026b_flatness.md,
Git blob fcf9bb63d7447a0684bff18d4b14bd22c100ce73.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: `/root/alternative_analysis` read the
complete candidate and independently reconstructed its block controls,
proposal probabilities, conditioning, iteration and QTG application.
The author is a separate child agent. The reviewer supplied the initial
block-reset idea and discussed the macro-conditioning device, so this is
a complete parent reconstruction with shared discussion, not a blinded
or formal audit. The parent had separately written and repaired QTG,
whose final audited source is fa3aba1e79f42a17bce8397881e862af20f6e7fc.

SCOPE_CHECKED_AND_NOT_CHECKED: BRT1--BRT7, all-dimensional original-law
velocity tube probability and its stated scalar periodic-profile corollaries.
No arbitrary measurable-set occupation estimate or full-target conclusion.

VERDICT: NO_GAP_FOUND in the final stated scope.

## Most fragile step reconstructed

Conditioning on the COMPLETE independent macro proposal configuration,
with all its proposals guaranteed accepted, gives a realized OU skeleton
using precisely those times and marks. The actual-minus-skeleton velocity
error has no macro jumps, even when a microscopic block contains many
macro times. This is why the block length may be eta^sigma regardless of
the spacing between macros. The independent microdriver retains an even
predictable acceptance coefficient after this conditioning.

At a block start with |E_0|<=eta/8, the two nominal controls at h/3,2h/3
are

    w_1=(eta/2)e_1,
    w_2=-exp(-b theta_2)E_0-exp[-b(theta_2-theta_1)]w_1.

Direct substitution in the OU impulse response makes the terminal error
zero. Both mark magnitudes lie between eta/4 and 3eta/4 when bh is small.
Their centers depend only on information already known at block start.
For h comparable to eta^sigma, the two time-mark volumes multiplied by
the lower Levy density are bounded below by structural constants:
h eta^d eta^(-d-sigma) is of constant size. Excluding other proposals
above r eta has a constant cost per block. Conditional on that full
medium-proposal configuration, the smaller even sum remains a martingale
with maximal second moment C h(r eta)^(2-sigma). Choosing r small makes
its path error a small fraction of eta at conditional probability at least
one half. Thus each block restores the core with a uniform positive
conditional probability. No altered source law is introduced.

## Remaining checks

1. For T>=c_*eta^sigma the equal-length partition with
   L=ceil(T/(c_*eta^sigma)) has no small final remainder and L<=C Teta^-sigma.
   Multiplying conditional lower probabilities gives exp(-C Teta^-sigma).
2. For a shorter total horizon, no correcting proposals are required. The
   no-medium-jump event and the conditional L2 maximal estimate give a
   lower bound exp(-C Teta^-sigma), including its limit one as T decreases
   to zero. The stated proof does not replace a constant success probability
   by an unsupported small-time exponential.
3. Position error solves Y'=-aY-E with Y_0=0, so its supremum is at most
   C Teta on the velocity event. This is a velocity-tube theorem; it does
   not claim the sharper kinetic position scale eta^(1+sigma).
4. The matching upper exponential order follows from the independent
   guaranteed lambda microstream of jumps larger than 2Aeta. Any such jump
   necessarily leaves a radius-Aeta error tube. Its rate is at least
   c_A eta^-sigma for sufficiently small eta.
5. The nominal macro-record probability uses ordered disjoint time windows,
   so there is no missing factorial. The cost of J specified macro proposals
   is bounded below by exp(-CT)(c delta^(d+1))^J. For QTG, J=O(N),
   delta=cN^-3 and eta=c'/N give exp[-C(N log(N+1)+N^sigma)].
6. Shifted jump times never give globally small velocity differences. The
   final BRT6 states global position discrepancy O(Jdelta), velocity
   discrepancy O(Jdelta) outside jump windows and O(1+Jdelta) inside them.
   Fixed-rectangle confinement therefore requires bounded Jdelta; the
   crossing application has Jdelta=O(N^-2), so this is satisfied. The parent
   requested this explicit qualifier before the frozen final version.
7. QTG's designated crossing portions stay c/N away from the macro windows.
   Choosing eta=c'/N small preserves both their endpoint margins and their
   inverse-speed separation. The earlier original contact-energy budgets
   and interpolation constants remain unchanged. This proves BRT7.2--7.3.
8. Solving Nlog(N+1)+N^sigma >=c log(1/e) gives the stated threshold sigma=1
   and degree lower bounds. The value-only approximation corollary assumes
   one fixed phase and uniform approximation constants; ordinary classical
   or smooth temporal regularity supplies neither.

## Limitations retained

All laws are the explicit full-stable/finite-residual approximants. The
microscopic PDE consistency cutoff is chosen for each individual classical
profile after the finite geometry is fixed. The resulting probability
theorem is uniform in that cutoff; no raw measurable martingale-problem
uniqueness is needed. The rate exponent is optimal for the specified
velocity-tube event only, and is not an obstruction to other coupling or
occupation mechanisms. The full research target remains open.
