# Review of the positive complement and exact-partition obstructions

Date: 24 November 2026 UTC. Reviewer: `/root`.
Review type: independent-author reconstruction in the continuing shared context.
The reviewer proposed the near-parallel test and its gray relabeling; this is
not a blind or fresh-context review and is not formal verification.

## Exact versions

- NPC38: `notes/reserve_near_parallel_positive_complement_current.md`,
  blob `94e77d41bdaacee6776376c8de942e4a1ed769cf`.
- FAP38: `notes/reserve_fixed_angle_gaussian_partition_obstruction.md`,
  blob `c625f235ee6cc71874d95e6d5989af26561f06ac`.
- NPS38 version 2: `notes/challenge_near_parallel_exact_partition_obstruction.md`,
  blob `24dfb0f5d7ce08d2caf65eb6c1b83d279bfcc4e0`.
- Positive-floor interface PFR38: blob
  `b59465581d0f790985bdf347b24e49c337811972`, with the separate
  version-specific review `audits/challenge_audit_positive_floor_rare_feature.md`.

## Checks reconstructed

The positive-complement minimum/maximum principle uses the actual scalar
stationarity equation and proves d/c<=s<=1/c at original and receiving
points. Its raw Euler test is expanded about the constant native feature
one. Keeping the source material subtraction gives the global amplitude
O(delta^2+k delta^4), when pk<=1. This includes the true far receivers.

The global amplitude is not integrated at zero. On a fixed physical
neighborhood of each source, the exact two-component likelihood ratio
and min(alpha,1)<=sqrt(alpha) give exp(-c/p) after Gaussian integration.
The adverse amplitude ratio costs exp(C delta^2/p). It is absorbable
either when delta tends to zero or when delta is a sufficiently small
fixed constant. Two derivatives of the outer Gaussian introduce only
polynomial factors. The canonical scalar equation has derivative at
least one and preserves the local C2 exponential estimate. Pairing an
even physical row gives an integrable O(exp(-c/p)|h|^2) small-mark bound.
The rest of the stable integral uses the global amplitude bound.

The fixed-angle Gaussian failure in FAP38 uses the true MRS rare-slot
optimum and exact two-homogeneity. Its primary current tends to zero
at Gaussian mark variance B/k; its p-times-Fisher has a fixed positive
limit. The positive complement's far Gaussian probability is exp(-ck),
so its possible k delta^4 amplitude does not alter that conclusion.
This is correctly distinguished from full stable integration.

For NPS38 the positive reserve is delta^2 k^beta at Gamma=pI. The
primary current error divided by this reserve is I_sigma(p)/k^beta;
its convergence to zero requires a>max(0,2-2/sigma). The positive
complement ratio is delta^2 k^(1-beta), requiring r>a(1-beta).
The Cp mass error divided by the reserve tends to zero exactly when
r<1-beta+a beta. These intervals are nonempty for every sigma in (0,2).

The native/gray relabeling is decisive: the near-unit coordinate is
original and the small rare coordinate is added gray. The original
quadratic gray mass is delta^2/k, not the mass of the entire two-source
block. Purely transverse spectators provide two large original cohorts
and a positive original gap without isolated physical Fisher. The
finite-collar and large-transverse-separation passage is the already
reviewed SGP38 passage, applied for each fixed p before taking the
asymptotic limit. All physical tails are retained. With b between a
and min(1-beta+a beta,r+a), the native gray mass is at most C/H.

The proposed earlier gray correction is consequently too small in
this interpretation: a static correction e(p,k) kappa^sigma G must
reach order k(pk)^beta on this family. Under the proposed observer
this is a kG/(T-t) clock, which the stated gray-mass budget alone does
not pay. This calculation does not establish a lower bound on costs
available from a richer native temporal history.

The strictly positive completion uses the actual positive-floor
optimum from PFR38. Taking epsilon=p^q with q>r+a makes k epsilon
negligible compared with delta^2 and leaves the logarithmic entropy
cost finite at the declared scale. The common normalization rescales
the squared quantities without changing the exponent comparison.

## Verdict and dependency limits

**NO_GAP_FOUND** in the stated static scopes of NPC38, FAP38 and NPS38
version 2, accepting the exact inherited QSE/MRS interfaces and the
separately reconstructed SGP/PFR passages identified above. The review
does not independently re-prove every earlier variational existence
or original-law theorem.

The examples do not realize the original temporal birth/source
constraints or fixed native geometric stage order. The p-dependent
collars and separations are explicitly static choices. They neither
refute a history-restricted estimate nor construct a bounded classical
solution violating the authoritative kinetic Hölder target.

The mixed-power repair changes the objective and copy; this audit
does not transfer the equal-power obstruction to that different law.
