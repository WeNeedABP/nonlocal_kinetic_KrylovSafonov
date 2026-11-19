# Capped spatial normalization: the precise missing shell payment

Date: 19 November 2026 UTC. Author: `/root/native_law`.
Identifier: **CSN32**. Status: scoped normalization diagnosis, not an
impossibility theorem and not a counterexample to the target.

This records the short additional test requested after MSE32. Read at
this use point: FAN32, `receiving_future_focus_normalization_ledger.md`,
`d35eba7d6717aad0fd4777f29a44164e2650a58b`; PAF32,
`native_positive_focus_source_and_receiving_gate.md`,
`4eedf810cbf74603c5b38d880a1a2b2c89bec46a`; VSG32,
`native_velocity_only_synchronous_small_gap_gate.md`,
`d886512797f8cd866949ad27751d2138b5a099c5`; and MSE32,
`alternative_mixed_zero_age_actual_entrance_ledger.md`,
`07d2757fed50731745e2a321bcbe216f1a71077e`.
Their positive-focus and actual-law results remain intact.

## 1. What flattening could improve

Put k=1+sigma and N=8. At a zero-age normalized FAN pair write

    p=|zeta|, q=A|xi|^(1/k), p^N+q^N=1.

The actual outward mixed shear has normalized first-order rate

    S/alpha=(A^k/k) q^(N-k) p cos(angle(xi,zeta)).     (CSN1)

MSE32 proves that shifting the focus to h>0 places this rate in the
actual entrance, beta_ent(h)/h -> S/alpha. Making h smaller does not
remove it. A gauge with a genuine flat spatial region containing the
selected pair could remove this local derivative. More generally, a
short traversal whose total normalized positive spatial variation is
O(q^N) would be useful if its genuine source strip were much longer
than q^N. This is a reason to test saturation; it is not a source
estimate for any field constructed here.

## 2. Global saturation loses the selection implication

For illustration at one fixed normalization scale, replace the spatial
term by a bounded increasing function S with S(r)<=q_*^N:

    D_cap(xi,zeta)=[|zeta|^N+S(A^k|xi|)]^(1/N).       (CSN2)

This is only a test gauge; unlike FAN's denominator it is not homogeneous.
At zeta=0 its denominator is at most q_*, however large |xi| is. The
FAN spatial comparison |Delta_x f|<=CM|xi|^(alpha/k) consequently no
longer gives the small factor C A^(-alpha) at such pairs. Even bounded
fields satisfying FAN1 may have far same-velocity oscillation of order
M. Their quotient can then be of order M q_*^(-alpha), while velocity
near-maximizers only guarantee the lower benchmark M. Thus the original
FAN proof does not force a maximizing pair into the flat local region.
For the unbounded, subcritical-growth native class, a bounded spatial
denominator need not even have a finite global supremum.

A homogeneous cap relative to |zeta| has the additional defect that
the resulting denominator vanishes for every same-velocity pair, unless
one reinstates a nonzero spatial term. These are properties of the
displayed gauges, not statements about every possible normalization.

Adding an unbounded isotropic spatial floor repairs finiteness, but the
far-pair comparison furnished by that floor has a structural constant
instead of A^(-alpha). Hence FAN's particular argument forcing a small
spatial fraction still does not apply to far pairs. A new exclusion of
those pairs would be required; no assertion that it is impossible is
made.

## 3. A restricted quotient has a real boundary and source shell

Restricting the sharp quotient to |xi|<=r retains local information, but
a supremum can lie on |xi|=r. Its ballistic relative motion is
xi+t zeta. If xi dot zeta>0, it leaves this comparison set immediately.
The restriction alone therefore supplies no positive future strip on
which the same sharp majorant holds. Moving the restriction outward or
smoothly patching an opposite-anchor barrier requires an estimate of
the field on the new shell.

For a concrete smooth patch, let chi(x/r) change between the local and
outer barriers over a spatial shell of width comparable to r. If E_sh
is their actual value discrepancy on that shell, the additional
transport term has the scale

    |v-c| E_sh/r,                                   (CSN3)

before division by alpha in the nonnegative normalized source fields.
The same modification also has its full velocity receiving terms; they
cannot be omitted. Existing spatial Holder information gives a generic
raw shell variation only of scale C r^(alpha/k). For a strip of physical
length comparable to r and bounded relative velocity, this generic
estimate does not yield an entrance or integrated source which is
o(alpha r): r^(alpha/k)/(alpha r) diverges as r decreases at fixed
0<alpha<k. This calculation diagnoses the use of THAT bound. It does
not prove a lower bound on every possible patch or actual occupation.

The same issue occurs with a smooth plateau: a near-maximizer may lie
in its transition. Merely knowing that its spatial fraction is small
does not supply strict interior plateau slack or control the transition
derivative. A discontinuous upward penalty changes the admissible
lower/upper tests and does not supply the smooth full-tail source used
by PAF/VSG without a separate proof.

## 4. A concrete condition that would reopen the route

A useful new lemma would provide a genuine local sharp normalization
and a source-preserving global patch such that, on its OWN actual law,
the extra entrance plus positive source and receiving debit satisfy

    beta_patch + E int_0^T [extra normalized debit]_+ dt = o(T),
                                                               (CSN4)

while retaining a structural positive fraction of the ordinary-time
receiving interval and the original small spatial gap required by VSG.
An adequate sufficient version would bound the actual shell discrepancy
and its occupation-weighted transport/receiving cost at the scale
o(alpha T). A signed cancellation against a reserve not already spent
in MSE4 would also suffice. No such shell estimate follows from FAN1,
the formal existence of a cap, or the already priced MSE curvature
budget. These are the precise missing inputs of this attempt.
