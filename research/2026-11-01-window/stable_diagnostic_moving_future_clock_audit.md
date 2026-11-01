# Independent audit of moving future-clock entropy

Date: 2026-11-01. Reviewer: `/root/stable_diagnostic/audit_entropy`.

CANDIDATE_VERSION: `stable_diagnostic_moving_future_clock.md`, MFC1--5
and the postweight/covariance discussion.
Inspected Git blob hash: `a9cfe9ae3aaf487ea462300e0c070b500ef91d03`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate-agent algebraic and
conditional-expectation reconstruction. Finite clock intensity only.

SCOPE_CHECKED_AND_NOT_CHECKED: Exact finite-slab tower identity and
conditional first-order expansion under the source's explicitly
required differentiability/domination hypotheses. No infinite-activity
passage, strict absorption, or unrestricted target conclusion checked.

VERDICT: NO_GAP_FOUND within that scope.

## Finite slab

At time s the future label is `(eta,omega)`, so its entropy is
`E_omega E_eta H(M_eta^-)`. At time `s+epsilon`, eta has been
forgotten, and the tower property gives the pair
`E_eta M_eta^+` conditional on omega. Subtracting the two quantities
and adding/subtracting `E_omega E_eta H(M_eta^+)` proves MFC1 exactly.
Convexity makes the displayed outgoing Jensen deficit nonnegative.
The two terminal weights remain the actual random variables A_T,B_T
on both endpoints, so no predictability substitution occurs.

The identity is a statement about finite measures. Choose any common
dominating measure for a given finite collection/mixture of pairs to
write the perspective; the value is independent of that choice.
The ratio cap ensures `n<=C m`. MFC1 itself needs no differentiability
or Gaussian observation.

## Survival and first-order terms

At finite total rate, the probabilities of no event and one q event
are `1-epsilon nu_total+O(epsilon^2)` and `epsilon nu(dq)` to first
order. Keep the continuous/no-event evolution separately. The
outgoing mixture's jump increment is
`epsilon integral(M_q^+-M_0)nu(dq)`; the incoming averaged entropy's
jump increment is
`epsilon integral[H(M_q^-)-H(M_0)]nu(dq)`.
Differentiation of H at M_0 gives MFC2, including both survival
terms. The same limiting no-event incoming pair must be used on
both sides; its smooth slab evolution is among the separately
retained continuous terms.

The source properly makes this passage conditional on one-event
limits and dominated derivatives. Ratio regularization alone would
not guarantee all these limits at zero spatial width. Positive
observation and the stipulated domination provide the stated finite-
activity setting; otherwise only MFC1 is claimed.

## Both Bregman forms

By definition,

    B_H(U||M_0)=H(U)-H(M_0)-DH(M_0)[U-M_0].

Substituting U=M_q^+ into MFC2 proves MFC3. Substituting U=M_q^-
and regrouping the linear increments proves MFC4. No sign changes
or missing masses occur. The first is precisely the small-slab
outgoing Jensen loss; the second combines the incoming deficit with
no-event survival and linearizes the genuine pair increment.

For a perspective H(m,n)=integral m phi(n/m), its two partial
variations at ratio r_0 are `phi(r_0)-r_0 phi'(r_0)` and
`phi'(r_0)`. Thus its Bregman divergence is exactly

    integral m_q[phi(r_q)-phi(r_0)-phi'(r_0)(r_q-r_0)].

For phi(r)=r log r this is MFC5. In particular its weight is m_q,
not m_0. The source's warning about zero ratios and infinite separate
terms is necessary and correct; the finite entropy difference alone
does not define an infinity-minus-infinity split.

## Postweights and covariance deletion

Under the q-Palm history, conditioning first on the endpoint mark
w turns the terminal weights into their actual post-event conditional
expectations. Averaging these same postweights over w gives the
incoming Palm weights by the tower property. Hence the state
increment uses the same postweights at pre- and post-state test
values, even when the recent terminal weight depends on w.

A q-dependent observation covariance is present at the incoming
Palm endpoint and absent after the atom is removed from the future
label. It therefore belongs to `M_q^+-M_q^-`. It must not also be
added as a separate heat term. Any bridge calculation has to match
these two endpoint kernels and weights.

For unchanged predictable physical weights, zero extra future
covariance and a causal process with future Poisson clock independent
of the past, the incoming q-Palm pair equals the no-event pair.
MFC4 then has zero incoming Bregman term. This is a valid diagnostic:
label deletion by itself does not produce strict entropy gain at
that physical diagonal.

## Open comparison

Nothing in these identities establishes a strict lower bound for
integrated incoming deficits relative to the remaining heat/current
loss. The proposed stable-scale quadratic comparison for arbitrary
varying denominator is a separate mathematical obligation.

