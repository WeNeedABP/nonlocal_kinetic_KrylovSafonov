# Independent audit: spatially tested signed cohort transport

Date: 2026-11-09 UTC. Auditor: /root.
Verdict: **NO_GAP_FOUND in the one-sided signed identity and its stated velocity-tail extension.**

Frozen source: `notes/cohort_spatially_tested_signed_deficit_transport.md` (SST), Git blob `a1f4cb33246c46e91ee7025f03de11093632ce1b`.
Antecedent SAC and its independent root audit were read. The complete SST source was read and its conditional calculation reconstructed.

## 1. True exits and the actual transport measure

The additional velocity exit is a genuine stopping time. Position is continuous at both source and exit jumps. The segment identity for the smooth spatial test therefore uses only preexit velocities, with no large overshooting POSTvelocity in its time integral. The exit observable itself retains the actual POSTdeficit. At a source causing immediate exit the segment is empty and the receiving value remains in the exit population.

The measure in SST6 is positive and is defined on actual path segments before any current is estimated. Its terminal deficit weight need not be predictable: no compensator is applied to that weight. Instead the endpoint conditional estimate is applied after each actual source stopping time. The normalized birth expectation is then evaluated by predictable compensation at birth. This order yields the claimed mass bound. The age first moment pays the segment length, while its squared length is bounded by T times that first moment on the fixed horizon.

## 2. Exact signs and the one-sided conclusion

Multiplication by the nonnegative birth spatial test preserves conditional concavity/Dynkin slack. Replacing that birth factor by the endpoint factor adds exactly the signed segment current. At birth, position is unchanged, so the same test multiplies both old and receiving values in the signed source increment. Its positive part is bounded by the same even-pairing estimate as SAC.

Time integration of the age convolution gives F(T-s). Adding the alive equilibrium seed produces the initial positive and terminal negative age faces in SST12. True exit values stay on the left, and the accumulated conditional slack is subtracted on the right. Each discarded term in SST13 has the required sign. The choice B^sigma<=h pays the birth increment after age normalization.

This proves an upper bound for a SIGNED integral against a fixed nonnegative smooth test. It does not bound total variation, the absolute integral, the positive part at each time, or a Bayes-posterior mismatch.

## 3. The unrestricted-velocity extension above order one

With the original validity exit retained, the auxiliary measure with terminal weight one dominates the deficit-weighted measure. Source PREvelocity tails, bounded source marks and the conditional full-row maximal tail bound give its C h A^(-sigma) tail after normalization. The rate cancels under the actual source compensation; no independence of the postsource row is assumed.

Combining that tail with total mass C h epsilon and splitting the tail integral at epsilon^(-1/sigma) gives the displayed h epsilon^(1-1/sigma) first moment precisely when sigma>1. This supplies absolute current integrability before a spatial cutoff is removed. At sigma<=1 the stated integral is unavailable, and the source correctly retains the additional velocity stop.

The original validity exit is not removed. The observable remains the own concave phase deficit. Identification with a common spatial decoder or a copied Bayes perspective is an unresolved additional obligation.
