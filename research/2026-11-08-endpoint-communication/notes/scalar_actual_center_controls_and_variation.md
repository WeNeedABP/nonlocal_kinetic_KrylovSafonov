# Actual center controls, averaged initialization, and the scalar variation obstruction

Date: 2026-11-08. Author: `/root/scalar_endpoint`.
Abbreviation: CEC. Current window: endpoint communication.

**Claim status:** proved auxiliary finite-mesh likelihood and energy estimates, with native passage under the stated coherent-law hypotheses; independent audit requested.
**Open application:** no uniformly paid control producing overlap has been constructed for the unrestricted native pair.
**Companion scope:** SCJ's endpoint jump survives a paid ordinary absolute-characteristic-variation estimate; this is not a two-sided-original-source counterexample.

## 1. Three precise advances

1. The genuine minimum receiving seed pays the *mean* initial proximal height of a uniform scalar offset interval at order \(R^\sigma\), even though the previously used pointwise bound was quadratic in \(R\).
2. An actual center drift with a pathwise quadratic-energy cap preserves, in both directions, the measure class of the retained actual occupation law. The finite-mesh proof is an exact Gaussian likelihood calculation. It permits native-index-dependent adapted feedback controls, but retains the same causal selection policy and genuine stops.
3. The same center drift has its own original-source height/receiving ledger, with an additional cost proportional to \(b\int|u|^2\). Thus a uniform finite-energy steering argument would be legitimate. Neither a support statement nor a nearby replacement law supplies that argument.

A separate calculation in Section 5 shows that the ordinary bound on \(\mathbb E\int|Th|\) cannot, by itself, eliminate the singular endpoint mass in SDO: SCJ already satisfies such a bound.

## 2. Averaged initialization from the original minimum receiver seed

Use the scalar SOF minimum at time zero:
\[
 h(0,x_*,v_*)=m,\qquad |v_*|+m\le M,\qquad h\ge m,
\]
with the original receiving estimate
\[
 \int_{|u-v_*|\le R_{\rm rec}}
 [h(0,x_*,u)-m]|u-v_*|^{-1-\sigma}\,du\le S.              \tag{CEC1}
\]
For each fixed finite radius, this estimate is taken in the exact GMT/SOF order: choose that receiver radius before the native classical index. No global Borel receiving integral at a prelimit minimum is assumed.

Let \(R\ge\max(1,2M)\), choose \(R_{\rm rec}\ge R+M\), and take
\(Z\) uniformly distributed on \([-R,R]\), independent of the residual center noise. With
\[
 D_0(z)=\inf_v[h(0,x_*,v)+b|v-z|^2],
\]
the competitor \(v=z\) gives
\[
 \begin{aligned}
 \int_{-R}^{R}D_0(z)\,dz
 &\le\int_{-R}^{R}h(0,x_*,z)\,dz\\
 &\le 2Rm+(R+M)^{1+\sigma}S .
 \end{aligned}
\]
Therefore
\[
 \mathbb E D_0(Z)\le M+C_\sigma S R^\sigma.              \tag{CEC2}
\]
The original pointwise competitor \(v_*\) still bounds every offset height by
\(M+b(R+M)^2\); that bound can be retained for a common localization while CEC2 pays the averaged law.

The same argument in dimension \(d\), with \(Z\) uniform on a ball, replaces \(1+\sigma\) by \(d+\sigma\) before division by the ball volume and again gives an \(R^\sigma\) average. The scalar endpoint application does not thereby become higher dimensional.

For the uniformly sampled actual fan, the source/height ledger hence gives an averaged bound of order \(1+R^\sigma\), with its existing dependence on \(b\) and the horizon retained. This is an improved initialization estimate, not an image-measure estimate. A monotone map close to an affine map in a parameter average can still have singular Stieltjes mass.

## 3. Exact finite-mesh likelihood for an adapted center drift

### 3.1 Same actual policy

