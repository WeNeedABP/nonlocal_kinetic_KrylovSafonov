# Review of the spatial Krylov estimate at small contrast

18 November 2026. Independent written review by /root/audit_geometry.

~~~text
CANDIDATE_VERSION: SPK29 v1, f8a562a19145681079b7d8df9257dab9020c3e22
VERDICT: NO_GAP_FOUND
REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate review of frozen proof, primary source and Fourier calculation
~~~

**SCOPE_CHECKED_AND_NOT_CHECKED.** For an existing kinetic law with a predictable, source-wise increment-even row and sufficiently small relative contrast, (1) bounds its actual spatial spacetime occupation for any initial phase. In dimension one the density is structurally bounded in \(L^2\). A smaller geometry-dependent contrast gives positive unblurred overlap for two compact-start occupations on actual compact velocity paths. The argument uses the full original row, its true exit values and the given physical time. The [unrestricted Hölder target](../../../docs/research/TARGET.md) remains open. [Frozen candidate](../notes/geometry_small_contrast_actual_spatial_krylov.md)

## One-sided phase-barrier estimate

After scaling both \(x,v\) by \(\Lambda^{-1/\sigma}\), the actual row belongs to \([1-\epsilon,1]\). Hou–Zhang's lower density estimate and fixed derivative upper estimates contain the same profile for their homogeneous unit Lévy density \(|w|^{-d-\sigma}\). At time one they give \(p_1>0\), \(|\nabla p_1|+|\nabla^2p_1|\le C p_1\) and boundedness. Their process is \((\int_0^t L_l\,dl,L_t)\). Its kernel from \((x,v)\) is precisely the translate by \((x+hv,v)\) appearing in SPK29. These are properties of the unit reference only. [Hou and Zhang, Theorem 1.1, equations (1.13)–(1.14), and equation (1.9)](https://arxiv.org/html/2410.18614v2)

The joint homogeneous dimension for time scaling is \(Q=d(1+2/\sigma)\). A physical velocity jump changes the normalized terminal-kernel coordinates by \((-w,-w)/h^{1/\sigma}\). Integrating the relative first derivative gives a bounded local ratio of \(p_1\) at distances at most \(\sqrt2\). Taylor's formula and the relative Hessian estimate then control the negative second difference for \(|w|\le h^{1/\sigma}\). Positivity gives its global bound \(2P_s\). Since \(q-1\le0\), the adverse part of \((L_q-L_1)P_s\) is at most \(C\epsilon P_s\int\min(|w|^2 h^{-2/\sigma},1)d\nu=C\epsilon h^{-1}P_s\). The transport cancels against the backward reference equation. Thus the nonnegative test times its deterministic integrating factor is a localized supermartingale and (4) follows. An unrestricted first velocity moment is unnecessary. With \(T=s+h\) and \(s\ge a/2\), the initial kernel is bounded uniformly in both centers and all initial states. The chosen terminal translation captures the entire rectangle in (5) in a positive compact part of the reference profile. This proves the phase mass \(O(h^{Q-\zeta})\), \(\zeta=C_*\epsilon\).

## MOST_FRAGILE_STEP_RECONSTRUCTED

Use \(\widehat f(\xi,\eta)=\int e^{-i(x\cdot\xi+v\cdot\eta)}f(x,v)dx\,dv\). For each actual mark \(w\) and time \(s\), the killed coefficient measure \(A_{s,w}\) satisfies \(|A_{s,w}|\le\epsilon\mu_s^R\). This follows from the predictable bound before any restriction on how the coefficient depends on the history. The time-state representation is valid jointly \(ds\,d\nu\)-almost everywhere.

Write \(b_N=N^{-\sigma/(1+\sigma)},\ \ell=N^{-1},\ r_N=N^{-1/(1+\sigma)}\). Then \(\ell=b_N^{1+1/\sigma}\), \(r_N=b_N^{1/\sigma}\), and \(\ell^d r_N^d=b_N^Q\). At physical age slab \(b\le h\le2b\), smooth \(A_{s,w}\) by a fixed positive compact probability bump separately at \(\ell\) and \(r=\min(1,(Nb)^{-1})\). Its product multiplier is bounded away from zero simultaneously at all \((\xi,h\xi)\) in the enlarged shell since \(\ell|\xi|,rh|\xi|\) are bounded. This proves the absolute-value inversion (6) with one fixed smoothed \(F\) throughout that age slab. Using a different smoothed measure at each \(h\) would invalidate the next Plancherel step.

