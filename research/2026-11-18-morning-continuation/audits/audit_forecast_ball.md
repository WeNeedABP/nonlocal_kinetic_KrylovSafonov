# Independent audit of the forecast-ball lower bound

18 November 2026. Written mathematical review by `/root/audit_geometry`.

```text
CANDIDATE_VERSION: SFB29 v1, f59f3ef98ad76cebb2c74072f73eb5d89923dd6e
REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate reviewer, frozen source, independent calculation
VERDICT: NO_GAP_FOUND
```

**SCOPE_CHECKED_AND_NOT_CHECKED.** I checked (1) for an existing conservative semimartingale with the stated global characteristics, the endpoint ground on its fixed velocity compact, and the conditional application to two genuine birth populations and one spatial decoder. The initial law may contain arbitrary history. The birth mass and a common positive observation age are inputs. Establishing an unrestricted kinetic law for the PDE, a decoder-noise upper bound and the Euclidean Hölder estimate are outside this result. This review used the [complete candidate](../notes/geometry_subcritical_forecast_ball_lower_bound.md) and the [exact target](../../../docs/research/TARGET.md).

**ISSUES.** No material gap found in the specified scope. In a sequence of native laws, the source masses, compacts, age interval and ground lower bound must be uniform before passing to the limit. The path compact is allowed to exceed the unit PDE cylinder.

## Barrier sign and every receiving mark

Write \(D=d+\sigma\), \(b=|z|\) and \(P=\langle z\rangle^{-D}\). The first two derivatives of the logarithmic cutoff have bounds \(C_j\langle z\rangle^{-j}\) uniformly for \(0<k\le1\) and \(M\ge4\). For \(|w|<b/2\), the paired Taylor integral is bounded below by
\(-C\Lambda b^{-D-2}\int_0^{b/2}u^{1-\sigma}\,du\).
For \(|w|\ge b/2\), evenness at the **same source** converts the pair to a single receiving difference. The full subtraction costs at most \(C\Lambda b^{-D-\sigma}\). For \(z+w\in B_1\) the kernel is at least \(\lambda(b+1)^{-D}\) and \(\phi(z+w)=P(z+w)\). All other receiving terms are nonnegative. This gives \(L_q\phi\ge c_1P\) for \(b\ge M\), including points beyond the support, with \(M,c_1\) independent of \(k\). On the whole space the bounded Hessian and bounded test give \(L_q\phi\ge-C_0\).

