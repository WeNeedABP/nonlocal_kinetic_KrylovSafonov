# Independent audit of the source-weighted coefficient energy

Date: 2026-11-18 UTC. Auditor: /root/native_current.
Target: **SCE31 v1**, root_source_weighted_coefficient_energy.md,
frozen blob d79e7a08f0a453dcaf0d99c7ff1513bb1598351b.
Verdict: **NO_GAP_FOUND in SCE10--15 and the stated scope/tradeoff.**
This is an auxiliary estimate; it does not prove NCC19.

Read the whole target and reconstructed its load-bearing arguments
against the fully read NCC31, TKH29 v2, PBS29 v1, CPB v2 and CFR31.
The source-sensitive centering estimate is genuinely stronger in its
information content than a bare contrast-amplitude bound, although
it need not be numerically smaller in every experiment.

## Centering and full receiver scope

The exact identity
\(W=(1-u)Q_1-uQ_0\) follows by centering the same actual \(q(z,w)\)
by a scalar common to both colors. Neither the observer subtraction
nor that scalar survives the coefficient difference. For each fixed
mark the positive source numerators \(R_i,S_i\) refer to the original
weighted measures \(h\mu_i\).

Weighted Cauchy with weights \(P_0,P_1\) gives

\[
 { [uR_0+(1-u)R_1]^2\over P}
 \le {u^2R_0^2\over P_0}
                  +{(1-u)^2R_1^2\over P_1}
 \le\beta_0 S_0+\beta_1S_1 .
\]

The arbitrary-mark inequality
\(|W'-W|^2/(P+P')\le |W|^2/P+|W'|^2/P'\)
is the same weighted Cauchy inequality. Translating the output
integral, not the physical source measure, gives the full large-mark
payment. No spatial tail ratio or exchange symmetry of the physical
kernel is being used.

## Small-mark derivative and the unchanged Brier test

The derivative of the centered coefficient numerator is bounded by
\(L\eta R_i\) because only the smooth observation is differentiated.
The ratio formula gives
\(|\dot u|\le2L\eta u(1-u)\). Differentiating the exact expression
for \(W\) yields

\[
 |\dot W|\le L\eta[uR_0+(1-u)R_1]
             +2L\eta u(1-u)(R_0+R_1)
 \le3L\eta[uR_0+(1-u)R_1].
\]

After weighted Cauchy, integration along the unit output segment uses
only the bounded translation comparison for \(P\). For each segment
parameter, translation in the full output integration returns exactly
\(\int\beta_i S_i\), which is
\(\int h\mu_i\,|q-a|^2 B_i\). Thus the source test really is the
native \(B_i=G*\beta_i\); it has not been replaced by a refitted
coefficient or an incoming physical prior.

Combining the two mark ranges gives SCE10, with
\(\min(1,r^{-2/\sigma}|w|^2)\), for all original stable marks.
Extended nonnegative interpretation and finite-annulus passage are valid.

## Selector payment and its actual loss

The elementary estimate
\(s^2/(1+s^2)\le |s|/2\) has the stated coefficient, so the CPB selector
gives SCE12 exactly. For \(r\le1\), its quotient by
\(r_0(w)=\min(1,|w|^2)\) is bounded by \(r^{-2/\sigma}\).
The fold relation
\(|\delta^2H|\le|\delta^2W|+R_w\) then proves SCE13 and comparison
with the actual same-test curvature reserve SCE14.

At the existing selector width,
\(k\epsilon(t)r^{2/\sigma}\) is of order
\(\theta\alpha r^{2/\sigma}\), so the resulting loss is indeed
nonuniform as alpha or the age tends to zero. It cannot be omitted.
The NSC31 amplitude calibration is consistent with this exact loss.

Replacing the selector's small-mark scale by the observation-scale
factor would change the actual law. The selector error would integrate
to \(C\epsilon/r\), and its exponential tangent would cost
\(Ck\epsilon/r\). SCE correctly preserves that adverse clock instead
of presenting the retuning as a proof.

The final qualification also matters: SCE controls the square-completion
penalty. The exact signed posterior covariance term can cancel even
when this upper bound is positive. Any future failure of this sufficient
source criterion would leave the exact signed current as a separate
possible route.

