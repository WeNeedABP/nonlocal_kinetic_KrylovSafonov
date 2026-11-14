# Independent audit of the future product resolvent

Date: 2026-11-14 UTC. Auditor: /root/repo_setup.
Claim: FOP version 1, `notes/future_product_resolvent_pays_combined_generator_and_matching_work.md`.
Exact audited Git blob: **b56c02f7a04b058e82251f3ae6150997c9305d53**.
Verdict: **PASS / no gap found at the stated actual-kernel, combined-generator and work scope**.

The review is a written proof audit, not formal verification. The
auditor did not write the product-resolvent construction. FOP and its
FOK input were read in full; the underlying native receiving-value
and ground identities were rechecked in the EGR/RFM audit work.

## 1. Two kernels, one future law

Both V and Z use the same original q continuation, the same sampling
law, and its true terminal atom. The two linear resolvent equations
therefore have the same hazard and the stated respective terminal
values. Dividing their exact product rule gives

    D_(q^Z)G=kappa(H/Z)(G-b_0).

The canonical drift in this quotient is retained. In particular the
formula is for the current physical parent variables at fixed output;
it is not a separate receiver transport equation. Positivity proves
the exact binary value identity FOP7, including both colors.

## 2. Horizon averaging and the ordinary receiving budget

At a fixed remaining horizon tau, the future sampling measure can be
written in the remaining future horizon r=T-s. For the stipulated
hazards it is independent of the translated absolute T. The colored
domination M_t P_(t,s)<=M_s then permits the change from T to s before
the final probability average. The native receiving-value budget at
each fixed r is uniform in r, with its fixed velocity smoothing
constant. This proves FOP9 without a false instantaneous-time bound
or a new source-age density estimate. The terminal atom is another
term in that same probability average.

## 3. Complete energy identity and conditioned construction

Applying the exact original product rule to Z(G-i)^2 gives the full
q^Z square and the algebraic term

    kappa Z(G-i)^2
       +kappa H[(G-b_0)^2-(b_0-i)^2].

Thus every sign and coefficient in FOP10--11 checks. The original
population starts at zero at its true source boundary; its literal
source face is positive and retained. Neither the matching square
nor the kappa E_I term has been absorbed into an unnamed error.

The conditional-probability argument correctly distinguishes the
original killing hazard kappa from the output-conditioned hazard
kappa H/Z. Adding the bookkeeping source B^orig+kappa M to the
original killed phase equation recovers precisely M at each physical
time. Its extra positive error face is kappa E_I. The sampled target
is bounded, so its stopped martingale square identity controls the
complete physical jump square and sampling square, including all
large receivers. This supplies a valid positive construction when
a global quotient derivative bound is unavailable. It does not
assert a conservative q^Z process after the terminal sample.

## 4. Native payment and the actual remaining variance term

For kappa=c/(tau z), the hazard integral is c log(z_f/z_coarse).
FOP8 and the horizon-averaged receiving bound pay its weighted error;
the terminal error is the actual receiving error at tau_f. Hence
FOP12 has its stated logarithm-of-the-fine-log cost. Cauchy--Schwarz
with the matching square and the full H mass gives FOP13 at each
fixed positive prefix. The note correctly retains the additional
z_f cost when a critical multiplier is inserted.

Conditional centering removes the time derivative of b_Z in FOP14.
The remaining forward term is exactly minus the H-weighted loss of
b_0 relative to b_Z; it becomes positive after reversing time. It
cannot be replaced by the fitted immutable-bit risk without its
nonnegative cross-prior calibration. Fixed-prefix compact/tail
comparison is enough for a qualitative native replacement if that
comparison is used, but the exact FOP15 can simply be retained.

No correction is requested. The paid combined generator, full square,
and matching square are valid positive interfaces. The unresolved
cross-prior conditional loss and the distinction between the H and Z
posteriors remain essential. This audit supplies no sign for that loss
and no target-resolution claim.

Exact input read: FOK `614a362d7bc7141b57123b585efe676eeb96247a`;
EGR `56ddb7ee761b624b06bf5d1f059e15b685faab4e`;
RFM `1951095a5668be709884e1e06e2d21cfcbed7d55`.
