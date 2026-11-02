# Exact finite-proposal response and the retained continuation term

Date: 2 November 2026. Author: `/root/physical_response`.
Status: written auxiliary derivation, self-checked; independent audit requested.
This note does not prove kinetic communication or the unrestricted Holder target.

Source snapshot: `204ff674782a45cf76ccd7ee71fe865bb3a09700`. The exact target is
`../../launch_message.txt`. Sources inspected in full for this calculation:
FMC (`../../finite_scale_mixed_current_reduction_20261027a.md`),
BCI (`../2026-10-28-window/finite_annulus_binary_current_interface.md`),
MRP (`../../sharp_profile_relaxed_martingale_realization_20261027a.md`, relevant
martingale construction and hypotheses), SAP
(`../2026-10-29-window/binary_signed_transform_response.md`), and the latest
strategy (`../2026-11-02-strategy/physical_martingale_mixing_strategy.md`).

## FPR1. Original law, finite annulus, and an honest rejection record

Fix a finite time interval `[s,T]`, a receiving annulus `A` with `nu(A)<infinity`,
and ONE actual kinetic law. Its original accepted physical jump measure restricted
to `A` has compensator

    N+(dt,dw):  k_t(w) nu(dw) dt,   lambda <= k_t(w) <= Lambda.

The coefficient may depend on the entire retained past. No Markov property or
state-only transition kernel is assumed. The original law, including all jumps
outside `A`, remains unchanged throughout. Let `I` be an initially measurable
binary label. In the sharp-profile application let `M` be the original true L2
martingale, with actual physical receiving increment `Delta_w U_t`, and suppose

    E|M_T-I|^2 <= eta.

Adjoin an independent Poisson random measure solely to generate a rejected record
`N-` with predictable compensator `(L-k_t(w)) nu(dw)dt`, where `L=2 Lambda`.
This is obtained by predictable thinning of the independent measure. The causal
enlargement preserves all original martingales. Accepted and rejected events
have no simultaneous times almost surely: their compensators have Lebesgue time
marginals and the added driving measure is independent. In particular a rejected
event does not move the physical phase or change `M`.

Set `p_t(w)=k_t(w)/L`. Then `0<p<=1/2`. At a proposal the acceptance/rejection
weights are `p` and `1-p`. The deliberate cap `2 Lambda` avoids the singular
denominator that would arise from using `Lambda` when `k=Lambda`.

For bounded predictable `a_t(w)`, define the compensated selector score

    S_t^a = int_(s,t] int_A a_r(w) N+(dr,dw)
              - int_(s,t] int_A a_r(w) k_r(w)/(L-k_r(w)) N-(dr,dw).
                                                            (FPR1.1)

The two predictable compensators cancel. Equivalently a proposal with mark `w`
and acceptance bit `B` contributes `a(B-p)/(1-p)`. The score is a genuine L2
martingale, starts at zero, and retains both accepted and rejected proposals.
Its predictable bracket is exactly

    <S^a>_t = int_s^t int_A a_r(w)^2 k_r(w)/(1-p_r(w)) nu(dw)dr
             <= 2 Lambda ||a||_infinity^2 (t-s) nu(A).       (FPR1.2)

No derivative of the acceptance field, finite-dimensional coefficient model,
or approximation to the physical small-jump process is used here.

## FPR2. Exact chronological response of a terminal variable

Let `tau<=T` be a stopping time and `H` an L2 variable measurable at `tau` in
the enlarged filtration. Stop the score at the same `tau`, including a jump
that causes exit. Let `Q_t=E[H|F_(t wedge tau)]`. Define `q_H^+(t,w)` and
`q_H^-(t,w)` as the predictable conditional means of `Q_t` under, respectively,
an accepted or rejected event at `(t,w)`. Formally these are the Radon--Nikodym
densities of the predictable projections of `Q_t N+` and `Q_t N-` with respect
to their compensators, with the process stopped at `tau`. Equivalently, in a
finite-proposal construction they are the conditional expected terminal values
under the two branches at the proposal, with the ACTUAL subsequent evolution
in each branch. This definition includes the full past and the true exit record.
It does not replace a postproposal future by a translation of an old future.

