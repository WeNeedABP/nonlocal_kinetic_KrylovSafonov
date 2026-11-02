# Audit of the terminal-Doob two-clock balance

Date: 2026-11-02. Auditor: `/root/stable_diagnostic/audit_entropy`.
Source: `stable_diagnostic_resampled_clock_doob_balance.md`, blob
`df1505b8e44f569fdaf9b8ac089ff32ed9fc1324` (the initial audited
version `e2605c635172e5eafbf56f7e74738fc3a880d63e` was amended only to
spell out the future-birth remainder in its final zero-remainder example).

**Verdict: NO_GAP_FOUND conditional on the stated audited FWC, PRV
and TSO inputs, with actual past B labels averaged before entropy
and the matching Gaussian-channel qualification retained.**

## A. The two current boundaries are genuinely different

At an actual B point, the independent auxiliary covariance does not
change. FWC's exact current boundary is therefore

    DH(M0)[Mpost-M0]-H(Ubar)+H(M0)
       =DH(M0)[Mpost-Ubar]-B_H(Ubar||M0).

The old prior is unchanged by the inserted B label: the whole terminal
count multiplier depends only on the current A count and its
deterministic future-count mean. Hence Ubar=M0+(0,e) is exactly the
appropriate incoming prior, not a Gaussian-smoothed one. The actual
postweighted state term admits TSO8's B-to-REST transfer. Its predictable
part is the common deterministic physical row acting on the no-extra-
point pair M0; its optional part uses the already paid Hilbert
source-rate jump energy. This yields -J_v plus the stated correction.

At an auxiliary point, the actual prior is unchanged. Incoming and
outgoing observed pairs are G_q M0 and M0, so the independent clock's
boundary is the common heat LOSS L_v. Its Gaussian direction is not
the physical mark of the actual B point. This distinction gives the
signs in RDC4 and prevents importing a second Palm Bregman.

## B. Terminal turnover and exact Gaussian cancellation

An actual B point inserted at terminal t changes physical velocity
there but neither terminal W nor Z_h. The observation is of the
CURRENT state at s, not the terminal phase. The insertion changes
no earlier A acceptance; simultaneous A and B times have zero Campbell
mass. Thus its terminal label boundary vanishes. The remaining actual
terminal contribution is the incoming weight derivative T_weight.
An auxiliary terminal point adds the tilted Gaussian and gives
-L_tilt.

Conditional on the actual future clock, the entire Doob prior remains
independent of the auxiliary clock. Therefore GHC applies exactly
in that auxiliary clock, with no prior-response term. In the matched
case J_v=L_v+B_v, so RDC6 and RDC7 follow by direct substitution.
The surviving B_v is exactly part of the original physical vertical
generator dissipation. Retaining actual past B labels instead would
give scheduled entropy jumps -L_v; the source correctly averages
those labels before entropy to obtain -J_v.

At fixed positive background, the rational velocity score and its
relative second-difference estimates bound J_v by C_R N int q nu_B.
This is the actual common-row dissipation, including its Bregman part;
it is not merely a Fisher bound for L_v. PRV and TSO pay the other
displayed terms, and the source/death formula gives coefficient one
in RDC8. Finite-band exhaustion never changes the physical law or
silently equates the two clocks.

## C. The newly legitimate conditioning and its exact limitation

Let H be the current original/A history and include the independent
auxiliary seeds from the start. The current observation Y is a
function of H and those seeds; actual future C is independent of
(H,Y). Hence conditional FCE can be used. If only Y, rather than
all of H, is retained, convexity supplies the exact passage

    Ent_C(E[F|Y,C])
       <=E[Ent_C(E[F|H,C])|Y]
       <=theta E[Ent(F|H)|Y]
       <=theta Ent(F|Y).

This is not conditioning on a future physical endpoint. Applying
the variance version to the bounded compensator running payoff is
therefore valid in the stated scope.

The old observed measure is C-independent, as is the attenuated
current recent ratio a(Y). The remaining b_C lies in [0,K_ell].
Taylor's formula for psi at a+E_C b, with
psi''(u)=1/(1+u)<=1/(1+a), gives exactly RDC9. This also proves that
the large entropy of a is untouched by the fresh-clock contraction.
When the FUTURE-BIRTH REMAINDER R_s^(t,C) vanishes, the additional
clock entropy vanishes even if that past spatial entropy is large.
The symbol R in this sentence denotes the remainder, not the fixed
positive Student velocity scale.

No strict coefficient for the complete F/h term is established by
these identities, and the source correctly leaves that interface open.

## D. Earlier-anchor addendum

Extended source receipt: `4f36176558b6ac81ad95e79af34ebd3e8bc65814`.

RDC6's appended observation is correct: if the FCE interval begins
before current s so that Z_h(s) becomes a future payoff, then the
physical current state inside Y_s is itself an endpoint of that
interval. Resampling only the auxiliary observation noise does not
make that physical state initial information. The proof in C above
no longer applies, because actual future C is no longer independent
of (H_u,Y_s). A new actual endpoint-information comparison is required;
the bounded future-remainder estimate does not provide it.
