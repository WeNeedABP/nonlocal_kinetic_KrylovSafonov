# Independent audit of NLA31: negative-fold entropy augmentation

Date: 2026-11-18 UTC. Auditor: `/root/alternative`.
Reviewed source: `notes/native_negative_fold_augmentation_of_true_entropy.md`,
NLA31 version 1, blob **3496e52bfaae51a775143461d22c7d444f065bd0**.
Verdict: **NO_GAP_FOUND at the complete conditional-reduction scope**.
The actual-history sign NLA11 remains unproved.

## 1. Exact original-law input

I reread the complete NFC31 source, blob
`56d129073524b79e267918b34ce2af341689fe97`, including the stronger
inequality before its simplification to NFC4. NFC1 gives

    B H <= -c(A_W+integral R_w nu)+e_j,

while its strengthened deterministic barrier satisfies

    B B_j <= -e_j-c A_B.

Their sum is exactly NLA1. The absolute second-difference triangle
bound gives the advertised control of A_F as a weaker consequence.
The favorable corner is preserved. Neither this summation nor the
time-barrier modification changes the common physical row or the
original immutable tag. CPB/NFC's true receiving conventions and
DFB's full-mark barrier estimates are retained at their stated scope.

## 2. Live bookkeeping and its integrability

At fixed alpha and classical stage, the frozen stopped F is
nonnegative and has integrable supremum after localization: its
large-mark growth is at most a stage-dependent constant times a
phase power of degree 2 alpha, and the available actual phase moment
can be chosen strictly above 2 alpha and below sigma. Thus the
localized drift/Tanaka formula passes to the true stopped field;
its expected nonnegative compensator is finite. This also justifies
the nonnegative supermartingale and deterministic-base use.

The expectation of the frozen stopped field is the live mass M_F
plus the accumulated LITERAL receiving F mass. Consequently

    dM_F=-dN_j-dR_F,

with both measures nonnegative. This is not obtained by pretending
that the real exit value is zero. At a later base, restricting to
the actually live cohort only lowers the nonnegative initial fold
expectation; its bound remains `C_H alpha+o_j(1)`. Integrating the
exact live identity proves NLA3 and the full compensator bound,
including any corner contribution.

## 3. Augmented current and signs

OES31 v2 and PES31 v1 are the exact original-only-box entropy
experiments constructed and checked in this continuation. Subtracting
`epsilon M_F/alpha` from their entropy functional changes its
differential by

    +(epsilon/alpha)dN_j+(epsilon/alpha)dR_F.

This gives NLA6 with the stated signs and no change of prior,
generator, observer, or receiver. The physical entropy copy remains
the same copy, and its bound by D_q/8 gives NLA7. The lower explicit
curvature part is a replacement for part of dN_j, not a second
reserve. Similarly, the fold-receiving measure is a separate favorable
term in this identity and is not counted twice in the compensator.

## 4. Faces, diagonal and conditional consequence

At the coarse face the only new debit is at most `C_H epsilon` after
the fixed-alpha classical passage. At the fine face F is nonnegative,
so the augmented entropy is bounded above by the unchanged entropy.
A lower bound on the augmented fine value is unnecessary for the
contradiction. The original entropy receivers are exactly the
previously paid OES/PES receivers; the new fold receiver has favorable
sign and finite total mass, without needing to vanish as j grows.

The horizon-averaged compensator credit is at most
`C_H |J| epsilon+o_j(1)`. It is a paid small reserve rather than a
free large budget. Choosing epsilon first, then the slow OES/PES
parameters and alpha, and taking j first at each fixed stage
preserves all error statements, including any `o_j(1)/alpha` factor.
The raw-decoder replacement remains the old current replacement and
does not consume this new reserve unless a later proof explicitly
allocates it.

If NLA11 held for the selected sufficiently small epsilon, integrating
NLA6, discarding only its favorable fold receipts, and using the
coarse and fine faces would give the required contradiction. The
note does not prove that estimate or infer a one-time sign from the
new source. Its distinction between the earlier adverse Brier
snapshot and an actual Shannon history counterexample is correct.

## 5. Scope retained

This is a rigorous augmentation of the same original-law conditional
gate, with explicit coarse cost and literal receiving terms. It
neither establishes the integrated spatial-coefficient history sign
nor resolves the unrestricted mathematical target.