The exact response formula is

    E[(H-E[H|F_s]) S_tau^a]
       = E int_s^tau int_A a_t(w) k_t(w)
                         [q_H^+(t,w)-q_H^-(t,w)] nu(dw)dt.  (FPR2.1)

Proof: apply the L2 martingale product formula to `Q` and `S^a`. Only their
simultaneous jumps enter. At an accepted event the score increment is `a`; at
a rejected event it is `-a k/(L-k)`. The predictable `Q_(t-)` portions cancel
between these two compensators. The two remaining projected postevent values
give the displayed right side. Localize first if needed; Cauchy--Schwarz of
the two brackets pays integrability. The initial term vanishes because
`S_s=0` and `E[S_tau|F_s]=0`.

For `H=M_tau`, optional sampling identifies the two conditional postevent means
with the actual values of `M`: an accepted jump changes it by `Delta_w U_t`,
while a rejected proposal leaves it unchanged. Thus

    q_(M_tau)^+ - q_(M_tau)^- = Delta_w U_t,

and

    E int_s^tau int_A a k Delta_w U_t nu(dw)dt
       = E[(M_tau-I)S_tau^a],
    |E int_s^tau int_A a k Delta_w U_t nu(dw)dt|
       <= sqrt(eta) [2 Lambda ||a||_infinity^2 (T-s)nu(A)]^(1/2).
                                                            (FPR2.2)

Here `E|M_tau-I|^2<=eta` follows from conditional Jensen and optional sampling.
This is an exact finite-proposal version of the SAP mechanism, with its rejected
branch explicit. It is not a new estimate of coefficient covariance.

## FPR3. The frozen BCI current and its precise future-response remainder

At fixed positive observation horizon `h`, let `b_t(o)=E[I|O_h=o]` for the
actual mixed prior at time `t`. With the additive observation noise integrated
out, put

    F_t(z,i)=E_G[2 i b_t(z+G)-b_t(z+G)^2],
    R_t(z,i)=E_G[(i-b_t(z+G))^2].

Since `i` is binary, `F_t=i-R_t`, `0<=R_t<=1`, and `|F_t|<=1`. The BCI
frozen-label current on `A`, integrated over `[s,tau]`, is exactly

    T_A(F)=E int_s^tau int_A k_t(w)
        [F_t(Z_(t-)+(0,w),I)-F_t(Z_(t-),I)] nu(dw)dt.       (FPR3.1)

For any terminal variable `H` as above, define the chronological continuation
remainder

    C_H^F(t,w)=q_H^+(t,w)-q_H^-(t,w)-Delta_w F_t.

There is the exact identity

    T_A(F)=E[(H-E[H|F_s])S_tau^1]
                 -E int_s^tau int_A k_t(w) C_H^F(t,w)nu(dw)dt. (FPR3.2)

The first term is the genuine response of the TERMINAL observable. The second
is the difference between that future response and the FROZEN receiving
increment. It is not optional: the two observables are different.

Taking `H=M_tau` makes the first term `O(sqrt(eta))`, but then the remainder
is exactly

    C_(M_tau)^F = Delta_w U_t - Delta_w F_t.                 (FPR3.3)

The small profile error does not estimate this difference. At positive
observation horizon the readout risk `R_t` can stay of order one while the
original state profile equals the permanent binary label. FPR3.3 is the
specific unpaid conversion in the proposed strategy; its sign or kinetic
compensation needs an additional argument.

These formulas require only bounded measurable predictable readouts. They do
not silently differentiate a rough time-dependent posterior. In particular,
FPR3.2 remains an exact statement before any temporal regularization.

## FPR4. Semimartingale readouts expose the drift and the true faces

