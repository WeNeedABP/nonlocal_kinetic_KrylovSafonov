# Audit of the finite-state extremal-profile diagnostics

Date: 2026-10-25. Scope: the two named Python scripts, the validation script and saved validation JSON, and small numerical cross-checks. This audit concerns only their finite-state model; it does not infer a continuum regularity theorem or its negation. The auditor modified only this audit. The parent investigator repaired input guards and generator-rate reporting during the audit; original slow-flow reports are preserved as `*_initial_reporting.json` and the same five parameter choices were rerun.

**Verdict.** The principal quadrature, drift, interval-projection, LP and amplitude-normalization formulas are algebraically consistent with the stated killed, finite-state generator. Their strongest unavoidable limitation is structural: zero exterior values impose strict killing, which already excludes every nonzero exact stationary/periodic profile and forces amplitude decay. The optimization does not certify a global optimum. Input/anchor guards and separation of Euler log rates from generator rates were repaired; small upward residual steps remain in saved policy histories, and the terminal candidate is not guaranteed to be the best encountered candidate.

## Algebra and signs

Write (h=2R/(n-1)), (D_su=u(v+sh)+u(v-sh)-2u(v)), with off-grid values zero, and (T=((n-1.5)h)^{-\sigma}/\sigma).

- **Radial integral.** For an increment-even coefficient, the full one-dimensional jump integral equals \(\int_0^\infty k(r)D_ru\,r^{-1-\sigma}\,dr\). Thus the shell weight \(w_s=\big(((s-.5)h)^{-\sigma}-((s+.5)h)^{-\sigma}\big)/\sigma\) has the correct factor: no extra (2) or (1/2). The tail matrix is \(-2I\), with weight (T), and the shells and tail have neither a gap nor an overlap.
- **Unresolved small radii.** Adding \((h/2)^{2-\sigma}/((2-\sigma)h^2)\) to (w_1) amounts to replacing (D_ru) by \((r/h)^2D_1u\) on (0<r<h/2). It exactly reproduces the quadratic second moment and is positive for (0<\sigma<2). It is a local approximation, with its coefficient tied to the first shell, not an exact integral for arbitrary profiles or radial coefficient variation.
- **Drift.** The code uses (b_x=-((1+\sigma)x/\sigma+v)), (b_v=-v/\sigma), and the neighbor in the sign of (b), with rate \(|b|/h\). This is the monotone approximation of \(-B\), not (+B). The policy time edge has rate (1/\Delta q) to (q-\Delta q), so it approximates \(-\partial_q\). Its zero-residual equation is \(-\partial_qu-Bu+L_ku=0\), or \(\partial_qu=-Bu+L_ku\). The flow uses this latter forward evolution. Periodicity is imposed only in (q); `nq=1` removes the time term.
- **Coefficient class.** Each row and radial shell has its own coefficient. This implements (k(q,x,v,r)=k(q,x,v,-r)\in[\lambda,\Lambda]). It does not enforce a single state-independent (k(r)), nor symmetry after exchanging the two jump endpoints. If the intended class requires either stronger restriction, these scripts optimize over an enlarged class.

For a fixed vector (u), let (d_{\ell i}=(D_\ell u)_i), (c=(\lambda+\Lambda)/2), and \(a=(\Lambda-\lambda)/2\). The possible generator values in row (i) are exactly

\[
[m_i-H_i,m_i+H_i],\qquad
m_i=(\mathrm{drift}\,u)_i+c\sum_\ell w_\ell d_{\ell i},\quad
H_i=a\sum_\ell w_\ell|d_{\ell i}|.
\]

The returned residual \(\max(m_i-H_i,-m_i-H_i,0)\) is the distance from this interval to zero. The choice \(k_{\ell i}=c+a\operatorname{sgn}(d_{\ell i})\operatorname{clip}(-m_i/H_i,-1,1)\) realizes the projection and stays in the coefficient interval. For (H_i=0), all variable contributions vanish; the denominator floor is harmless at ordinary scales, though it is not an exact treatment of subnormal arithmetic. This formula also covers \(\lambda=\Lambda\).

For fixed (k), the stacked LP inequalities are exactly \(Au-e\mathbf1\le0\) and \(-Au-e\mathbf1\le0\). With (e\ge0\), this minimizes \(\|Au\|_\infty\), with all rows—including anchor rows—constrained, \(|u_i|\le1\), and the two selected anchor values fixed. Rowwise reselection minimizes the residual for that (u). Alternation would therefore be nonincreasing in exact arithmetic; it is a nonconvex joint problem in ((k,u)), and neither this alternating scheme nor its stopping test proves global optimality or convergence of the vector or policy.

