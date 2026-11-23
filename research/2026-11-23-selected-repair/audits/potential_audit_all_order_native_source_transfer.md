# Audit of the all-order aggregate native source transfer

Date: 23 November 2026 UTC. Auditor: `/root/repository_history`.
Exact source: `notes/root_all_order_native_source_contact_transfer.md`,
Git blob `e9a5fd39014786ba3e9f5fc10ad98837d7f319d5` (**ACT37**).
Verdict: **NO_GAP_FOUND** in its stated aggregate-transfer and
explicit-remaining-current scope.

The auditor authored the NBO, PCT and MDI inputs and therefore discloses
that overlap. The GCT all-order extension was read in full and its
truncated Gaussian-mgf, curvature and full-stable estimates were
independently reconstructed. This audit checks the new corollary and
the complete copy/current bookkeeping; it is not an additional
independent audit of the auditor's own input proofs.

## 1. All-order source transfer

GCT controls the negative physical generator of `h=a_p w-v` with the
original pi weight at rate `p^(1-beta)log(e/p)`. Since `0<=x<=a_p`,
the same one-sided bound applies with pi x. MDI separately gives the
signed material integral, with its literal correction
`-2a_p epsilon Copy_N`. The fixed native field stage bounds `A_qv`
uniformly over the actual bounded rows, and the exact integral
`int pi|x-1|=O(p log(e/p))` justifies replacing pi x by pi against
that fixed field. These facts prove A4 with the displayed coefficient.

The original VSL inequality can be multiplied by the actual nonnegative
pi and integrated. The scalar source costs at most `2M` times its
pointwise coefficient; full J_v and chain birth remain as written.
This proves A5. The statement is aggregate, at the original q; it does
not establish feasibility of a posterior-averaged row or a pointwise
source inequality for w.

## 2. Exact remaining relaxed current

From MDI,

    N'=int L_qJ+gamma^(-1)int pi x Yw+Copy_N/(1-p).

Multiplication by `1-p`, insertion of `A_qw=Yw+L_qw`, and
`pi x=2C/w` give A6-A7 exactly. In particular,

    (1-p)/gamma=(2-p)/2.

The paired ratios in the resulting physical term are the original
`T_+=w(z+Lzeta)/w(z)` and `T_-=w(z-Lzeta)/w(z)`; this is precisely
the RCD/SMR relaxed S_q, with its original source-dependent row.
There is no hidden constant-row replacement in A6.

## 3. Copy counted once

A4 first has to be divided by a_p before insertion in A7. Its covariance
correction then becomes `-2epsilon Copy_N`. Multiplication by
`(2-p)/2` gives `-p Copy_N`. The pre-existing copy in A7 therefore
becomes `(1-p)Copy_N`; division by `1-p` leaves the original copy
exactly once. The favorable sign of that intermediate correction is
not a separately spendable new reserve.

Likewise, A7 is an alternative exact representation of the original
complete current. If a subsequent proof wants to retain the original
RCD true-receiver surplus explicitly as well, it must use the original
RCD identity or a declared allocation between the two representations.
It cannot simply append that surplus a second time after transferring
the full A_qw term. ACT itself does not perform such an addition.

## 4. Parameter order and claimed scope

The source correctly keeps the fixed native field stage before p, the
positive elapsed-time layer paid by NEL, fixed positive covariance-band
constants, and the later law approximation order. The vanishing error
has the stated order for every fixed `0<sigma<2`; no estimate uniform
as sigma tends to two or across native field stages is claimed.

The sign of S_q and its critical source/output-row comparison remain
explicitly open. The note does not infer a new regularity sector,
differentiate a small value gap, or grant the obstacle a new optimizer.