Fix one classical profile, one admitted mesh \(0=t_0<\cdots<t_N=T\), and one fixed causal measurable rule for selecting actual proximal minimizers. This rule may read the revealed center history and any fixed auxiliary randomness. It is held identical in the two constructions; a controller label must not secretly change the selection policy.

The actual scheme performs its usual physical flight and postflight reselection before the next center increment. Let \(\xi_k\) denote that increment, and let \(\mathcal F_k\) contain all history available before it.

The uncontrolled conditional center law is
\[
 \xi_k\mid\mathcal F_k\sim N(0,2h_k I_d).
\]
The controlled law has
\[
 \xi_k\mid\mathcal F_k\sim N(h_ku_k,2h_k I_d),             \tag{CEC3}
\]
where \(u_k\) is predictable. Impose the pathwise bound
\[
 \sum_{k<N}h_k|u_k|^2\le U<\infty.                       \tag{CEC4}
\]
The initial offset and auxiliary randomness have the same distribution in both constructions. A stopped controller may enforce CEC4 by setting \(u_k=0\) after its energy cap is reached.

The conditional Gaussian density ratio gives the exact path likelihood
\[
 L_N=\frac{dP^u}{dP^0}
 =\exp\left\{
 \frac12\sum_{k<N}u_k\cdot\xi_k
 -\frac14\sum_{k<N}h_k|u_k|^2
 \right\}.                                             \tag{CEC5}
\]
Here each \(u_k\) is evaluated as the same predictable functional of the realized past. Equation CEC5 compares the literal actual schemes; it does not freeze future feedback.

For every \(p>1\),
\[
 \mathbb E_0L_N^p\le
 \exp\{p(p-1)U/4\}.                                    \tag{CEC6}
\]
Indeed the \(p\)-th power is the Gaussian exponential martingale with coefficient \(pu_k/2\), multiplied by
\(\exp\{p(p-1)\sum h_k|u_k|^2/4\}\). The latter is bounded by CEC4. The finite product martingale has expectation one by successive conditional Gaussian integration.

Under \(P^u\), the centered increments \(\xi_k-h_ku_k\) have the uncontrolled Gaussian law. The reciprocal likelihood consequently satisfies the same estimate:
\[
 \mathbb E_uL_N^{-p}\le
 \exp\{p(p-1)U/4\}.                                    \tag{CEC7}
\]
Both finite-mesh laws are equivalent.

### 3.2 Occupation and native passage

For example, for any path event \(A\),
\[
 P^u(A)\le e^{(p-1)U/4}\,P^0(A)^{1-1/p},
 \qquad
 P^0(A)\le e^{(p-1)U/4}\,P^u(A)^{1-1/p}.                 \tag{CEC8}
\]
The same inequalities apply to a position endpoint, or to the normalized spacetime occupation obtained by sampling an independent uniform time in \([0,T]\). Genuine exit indicators can be included as path functionals. One can keep a cemetery state after exit to obtain probability measures and then restrict to the alive region.

Suppose the mesh, localization, and native passages retain both actual marked laws coherently, with the same energy cap \(U\), and yield occupation limits \(\nu^0,\nu^u\). The controls themselves may depend on the native index. For nonnegative bounded continuous test functions, Hölder's inequality from CEC6–7 passes through weak convergence:
\[
 \int f\,d\nu^u
 \le e^{(p-1)U/4}
       \left(\int f^{p/(p-1)}\,d\nu^0\right)^{1-1/p},    \tag{CEC9}
\]
and conversely. Standard bounded continuous approximation gives the corresponding Borel inequalities. Thus
\[
 \nu^u\sim\nu^0                                         \tag{CEC10}
\]
on the same observation space, with \(L^p\) Radon–Nikodym bounds in both directions. For unnormalized occupation measures the harmless horizon factors are restored.

