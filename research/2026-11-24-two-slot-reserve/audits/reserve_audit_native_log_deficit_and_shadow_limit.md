# Independent audit of DLP38

Date: 24 November 2026 UTC. Reviewer: /root/two_slot_reserve.
Candidate: `../notes/transfer_native_log_deficit_ledger_and_shadow_limit.md`.
Exact reviewed Git blob: `0fb5d5d02be8d4a5a2ee7565967a84bd7efea6f3`.
Outcome: **NO_GAP_FOUND in the declared scopes**. This is a written
mathematical audit, not formal verification. No target theorem or genuine
history realizing the instantaneous calibration is certified.

## 1. Scopes kept separate

The candidate proves an actual-law logarithmic identity under its displayed
original source inequality. Separately, it adapts the audited WSC38/WSF38
finite-prior construction to a shifted native plateau and derives a lower
bound on every instantaneous optimal raw multiplier. It explicitly does
not transfer that finite-prior jet to a full native history.

I read the complete candidate and checked its use of corrected WSC38 v2
`5377f66336968d157aa9082a33ba8b4ff422d45b`, WSF38 v2
`a4ab8458980a328d6cdc93c33a30e5801e9eabe8`, and the full-source VSL37
identity at `2e9f66627ea66e4c359768e9340fdaa44491b746`. WSC/WSF were
authored by this reviewer and independently audited by the candidate's
author at `02c7119f6292c774cf424f3f1287c822c089c744`; that dependency is
declared rather than treated as an independent re-audit of those two
earlier constructions. The new logarithmic and multiplier steps below
were checked directly.

## 2. Actual logarithmic ledger

With e'=−F and h_i=1−v_i+e, the compensated source is exactly
R_i=A_qv_i+F>=S_i, so A_qh_i=−R_i. The oriented jump remainder of
log is

    log(h_i'/h_i)−(h_i'/h_i−1),

and therefore has the negative of the candidate's nonnegative sign.
This verifies L3 and the exact same-law integrated equality L4. The
argument does not swap sending and receiving rows, and the buffer has
no jump increment. Fixed positive epsilon gives the stated classical
small-mark domination and bounded large-mark ratios.

Disjointness gives

    (1−v_0+e)(1−v_1+e)=(1+e)(1−v_0−v_1+e)

by direct multiplication. At the initial time Jensen bounds the second
logarithm by the logarithm of its actual mean; at the terminal time both
factors are bounded below by epsilon and 1+epsilon. The resulting two
ratios are exactly

    1+[D_0/M+f_0]/epsilon,
    1+f_0/(1+epsilon),

which verifies L6 without a spurious wrong-color log(1/epsilon) debit.
For a genuine stopping time the terminal buffer is at least epsilon,
so the same upper bound survives with the true stopped values. It is
not an assertion that those stopped values are zero.

For r>0,

    r−1−log r−(sqrt(r)−1)^2
        =2[sqrt(r)−1−log sqrt(r)]>=0.

Integrating (r−1)/r on either side of one gives the second inequality
in L7. Its denominator after substituting r=h'/h is exactly
2h max(h,h'), as stated. The subsequent reciprocal-shadow use is
conditional; the candidate does not derive that shadow comparison
from the scalar chain rule.

## 3. Shifted original-source calibration

The Brouwer interval in L9 is preserved because the actual canonical
insertion influences remain in [1,C_k]. At fixed p,k, all source
values converge to one, so the same finite-prior continuity and
fixed-band norms used in WSC apply. Along the true own sheet,

    Delta v_i=−xi_H Delta Phi_i,
    1−v_i=H^(−2)+xi_H Phi_i.

The common offset changes neither of these exact relations. The source
plateau remains above 3/4 and admits the same smooth original variable
u_i=v_i^(1/alpha).

The reference jet L10 is the original reference equation, not merely
the weaker powered constraint. The only potentially dangerous division
is the mismatch between the original −alpha u_i^(alpha−1)epsilon_H
forcing and the selected −alpha epsilon_H allowance. Its exact size is

    [1−u_i^(alpha−1)]epsilon_H/xi_H
        =O(H^(−2) H^(−1)/H^(−5/2))=O(H^(−1/2)).

Thus the adverse insertion-current margin persists. The full material
coefficient multiplies A_qv_i, as required by the corrected WSC
completion; its added forcing has the favorable sign and magnitude
O(H^(−1)). No recurrence of the earlier pi Yv versus pi A_qv error
was found.

The declared true collars satisfy R_H^(−sigma)=o(xi_H). This is
enough for the full source residual divided by xi_H to vanish and
for the full chain-birth tail to be retained. It also implies
H^2 R_H^(−sigma)=o(H^(−1/2)), which is the stronger-looking log-tail
bound later used in L18. The candidate does not mistakenly identify
that true far birth with the quadratic O(xi_H^2) local birth.

## 4. Raw dual lower bound and signs

For the maximization of int q A subject to int q d<=c, evaluating
an optimal Lagrangian dual at the constant floor a gives exactly

    int a A−V <= ell(int a d−c), ell>=0.

The reference margin then gives

    int a d−c
      =−A_ref v+(L_ref−L_a)v−F+delta_v J_v+rho_v B
      <=(Lambda−a−delta_v)J_v−rho_v B−eta
      <=C J_v.

This checks the essential sign in L15, including the scalar forcing
cancellation and the full original birth. It does not assume that the
constant floor is itself source feasible.

The constant-row insertion gain of the one-hot carrier is nonnegative.
Besides the cited WCF calculation, this follows from concavity and
translation invariance of its variational functional: common convolution
of each tagged measure is a mixture of common translates, so concavity
increases the functional. Its derivative is the canonical constant-row
insertion current. The replacement of that carrier current by the raw
native test costs O(xi_H) using the exact sheet relation, bounded Phi,
and the fixed-prior paired and square-increment norms. True collars add
o(1). The raw Z versus raw Q baseline difference is also O(xi_H),
with the same tail control.

Consequently the summed floor value is at least −o(1), whereas every
feasible raw value remains bounded above by a fixed negative number.
Summing the dual inequalities with the actual source masses gives
sum mu ell J_v>=c_*. Since J_v<=C xi_H, it follows that
sum mu ell>=c/xi_H for every optimal multiplier vector. Strict Slater
slack and compactness of the finitely many integral coordinates of the
bounded row box justify the finite-dimensional dual argument even when
the underlying stable measure has infinite total mass: the coefficient
functions themselves are integrable in the paired convention.

Finally multiplying the last inequality by the pointwise lower sending
deficits H^(−2) and H^(−1), respectively, gives exactly the H^(1/2)
and H^(3/2) divergences in L17. Nonuniqueness of an optimal dual vector
does not alter this conclusion.

## 5. Direct log resources and remaining limitation

On an uncut own sheet, the relative receiving perturbation is at most
C xi_H/H^(−2)=O(H^(−1/2)). The quadratic log remainder is therefore
bounded by C H^(−1) times the fixed Phi square-increment energy. The
source bound is O(xi_H H^2)=O(H^(−1/2)); the exact compensated forcing
residue divided by the deficit is O(H^(−1)). Inactive colors have
denominator at least one and contribute only the displayed O(F)
compensation. The tail check in Section 3 validates the o(1) terms.

These estimates verify L18 in its instantaneous scope and are fully
consistent with the same-law identity L6. The note rules out a uniform
reciprocal-deficit estimate for the raw multiplier from the listed
instantaneous premises. It does not rule out a temporal price estimate,
the stopped-carrier route, or an additional geometric estimate on a
genuine native history. No correction to the reviewed bytes is requested.
