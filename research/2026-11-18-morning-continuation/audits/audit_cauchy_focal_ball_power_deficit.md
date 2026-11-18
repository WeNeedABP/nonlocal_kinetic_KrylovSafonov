# Review of the thin Cauchy focal ball

18 November 2026. Independent written review by `/root/audit_geometry`.

```text
CANDIDATE_VERSION: FPH29 v1, a61c161df3d0b22348ac1b73eff9ec08163f7774
VERDICT: NO_GAP_FOUND
REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate review of the frozen source and independent derivation
```

**SCOPE_CHECKED_AND_NOT_CHECKED.** For each \(d\ge1\), \(\sigma=1\), \(0<\lambda<\Lambda\), prescribed \(T>0,y\), the same deterministic kernel gives a conservative weak kinetic law from every initial phase and an upper bound \(C_T r^{d+\delta}\) at that center. The proof is uniform in the initial phase and fixes the kernel before the radius. Its conclusion is an obstruction to a prescribed-ball lower bound. The [Euclidean Hölder target](../../../docs/research/TARGET.md) remains open. [Frozen candidate](../notes/geometry_cauchy_focal_ball_power_deficit.md)

## Symbol, sign and all-dimensional row

For the symmetric measure \(\nu(dw)=|w|^{-d-1}dw\), rotation invariance and scaling give the Fourier symbol \(-b_d|\xi|\), where \(b_d=\int(1-\cos w_1)\,d\nu>0\). The integral converges at zero by quadratic cancellation and at infinity by integrability of the Lévy tail. The Gaussian mixture for \(P=(1+|z|^2)^{-(d+1)/2}\) reduces its Fourier transform to a constant times \(I(a)=\int_0^\infty s^{-1/2}\exp(-s-a^2/(4s))\,ds\). For \(a>0\) differentiation and the substitution \(s=a^2/(4v)\) give \(I'(a)=-I(a)\). Hence \(L_\nu P=b_d\partial_u[u^{-d}P(z/u)]_{u=1}=-b_d(dP+z\cdot\nabla P)\).

At large \(|z|\) the ball \(B_{1/2}(-z)\) has \(\nu\)-mass comparable to \(|z|^{-d-1}\). There \(\chi=1\) and the paired second difference is bounded below by a positive constant. On the remaining compact in \(z\), a sufficiently distant fixed annulus has \(\chi=1\) and \(\delta_w^2P(z)\le-P(z)\). This gives (3) in all directions. The smoothed sign loses at most \((uP(z)/2)\int\chi\,d\nu\), which is finite by the hole in \(\chi\). Consequently the sourcewise scalar density \(k=m-e\chi\psi(\delta_w^2P/P)\) takes values in the original interval and is increment-even at each sender. This check also covers the angular dependence for \(d>1\). Its generator is bounded above by \(mL_\nu P-ec_*P\), leaving \((A\delta-ec_*)P\le0\) in (5), since \(A=mb_d>0\).

## MOST_FRAGILE_STEP_RECONSTRUCTED

Fix any deterministic strip ending before \(T\). Pick a positive cutoff at most one and smaller than \(A\inf(T-t)/4\) on the strip. All marks below it have the constant density \(m\nu\). Construct those as a compensated truncated Lévy process. Above it the proposal intensity \(\Lambda\nu\) is finite. At successive proposal times accept with probability \(q(t,X_{t-},V_{t-},w)/\Lambda\), updating velocity and its flight integral at the actual receiver. The even integrand on every bounded symmetric annulus cancels the drift correction for the chosen cutoff. This constructs the complete stated characteristics despite arbitrary large marks. Iterating on countably many adjacent strips yields one process up to \(T\).

The expected count of actual marks above unit size up to \(T\) is finite. Thus their actual sum has a finite left limit, without a first absolute moment assumption. The compensated unit-ball martingale has total second moment bounded by \(\Lambda T\int_{|w|\le1}|w|^2\,d\nu<\infty\), giving its almost sure terminal limit. Hence \(V\) has a finite left limit and \(X\) extends continuously by integration. Set \(V_T=V_{T-}\) and continue with the constant \(m\) Cauchy row. No predictable atom occurs at the gluing time. This is an actual weak law from each initial phase.

For \(Y=X+(T-t)V-y\), flight cancellation gives \(dY=(T-t)dV\). In \(z=Y/R\) a physical mark becomes \((T-t)w/R\), so (6) produces precisely the normalized row \(k(z,\cdot)\), with intensity factor \((T-t)/R\). Since \(-R'/R=A(T-t)/R\), the drift of \(R^{-(d+\delta)}P(Y/R)\) has the sign in (7). Localization on each fixed substrip gives (8). The bound at the initial phase uses only \(P\le1\).

Fix \(r<R(0)\). For every receiving row with the stated upper bound, (9) follows by the Hessian estimate on \(|w|<|z|/2\). On the complement the incoming term is bounded above by \(C|z|^{-d-1}\int P\) and the outgoing term by \(CP(z)/|z|\). The fixed-scale test \(P(Y/r)\) from \(R(t_r)=r\) onward therefore has drift at most \(C(T-t)P(Y/r)/r\). The integral of \((T-t)/r\) from \(t_r\) to \(T\) is exactly \(1/A\). Gronwall and bounded convergence at the genuine endpoint give (10) and hence (1), since \(\inf_{B_1}P>0\). This step compares the earlier forecast to the actual terminal law for the same fixed row.

**ISSUES.** No material gap found. Taking any \(0<\eta<\delta\) contradicts the proposed lower power \(d+\eta\) for this one center and law. A single thin ball gives neither terminal singularity nor a counterexample among the bounded classical PDE solutions.

**SOURCE_AND_HYPOTHESIS_CHECKS.** The Cauchy identity, jump construction, choice of \(\delta\) and final change of scale are internal to the frozen proof. FTS (`cfc07cc3f7c3f9502dc48a2ccc82f1123bc5bc0a`) and TFO (`2c661d07d3a1d3753fcc3ae0facc5486e2877924`) support the historical reference to other one-dimensional focal singularity constructions. Neither supplies the estimate reviewed here. This is a written mathematical audit.