In particular, a property of the *same original limiting profile* that holds \(\nu^0\)-almost everywhere also holds \(\nu^u\)-almost everywhere. The argument does not identify two different profiles or transfer a row from one tag to another.

For two native colors, if uniformly energy-capped actual controls produced controlled occupation measures with a nonzero common component, CEC10 would give a common component of the original occupations as well. This is a sufficient control criterion for the scalar overlap problem. No such controller is asserted here.

The equivalence is deliberately stronger than a support statement. It also means that a bounded-energy change cannot, by itself, remove a genuine null carrier of one occupation law.

## 4. The controlled scheme has its own source/curvature ledger

The likelihood comparison is not used to assign an unpaid \(L^1\) source budget to a changed law. The original proximal calculation can instead be repeated directly.

Let \(D_k^+\) be the actual postflight envelope at the old center, and \(w_k\) its postflight winner. The same original-source step as NSE has the form
\[
 D_k^+ +c h_k P_k
 \le D_k+h_k[a_k+C b^{\sigma/2}D_k^{1-\sigma/2}]+r_k,     \tag{CEC11}
\]
with the full receiving conventions, original valid-source restriction, and admitted mesh error. Any additional nonnegative flight-reselection work can remain on the left.

The exact Gaussian-center Bregman identity is still valid for a drifted increment:
\[
 D_{k+1}
 =D_k^+ +2b(C_k-w_k)\cdot\xi_k
       +b|\xi_k|^2-2b\mathcal R_k,\qquad \mathcal R_k\ge0.
                                                               \tag{CEC12}
\]
Because the profile is nonnegative,
\[
 b|C_k-w_k|^2\le D_k^+.
\]
Conditional expectation and Young's inequality therefore give
\[
 \mathbb E_k[D_{k+1}+2b\mathcal R_k]
 \le (1+h_k)D_k^+
       +2bdh_k+b h_k|u_k|^2+b h_k^2|u_k|^2.             \tag{CEC13}
\]
The last term sums to at most \(bU\max h_k\). Combining with CEC11, using \(D^{1-\sigma/2}\le1+D\), and applying discrete Gronwall gives, after mesh refinement,
\[
 \mathbb E D_{\rm stop}
 +c\,\mathbb E\int_{\rm alive}P\,dt
 +2b\,\mathbb E\sum_{\rm alive}\mathcal R
 \le C_{b,T}\left[
 \mathbb E D_0+1+\int_0^T a_+(t)\,dt+bU\right].          \tag{CEC14}
\]
The accompanying time-integrated height and proximal-action estimates follow in the same way. Constants may depend on \(b,T\); no uniform small-\(b\) or long-horizon claim is made.

At each finite field, all source/receiver compacts and all true exit conventions are the same as NSE. The full last center increment is retained if it causes an exit. CEC13 is applied with the predictable alive indicator. One first localizes the controller and selected states, refines the mesh at that fixed field, and removes localization using the resulting estimates. CEC4 also implies that a drift increment is at most \(\sqrt{U h_k}\), so it does not introduce a macroscopic center jump in the refined limit.

Combining CEC2 and CEC14 yields an actual controlled averaged ledger with initial cost \(O(R^\sigma)\) and control cost \(O(bU)\). It does not bound the Jacobian or image defect of the offset-to-position map.

## 5. SCJ already has paid ordinary absolute characteristic variation

This is an addendum to the frozen SCJ source
`scalar_ordered_fan_source_compatible_jump.md`,
blob `6e9ca1a9dc27392d243974101444270f4430c4d1`.
No SCJ bytes are changed.

