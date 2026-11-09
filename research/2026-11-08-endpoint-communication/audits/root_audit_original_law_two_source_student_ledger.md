# Independent audit of the unchanged-law two-source ledger

Date: 2026-11-09 UTC. Reviewer: `/root`.

Source: `notes/original_law_two_source_student_ledger.md` (OSW),
Git blob `ce20227dc1f4e70a3716d2e8e2d98ece2f1d6171`.

**Verdict: CHECKED / NO_GAP_FOUND in the stated auxiliary scope.**
OSW strengthens the VSW interface to one unchanged physical law. It
does not prove a bound for the surviving signed collision current,
or the unrestricted target. This is a written mathematical audit,
not formal verification.

## Exact dependency and contribution scope

The reviewer read OSW completely and rechecked VSW's source-square,
scale, weight, transport, less-observed-current and moving-face
calculations against the changed constants. Frozen VSW is
`83abcf0a852fb2d5de3db0c0ee7b8052f577771f`; its earlier independent
review is `6b154843dfaeece227748b87ddc49279fb1cc82a`. PSR's positive
channels and full stable bounds are used at corrected version
`b977412115d5499523cc2c73fcad1b98b5ebd48a`. The initial actual law
and native budget remain those of TSC/AHB; no new existence or
terminal likelihood theorem is required by OSW.

The reviewer had previously suggested testing this lower-floor
decomposition. The algebra and law argument below were reconstructed
independently from the frozen source. This disclosure distinguishes
independent verification from independent discovery.

## 1. The physical generator is unchanged

The two deterministic Lebesgue source densities have sum

    h_tau=f_p p_H^+ + f_G Gamma_H <= (lambda_q/2) nu.

Thus k_(t,tau)=q_t-h_tau/nu is even and lies in
[lambda_q/2,Lambda_q]. The two marking probabilities are disjoint,
nonnegative and sum to at most one half. Their predictable
compensators are exactly f_p p_H^+ dw dt and f_G Gamma_H dw dt,
including all large marks. Marking creates neither additional
physical jumps nor a changed phase law.

The rates can diverge toward the final time. This is harmless here:
on every positive floor the source count is finite, and the actual
terminal path is already part of the old law. No terminal marked
likelihood or uniform integrability is invoked.

In the forward equation, this is an instantaneous algebraic
decomposition of the old generator. No derivative of k_(t,tau)
is created merely by evaluating that generator. A functional that
itself contains k_(t,tau) would have a parameter derivative; OSW2
and OSW5 explicitly retain that separate future obligation.

## 2. The live-field bookkeeping uses the complete old drift

The old F=F_0+M^F+B^F decomposition is retained. In particular B^F
is not the drift of a fictitious residual-only physical law. The
residual jump energy and the two source jump energies partition the
original q jump energy exactly, as OSW8 states. Every use of the
live-field Young inequality can therefore be charged to the same
old native bracket. Continuous bracket and predictable BV remain
included.

The source contribution is the exact negative square

    -f_K E int K_H(w) [Delta u_j - Delta F]^2 dw.

Comparison with its frozen-observation square costs the actual
channel field jump energy. It does not cost f_K times fidelity.
This distinction remains valid when the integrated source count is
infinite.

## 3. The lower margin and all finite clocks survive

Choosing the genuine copy amplitude A below lambda_r=lambda_q/2
and A_*=A+(lambda_r-A)/4 leaves a strict residual lower margin.
The old original-row live cross calculation then applies to k,
with constants depending only on the enlarged structural tuple.

All observation formulas are unchanged. The Student source pays
the scale derivative through a f_p=K c_p/tau. The Pearson source
pays the mixed transport. The less observed residual current has
the CBR bound C(r_0+a_F)/tau, with the same actual copy and the new
positive residual margin. Its multiplication by a makes the clock
integrable. Normalizing a' r_0 costs a', because r_0<=r_1<=R.
These facts give exactly OSW9, with the original native error
measure, and preserve both retained source penalties.

## 4. The populations, faces and covariance are correctly identified

At every (t,tau), both observations start from the same mu_t of Q.
The coarse risk floor uses its old initial tag masses and uniform
moments. The fine risk limit uses its actual terminal path and the
same fixed-alpha continuous field. Consequently the order of the
alpha and copy-floor choices in VSW28 is unchanged.

Since h_tau/nu is deterministic at each mark, subtraction leaves

    Cov(F,k_(t,tau)(w)|O_j)=Cov(F,q_t(w)|O_j).

It changes the coefficient of the favorable square, not this
linear covariance. That identity is exact even for a history-
dependent q and a continuous live label.

The two-parameter observation family now has no hidden population
selection when tau changes. A rectangular rewrite nevertheless
has both physical-time faces and both copy-time faces. OSW does
not discard any of them, or any derivative of an added action
potential or normalized receiving representative.

## Remaining obligation

One must upper-bound the signed normalized full receiving current
on this unchanged law, retaining its stable negative square, its
finite-mark negative square and the additional Student source
penalty. OSW removes a law-selection obstacle to such an estimate;
it does not supply the estimate. The generic critical bound
C H^(-sigma) r remains insufficient.
