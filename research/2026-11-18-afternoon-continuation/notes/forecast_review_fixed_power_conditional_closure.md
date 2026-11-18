# Review of FPC30: the fixed-power conditional native closure

**18 November 2026. Reviewer: /root/forecast_energy.**

## Frozen source and verdict

Reviewed FPC30 v1, root_fixed_power_conditional_native_closure.md, blob 59ab65b8053452e6887e471fbdaec349f38619a3. Read BGS30 v2 in full at 3731817f0b410dea1d7c3945bef981f0535c2523, and checked the reduction against the exact EXF, TPG v2, CRF, COV, and REF formulas already derived or independently reviewed in this branch. REF30 v2, 379379cf0fa5064782958c4bd77341b3e287677f, changes source status and the superseded low-order warning, not its estimate.

**NO_GAP_FOUND in the stated CONDITIONAL reduction.** The conclusion remains conditional on NC, equation (26), with the genuine same-law regularization convention stated there. This review does not prove NC. RSD's separate kernel theorem and the inherited CPB/AHB reduction remain cited mathematical inputs; their proofs are not replaced by the parameter arithmetic below.

## 1. Structural order and tail compatibility

The order of choices is consistent. A finite structural Student exponent \(M\) satisfies the RSD requirements, including a second noise moment. A fixed integer \(m>2+M/\sigma\) then makes the exact whole-loss inverse exponent \(1/(m-2)\) integrable against every original stable mark. CRF applies to the whole loss with taper exponent \(\ell=m-1\), even though its expanded coefficients include a first-order negative-height hinge.

Choosing \(p>0\) after \(m\) makes
\(\gamma=\Gamma_*pm^2<1/2\). Both \(p\) and the REF exponent
\(\vartheta=p/[m(1-p)+p]\) remain strictly positive and fixed in the alpha limit. There is no competing Student moment of order \(1/p\) after RSD/REF. The small Gaussian covariance and the large coarse horizon are therefore fixed structural objects.

The notation in the frozen EXF estimate is consistent with NC: after choosing the Gaussian amplitude, the physical frozen current retains \(2\theta_m r^{2/\sigma-1}{\cal V}\); the actual covariance derivative consumes one \(\theta_m\) copy. This leaves the one positive copy used in FPC's final integration.

## 2. Actual barrier, source, and stopping selection

The free-flight barrier has zero material derivative, and its full original-row stable generator is bounded by the displayed \(\alpha^P(1+t)^\sigma\) quantity. The deterministic subtraction therefore produces a genuine source-free supermartingale height with an increasing clock at least as large as the original CPB clock. Its martingale includes the real barrier jumps.

At fixed alpha and fixed strip, \(j\) is taken first. Then
\[
 E_{\alpha,j}(T_*)/g
 =o_j(1)+O(\alpha/A+\alpha^{P-1}/A)\to0.
\]
The same \(j\)-first order also makes the barrier dominate the global cutoff bound at every true distant box receiver. No projected overshoot or survivor-only row is introduced.

Before the declared own stop, the raw own height is below \(1/4\), hence equals the fold at every sender. A nonzero-loss killing receiver is opposite and has a fixed positive original fold remainder. The deterministic all-receiver lower bound tends to zero in unscaled height, so BGS absorbs its exact removal, including the signed inverse contribution, in a fixed fraction of that same fold reserve. This absorption is uniform in the unbounded root decision; multiplying by the positive age weight does not amplify a leftover error.

For zero-loss gray and box deaths, BGS retains the killed marks in the FULL inverse current using its positive killing margin. It does not appeal to evenness after a survivor restriction. Initial nonzero exclusions are part of the original initial selection, not an invented time-zero fold reserve.

## 3. Fixed-order latent and noise moments

Only finitely many overshoot orders, through \(m+\ell\), are needed. Since these orders are fixed, their constants may depend on the fixed coarse strip. Taking alpha sufficiently small makes their polynomial-tail restrictions valid. The barrier only reduces the random negative tail; its deterministic source subtraction is controlled by the preceding ratio.

