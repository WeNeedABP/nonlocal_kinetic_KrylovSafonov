# Root audit of natural observed covariance and the reset-source current

Date: 2026-11-03. Author: /root.
Status: NO_GAP_FOUND in the two exact auxiliary scopes stated below.
This is a complete-text mathematical reconstruction, not formal verification
and not a proof of the unrestricted target.

## Sources read in full

- NPF: pairing_natural_scale_observed_covariance_floor.md,
  2f3fe17c8d1cc49384ed7af5d26b5012b341344f.
- RSC: alternative_reset_source_spatial_current_cancellation.md,
  b3e36907824075263398e3104cde262d2a70e309.

Their independent communication receipts are respectively
communication_audit_natural_observed_covariance.md,
3a54b62495cfc40b2fc0c6e32796b98190ec7544, and
communication_audit_reset_source_current.md,
566b06d1441ecd03752ba06ddb24ce0a2f92c5fb.
This root audit does not replace those separate reconstructions.

## NPF: reconstruction of the matrix lower bound

For a positive observation kernel with |grad log k_ell|<=A/ell,
conditional differentiation gives

    grad g=Cov(B,grad log k_ell),
    |grad g|<=A s/ell,
    |grad s^2|<=2A s^2/ell.

The second formula includes the derivative of the normalizing density;
the derivative of the posterior mean cancels because its centered first
moment vanishes. Variance comparability follows without assuming positive
variance or a lower bound on the output density.

The independent spatial observation noise is revealed at the incoming
history S=T-delta. This does not alter the original compensator: it is
independent of the entire physical path. The known focal center
C=X_S+delta V_S+N_ell differs from Q=X_T+N_ell only by the original
integrated velocity increment. Its tail costs C delta^(1+sigma)/ell^sigma;
there is no observation-noise tail or incoming-velocity moment here.

On the incoming event s(C)<=exp(A)epsilon, the posterior mean restricted
to the ball B(C,ell) is C epsilon/ell-Lipschitz. Radial projection gives a
jointly measurable global extension. Freezing the transverse incoming
velocity makes the full graph fixed by that history. The BGS construction
therefore applies conditionally to this graph. Its matrix order A'=A Db
is retained, and ||A-I||<=C delta Lip is the required additional estimate.

The event of small scalar posterior error does not bound the transverse
terminal residual. NPF explicitly pays this with the actual maximal event
|V_T-V_S|<=M delta^(1/sigma). The transformed scalar error is bounded by

    epsilon+C delta Lip [epsilon+M delta^(1/sigma)].

With delta=c0 ell^(sigma/(1+sigma)), epsilon=a delta^(1/sigma),
the transverse contribution is at most C M c0^(1+1/sigma)epsilon.
Choose M, then c0, then a. This order is consistent simultaneously with
the graph straightening interval, the focal and transverse tail losses,
and the scalar projection concentration upper bound.

The ordinary clipping event is used only to identify B=e.V_T there.
The two posterior Markov losses are separate and both have expectation
eta=E Var(B|Q). The resulting eta>=epsilon^2/4 is uniform in the fixed
unit direction e; this proves the integrated matrix inequality, not merely
a trace estimate followed by an unjustified isotropy assertion.

The finite-second-moment variant uses V itself and redoes differentiation
with integrable quadratic domination. It does not rely on radial clipping
being monotone for covariance matrices. The conditional renewal version
keeps the actual future after its incoming history and uses a paid radius
B0 h^(1/sigma) for the velocity increment. The small-floor variant completes
only the transformed process and retains the exact no-added-tail factor.

No pointwise output bound, exact-position graph exclusion or favorable
EWR current sign follows from this integrated theorem alone. In particular
the physical clipped velocity readout is not the full physical-minus-copy
velocity current. The natural lower bound tends to zero with the copy
scale, which is consistent with a rough Borel exact-position graph.

## RSC: reconstruction of the genuine marked-source calculation

A bounded Lipschitz mean m(v) is realized by translating one fixed compact
bump g0. The rate lambda0 is chosen uniformly below half the original
stable lower row on the bounded source support. This source is generally
not even, but it is a genuine marking of the unchanged even physical row.
The residual marked process is not silently asserted to be drift-free.
The source's total rate is constant, so X and the immutable tag retaining
their source values gives exactly the affine spatial reaction.

Taylor expansion of the source's ballistic displacement has the first
term -u div j_m. The incoming ballistic velocity cancels between genuine
PREcohort and ordinary comparisons. Both use their original even futures.
Replacing m(V_s) by m(V_t) costs u^(1+beta/sigma)/ell, with beta<min(1,sigma),
using bounded Lipschitz continuity and the actual increment estimate.
The other terms have the powers listed in RSC6; the differentiated focal
estimate legitimately uses the copy kernel's W^(3,1) bound.

The positive comparison population p-a_eta div j_m is introduced before
expanding q^2/p. Relative score control makes it at least p/2 when eta is
small relative to ell. Integration by parts gives the first perspective
derivative +W_m. Binary perspective Lipschitz continuity and denominator
comparison pay both the actual-population remainder and posterior refit.

With D=partial_t-partial_tau, the exact reaction contributes the same
d_eta/eta and lambda0 R_eta/eta as CST. The four-face functional is retained;
the seed cancels only the initial physical face, not the other three.
At fixed copy scale this yields W_age/lambda0 -> W+W_m. Integration in the
copy horizon gives the stated three-term error, and M>max(1+2/sigma,1/beta)
is sufficient for eta=tau0^M. This is a genuine first-order correction,
not a claim that either current vanishes.

For m_R=-chi(V/R)V, filler births outside the reset region preserve the
constant rate. Sending R to infinity is justified in the displayed global
argument only when sigma>1 with bounded initial velocity. It cancels the
physical velocity flux but leaves -partial_tau E, which is nonnegative by
Markov convolution of the independent copy. It is therefore not the desired
favorable upper sign. At sigma<=1 the velocity-tail passage is explicitly
unpaid. A normalized receiver/fidelity estimate as lambda_R tends to zero
would need a further uniform argument and is not supplied by this identity.

The original-profile time-fidelity calculation is unchanged because it
uses true source POSTvalues and constant count intensity, not source-mark
evenness. Its separate POST trace and selection flags still must be paid.

## Next concrete use

Test selected-output and smallest-eigenvalue versions of NPF with their
actual probability losses, and then identify any signed current estimate
they genuinely imply. The reset identity gives an exact diagnostic for
that test: an alleged upper cancellation must also price the remaining
positive copy information and every copy face.
