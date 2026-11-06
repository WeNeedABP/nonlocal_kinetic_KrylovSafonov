# Independent audit of projected occupation coefficient discontinuity

Date: 2026-10-27. Reviewer: /root/viscosity_approximation.
Reviewed source: projected_occupation_coefficient_discontinuity_20261027a.md,
frozen Git blob 9d38b368a022afdbb60f60ebd46220b0a90b94b2.
The exact saved VRS source, blob 88f7f8ba2e73634805bc5db12243e4e862e49b84,
was retrieved and read for its invariant-gate and nested-limit interfaces.
Verdict: NO_GAP_FOUND in VPO's stated extension, conditional on the
previously audited microscopic uniqueness/core facts imported from VRS.
No same-kernel overlap counterexample or target counterexample is asserted.

## VOA1. The kinetic two-scale passage

For forward drift \(X'=V\), the coordinate \(Y=X-tV\) has no continuous
transport term and a jump \(w\) acts by \((Y,V)\mapsto(Y-tw,V+w)\).
Thus the Fourier jump frequency is exactly \(\zeta-t\xi\).
Evenness eliminates the sine term, and the generator of each fixed
Fourier test is uniformly bounded on a fixed time strip.

For \(0<r<\min(1,\sigma)\), the compensated small-jump maximal estimate
and the finite large-jump \(r\)-moment give the asserted uniform
supremum moment. This uses no first moment of \(V\).
It controls the tails of \(Y\) and \(X\) as well. Tightness and
equicontinuity of the fixed Fourier moments yield uniform weak
convergence of one-time phase laws along a subsequence.

For the lifted fast phase \(nV\bmod2\pi\), divide the evolution identity
for the time-tested Fourier mode by \(n^\sigma\). The newest stable
and finite-shell symbols converge to the exact microscopic symbols.
Every fixed old shell and the coarse gate has a bounded rate while
this limit is taken, hence vanishes even on the high-frequency test.
The conditional stationarity identities identify the fast conditional
law with the corresponding unique invariant probability from VRS.
The product disintegration with the slow spacetime marginal is
therefore justified.

In the slow equation the newest-shell contribution is
\(O(n^{\sigma-2})\) and disappears. The lifted product limit averages
the coarse gate and retains the original initial distribution.

A direct uniqueness reconstruction is available without an unbounded
transport test: in characteristic coordinates the baseline generator
is diagonal in \((\xi,\zeta)\), with multiplier
\(-a c_\sigma|\zeta-t\xi|^\sigma\). Multiplying each Fourier evolution
identity by its scalar integrating factor gives the Fourier transform
of the mild measure equation. Fourier inversion identifies that
equation. The remaining finite jump operator has bounded total-variation
norm, so Gronwall proves uniqueness. This supplies precisely the
bounded-perturbation passage used in VPO3.

## VOA2. A fixed projected observable detects the limit

For the additive limiting law,

\[
 X_t=tV_0+\int_0^t(t-s)\,dL_s.
\]

Independence and the even initial density give the displayed real
characteristic expectation. Since \(|V_0|\leq1\),
\(\widehat\rho(t)\geq\cos1>0\) for \(0\leq t\leq1\).
The coarse-shell symbol is strictly positive at every positive
frequency, and its time integral is positive at \(t=1/2\).
The mean-value bound in VPO4 is therefore a positive lower bound
independent of the microscopic perturbation size.

The nested frequency limits are taken one at a time, with earlier
frequencies fixed. Finite choices can approximate both limiting
occupation tests simultaneously. No simultaneous independence of all
microscopic phases is assumed.

## VOA3. Exact cutoff, localization, and scope

After fixing the finite list, the common replacement of the very
small-jump coefficient by \(\lambda\) changes neither the nonnegative
kernel difference nor its multiplier sup norm. Coupling the removed
additive small-jump noise gives the \(O(\delta^{2-\sigma})\) squared
maximal error. Its integrated-position error is bounded by the velocity
error times the fixed horizon. This proves strong convergence of the
additive kinetic semigroups on \(C_0\); the fixed finite-operator
perturbation series transfers convergence to the actual laws.

Uniform moments permit bounded cosine tests and one fixed large killed
domain. The resulting fixed positive occupation discrepancy is
independent of the small multiplier difference. It concerns TWO
different kernels with the same initial velocity density.

The final bounded transport-distance consequence follows from
\(|\cos x-\cos y|\leq2\min(1,|x-y|)\) for every same-time coupling.
It does not imply small common mass for two initial positions evolving
under ONE kernel. Thus it excludes the proposed uniform cross-kernel
continuation modulus, while leaving CSO's same-kernel overlap question
and the original Holder target open.

