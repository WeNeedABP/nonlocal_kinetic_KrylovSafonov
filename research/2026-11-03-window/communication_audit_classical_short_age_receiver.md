# Independent audit of the classical short-age receiving diagnostic

Date: 2026-11-03. Auditor: /root/communication.
Verdict: **NO_GAP_FOUND in the stated short-physical-horizon scope**.

Complete frozen source:
alternative_classical_profile_short_age_receiver_obstruction.md (CPR),
85eb78f99ebfbaadf4c9923e165757b68394f6e0.
This audit retains \(T=h\), the true receiving POSTvalue, and the
actual full stable row. It does not infer a positive-age
counterexample.

## ACP1. The state profile and rare-event upper bound are genuine

The displayed semigroup formula is exactly the conditional
expectation of the smooth terminal state test \(F_h(X_h,V_h)\)
under the unchanged additive stable law. The future increments
remain fresh in the enlarged B/C-marked filtration. Thus \(M_t\)
is both a deterministic classical function of the unmarked
current state and a martingale in that enlarged filtration.
No count-history label appears in its terminal value.

For the fixed small-jump cutoff, symmetry gives the cumulant
\(\psi(\theta)=\int(\cosh(\theta w)-1)K(w)dw\).
The bound
\(\psi(\theta)\le C\theta^2e^{\theta\delta}\delta^{2-\sigma}\)
and \(\theta=(3/q)\log(1/h)\), \(3\delta/q<1/2\), imply
\(h\psi(\theta)\to0\). The exponential maximal inequality
therefore gives the stated \(O(h^3)\) two-sided excursion
probability while retaining every small jump.

If there is at most one large jump and the small-jump velocity
stays within \(q=1/20\), the final velocity restriction forces
that large mark to have size at most \(1/10\). Its total possible
position contribution, including the small-jump part, is then
less than \(h/4\). This proves the support exclusion and
\(\delta_h\le Ch^2\). Independence of the small-jump component
and finite large-jump Poisson measure also gives
\(E[N_B(h)F_h]\le Ch^2\), with no omitted count correlation.

## ACP2. The lower event and POSTstate estimate have adequate margins

The chosen B and C intervals force
\[
 3h/8\le\tau-s\le5h/8.
\]
The terminal plateau runs from \(h/3\) to \(2h/3\), so the
distance to its spatial edges is at least \(h/24\).
All mark and small-jump errors in the full two-jump event total
at most \(3\epsilon h\), well within that margin for
\(\epsilon=10^{-3}\). The terminal velocity is at most
\(3\epsilon<1/100\). Hence \(F_h=1\) and
\(\delta_h\ge ch^2\).

At the true C POSTstate, the past conditions alone place the
velocity within \(3\epsilon\) of zero and the position within a
fixed small margin of \(\tau-s\). A fresh ORIGINAL stable future
whose velocity increments stay within \(\epsilon\) adds at most
\(4\epsilon h\) of further spatial error and at most
\(\epsilon\) of velocity error. The plateau margins remain
strict. Its conditional probability is at least \(1-Ch\) with
a constant depending on the fixed \(\epsilon\). Therefore
\(M_\tau\ge1/2\) for small \(h\), using only the actual POSTstate.
The absence of later jumps in the event used to count its
probability is not inserted into this conditional expectation.

The finite-clock event has probability at least \(ch^2\).
The true PREage at C is at least \(e^{-1}/h\), and C is its
channel's first event. This gives the receiving lower bound
\(ch\).

## ACP3. The optional identity and the uniform receiving cap are paid

For the first-C integral, conditional expectation at the
receiving stop gives exactly
\[
 E\!\int T_h(t-)M_t\,dN_C^{\rm first}(t)
 =E\!\left[F_h\int T_h(t-)\,dN_C^{\rm first}(t)\right].
\]
Since there is at most one such event, its clock is bounded by
\(\lambda_B+h^{-1}N_B(h)\). CPR5--6 then give the upper bound
\(Ch\). The POST convention is essential and is respected.

For WRC's uniform-ball receiver after removing B, the chosen
weight is at most one and has a fixed positive lower bound at
the retained C mark. Before that C event, every other residual
mark in the good event has size at most \(\delta\). Their
accumulated receiving weight is bounded by the displayed
\(J_h\), with expectation \(2c_R\delta h\). This small-jump
functional is independent of the large-jump event; together
with the small-jump velocity event it has probability tending
to one. Thus the PREcap is still below one and C is retained.

The capped receiver has total mass at most two. The same
optional POSTvalue identity therefore gives its matching
\(Ch\) upper bound. Exact receiving-ball cancellation transfers
the lower bound to the nonnegative age-weighted receiving
predictor with the stated flags; removing those flags only
increases this nonnegative quantity.

Finally \(F_h^2\le F_h\). LAF's time-integral inequality and
\(E[N_B(h)F_h]\le Ch^2\) give the \(O(h^2)\) ordinary TIME
fidelity bound. The receiving cost and time cost are thus
separated on the same actual classical state profile.

## ACP4. Scope of the diagnostic

The construction disproves a general removal of the inverse
age solely from bounded classical state dependence, martingale
fidelity, and a one-event receiving cap on fresh horizons
\(T=h\). It has a fixed physical row and fixed source channels.

It does not have a fixed positive-age incoming phase
distribution, balanced immutable labels, or the normalized
sharp two-anchor envelope. The terminal spatial derivatives
depend on \(h\). These restrictions prevent it from refuting
the still-open buffered original-profile receiving estimate.
The audit confirms the distinction, rather than extending the
countertest across it.