On \(b\le M\) the dilation term for \(\beta_0=D-e_0\) equals \([D/(1+b^2)-e_0]P\). The prescribed upper bound on \(e_0\) leaves a fixed lower bound \(b_M>0\). Choose \(A\) using \(b_M,C_0\). On \(b>M\) the same term is at least \(-(e_0+k\|\eta'\|_\infty)P\). Choosing \(e_0,k\) sufficiently small after \(A\) therefore proves (2) with \(0<e_0<\sigma\). The support radius may be large and stays fixed at every subsequent scale.

For \(h=T-t\), integration by parts gives \(dY=h\,dV\). If \(R^\sigma=Ah^{1+\sigma}/(1+\sigma)\), then \(-R'/R=Ah^\sigma/(\sigma R^\sigma)\). The drift of \(R^{-\beta_0}\phi(Y/R)\) is consequently \(h^\sigma R^{-\beta_0-\sigma}\) times the left side of (2), with the row evaluated at marks \((R/h)w\). Rescaling symmetric truncation adds only an integral of an odd function over a finite annulus, which vanishes. On a closed time interval before \(T\), the stopped test is uniformly bounded, so conditional dominated convergence removes localization. The sign gives the lower conditional expectation in (4) with \(\rho=2^{-(1+1/\sigma)}\).

## MOST_FRAGILE_STEP_RECONSTRUCTED

At a stopping time, split the physical marks at \(L/4\). Over a further duration \(u\), the large-mark count has conditional mean at most \(CuL^{-\sigma}\). For the compensated smaller marks, the conditional second moment is at most \(CuL^{2-\sigma}\). The symmetric truncation drift vanishes at this cutoff. Doob's inequality now gives (5) for every \(0<\sigma<2\), without taking a first moment of the full tail.

I checked the entrance claim a second way using only jumps of the original process. From \(|Z_0|\le K\), use (5) to make the probability of departing \(B_{K+K_1}\) during the whole interval at most \(1/8\). In its last length \(l\), count the first jump with \(|w|\ge b/8\) and \(Z_-+w\in B_{b/4}\) before previous departure. For a live starting position the set of admissible marks has volume at least \(|B_{b/4}|-|B_{b/8}|>0\), and \(|w|\le K+K_1+b/4\) there. Its rate is at least a fixed \(j_*>0\) and at most \(C(b/8)^{-\sigma}\). Choose \(l>0\) so the chance of a previous count is at most \(1/8\) and (5) bounds post-jump travel beyond \(b/2\) in duration \(l\) by \(1/4\). The predictable live probability is at least \(3/4\), so stopped compensation gives first-count probability at least \(3lj_*/4\). Conditional on that receiving history at least \(3/4\) of the continuations end in \(B_b\). This verifies the floor in the candidate's thinning argument while preserving the complete process.

On one stage, freeze the normalization at \(R(s)\) for the entrance estimate. Its operational duration is \((1-2^{-(1+\sigma)})/A\). From every point of the support \(|Y_s|/R(s)\le S\), the entrance argument into a fixed ball where \(\phi(\cdot/\rho)\) is bounded below gives the same \(m>0\). Write \(f=\phi(Y_s/R(s))\), \(a=\rho^{\beta_0}\) and \(b'=\rho^{D-e_0/2}<a\). Removing the velocity-excursion event's complement costs at most \(\delta=CL^{-\sigma}\) from the expectation. On the support we therefore retain at least \(\max(af,m)-\delta\). If \(b'f\le m/2\), take \(\delta\le m/2\). Otherwise \((a-b')f>(a-b')m/(2b')\), which pays the subtraction for sufficiently large fixed \(L\). Outside the support the right side of (7) is zero. This reconstructs the multiplicative step despite arbitrarily small positive values of the compact test.

In the preparatory interval the frozen operational duration is \((2^{1+\sigma}-1)/A\). The conditional entrance floor on the bounded initial forecasts pays a fixed preliminary velocity trim. Iterating (7) by conditional expectation gives weighted mass at least \(m_2\rho^{\beta N}\), \(\beta=D-e_0/2\). The sum of all stage excursions is bounded by \(L(b_0/2)^{1/\sigma}/(1-2^{-1/\sigma})\). On the final interval (5) gives probability at least \(3/4\) after every retained history. The identity \(Y_T-Y_{s_N}=\int_{s_N}^T(V_u-V_{s_N})\,du\) then gives the stated \(L_2h_N^{1+1/\sigma}\) error. For \(h_0=T/2\), minimality of \(N\) with \(C_fh_0^{1+1/\sigma}\rho^N\le r\) implies \(\rho^N>\rho r/(C_fh_0^{1+1/\sigma})\) for all sufficiently small \(r\), uniformly in \(T\). On the terminal event the spatial error is at most \(r/2\) and the entire velocity path obeys a bound independent of \(N,r\). This proves (1) with \(\varepsilon=e_0/2\).

## Common blurred component and limit order

Condition on each retained actual birth history, multiply by the ground minimum on the fixed velocity ball, and integrate over its birth mass. For either color this yields \(\mu_{i,t}(B_r(y))\ge c r^\beta\). A density \(k_\ell=\ell^{-d}k(\cdot/\ell)\) with \(k\ge k_*>0\) on \(B_{1/2}\) thus gives both output densities a common lower component \(c'\ell^{\beta-d}1_K(y)\,dy\) on any fixed positive-volume compact \(K\). The exponent is \(\sigma-\varepsilon\).

For the two blurred densities \(a,b\), the single-decoder loss \(a\theta^2+b(1-\theta)^2\) is at least \(ab/(a+b)\ge\min(a,b)/2\), using zero when both vanish. With the same decoder at the original and noisy outputs, \(E_\ell\le2E_0+2D_\ell\), so \(D_\ell\ge c''\ell^{\sigma-\varepsilon}-E_0\). Physical-time integration multiplies the common lower mass by the fixed strip length. In the native criterion, first let \(E_0\) tend to zero at fixed \(\ell\) with uniform constants, then compare with an upper rate as \(\ell\downarrow0\). Such an upper estimate for the same noise and actual population remains open. The resulting lower component belongs to the blurred pair.

## SOURCE_AND_HYPOTHESIS_CHECKS

I verified the candidate blob and the target source. In the baseline commit `80892999d77bab892ae27066df7dc2370a22041e`, IFC v1 (`5adba58800b2772c59c101b9b80e2585390e0561`) and its audit (`16419b906d46597c472a4c94db5d26783bde9312`) give the predecessor compact-path exponent \(d+\sigma+\delta\). Its provenance comparison (`03e158c65780155067cb2cf3134a3c040d012fa7`) gives the \(\ell^\sigma\) floor for heavy-tailed noise acting on fixed compact mass. I also read NCM (`31486bd63d25acf9b11c776f089dc4fd977e7c5e`) and its review (`37cac23f28b8ba6cf4bdfab7253fbc81f15907bd`) to check the per-color birth premise and the full original descendants in the stated application. The positive gain in (1) was checked from the frozen argument itself. This is a written review, with no formal proof certification.