## CFL, amplitude and the unavoidable support obstruction

Every admissible matrix (A(k)) has nonnegative off-diagonal entries. Its diagonal magnitude is bounded by

\[
R_* =\max_i(r_{x,i}+r_{v,i})+2\Lambda\Big(\sum_s w_s+T\Big).
\]

For (0<\mathrm{cfl}\le1), the flow uses \(\Delta t\le\mathrm{cfl}/R_*\). Consequently \(I+\Delta t A(k)\) is entrywise nonnegative, and the explicit step obeys the sup-norm maximum principle for each selected policy. `interval` and `derivative` implement the same rowwise projection as the policy script.

The tail gives the uniform row-sum bound \(A(k)\mathbf1\le-\kappa\mathbf1\), where \(\kappa=2\lambda T>0\). At the imposed (+1) anchor, which is a global maximum under the box constraints, every drift and jump difference is nonpositive, and the tail contributes at most \(-\kappa\). The analogous negative anchor has generator value at least \(\kappa\). Hence **every feasible anchored profile has residual at least \(\kappa\)**, regardless of the optimization. In particular, a nonzero exact periodic or stationary profile on this finite killed grid is impossible. Other exterior jumps give an even stronger bound; the tail alone suffices.

The same row-sum inequality and nonnegative Euler matrix give, for every vector and admissible selected policy,

\[
\|u^{j+1}\|_\infty\le(1-\kappa\Delta t)\|u^j\|_\infty,
\qquad
\|u^j\|_\infty\le e^{-\kappa j\Delta t}\|u^0\|_\infty.
\]

Thus positive decay is forced by support truncation even before any kinetic mixing argument. For (n=13,R=3,\sigma=\lambda=1), the tail-only lower bound is (\kappa=0.3478260869565\). Positive residuals or decay on a fixed box cannot decide existence or behavior of a whole-space profile; an increasing-domain argument with error control would be needed.

Positive homogeneity gives (F(a u)=aF(u)) for (a>0). Dividing each Euler update by its positive sup amplitude and adding the logarithm of that amplitude is therefore algebraically equivalent to evolving the unnormalized vector, up to floating-point error. Normalized shape/oscillation records alone do not measure persistence of physical amplitude.

The reported temporal decay slopes are **Euler log-decay rates**. For a fixed normalized discrete eigenvector with generator eigenvalue \(-\gamma_E\), they equal \(-\log(1-\gamma_E\Delta t)/\Delta t\), rather than \(\gamma_E\). The original `eigen_sandwich_residual` used the recent log rate. The repaired script separately computes the instantaneous generator rate \(-\max_{|u_i|=1}\operatorname{sgn}(u_i)F_i(u)\), with a (10^{-12}) tolerance for maximizing nodes, and reports both `generator_eigen_sandwich_residual` and `greedy_eigen_residual`. The latter directly tests (F(u)+\gamma u\); the former tests whether some row coefficients realize \(-\gamma u\). This separation is correct. Neither a small residual nor a fitted rate proves an exact continuum eigenpair or an optimal decay rate.

## Actual checks and findings

