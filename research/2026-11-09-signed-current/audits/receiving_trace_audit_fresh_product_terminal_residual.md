# Independent audit: fresh product comparisons and terminal residual

Date: 2026-11-09 UTC. Reviewer: `/root/receiving_trace`.
Reviewed source: `../notes/fresh_product_comparisons_and_exact_terminal_residual.md`,
version 2, blob `f365163bbcd0e11eee275c8eab692cdbf229a6d2` (FBC).
Result: **NO_GAP_FOUND in the stated split and calibration scope**.

I read the complete source, reconstructed FBC1--12, and checked the exact
revision from v1 `56cda123f23d0a3f7fb9c0410ca8cf727240e9d3`. The sole v2
addition is the no-double-counting paragraph that I requested: the finite
source action is already part of the full collision and must be reserved
or subtracted before its negative square is used in a combined estimate.
I previously independently audited SIT and CAM v2, and read STI in full.

## 1. Finite fresh-birth comparison

The old propagated cohort and the fresh first-source law have the same
physical terminal time but distinct actual birth fibers. Testing both
phase measures against the OLD current posterior is legitimate. Exact
finite-measure orthogonality gives the fresh-prior negative refit in FBC2,
with no mass normalization. STI's composition identity gives the MINUS
sign in FBC3. The clock `1/(L-tau)` has the stated logarithmic integral
on the positive-age part and remains singular at the birth face; the
source explicitly retains the separate obligation there.

## 2. Product-tested current and exact old-prior remainder

The product source colored law is `m_i(dx) r_b(v)dv`. Pure output velocity
derivatives can be placed on the fixed receiver before convolution;
its two relative derivative bounds remain valid after the oblique and
kinetic copies. The quotient rule gives bounded first and second
velocity derivatives of the product posterior. Its full paired stable
curvature is uniformly bounded by the small-mark Taylor estimate and
the bounded large-mark tail. No spatial density of `m_i` is needed.

The actual OLD-prior covariance satisfies
`|Cov(I,q|O)|<= (Lambda-lambda) u(1-u)`. Pairing its linear increment
against the product posterior is legal because this coefficient is
increment-even. Discarding the negative product square gives FBC7 with
no copy-age clock. Expanding `u=b+e` proves FBC8 exactly. The source
correctly does not declare `c_q-k Delta b` even: the mixed product of
increments is retained separately and is integrable at each positive
floor. Every term retains the old source prior and the full receiving
tail. The fresh-prior squared error cannot be identified with these
old-prior increments from positivity of densities alone.

## 3. Same-cohort finite refresh and no extra square

For the true terminal product source `J`, its conservative action is
`J-kappa Id`. Pairing this with the current old loss gives FBC10. The
outgoing term is at most `||kappa|| Risk(P)` by the same LATENT
source/noise coupling, not by an incorrect pointwise posterior comparison.
The receiving source risk and receiving-prior refit are negative with
the displayed orientation. No symmetry of the source-subtracted row
is asserted.

This is an actual component of the full current in FBC8. Version 2 now
expressly prohibits adding its negative square a second time. A proof
using it must reserve or subtract that source and account for the
resulting remainder. The note does not claim such an absorption.

## 4. Full-current calibration and scope

Each finite-source squared loss lies between zero and its source mass,
so their DIFFERENCE has absolute value at most that mass; this verifies
the bound in FBC11 without an unnecessary factor two. The refit is also
at most the source mass. A fixed smooth compact incoming multiplier and
fixed faster Student receiver can be placed below CAM's uniform stable
floor by reducing its rate, without changing the actual physical law.

CAM's full-current integral is order one on its shrinking copy interval,
whereas risk, the positive product-tested current, and all finite-rate
source terms have order `h_epsilon` integrals. Therefore the old-prior
cross/negative-square remainder in FBC8 has an order-one positive
integral. This rules out exactly the stated GENERIC instantaneous
absorption by those finite-rate quantities. It is not a fixed-age,
fixed-horizon native counterexample; that missing premise is retained
throughout. A signed potential or an estimate using the full original
native horizon is not excluded.

The established pieces are FBC2, FBC7, and the correctly reserved source
identity FBC10. The remaining task is the complete old-prior terminal
residual, with native dynamics and all signs preserved. This audit
makes no resolution claim for the authoritative target.
