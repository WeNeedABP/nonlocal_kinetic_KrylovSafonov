# Independent audit: shifted barrier inside the wide-row selector

Date: 2026-11-18 UTC. Auditor: `/root/material_time`.
Identifier: **SBR28 audit**, version 1.
Verdict: **NO_GAP_FOUND in the stated auxiliary construction and limit order.**

Audited source:
`../notes/root_shifted_barrier_inside_wide_row_selector.md`,
version 1, blob `9cebeda3f0951d201b2f6ed53ee7a56c8be97306`.

This is a newly declared actual law. The review does not transfer
OHR/SFR raw-field or global-fold estimates to it, and does not establish
its full observed-current inequality.

## 1. The barrier is paid under the original rows

The kinetic cutoff has velocity scale R and position scale R^(1+sigma).
Before its true exit, both its transport derivative and its complete
original-row stable generator are bounded by C M_j R^(-sigma).
The latter constant uses Lambda, not q_hi. DFB's complete absolute
stable and transport bounds likewise give the required C_H alpha
bound for the smooth range barrier.

The decreasing-time correction in SBR4 therefore gives SBR5 for
every original even row in [lambda,Lambda]. Its selector term tends
to zero at fixed alpha by SBR3. The fixed compact initial source has
zero cutoff for large j and hence an O_H(alpha)+o_j(1) initial barrier,
with leading constant independent of both auxiliary rates.

Global range domination follows separately inside the approximation
box and outside it, where at least one cutoff is one. At every true
kinetic-box receiver, including an overshooting jump or a continuous
position exit, the cutoff supplies the asserted domination of M_j.
No expectation of the future barrier under the auxiliary law is
needed in this argument.

## 2. One-sided selector and exact drift signs

Since g0+g1>=1, the masks supported below 1/3 cannot overlap. At an
active hinge its own mask is exactly one. The declared row is even,
continuous for nonzero marks, and between q_lo and q_hi. In particular
its value at zero paired shifted-field curvature is q_lo exactly.

For D>=0 the comparison term is
(k-q_lo)D>=(lambda-q_lo)D. For D<0, writing r=|D|/(eps_j r0),
the discrepancy from the ideal upper row is

    (q_hi-q_lo)(1-psi_+(r))|D|
                 <=C_psi(q_hi-q_lo)eps_j r0.

After the paired factor 1/2, this is precisely the selector error
paid by SBR5. Combining the original comparison for W with that
barrier inequality yields SBR13 for both signs of W. The paired
convex identity delta²a=-D+R then gives SBR14 and the three separate
nonnegative terms in SBR15. In particular the large L_q B term has
not been estimated as a new error; it remains inside the exact
comparison term.

At zero hinges the entire receiving term is nonnegative. The same
convex approximation or Tanaka convention used for BSH retains the
favorable corner term. Thus both features are bounded submartingales
on the new law, with their true receiving values.

## 3. Near-cap and global curvature coefficients

For a>=delta/2, a positive hinge remainder means at least one
untruncated receiver is negative, so its positive part is zero.
The sum of both actual receiving positive parts is therefore at most
delta, including the case where both vanish. Hence delta²a<=0.
Since D=R-delta²a, one has |delta²a|<=D=|D| in this case.
When R=0 the two absolute curvatures agree. This proves SBR16 with
the stated minimum of the two original-versus-auxiliary gaps.

For arbitrary active a, the triangle inequality
|delta²a|<=|D|+R gives only the minimum that also includes q_lo.
At inactive a the direct generator similarly gives q_lo/2.
The note correctly retains this weaker low-amplitude branch instead
of assigning it the near-cap coefficient.

## 4. Actual law, stop, and uniform native error

At each fixed alpha and j the two auxiliary rate bounds are finite,
strictly positive, and the generator has the continuous-test
domination required by the inherited finite-annulus/tightness
construction. The same coefficient is used for both original bits.
The extension by q_lo at the kinetic boundary is continuous because
the masks have already vanished there. No law for the original
comparison row is assumed.

The two bounded features lie in [0,delta], are disjoint, and their
sum is at most delta. Their literal receiver at the true exit is zero.
Consequently the complete square formula gives the nonnegative
reservoir J and its full bracket bound. Conditional submartingality
given the original bit yields future fidelity directly from the
initial deficit. The expected sum of the two increasing drift
compensators is bounded by delta minus the initial expected sum,
hence O_H(alpha)+o_j(1). All these conclusions have constants
independent of q_lo and q_hi after the fixed-alpha limit.

This uniformity does not require an alpha-uniform upper-row moment
estimate. Such moment or law-tightness constants can depend on the
fixed alpha through q_hi while j tends to infinity. The native
bounded-feature assertions follow from their exact bounded
submartingale identities. The source appropriately does not claim
uniform absolute transport, raw-field work, or the old flip ledger.

## 5. Quantifiers and remaining scope

The order is valid: choose alpha and finite auxiliary rates, then
remove j and selector errors, and only then vary alpha and its rates.
The auxiliary interval is not substituted for the fixed interval
in the authoritative problem. The initial Gaussian coarse face
uses only the unchanged priors and the initial feature deficit;
the fine face uses the same bounded, disjoint raw support implications
and the sharp modulus. Neither imports a future barrier moment.

The exact construction permits q_lo decreasing and q_hi increasing
without an extra initial alpha log(q_hi) loss. It does not prove that
such a choice improves the full risk current. The note explicitly
retains the zero-cost/positive-curvature and low-source obligations.
No repair requested.

Supporting sources checked at the use points: BSH28
`7f2970c0ef95bd764a1ccb81b0e7c92ca98228b3`; DFB28 v2
`9c1127952e835436345db351fdbb8f8df5760c76`; CPB v2
`9c264371414cff9e6206dfe9c9abb6c36147c00d`.
