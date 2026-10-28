# Root audit of transverse overlap and separation-potential tails

Date: 2026-10-28. Reviewer: /root.
FROZEN_TCO_SOURCE_GIT_BLOB: 75f1b7f8a5fa76cd1c89c905269b296e979f22c6
FROZEN_SPT_SOURCE_GIT_BLOB: 12b8408b7278616834285197f4a0d2b7eb8e7f5d
VERDICT: NO_GAP_FOUND in their stated d=1 actual-law scopes.

The reviewer read TCO and SPT and independently fetched the complete
support input tagged_full_support_dense_covariance_degeneracy.md at
334618b78943dc99502a3a640645c4ce9b95ac32, blob
4485189182ba4780faeb435e6d169f94bf32ab90. Its exact TFS1.2 applies
to initial positive-probability tags of conservative predictable stable
laws, at every positive deterministic time and every open phase set.
This audit imports its original-jump support construction and the
previously audited skeleton lemma; no endpoint density is assumed.

The conditional short velocity-tube estimate is reconstructed directly
by splitting jumps and applying the compensated-small-jump L2 maximal
inequality. Stable evenness removes annular drift. Because the bound is
conditional on the whole initial past, it can be multiplied by the
possibly tiny probability of the two chosen phase boxes. Subtracting
an unconditional error from that probability would not work, and is
not done. Independent tagged copies have the required product law.

The initial relative gap is between 3h/8 and 5h/8 and its derivative
is between 3/2 and 5/2. Hence exactly one transverse zero occurs in
the stated interior time interval. The individual velocity and position
bounds keep a fixed buffer inside the desired open rectangle.

For TCO, a time interval of length 2r/5 around the crossing has relative
distance at most r/2. A spatial interval of length r/2 then lies in both
positive lower-bound regions of the two mollifiers. Multiplying their
heights and integrating space and time gives the constant c_phi^2/5.
The weights are bounded below on the retained tube. Tonelli and product
independence give exactly the claimed local product lower bound, for
all sufficiently small r. Dividing by the universal density-sum upper
bound proves the spatial-only variance lower bound proportional to r.

The TCO dual-density contradiction uses buffered compact spatial
convolution on a smaller rectangle. For finite conjugate exponents,
strong local approximate-identity convergence pays the product. At the
L1/L-infinity endpoints the bounded factor and spatial differentiation
pay the two error terms separately. Weighted densities are bounded by
the assumed ordinary tagged densities and remain segregated. Thus the
limit is zero, contradicting the transverse lower bound. This is a
valid independent reconstruction of the earlier local-density criterion
without a rank chain rule or quantile/path reconstruction.

For SPT, the relative path grows at most (5/2)|t-tau| from its zero.
Within radius (2/5)exp(-2R), the two potentials have sum greater than
2R, so at least one exceeds R. Dropping the product event only enlarges
the nonnegative marginal integrals. Their tag probabilities and velocity
weights give the stated exponential lower tail, and layer cake yields
divergence of the critical exp(2 Phi) moment on every open rectangle.

Neither argument evaluates a density at the crossing time. Neither
proves a conditional crossing-time density, joint spatial absolute
continuity, or a full-phase posterior lower bound. Their construction
uses one-dimensional order and is not silently extended to d>1. Finite
Dini risk and finite first separation-potential moment remain compatible
with both conclusions. The exact unrestricted target is not resolved.