Suppose additionally that the ACTUAL readout `Y_t=F_t(Z_t,I)`, stopped at `tau`,
has the decomposition `dY=dL+dA`, where `L` is a square-integrable martingale,
`A` is predictable finite variation, `A` has no simultaneous jump with
the finite proposal score, and

    E int_s^tau |S_(t-)^1| d|A|_t < infinity.

The products in the displayed identities are also assumed integrable; bounded
`Y` and an L2 score suffice for their endpoint terms. Alternatively all formulas
hold first under stopping localizations, and an unlocalized use requires a
proved uniform-integrability passage. These conditions hold for sufficiently
smooth bounded readouts with bounded drift after actual localization; they must
be verified before using this paragraph for a rough posterior. Predictable
finite variation alone would not pay the displayed expectation.

Then the same product formula gives

    T_A(F)=E[Y_tau S_tau^1]-E int_s^tau S_(t-)^1 dA_t.      (FPR4.1)

With `H=Y_tau`, the integrated continuation remainder in FPR3.2 is precisely
the second term in (FPR4.1). In branch language,

    C_(Y_tau)^F(t,w)
       = difference of the two conditional expected future drift integrals
           E[A_tau-A_t | accepted/rejected proposal at (t,w)].

This contains the entire later state-dependent evolution. It includes any
effect of an early accepted jump on all subsequent acceptance fields.

For a smooth readout under the kinetic row, the finite-variation density is

    dA_t = 1_(t<=tau) [partial_t F_t + V_t.grad_x F_t
                                      + L_(k_t) F_t](Z_t,I)dt. (FPR4.2)

The FULL original jump operator occurs in this formula. In particular it
retains all small jumps outside `A`; replacing it by `L_A` would change the
process or omit a generally nonzero residual. Increment evenness justifies
the centered second-difference definition of the small-jump part for these
smooth tests.

The ordinary Dynkin formula makes BOTH physical time faces visible:

    T_A(F)=E[F_tau(Z_tau,I)-F_s(Z_s,I)]
       -E int_s^tau [partial_t F_t+V_t.grad_x F_t
                                   +L_(A-complement)F_t](Z_t,I)dt. (FPR4.3)

For the binary readout its face difference is `E R_s-E R_tau`.
It need not be small when `eta` is small. If `tau` is an exit time, the value
`F_tau(Z_tau,I)` is evaluated at the actual overshoot with the original label;
it is never a common cemetery value. For a deterministic time interval both
endpoints in (FPR4.3) are retained. In the score formula its lower product face
is zero because the score is STARTED at `s`, not because an initial entropy
face has acquired a favorable sign.

An alternative exact rearrangement is

    T_A(F)=E[(M_tau-I)S_tau^1]
       -E[(M_tau-Y_tau)S_tau^1]-E int_s^tau S_(t-)^1 dA_t.  (FPR4.4)

Only the first term is paid by the sharp-profile terminal prediction error.
The terminal readout discrepancy and its physical drift remain. No sign or
smallness is asserted for either one.

## FPR5. Scope and next mathematical obligation

This calculation gives the exact chronological finite-proposal identity
requested in the latest strategy, including rejection, actual continuation,
all original small jumps, and time/exit faces. It rules out equating the frozen
BCI shift with a terminal response without the term `C_H^F`.

For fixed positive horizons and a finite annulus, the predictable score has a
structural bound independent of coefficient derivatives and radial complexity.
FMC can select such a testing annulus without changing the original law. What
is still missing is a kinetic estimate of the particular continuation remainder,
together with the real faces, on the solution-selected two-anchor family.
Neither the score identity nor SAP supplies that estimate by itself.

The next executable step is to combine (FPR4.3) or (FPR4.4), after a justified
posterior regularization, with the exact kinetic copy/transport commutator at
two observation horizons. A valid closure must bound the signed continuation
and readout-face combination; bounding only the score term repeats SAP.

