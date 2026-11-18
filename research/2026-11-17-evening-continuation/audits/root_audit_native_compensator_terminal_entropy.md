# Independent review of NTE28 v1

Reviewer: `/root`. Date: 2026-11-18 UTC.
Reviewed source: `notes/material_native_compensator_terminal_entropy_payment.md`,
exact blob **2e852ea208ba6e584b5c29e85033314994668c4b**.

Verdict: **NO_GAP_FOUND in the continuous-compensator and genuine fixed-test
scope stated in the note.** The moving-optimizer bridge remains unproved.

## Checks reconstructed

For a continuous increasing K, the pathwise backward Stieltjes identity
for (K_H-K_theta)^n is valid with no jump correction. The conditional
remaining-budget hypothesis at every bounded stopping time permits optional
projection under its predictable continuous measure. Induction gives the
conditional factorial bound; localization first and monotone convergence
remove boundedness restrictions. Summing the nonnegative series at 1/(2B)
gives exactly E(exp(K_H/(2B))-1)<=E K_H/B. The constants in NTE2--3 agree.

For a bounded submartingale u=M+K in [0,delta], optional sampling identifies
the conditional expected remaining K with E(u_H-u_theta|F_theta), bounded
above by delta-u_theta. At the declared near-cap stop this is at most
eta*delta while alive, and is zero after the stop. The actual receiving
value is retained; freezing the compensator does not reset u to zero.
The analogous square-reservoir calculation gives the predictable bracket
budget delta^2-u_theta^2, hence 2eta*delta^2 before that stop. This does not
bound actual rare jump sizes and does not assert a strong jump-BMO norm.

For a genuine nonnegative submartingale X in the usual stopped filtration,
X_s<=E(X_H|F_s). Projection against continuous dK and nonnegative
localization prove E int X_(s-)dK_s<=E(X_H K_H). Apply entropy duality with
the density X_H/m and the exponential parameter 1/(2B). The moment bound
then gives precisely 2B*m*Ent(X_H/m)+2m*E K_H. A terminal bound X_H<=M
implies Ent(X_H/m)<=log(M/m), including the stated normalization.

The fixed Gaussian test is legitimate when its ENTIRE clocked time/phase
process is stopped literally. If stopping occurs at tau, the terminal
variable in NTE6 is that stopped test value; one cannot replace it by an
independently continued or newly optimized Gaussian at H. The fixed
positive floor still bounds all such stopped Gaussian values. The note's
phrase "after its true stop" is read in this literal optional-stopping
sense, consistently with its section 2 and receiving warning.

## Retained limitation

Neither a moving interval optimizer nor a source-time posterior norm is
automatically a genuine fixed future submartingale test. The terminal mass
m and its entropy in NTE6 have to be identified or bounded on the actual
law. A near-cap killing scheme must separately pay its real entropy
receiving trace. The note retains both obligations. In particular, the
small buffer eta*delta is not by itself a small normalized error if the
loss is divided by the same eta*delta.

This is an auxiliary conditional payment lemma. It supplies no complete
observed current, no whole-strip counterexample, and no target resolution.

Fixed research deadline: 2026-11-18 04:39:15 UTC.
