# Root audit of SRS32: actual receiver-born synchronization

Date: 2026-11-19 UTC. Reviewer: `/root`, independent of the author.

**CANDIDATE_VERSION:** SRS32 v1 with the success-fraction clarification,
`../notes/receiving_source_paid_common_time_packets.md`, Git blob
`1964af5881b58a91fe8b37b799a36e3e7034216a`.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE:** complete source read and independent
reconstruction, including the actual PRM receiving budget and its channel
geometry. This is mathematical review, not formal verification.

**SCOPE_CHECKED_AND_NOT_CHECKED:** a supplied Borel all-birth original-field
law, its true stopped source formula, and an accepted-record joining are
premises. Under them, the common-time extension, costs, geometry, exits and
conditional sharp criterion are checked. Existence of those laws for an
arbitrary unlisted field, a same-law occupation domination, positive native
overlap and a target solution are not conclusions of SRS32.

**VERDICT: NO_GAP_FOUND** in the declared auxiliary and conditional scope.

## 1. The source belongs to the new packet law

Conditioning on the COMPLETE joined packet fixes both the earlier birth
and its continuation duration. A fresh sample of the supplied birth kernel
is then legal. The joining need not be coadapted before receipt, and no
such property is used. Integrating its own stopped source inequality gives
the original height plus all later reserve at cost `H_i+A_i m ell`.

The literal original height at a failed source exit is retained before
the successful submeasure is selected. Thus dropping unsuccessful mass
does not hide a receiving debit. There is no assignment of this source
budget to the old free-characteristic bridge. The distinction is central
and remains explicit throughout SRS3--4.

## 2. Full stable fluctuation and geometric check

The large-jump compensator above r/4 is `O(q_+ a r^(-sigma))`; the
smaller compensated martingale has second moment
`O(q_+ a r^(2-sigma))`. Increment evenness removes every intermediate
annular drift. Their union bound and Doob inequality prove SRS5, including
the case of adapted rows. Integration proves the p moments for p<sigma.
Since `|N_a|<=a sup|M|`, the kinetic spatial power in SRS6 is exactly
`a^(p/sigma)`. No moment at or above sigma is used.

The common record label gives
`y_i=beta+(T_*-s)c-a_i+(T_i-T_*)(c-d_i)`.
Advancing to S adds `(S-T_i)(c-d_i)`, so subtracting the two endpoints
cancels the entire c term and gives exactly SRS8. For
`p<min(1,sigma)`, concavity bounds the sum of the deterministic offset
errors and the at most one genuine stable continuation, yielding SRS9.
The PRM second-moment bounds then give SRS10 by Lyapunov/Jensen with
the displayed powers. The normalized receiver heights still contain
`H_i/m`; the metric cancellation does not remove that factor.

## 3. Source exits and the sharp criterion

A deterministic free segment with the stated position and velocity
buffers can exit only if the velocity fluctuation exceeds, up to fixed
norm constants, `min(r_v,r_x/ell)`. SRS5 therefore proves SRS11.
This requires the source time buffer and the stated deterministic
safe-region condition; neither is inferred from a small height alone.

SRS12 is the two Markov bounds on the successful submeasure. For SRS14,
Hölder on its mass `m q`, where q=1-e, gives the factor
`q^(1-alpha/p)K_p^(alpha/p)`. Dividing by the SAME q on both sides
and expanding at alpha=0 yields
`p^(-1)log(K_p/q)+Hbar/q+C_b<0` as a sufficient criterion. This expression
decreases with q, since its derivative is `-1/(p q)-Hbar/q^2`.
A fixed positive lower bound q_* therefore suffices, with the true
failure fraction retained. It need not be o(alpha).

For NUI's original nonnegative-barrier deficits, the schematic sharp
comparison can be obtained as
`1=W_1-W_0+alpha(H_0+H_1)-B_0-B_1`, followed by the same-time unit
modulus and its classical approximation error. An actual application
must still ensure that both receivers lie in that approximation region
and pass j first. SRS13 states its interface rather than assuming it.

**ISSUES:** no material gap found. The quantitative success condition
is unproved for the unrestricted native family; SRS32 correctly records
the rare-height versus logarithmic-distance conflict instead of claiming
that synchronization resolves it.