Thus the REF moment
\[
 {\cal W}_m(t)\le C
\]
is uniform in the actual stopped populations. This is a fixed-order binomial estimate, not exponential integrability.

The normalized independent noise has a Gaussian tail plus a centered Poisson second-moment bound \(C\zeta\). Markov's inequality therefore gives the full flag probability in (19). Because the flag belongs to the independent observation noise, its height moment is exactly the flag probability times the latent moment. No posterior independence or small-mass-to-moment inference is used.

## 4. Rare clocks and the complete fine face

With \(A=\sqrt{\log(1/\alpha)}\), all constants chosen before alpha, and
\[
 r_f=e^{-\sigma KA},\qquad R_A=e^{DA},\qquad\zeta=e^{-BA},
\]
the RSD/REF current error has weighted integral bounded by
\(C\zeta^\vartheta r_f^{-\gamma}\). The factor \(1/\gamma\) from integration is harmless because gamma is fixed. The displayed strict choice of \(B\) pays this error.

At one output, two good normalized-noise inputs differ in velocity by at most \(Cr_f^{1/\sigma}R_A\) and in position by at most \(Cr_f^{1+1/\sigma}R_A\) after inverse free flight. The same-time kinetic gauge is therefore bounded by \(Ce^{-(K-D)A}\). The fixed covariance constants enter only the harmless \(\log C/A\) correction.

Since \(\alpha A\to0\), expanding the sharp modulus gives the stated first-order deficit. The live own-height condition gives the opposing lower contrast \(1-2(g+E_{\alpha,j})\). The strict finite margin \(K-D>4\), enlarged if the inherited gauge convention requires it, excludes both colors in the good subpopulation. This is a same-time statement about actual live inputs.

The good risk is EXACTLY zero because TPG has a pure-color endpoint even with negative heights. REF then bounds the actual full risk by the rare-noise flag to power \(\vartheta\). The double-exponential Gaussian tail and the \((B+2D)\vartheta\) seed exponent both beat the same fine weight. No broadened observation is used.

## 5. Coarse initialization and limits

The coarse estimate is applied at physical time zero, on the compact original initial populations. The fixed covariance admits COV's bounded-likelihood output core. The barrier is \(O(\alpha^P)\) there. The initial taper lower bound accounts for its small shift, the initial positive own-height first moment, zero-loss initial gray exclusions, and the actual \(O(\alpha)\) nonzero opposite exclusions.

The inequality
\[
 {\cal L}_b(h)\ge(1-h)_+^\ell b^m
\]
and the exact three-slot raw variational formula then give the positive coarse supply, uniformly over the fixed horizon band. There is no evolved-density flattening assertion and no dependence of the selected original law on the horizon.

All fine scales, kernel constants, and unbounded decision truncations are fixed when the classical \(j\)-limit is taken. FPC explicitly leaves any common limiting-current control to NC rather than subtracting two separately infinite quantities.

## 6. Conditional implication

The weight derivative has the correct sign:
\[
 d(r^{-\gamma}E)=r^{-\gamma}dE+
                      \gamma r^{-\gamma-1}E\,dt.
\]
NC supplies the original native block plus this weight derivative minus two copy coefficients. The actual covariance consumes one of those coefficients. The remaining positive Fisher term may be retained or dropped after the common regularized integration.

The rare seed error vanishes, the weighted fine face vanishes, and the weighted initial coarse face is bounded below. Thus (27) is a genuine contradiction under NC and the stated inherited inputs.

The exact unresolved obligation is therefore the integrated actual-law native inequality (26), including the full correlated height/observation term, actual stopped receivers, and common horizon law. Nonnegativity of the separate CRF or BGS reserves is insufficient to establish it. This audit does not turn that inequality into a theorem.