- Independently integrated selected radial weights and directly indexed drift differences on (n=9,n_q=7), (\sigma\in\{0.4,1,1.7\}). Maximum discrepancy was (1.42\times10^{-14}\). Random-vector coefficient bounds and realized projection identities passed for \(\Lambda=1,10\), with error at most (4.27\times10^{-14}\). The corresponding Euler matrices were nonnegative and satisfied the tail contraction bound.
- Compared the vectorized slow flow with a separately assembled sparse controlled evolution without normalization: (n=9,R=3,\sigma=\lambda=1,\Lambda=3,T_{\rm run}=0.2\), 11 steps. Final normalized-shape error was (3.33\times10^{-16}\); accumulated log-amplitude error was (1.11\times10^{-16}\).
- Recomputed the final residuals of all 13 validation profiles without rewriting them: exact agreement with the saved JSON at the displayed floating-point values. Saved projection identity errors are at most (4.16\times10^{-13}\), with zero anchor/range violation and admissible coefficients. Final residuals range from 1.72148 to 3.17564; none is a near-zero residual certificate.
- **The validation is not independent at the discretization level:** it imports both `build` and `choose_policy` from the audited script. It checks internal consistency and final saved vectors, not the physical operator, quadrature convergence, previous LP feasibility/duality, solver tolerances, or slow-flow implementation. It has no assertion thresholds and could write an empty validation result if its glob matches no profiles.
- Saved policy histories have upward steps despite the exact-arithmetic descent property. The largest is (1.329596978\times10^{-6}\), from iteration 15 to 16 in `extremal_profile_q4_n25_p4_c10_20261025b.json`. No best-incumbent safeguard is used. This is small relative to the residuals, but precludes a claim of numerically enforced monotonicity or (10^{-8})-accurate optimization.
- In the original \(\lambda=\Lambda=1\) slow report, the final recent log rate is 3.0384767264; its Euler-equivalent generator rate is 2.9956214065. The difference 0.0428553199 is close to its original eigen-sandwich residual 0.0428163576. For the original \(\Lambda=50\) report, the difference is 0.0006288202 despite zero original sandwich residual. These historical values are in the preserved `*_initial_reporting.json` files, not the repaired reporting schema.
- **Repaired generator reporting verified:** recomputed the last records for all five rerun slow profiles using sparse matrices separately from their vectorized flow implementation. Differences in instantaneous rate, generator sandwich residual and greedy residual were at most (4.45\times10^{-15}\). The corrected \(\lambda=\Lambda=1\) instantaneous rate is 2.9956603689 and greedy residual 0.0002915145. For \(\Lambda=50\), they are 1.4788692687 and (1.57\times10^{-13}\), respectively.
- **Repaired guards:** input validation now checks the usual parameter ranges, and `build(nq=1,n=5,extent=3)` now raises `ValueError` for merged anchors. Before repair, this call silently retained only `{4: -1.0}`. Existing validated runs already had distinct anchors. Short slow-flow runs initially left just one sample in the final-quarter fit: horizons 0.2 and 1.0 produced `RankWarning` and a non-identifiable fitted decay rate. The final script retains at least two points; both short cases were rerun without warnings. This fit edge case did not affect the supplied horizon-20 runs.

## Limits of interpretation

No mesh/domain/time refinement error bound, interval arithmetic, continuum residual, interpolation regularity, or compactness of profiles/coefficient fields is supplied. Upwind drift and the periodic time grid add artificial diffusion; the subgrid quadrature uses a second-difference closure; fixed support removes all unknown exterior data. Anchors are nearest nodes, not automatically exactly \((x,v)=(\pm0.5,0)\), and constrain only one time slice. Large temporal range can reflect the loose box/anchor optimization and is not evidence of an accurate time-dependent solution. Policy iteration may stop at a nonglobal value; greedy minimal instantaneous motion need not maximize later amplitude or solve an optimal-control problem. Numerical decay fits over one finite time interval do not establish asymptotic rates. The scripts are useful finite-state diagnostics subject to these restrictions, not continuum existence, nonexistence, regularity, or counterexample certificates.

## SHA-256 of audited inputs

```text
d8ce1f6786c0ac843a62ebb179fa4fdefbffe6f766da0d5e77ad733f0113f7c8  extremal_profile_policy_probe_20261025b.py
cd15efe82816f328de33ac300101b2223c9e320c4e1d924292311444fdceb458  extremal_profile_slow_flow_20261025b.py
2f51a7fb6c183135526dabc409e588b067b2e60df51d7d3e107f9eaca262c1d2  extremal_profile_validate_20261025b.py
b5556071f423886d4fcf6870308283756d98721337b4a6ab4ac50ca233b1656e  extremal_profile_validation_20261025b.json
019e7588c9ead2437d0b2b8efccd402fd8959abb6cd75bad3495b4b7a2d85238  extremal_profile_validation_console_20261025b.txt
ff2426e515ffa49ce7e26e2818f32c5419853f38eb5508f5a61961c6d60afd5f  extremal_slow_n25_R3_c1_T20_20261025b_initial_reporting.json
ccae9d9ed03c36720dfbcccc84da8fd28f38597634f18373a1f7705dbaf7975d  extremal_slow_n25_R3_c50_T20_20261025b_initial_reporting.json
052af803f0224068f02e7538df08fed799a9d031cccca0becc4a7e560b100122  extremal_slow_n25_R3_c1_T20_20261025b.json
af0f2437a181a66bb6ba51bc458c0661484fae520a53542e552d9b2caf2286e1  extremal_slow_n25_R3_c50_T20_20261025b.json
ab5008242a50bd990067017fa87e20e2bd893e970adc596ac8069e12b7559f97  extremal_slow_n25_c10_T20_20261025b.json
820701067125c28dde019f2a2d7e4c43fbcbb0c78c24356eca9231a92af693ef  extremal_slow_n49_R3_c10_T20_20261025b.json
50da8320c5953087497e98f291e4ad2c89641734542d95e920214e0db2d6a6db  extremal_slow_n49_R6_c10_T20_20261025b.json
```
