# Independent audit of additive-inner phase compactness

Date: 2026-11-04. Auditor: /root/core_response.
Source: `regularization_additive_inner_phase_compactness.md`,
Git blob `2d72acc538d218f142cfab5edcd422703982bc2b`.
Disposition: **NO_GAP_FOUND within the stated actual additive-inner model.**

The source was read in full. TJK and TSCM had already been independently
read in full for the FDR audit. This receipt focuses on the new driver,
initial-enlargement, source-disintegration, and actual-law interfaces.

## 1. The fixed compensator is strong enough

The assumption on the inner marked point measure is relative to the
full retained filtration. That is essential. A merely correct
unconditional marginal law for the inner path would not suffice.

Thinning actual outer points into the deterministic lower measure is
legitimate because that measure is dominated by the predictable outer
row. Completing the remainder to the deterministic upper-minus-lower
measure can be done using an independent auxiliary Poisson measure
and predictable thinning. The original process and its accepted points
are unchanged. Independent auxiliary marking preserves the original
compensators in the enlarged construction filtration.

The completed joint marked measure, with labels for inner, baseline,
and outer remainder, has a deterministic compensator and has no common
jump points between its labeled components. The Poisson
characterization on finite mark regions gives a joint Poisson measure
relative to the retained filtration. Exhausting the sigma-finite inner
mark measure gives the claimed independent Poisson driving components.
This does not imply independence of the accepted outer process and
the inner driver; the acceptance rule still sees the old history.

## 2. Initial enlargement by the complete inner path

At a deterministic time \(s\), the joint future increments of all
three completed drivers are independent of the retained
\(\mathcal F_s\), with the product Poisson law. In particular, the
future outer baseline/potential increments are independent jointly
of \(\mathcal F_s\) and of the future inner increments. The inner past
is already in \(\mathcal F_s\). Thus adjoining the complete inner
path at time zero preserves the outer baseline/potential future
increment laws relative to the enlarged filtration.

This joint independence argument is the required justification;
independence of the two marginal paths alone would not establish an
initial-enlargement statement for an arbitrary extra filtration.

The actual accepted outer measure remains adapted and lies pathwise
between the baseline and potential measures. Taking their dual
predictable projections in the initially enlarged filtration therefore
bounds its new compensator between the same two deterministic
measures. The new compensator need not equal the original predictable
row, and the audit does not infer its evenness. Neither property is
required for the conditional marked-hazard calculation.

The right-continuous extension and the standard stopping-time argument
for the preserved Poisson drivers justify conditioning at an actual
outer birth. The lower clock bound gives the survival upper bound;
the upper mark measure gives the marked intensity bound. Both hold
after the full inner path is frozen.

## 3. Endpoint determinant after freezing the inner path

On two consecutive outer jumps after a source birth, the additive
inner contribution is
\[
\left(\int_0^\ell(W_{\tau+a}-W_\tau)\,da,\,
      W_{\tau+\ell}-W_\tau\right).
\]
For a fixed total lag \(\ell=s+r+u\), this depends on neither selected
outer mark nor its individual jump time. The remaining affine map is
\[
(w_1,w_2)\longmapsto
((r+u)w_1+uw_2,\ w_1+w_2),
\]
whose absolute determinant is \(r^d\).
The TJK dyadic-middle-gap upper kernel is therefore merely translated
by the frozen inner increment. No derivative or regularity of the
outer acceptance feedback is used.

This argument would fail for an arbitrary state-dependent inner
component: freezing its whole path could change the outer clock law,
and the resulting endpoint correction could depend on the selected
outer marks. AIC's fixed full-filtration compensator supplies exactly
the missing structure.

## 4. Correct source Campbell and convolution order

The future inner shift makes the source test anticipative in the
original filtration. AIC correctly applies Campbell only after the
initial enlargement, where the full inner path is known. It first
replaces the enlarged-filtration actual source compensator by the
deterministic upper measure. The source jump's velocity translation
is bounded before unconditioning, just as in TJK.

After this deterministic bound, the remaining random source phase
at a deterministic time \(a\) is measurable in the original
\(\mathcal F_a\). The inner increment after \(a\) is independent of
\(\mathcal F_a\), with the fixed lag-dependent law
\(P_\ell^{\rm in}\). Consequently averaging the translated kernel
gives the convolution of the actual unconditional source law with
that fixed probability measure.

This is the load-bearing cancellation of the conditioning issue.
One cannot retain a future-inner-dependent source rate in that
factorization. AIC removes it first, so the factorization is valid.

BMK is applied to the full original actual process before any
conditioning on its inner path. Its bounded jump size and total
second-moment bounds give the required fourth-moment normalization.
The resulting sheared Gaussian source copy has the TJK \(L^p\) bound.
Convolution by \(P_\ell^{\rm in}\) is an \(L^p\) contraction at each
fixed lag, hence also for the spacetime norm. No conditional-on-inner
BMK assertion is used.

## 5. Actual small-gap mass and the forward equation

The dyadic \(L^p\) upper bound is unchanged by the convolution. The
separate \(L^1\) small-gap estimate remains an actual clock estimate:
upper outer hazard, lower following-flight hazard, and expected source
count. Interpolation therefore gives the same summable \(L^q\) series.

The retained population is the adapted monotone event of at least
three actual outer jumps. Its forward balance has the third-outer
birth measure of mass at most one and a chord current containing both
inner and outer increments. Symmetric compensation is used in the
original filtration, where the rows are even. The finite total
second moment justifies the segment identity and bounds the matrix
current even with infinitely many inner jumps.

Thus TSCM's measure-source averaging step applies. The first-three
outer-flight loss is \(O(\epsilon^2)\), and the actual projected
spacetime occupations are strongly precompact as claimed.

## 6. Fixed-ratio completion and its limitation

Completing the old inner component to its deterministic upper stable
measure, while retaining the original outer points and full old
history, realizes the stipulated additive-inner model. The completed
inner driver and completed outer drivers have the required joint
deterministic compensators. Their accepted outer row need not be
a function of the completed phase, which the theorem permits.

For a fixed ratio \(c>0\), all density/rate constants are fixed and
the added compensated martingale has quadratic variation bounded by
\(C c^{2-\sigma}\). The stated maximal path-error estimate follows
from the martingale isometry and Doob. Allowing \(c\downarrow0\)
would degenerate the finite outer-class constants; no uniform claim
is made.

Finally, path closeness does not carry a changing rough decoder from
the old position to the completed position. The audit confirms the
occupation and compactness theorem for the actual completed law.
It supplies no native decoder-fidelity transfer and therefore does
not resolve the original infinite-feedback target.
