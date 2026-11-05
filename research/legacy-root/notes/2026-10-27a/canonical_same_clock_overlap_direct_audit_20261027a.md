# Focused independent reconstruction of the canonical overlap reduction

Date: 2026-10-27. Reviewer: `/root/direct_hitting`.
Candidate: `canonical_same_clock_overlap_reduction_20261027a.md`,
blob `5ee5513c4fcf67f78e26189b494e93167aeeae07`, read in full.

**Verdict: NO_GAP_FOUND in CSO2--CSO5**, conditional on the stated STF,
WCE, WCR, TVA/TRC and SAC inputs. The reviewer authored NPC and so does
not present this as an independent proof audit of NPC itself. This is
an independent reconstruction of its new same-time use and of the
common-process interface. STF's internal blowup was read, but its full
independent audit belongs to the separate STF review.

At the WCE weighted maximum with zero lag, the pair supporting function
is `M(1+alpha Psi)`. On the structural compact it has first/second
velocity jets of size `O(alpha)` and pair transport `2 alpha M t`.
The actual endpoint gap is at least one. NPC's positive-increment and
common-receiver comparisons use only points on this SAME time slice
when the lag is zero; no sharp time modulus enters. Its slopes and
absolute compensated stable integrals therefore give the fixed-annulus
mean purity in CSO2.3. The common-receiving-velocity comparison has
precisely the sharp constant one, so taking logarithms gives a positive
spatial separation independent of alpha. A fixed constant greater than
one would not suffice, but none is inserted here.

WCR's fixed interval normalization gives one common near-[0,1] function
on the entire chosen backward strip, including the exterior allowance
needed for clipping. The clipping radius, spatial/velocity stopping
domain, and both annuli are fixed before alpha and the approximation
tolerance. Moving both starting fibres to one common negative time
uses continuity only on their compact union, and changes their averages
by the prescribed `alpha^2`. The proof does not demand a structural
lower bound on this time shift.

One TVA/TRC approximation is then applied to this SINGLE clipped
function on a receiving compact containing both starts and all tested
receivers. Thus both populations really use the same realizing kernel;
two unrelated approximations are not substituted. The midpoint shift
and one common affine normalization give range [0,1] and preserve the
`O(alpha)` endpoint deficits and source. Dividing the TVA parameters by
`2-sigma` yields the stated physical kernel bounds. Removing J leaves
an even residual stable lower bound lambda/2; below a sufficiently small
increment cutoff the exact additive coefficient remains the original
lambda, which is compatible with that weaker lower bound.

The velocity maximal inequality applies to the complete even residual
kernel, whose upper bound is still Lambda. With the displayed enlarged
velocity radius, its initial velocities have a fixed margin. The
spatial radius then contains every path whose velocity remains in that
ball for one unit, giving the nonvanishing killed occupation masses.
The absolute testing annulus A1 and the increment annulus supporting J
have the asserted containment for every pre-exit velocity; their
distinct roles are correctly kept separate.

Finally, SAC's first-channel stopping identity retains all actual exit
values. Nonnegativity permits dropping them, and averaging the initial
velocity law does not alter the identity. Applying it to F and 1-F uses
the same residual dynamics and the same physical clock. Since the
receiver mean lies in [0,1], the wedge inequality is exact and proves
only an upper bound `C alpha` on overlap. The positive lower bound is
explicitly left unproved. Neither fixed coarse partitions nor a weak
limit of the laws can manufacture that missing lower bound.
