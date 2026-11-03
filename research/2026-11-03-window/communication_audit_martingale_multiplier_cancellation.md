# Independent audit of the original-martingale source multiplier

Date: 2026-11-03. Auditor: /root/communication.
Verdict: **NO_GAP_FOUND for the stated fixed physical tests.**

Audited in full:
alternative_martingale_multiplier_source_cancellation.md,
6957ec0cab6865bc1ad9e1555f0ef55f8e560e81.
BCM and LAF were reread for the actual source chronology:
207d3b3f9874271190e66aa64703f9c5b06465f9 and
b97bed3a45f1e921baa195ee582024fc0d9a3177.

## AMS1. Exact product and simultaneous source jumps

Write b_eta=eta Z_eta and Y=U-I. The product rule in the order
\[
            d(b_\eta Y\phi)
                =b_{\eta,-}\,d(Y\phi)+(Y\phi)_{\rm POST}\,db_\eta
\]
is exact for the finite-variation source-age factor. Expanding
d(Y phi) retains Y_PRE dphi, phi_PRE dY and d[Y,phi].
Consequently the additional source uses the simultaneous POSTvalue
of BOTH Y and phi, whereas every physical bracket term has the
predictable PREweight b_eta.

With the fixed test vanishing near the two physical time endpoints,
expectation gives exactly MSC3. No source jump is removed from the
full physical bracket; only the newly born cohort is correctly absent
from its own instantaneous PREweight.

The physical smooth test has no continuous martingale part. A
possible continuous martingale part of the original relaxed profile
therefore contributes zero covariance with this test. It remains
included in the positive full-bracket bound.

## AMS2. The two distinct source-age budgets are correct

LAF's normalized time-integral inequality gives
\[
 E\int Z_\eta |Y|^2dt
       \le\eta\Delta_2+\nu^{-1}E[N_T|Y_T|^2]=F_\eta.
\]
For the predictable bracket, the seed costs at most eta Delta_2.
The cohort born at a true source stop s contributes only for t>s,
and its exponential weight is at most 1/nu. Conditional square-
integrable martingale isometry at that POSThistory gives
\[
 E([Y]_T-[Y]_s\mid\mathcal F_s)
       =E(|Y_T-Y_s|^2\mid\mathcal F_s)
       \le E(|Y_T|^2\mid\mathcal F_s).
\]
Summing first over genuine stops and only then using the tower
property produces the retained correlation E[N_T|Y_T|^2].
Thus MSC5 has no missing inverse-age factor or simultaneous-jump term.

The smooth test's full-row jump-square density is uniformly bounded.
Its bracket budget is therefore at most C_phi eta T, because
E b_eta(t)=eta. A marked non-even source does not change this
calculation: the compensated physical row remains the full even row.

## AMS3. Integrability and the final rate

The physical drift contribution is at most
\[
       \|G\phi\|_\infty\,\eta\sqrt{T F_\eta}.
\]
Weighted Cauchy--Schwarz for jump covariations, followed by expectation,
bounds the bracket contribution by
\[
                        \sqrt{C_\phi\eta T F_\eta}.
\]
Their sum has the claimed C_(phi,T) sqrt(eta F_eta) bound for eta<=1.

The localizations can be removed with the stated assumptions.
The source squares are integrable by the count/error correlation,
and the death square by the first budget. The finite-variation
drift and covariance contributions are integrable by the bounds
above. Moreover,
\[
 \sup_t b_\eta(t)|Y_t\phi_t|
     \le\|\phi\|_\infty(\eta+N_T/\nu)\sup_t|Y_t|
\]
has finite expectation by the Poisson second moment and Doob's
L2 estimate. This supplies the required class-D control without
assuming count/profile independence or a fourth error moment.

Nonzero physical time faces have the exact stated b_eta Y phi
values. The displayed second moment of b_eta(T) follows from
the compensated constant-rate source count and includes its seed.

## AMS4. Scope retained

The result pays the SIGNED arrival-minus-death work. It neither
bounds the positive arrival alone by the smaller rate nor deletes
the actual death. The original profile is used at its true physical
velocity. It has not been replaced by a threshold/intermediate
receiving value.

The constant involves the actual generator and jump-square bounds
of the fixed smooth physical test. An eta-dependent MC pullback
does not inherit those bounds automatically. This is complementary
to BDC's fixed additive-backward-test cancellation; it does not
identify either identity with the nonlinear copied-information
current.

The bounded-forcing correction uses the total masses of BOTH source
signs and is correctly retained. No additional target conclusion
is asserted in the audited note.

