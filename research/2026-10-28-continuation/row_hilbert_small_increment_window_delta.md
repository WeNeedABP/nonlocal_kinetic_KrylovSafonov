# Only small-increment windows are needed in the Hilbert approximation theorem

Date: 2026-10-28. Author: `/root/row_budget`.
Status: complete strengthening candidate; separate audit requested.
The frozen HSH theorem is unchanged. This note removes its unnecessary
large-increment window restriction by choosing the failure blowup scales
after the prescribed logarithmic lengths.

## HSI1. Strengthened hypothesis

The full HSH1 conclusion remains valid if its extra hypothesis is imposed
ONLY for logarithmic windows contained in 0<|w|<1. Explicitly, for every
q0 satisfying q0+L_*<=0 require a factor pair shared across all phase
bases exactly as in HSH1, with

    integral_(exp(q0)<|w|<exp(q0+L_*))
       |k(t,z,w)-<b_(q0)(t,z),c_(q0)(t,w)>|^2
                                      dmu_log(w)<=B.   (HSI1.1)

Keep the same fixed factor bound R, all measurability requirements and
all original stable bounds. No additional assumption is imposed on the
increments |w|>=1. The constants L_*,alpha_*,C_* depend only on
d,s,lambda,Lambda,R,B, as before.

If factors are initially specified only on their window, extend c by
zero outside it. This preserves evenness, strong measurability and its
norm bound. The square approximation is used only inside that window.

## HSI2. Force the chosen classical blowup radius below the window scale

Repeat HSH3's contradiction for this enlarged class: assume no finite
L admits any positive uniform estimate. Fix alpha with
0<4alpha<beta<min(1,sigma), and choose L_j->infinity.

For the j-th class, failure supplies normalized classical inputs with
arbitrarily large weighted same-time seminorm S_j. Choose them so large
that, in addition to all ordinary STF requirements,

    S_j >= 4 max(C0,1)^alpha exp(alpha L_j) j,          (HSI2.1)

where C0 is a fixed upper bound for STF's boundary weight b. Choose the
near-maximizing pair with relative accuracy 1-epsilon_j tending to one,
and with 1-epsilon_j>=1/2. The convergence to one is retained for STF's
exact sharp limiting modulus; only its lower bound 1/2 is used in the
following radius estimate. Its oscillation
amplitude A_j is at most two because the original input is bounded by one.
The exact STF pair inequality gives

    A_j >= (S_j/2)(r_j/b_j)^alpha,
    r_j <= C0(4/S_j)^(1/alpha) <= exp(-L_j).            (HSI2.2)

The final inequality follows from HSI2.1; the extra factor j only makes
the bound stronger. Thus the radius is small enough BEFORE the factor
window is selected; no control of a subsequently chosen maximizer is
being assumed without proof.

The normalized central window maps to the original window

    r_j exp(-L_j/2)<|w_original|<r_j exp(L_j/2).

By HSI2.2 its upper endpoint is at most exp(-L_j/2)<1. Therefore it is
an admitted window in HSI1.1, with deterministic origin
q0=log(r_j)-L_j/2. Choose its ONE shared factor pair and apply the
original STF coordinate pullback. The factor norms stay R and the
normalized central-window error is at most B.

No joint measurable selection in the real window origin is needed:
after the classical input and its pair are fixed, q0 is one deterministic
number, and the hypothesis supplies one measurable factor pair for it.

## HSI3. The remainder of the HSH proof is unchanged

STF's tails still use the original full stable upper bound, with the
separate amplified exterior-tail quantity e_j->0. Larger receiving
increments need no factor representation to pay those function tails.
For every fixed normalized increment annulus A_Q, eventually
2log Q<L_j. The selected window therefore contains A_Q, and HSH4's
actual scalar-smalljump cutoff equals the original coefficient there
once delta_j<Q^(-1). This gives the same annular square constraint.

HGC yields the global Hilbert/remainder representation in the inner
actual-law limit. The sharp martingale and source/energy budgets pass
exactly as in HSH4. Complete the fixed-alpha construction first, then
run the outer alpha-to-zero LSP limit as in HSH5. Its deterministic
testing-channel correction is absorbed in one additional Hilbert
coordinate, and the global entropy/communication theorem contradicts
the nontrivial spatial tag.

This proves HSI1 with no large-increment approximation hypothesis.
The argument chooses the original seminorm threshold after L_j, which
is legal under the stated exact negation of every uniform estimate.

## HSI4. Relation to the saved square-Dini theorem and limitation

EDH's original hypothesis has one bounded Hilbert factor and a uniform
small-increment square-Dini norm D^2. Restricting its residual integral
to any window inside |w|<1 gives HSI1.1 with B=D^2, for EVERY window
length. Thus HSI includes the full saved EDH coefficient class, with
its arbitrary bounded large-increment remainder, while also permitting
infinite total small-increment remainder budget if the long local
window budgets stay bounded.

No fixed R,B approximation on long windows is implied by the original
ellipticity alone. HSI therefore remains a proper-class extension and
does not settle the unrestricted exact problem. It also gives no
numerical L_*(R,B) with which to infer an unrestricted limit.

Dependencies: HSH's frozen theorem and its HGC/ROR/LSP/EAD interfaces;
STF3's exact weighted pair inequality. No new external theorem is used.
