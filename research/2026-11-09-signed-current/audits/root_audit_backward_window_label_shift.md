# Root review of the backward-window native label shift

Date: 2026-11-09 UTC. Reviewer: `/root`.

Source: `../notes/backward_window_label_shift_at_actual_jumps.md`.
Exact reviewed Git blob: `34b3b24d6f800105b68a0a57d94480350fe613d0`.
Verdict: **CHECKED auxiliary estimate**, under the stated actual-law,
finite-prefix, lag and native-semimartingale hypotheses. This is not a
complete history-potential derivative and not a solution of the target.

## Fixed-lag calculation

The delayed càdlàg adapted process at a strictly positive deterministic lag
is predictable: on each strict prefix one may use right-grid samples whose
sample times are still uniformly earlier than the current time. The limit
is the displayed delayed value by right continuity. Hence the first event
sum can be compensated against the actual selected-jump rate. Replacing
the incoming left trace by its right value only in the subsequent Lebesgue
integral is justified by pathwise countability of jumps and Fubini.

OPRT's deterministic-time identity gives exactly `r(u)-r(u-h)`; it is not
used at a random future time or under a Palm-changed initial law. Positive
Stieltjes Fubini counts each risk increment for a time interval of length
at most `h`, proving BWS1. The post-event estimate separately adds the
actual posterior jump budget. The factor `2(1+Kh)` in BWS2 is valid.

For the live field, the product formula for the squared increment retains
the full martingale bracket. Boundedness of `F` pays the continuous
finite-variation integral linearly; there is no unproved second moment
of its total variation. Continuity of that variation part is an explicit
LCV input, and is exactly what permits paying all field jumps by `[M]`.

## Shrinking-lag calculation

For each Stieltjes increment at `s`, the contributing upper times satisfy
`s<=u<=s+ell(s)` and `ell(u)>=ell(s)/(1+Lip(ell))`. Their weight under
`K(u)<=C0/ell(u)` is therefore at most `C0(1+Lip(ell))`. This proves
BWS10 without assuming absolute continuity of the risk. The same argument
applies to the nonnegative expected bracket and variation measures.

The positive lag is bounded below on a strict prefix, so predictability
continues to hold. Prefix limits use monotone convergence of the actual
nonnegative event sums; an infinite terminal event count is not silently
multiplied by an ordinary baseline risk.

For a window specified at its lower endpoint, the map
`u=t+h_start(t)` is increasing and bi-Lipschitz only under the stated
strict bound `Lip(h_start)<1`. Its inverse gives the correct lag
`ell(u)=h_start(theta(u))`, with Lipschitz constant at most `L/(1-L)`.
The stated rate and Jacobian bounds follow. No upper-face physical
coefficient is replaced by its lower-face value.

## Exact scope retained

Conditional Jensen in BWS9 uses the SAME finite event prior and SAME
observation for both labels. It cannot identify estimators fitted to
different priors. The estimate pays an earlier-label replacement at an
actual upper jump; it does not pay a forward source-cohort replacement,
a shifted copy, future conditioning, adaptive selection, or forgetting
of a history record. Those terms must appear in the proposed two-face
identity before this lemma can be applied to it.

The source's final non-closure statement is correct. No revision is
required for the stated auxiliary result.
