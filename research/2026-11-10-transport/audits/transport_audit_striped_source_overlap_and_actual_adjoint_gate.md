# Independent audit of striped-source overlap and the actual adjoint gate

Date: 2026-11-10 UTC. Auditor: /root/transport_alternative.
Source: notes/striped_source_two_time_overlap_and_actual_adjoint_gate.md
Frozen source SHA: 4233cfef2560b0f52c927dea7247ef1f55dede41.
Verdict: **NO_GAP_FOUND**, for its reference estimates and conditional
native necessity. The actual overlap premise is not established.

## Sources read and exact scope

SOT and RFA3da73618f27b9ac7c6d38ca000e4152c2ed4ce65 were read completely.
The exact CWF41e902b8db9f8a77f6255e2abbb16c97e4156c9e, GSR
3e8d0d10144da0b1b380ba4f0c4e7e58f1cf2cf4, and TBC/BSC conventions
were checked against the complete source texts already read in this
investigation. ATB623312c6bb0bf48c287845dcfa4021af76c008e1 is the
auditor's explicit short-time construction; its scope is distinct.

SOT does not assert that RFA's frozen phase law is a native product
birth, a positive-age cohort, or a fixed-horizon native realization.
Its use of CWF fidelity is an explicit hypothetical-extension premise.

## 1. The actual initial spatial marginal and full reference overlap

In RFA's variables, X=Y-tau V and its active color law has density
rho_i,arr(y) zeta(v) chi_i((y-tau v)/delta)/Z_i,tau(y).
The Jacobian from(y,v) to(x,v) is one, giving SOT4 exactly.

In each block put y=x_k+delta z. Replacing Z_i,tau^(-1) by
bar chi_i^(-1) costs O(omega tau), by its uniform relative error.
Translating the fixed density zeta by delta z/tau costs
(delta|z|/tau)||zeta'||_1 per unit profile mass. The fixed profiles
have finite first moment, so summing gives O(omega delta/tau).
With delta=tau^2 this proves SOT5. Its constants do not acquire
an additional number-of-blocks factor.

The common envelope has mass omega and L1 derivative at most
C omega/tau. These follow by summing the positive translated
envelopes and their derivative norms; envelope overlap is immaterial.

The reference takes a literal independent eta velocity and then keeps
the entire additive Cauchy future. Its spatial density is eta_u
convolved with a Cauchy density of scale kappa u^2. Placing one
derivative on eta_u gives the exact C/u bound in SOT7. No no-jump
conditioning or free-flight replacement of that reference occurs.

For the mean-zero periodic mask, write
a_i(x/delta)=delta partial_x A_i(x/delta). Integration by parts gives
(a_i E)*k_u=delta(A_i E)*k_u'-delta(A_i E')*k_u.
This proves SOT8 in full L1, and SOT3,5 imply SOT9. The common part
of two positive densities loses at most the sum of their L1 errors
from their comparison densities. Choosing the fixed lower age constant
large, then tau small, therefore proves SOT10. This is overlap of
the complete array outputs, not an assumption about isolated blocks.

## 2. The early source-time comparison remains properly smoothed

SOT11 uses the per-initial-state natural density, since RFA's initial
law is correlated. Its denominator g(V_0) is bounded below on the
fixed compact initial velocity set. The endpoint product
|V_s|g(V_s) is bounded, and the potential has a fixed lower bound.
This proves the active first-moment estimate without a product-start
substitution or a first moment under the original Cauchy law.

Integrating dX=Vdt gives E1_act|X_s-X_0|<=C omega s. Pairing the
same actual paths before and after translation by the explicit k_u
then gives SOT12 with its C/u derivative norm. It asserts no TV
continuity of the unsmoothed actual spatial marginal.

The fixed window u in[u0,2u0], s in[0,epsilon u0] makes s/u small.
Together with the initial striped reference estimate, this yields
SOT13 for one sufficiently small fixed epsilon. All future times
remain inside the prescribed structural horizon.

## 3. Exact Campbell descendants and native necessity

For fixed u, the measure
E sum_(S in J)1_act1_(I=i)delta_(S,X_(S+u))
has time marginal a gamma_i omega ds, because the ACTUAL natural
marked count has constant intensity a. Disintegration therefore
defines the finite endpoint measures C_i(s,u) for almost every
source time. The same construction can be made jointly after
integrating in u. Every C_i has mass gamma_i omega.

At a reset, X is continuous and unchanged. Actual marked
compensation gives the birth spatial marginal m_i(s), and the
genuine product channel gives receiver eta independently of the
prebirth record. The subsequent conditional law retains that
record and all later jumps. Thus Campbell is not being applied
directly to an anticipative terminal test as if it were predictable;
the endpoint measure is defined by the actual marked sum.

For a measurable spatial candidate theta, color-0 and color-1
losses are theta and1-theta. On their common endpoint part those
losses sum to one, proving SOT15. Tonelli rewrites its right side
as the physical-time loss multiplied by the number of eligible
earlier sources. This count is bounded pathwise by the full N_t,
which proves SOT16 without any refit or independence assertion.

If the actual field extension supplies CWF's same-law receiving
fidelity, its literal theta_alpha may now be inserted. The true
exit and the full postexit count error remain exactly the CWF
ones, so SOT17 follows in the prescribed classical limit order.
If original birth records are present, this argument is read
fiberwise on those records or on their joint endpoint measure;
it does not erase an observed coordinate before forming overlap.

The reference lower bound does NOT establish actual overlap.
SOT18, or the explicitly stated integrated alternative, is a
separate unproved premise. Conditional on that premise, SOT19
is correct and contradicts alpha/omega->0. This distinction is
maintained throughout the source.

## 4. Weak-transfer scale diagnostic and the adjoint identity

For a spatial Holder exponent alpha/2, an algebraic coupling
accuracy produces a bound of the indicated form C omega u^(c alpha).
On u between C0 delta and a fixed number at most one,
alpha log(C/delta)->0 forces u^(c alpha)->1 uniformly.
This calculation shows that this particular estimate is insufficient;
SOT does not turn it into a lower bound on the true coupling error.

For a fixed smooth terminal spatial test, the additive-reference
backward extension solves its backward equation. Ito under the actual
natural generator gives SOT21 with the stated sign:
actual terminal expectation minus reference terminal expectation equals
the actual occupation of(A^g-A^ref)U. Averaging at a Campbell source uses
the SAME receiving product measure in the two initial expectations.

The transport pieces cancel because both generators have dX=Vdt.
The natural odd compensated drift and full receiving tails remain in
A^g. At fixed smooth terminal data, localization is justified by bounded
velocity derivatives, the natural finite large-mark rate, and the
available first moments. No coefficient derivative is taken. A bound
uniform in a native terminal decoder would require an additional
argument; the identity by itself supplies none.

## Certified conclusion

The complete additive-reference overlap, its stability for early actual
source times after reference smoothing, and the exact count-weighted
native necessity are sound. They identify a useful two-time actual
overlap/adjoint obligation. They do not prove actual source domination,
a receiver trace transfer, or a contradiction for an arbitrary native
fixed-horizon extension.

This audit was preserved through the functioning GitHub connector after
the local executor outage. No local numerical computation is claimed.