Covering the smoothing support costs at most \(C\max(1,(r/r_N)^d)\) natural rectangles. Dividing their mass by \(\ell^d r^d\) and using \(\|F\|_1\le\epsilon\) gives
\[
 \|F\|_2^2\le C\epsilon^2 b_N^{-\zeta}\max(1,b/b_N)^d.
\]
Its velocity support is contained in \(B_{R+C}\). For \(e=\xi/|\xi|\), set \(G(p)=\int_{e^\perp}\widetilde F(\xi,pe+v')\,dv'\), where the tilde denotes the Fourier transform in \(x\) only. Each transverse slice has \((d-1)\)-volume at most \(C(R+C)^{d-1}\). In \(d=1\) the transverse integral simply evaluates \(\widetilde F\). One-dimensional Plancherel and the substitution \(p'=h|\xi|\) give
\[
 \int_b^{2b}|\widehat F(\xi,h\xi)|^2dh
 \le \frac{2\pi}{|\xi|}\int|G(p)|^2dp
 \le \frac{C(1+R)^{d-1}}{N}\int|\widetilde F(\xi,v)|^2dv .
\]
Spatial Plancherel contributes only \((2\pi)^d\) on integrating the last expression in \(\xi\). This verifies (8) without a spurious shell-volume factor and without regularity, a common mark envelope, or factorization of the actual coefficients.

## Exact stopped response and dyadic gain

At output frequency \(\xi\), the backward spatial character for the unit reference is
\[
 e^{-i\xi\cdot(x+hv)}
 \exp[-b_{d,\sigma}|\xi|^\sigma h^{1+\sigma}/(1+\sigma)] .
\]
The original paired generator difference acting on it produces \((q_s(w)-1)[\cos(h\xi\cdot w)-1]\). Thus (9) has the correct sign, normalization and trace frequency \((\xi,h\xi)\). The full absolute mark weight on a shell and age slab is \(C(Nb)^\sigma\). Applying Minkowski in the physical mark, Cauchy–Schwarz in an interval of length \(b\), and the unit-Jacobian substitution \(s=t-h\) yields the displayed bound before (10). The dominant power at \(b=b_N\) is
\[
 b_N^{-\zeta/2} N^{\sigma-1/2} b_N^{\sigma+1/2}
       =N^{-(1-\sigma\zeta)/(2(1+\sigma))}.
\]
Shorter slabs form a geometric sum since \(\sigma+1/2>0\), and the reference exponential pays every polynomial on longer slabs. Low frequencies are controlled by the complete paired integrable mark weight. Taking \(\sigma\zeta\le1/2\) gives the stated uniform \(L^2\) bound on \(D_R\).

Apply the backward test until \(t\wedge\tau_R\) on \(\{s_0<\tau_R\}\). Its integral uses all physical marks at the live sender, including the exiting mark and its full phase overshoot. The terminal test contains the reference value from the actual exit when \(\tau_R\le t\). Subtracting that value to form the killed marginal gives the positive sink \(J_R\) with its single minus sign in (11). The argument also accounts for continuous exits. Graphs of \(\tau_R\) have zero \(ds\)-measure in the compensator. The baseline spatial kernel is a translated stable density at ages at least \(a/2\) and hence has a uniform \(L^2\) bound. Therefore the killed occupation is dominated as a positive measure by this baseline plus \(|D_R|\). This rules out a hidden absolute continuity assumption on the unknown law or its exit distribution.

## Removing the stop and comparing two laws

The discarded paths contribute at most \(C_H R^{-\sigma}\), by the original stopped-time maximal inequality after translation to \(V_0=0\). For \(|E|\le1\), balancing against \((1+R)^{(d-1)/2}|E|^{1/2}\) gives \(R=|E|^{-1/(2\sigma+d-1)}\) and power \(\sigma/(2\sigma+d-1)\). This gives the stated weak density exponent. In \(d=1\) test the uniformly \(L^2\)-dominated killed measures against nonnegative \(L^2\) tests and let \(R\to\infty\). This establishes strong \(L^2\) for the full occupation. Conditional Galilean transforms preserve spatial spacetime volume, so random initial states do not alter the uniform bounds.

For compact starts, a fixed compact at \(s_0\) retains a positive mass in both baseline terms, uniformly for all sufficiently large \(R\). Each baseline therefore has density at least \(c_0>0\) on the chosen spacetime cylinder. Its negative deviation from the corresponding killed occupation has mass at most \(C R^{-\sigma}+C_K\epsilon(1+R)^{(d-1)/2}\). Choosing \(R\) first and then \(\epsilon\) makes these deficits smaller than a quarter of the baseline cylinder floor for each color. Integrating the pointwise smaller killed density gives the claimed common mass. Weighting by the minimum ground on that fixed velocity compact preserves it. This conclusion is a genuine overlap of spatial **spacetime** occupations and has geometry-dependent contrast threshold.

**ISSUES.** No material gap found in this restricted theorem. For large contrast the rectangular estimate may be vacuous and the shell sum in (10) loses the needed gain. An unrestricted estimate for all fixed contrasts and full-phase occupation regularity remain outside the result.

**SOURCE_AND_HYPOTHESIS_CHECKS.** I checked the exact external theorem above and the internal SKR28 v2 use (d6d1362764f835a282ded962c6af64925e17fe31). PFG (d9c20641f954d9f09db3ab0d8a59f59c09aaf368) supplies the earlier projected reference formula. SDS (574ce9067a7d6892efd72e3b8fcb3f2365dd518d) assumes a fixed mark envelope and finite phase centers. This proof derives (8) for the actual coefficient measure and imports no such restriction. This is a written mathematical review.