For its smooth profiles and unique minimizers,
\[
 Th_n=e^{-\gamma t}
 [-\gamma H_n+v\chi_\delta'(x)-a_n'(x)v^2]\le0.
\]
Let \(D_n(t,x,c)\) be its proximal envelope with \(b=1/2\). Along the actual Brownian-center solution,
\[
 dD_n(t,X_t,C_t)
 =\bigl[Th_n(t,X_t,g_n)+\partial_{cc}D_n(t,X_t,C_t)\bigr]dt
   +\sqrt2\,\partial_cD_n\,dB_t.                         \tag{CEC15}
\]
The envelope theorem supplies the own-characteristic derivative; uniqueness makes the finite-\(n\) envelope smooth. SCJ has
\[
 \tfrac12\le\partial_cg_n\le1,\qquad
 \partial_{cc}D_n=1-\partial_cg_n\in[0,1/2].
\]
After stopping and then using SCJ's uniform moment bounds,
\[
 \mathbb E\int_0^T |Th_n(t,X_t,g_n)|\,dt
 =\mathbb E D_n(0)-\mathbb E D_n(T)
   +\mathbb E\int_0^T\partial_{cc}D_n\,dt
 \le \mathbb E D_n(0)+T/2.                              \tag{CEC16}
\]
Thus its actual ordinary absolute-characteristic-variation budget is uniform in \(n\), while its limiting endpoint map still has the positive Stieltjes atom proved in SCJ20.

The source distinction remains essential:
\[
 (T+L)h_n(t,0,1)=-e^{-\gamma t}n+O(1).
\]
SCJ has a bounded upper original source, but violates the paired lower-source consequence. CEC16 shows that the latter consequence cannot be replaced abstractly by only a paid ordinary \(\int|Th|\) estimate if the intended conclusion is zero singular endpoint mass. A proof using the native pair must retain more of the off-contact source/collision identity, or prove a weaker quantitative defect statement.

## 6. Exact remaining control obligation

An attractive formal controller would cancel the drift of the selected velocity, thereby exposing a kinetic diffusion. Even in a smooth unique-contact chart, this demands more than the existing paid work.

Write \(v=g(t,x,c)\), \(A=2b+h_{vv}>0\). For a center drift \(u\),
\[
 dg=[g_t+g g_x+g_{cc}+u g_c]dt+\sqrt2g_c\,dB,
 \qquad g_c=2b/A.
\]
The drift-cancelling choice is
\[
 u=\frac{\partial_v(Th)-h_x}{2b}
       +\frac{2b\,h_{vvv}}{A^2}.                         \tag{CEC17}
\]
This follows by differentiating \(h_v+2b(v-c)=0\). It is only a smooth-chart identity, not a permissible native controller: its quadratic energy is unproved, and \(g_c\) may degenerate. Neither an \(L^1\) bound on \(Th\) nor the center Bregman ledger controls the displayed derivatives.

A successful alternative controller need not use CEC17. It must be predictable, preserve actual minimizer selection, have a quadratic-energy cap uniform in the native index, and produce a common measure rather than merely dense support. CEC5–14 then supply the necessary law and source interfaces.

## 7. Provenance and interpretation

Exact sources used:

- SOF, `research/2026-11-05-native-overlap/notes/native_overlap_scalar_source_paid_outward_fan.md`, blob `8722c1037b5281e83375a0a2b2e89c891a4c2300`, and its matching audit `3d40030dd07710b70cbc908dddfe8cc5355fed77`.
- NSE, `research/2026-11-04-window/core_native_brownian_center_envelope_law.md`, blob `15ac751466206b6d6582058b09d1e3eaa28de537`.
- NBG, `research/2026-11-05-native-overlap/notes/root_native_gaussian_bregman_budget.md`, blob `4e800bf771666424f65c879bafbe8883890a53a2`.
- NTR, `research/2026-11-05-native-overlap/notes/native_overlap_transport_and_reselection_ledger.md`, blob `af51c920e170693817f8f039c5a21ca936f14544`.
- SCJ and SDO are the current-window companions. Their exact paired-native limitations remain unchanged.

The Gaussian likelihood proof and all three estimates above were reconstructed here. No external kinetic density theorem, weak uniqueness result, or generic support theorem is being imported.
