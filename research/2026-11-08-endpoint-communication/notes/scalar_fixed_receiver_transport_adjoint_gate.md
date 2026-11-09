# Fixed-receiver transport: a paid signed identity and its adjoint-row gate

Date: 2026-11-08. Author: `/root/scalar_endpoint`.
Abbreviation: FRT. Window: endpoint communication.

**Claim status:** proved exact identities, a proper-class integrated estimate, and an algebraic obstruction; independent audit requested.
**Target status:** unresolved. The unrestricted source-velocity-dependent row and the passage from the signed receiver debit to singular endpoint image mass remain open.

## 1. Why fixed absolute receivers are useful

The scalar proximal response, when it is smooth and unique, satisfies
\[
 g_x=-\frac{h_{xv}}{h_{vv}+2b}.
\]
Thus an upper bound on the negative mixed derivative is relevant to endpoint expansion. A three-velocity source difference exposes this derivative, but it also exposes collisions at off-contact receivers. Those collisions must keep their original source rows.

There is a useful way to integrate the identity without introducing a new velocity-reselection trace: average at fixed *absolute* velocities, rather than at offsets around the moving selected velocity. The average is then a function of \((t,x)\) alone, so it has an ordinary chain rule along the actual finite-variation position path.

This note proves a signed integrated estimate on the **same actual selected law** under a precise adjoint-weight premise. The premise holds for source-velocity-independent rows, and for a stated fixed weighted-symmetric extension. It is not implied by increment evenness. Section 6 gives an explicit failure of an unweighted adjoint estimate even when the active-source curvature and full receiving height stay bounded.

## 2. Exact three-receiver identity, with the original rows retained

Write
\[
 q(t,x,v)=(\partial_t+v\partial_x)h(t,x,v)+\mathcal L h(t,x,v),
\]
where
\[
 \mathcal Lh(t,x,v)=\frac12\int_{\mathbb R}
       \delta_w^2h(t,x,v)\,k(t,x,v,w)|w|^{-1-\sigma}\,dw.
\]
The multiplier is even in \(w\), and \(\lambda\le k\le\Lambda\). The source \(q\) is the *original* source. For this calculation all fields are classical on the required finite compacts, and the full integrals are finite; the original finite-radius/essential-source passage can be performed before using it at a native selected point.

Fix a base velocity \(v\) and a displacement \(r>0\). Set
\[
 S_r=h(v+r)+h(v-r)-2h(v),\qquad
 A_r=h(v+r)-h(v-r),
\]
suppressing \((t,x)\). Direct differentiation gives
\[
 \delta_r^2(Th)=T_vS_r+r\partial_xA_r,                   \tag{FRT1}
\]
where \(T_v=\partial_t+v\partial_x\). Consequently the symmetric cross-transport debit
\[
 B_r:=-r\partial_xA_r
\]
has the exact expression
\[
 B_r=T_vS_r-\delta_r^2q+\delta_r^2(\mathcal Lh).          \tag{FRT2}
\]
For a smooth field,
\[
 \frac{B_r}{2r^2}\longrightarrow-h_{xv}
      =(h_{vv}+2b)g_x                                   \tag{FRT3}
\]
at a nondegenerate proximal contact. This is only the local diagnostic relating the debit to expansion; no small-\(r\) limit is passed through a native budget.

The collision term in FRT2 is
\[
 \mathcal Lh(v+r)+\mathcal Lh(v-r)-2\mathcal Lh(v).
\]
Its first two rows are evaluated at \(v+r\) and \(v-r\). If \(L_{k(v)}\) denotes the operator using the row at the base velocity for all shifted values, then
\[
 \delta_r^2(\mathcal Lh)(v)
 =L_{k(v)}(\delta_r^2h)(v)+\mathfrak C_k(v,r),            \tag{FRT4}
\]
with
\[
 \begin{aligned}
 \mathfrak C_k(v,r)=\frac12\int&
 \delta_w^2h(v+r)\,[k(v+r,w)-k(v,w)]\\
 &+\delta_w^2h(v-r)\,[k(v-r,w)-k(v,w)]
 \;|w|^{-1-\sigma}\,dw .
 \end{aligned}
\]
All tails occur in this formula. Source increment evenness does not make the commutator zero.

At a single actual Euler flight with constant selected velocity \(v_k\), FRT2 can be integrated with \(v=v_k\). Summing such identities would introduce the changes in \(S_r\) when the winner is reselected. An ordinary-time bound on \(S_r\) does not control those traces. The fixed-receiver construction below avoids that particular trace, without discarding the off-contact collision term.

## 3. Fixed absolute receiver averages on the actual law

Let \(\psi\in C_c^\infty(\mathbb R)\) be fixed; it may be signed. Define
\[
 F_\psi(t,x)=\int\psi(u)h(t,x,u)\,du,
\]
\[
 Q_\psi(t,x)=\int\psi(u)q(t,x,u)\,du,\qquad
 C_\psi(t,x)=\int\psi(u)\mathcal Lh(t,x,u)\,du,
\]
and, for the actual physical velocity \(V\),
\[
 B_\psi(t,x,V)=
       \int\psi(u)(V-u)\partial_xh(t,x,u)\,du.           \tag{FRT5}
\]

Let \(X\) be the same actual selected position path, with \(X'=V\). At each finite classical field, differentiation under the fixed finite receiver integral gives
\[
 \frac{d}{dt}F_\psi(t,X_t)
 =Q_\psi(t,X_t)-C_\psi(t,X_t)+B_\psi(t,X_t,V_t).          \tag{FRT6}
\]
No derivative of the selected velocity is present. The formula remains valid for a bounded measurable selected velocity or a retained finite-field occupation realization, because \(X\) is absolutely continuous and \(F_\psi\) is \(C^1\) in \((t,x)\).

For a compactly supported \(C^1\) spacetime test \(\zeta(t,x)\), vanishing at the two time endpoints,
\[
 \begin{aligned}
 \int\zeta(t,X_t)B_\psi(t,X_t,V_t)\,dt
 ={}&-\int(\zeta_t+V_t\zeta_x)(t,X_t)F_\psi(t,X_t)\,dt\\
 &-\int\zeta(t,X_t)Q_\psi(t,X_t)\,dt\\
 &+\int\zeta(t,X_t)C_\psi(t,X_t)\,dt.                    \tag{FRT7}
 \end{aligned}
\]
This is a pathwise finite-variation identity. A future event can be used to restrict this already constructed identity without changing a selector or using an anticipatory stochastic integral.

### An exact localized expectation statement

Suppose \(E\) is an event on which the same actual path remains valid throughout the observation interval and \(|V_t|\le V_*\). Take the receiver support and every source/receiver compact before the native index. The source assumption below is required at all receivers in \(\operatorname{supp}\psi\), not merely at the selected velocity.

Let
\[
 J(u)=(1+u^2)^{-(1+\sigma)/2},\qquad
 F_J(t,x)=\int J(u)h(t,x,u)\,du.
\]
Assume
\[
 |q(t,x,u)|\le A(t)
 \quad\hbox{on the tested source/receiver region},        \tag{FRT8}
\]
and the adjoint-receiver estimate
\[
 |C_\psi(t,x)|\le C_\psi^* F_J(t,x).                     \tag{FRT9}
\]
Then FRT7 implies
\[
 \begin{aligned}
 \mathbb E\!\left[
 1_E\left|\int\zeta(t,X_t)B_\psi(t,X_t,V_t)\,dt\right|
 \right]
 \le{}& C_{\psi,\zeta,V_*}\,
       \mathbb E\int1_E F_J(t,X_t)\,dt\\
 &+\|\zeta\|_\infty\|\psi\|_{L^1}\int A(t)\,dt.           \tag{FRT10}
 \end{aligned}
\]
The constant includes the actual derivative norms of \(\zeta\). This controls the absolute value of a **signed time integral**. It does not control \(\int|B_\psi|\) or \(\int(B_\psi)_+\).

On \(E\), the expected receiver mean is paid by the original selected-source ledger. Indeed, at an actual contact \(V\), write
\[
 D=h(t,x,V)+b|V-C|^2,\qquad
 P=\int(\delta_w^2h(t,x,V))_+|w|^{-1-\sigma}\,dw.
\]
Even pairing gives
\[
 \int J(w)h(t,x,V+w)\,dw\le C[D+P].
\]
For \(|V|\le V_*\), comparability of translated polynomial weights then gives
\[
 F_J(t,x)\le C_{V_*}[D+P].                              \tag{FRT11}
\]
Since \(E\) lies inside the actual alive event for every tested time, the expectation of its right side is bounded by the same actual NSE/SOF height and curvature ledger. No budget has been transferred to an off-contact path.

### Essential original sources: the averaged trace repair

FRT6 with the displayed original row is a pointwise identity when the original source bound is pointwise. An essential source bound must not simply be evaluated at the selected physical position. For the proper classes in Section 4, the integrated estimate has the following repair.

Define the finite-receiver transport quantity
\[
 \mathcal A_\psi(t,x)=
 \partial_tF_\psi(t,x)+\partial_x\int u\psi(u)h(t,x,u)\,du.
\]
It is continuous on each required classical physical compact. Fubini applied to the essential original source gives
\[
 |\mathcal A_\psi|\le A(t)\|\psi\|_1+C F_J
\]
for almost every \((t,x)\), by the adjoint estimate. Retain a continuous source majorant on the fixed horizon, as in the explicit native barrier.

Truncate \(F_J\) to a finite receiver radius inside the classical region. The truncated mean is continuous. If the original full receiving values obey the retained uniform polynomial tail bound, the omitted positive tail is at most an explicit uniform allowance \(\eta_R\) on the source compact. The inequality with the continuous truncated mean and this allowance therefore extends to every physical source. The radius is chosen before the native classical index. It follows that
\[
 |\mathcal A_\psi|\le A(t)\|\psi\|_1+C F_J+C\eta_R
\]
at the selected physical positions. The pathwise identity
\[
 \frac{d}{dt}F_\psi(t,X_t)=\mathcal A_\psi(t,X_t)+B_\psi(t,X_t,V_t)
\]
now proves FRT10 with the retained \(C\eta_R\) allowance. It vanishes in the admitted radius/native order. No exceptional value of the original rough row has been evaluated or replaced. No continuity of the full Borel tail is asserted.

For the fixed weight in Section 4.2, the same argument uses \(m\psi\), which is bounded with compact support; its integrals against the classical field remain continuous in \((t,x)\). A uniform full-tail majorant is an explicit premise of this trace repair, not a consequence of the ordinary selected \(L^1\) budget alone.

The exact native pair can supply FRT8 on fixed receiver compacts: upper bounds for both colors and their exact sum identity give a lower bound for either original source, with the known barrier source included. An upper bound for one source alone does not supply the upper estimate in FRT10.

## 4. When the adjoint estimate is paid

### 4.1 Rows independent of the source velocity

Suppose, as an additional hypothesis,
\[
 k(t,x,u,w)=k_0(t,x,w).
\]
The row may still be merely measurable in \((t,x,w)\), and remains even in \(w\). At each fixed \((t,x)\), the operator is translation invariant and symmetric in velocity. Therefore
\[
 C_\psi(t,x)=\int h(t,x,u)L_{k_0(t,x)}\psi(u)\,du.        \tag{FRT12}
\]
This identity follows first for a truncated even increment measure by a literal change of variables. Passing the truncations uses the smoothness of \(\psi\), its compact support, and the full weighted receiving integrability of \(h\).

Uniformly over the admitted rows,
\[
 |L_{k_0}\psi(u)|\le C_{\psi,\Lambda,\sigma}J(u).         \tag{FRT13}
\]
On a fixed bounded set, the small-jump part is controlled by the Hessian of \(\psi\), and the large-jump part by its sup norm. Outside a larger set, the only nonzero receivers of \(\psi\) lie in its fixed support; the stable upper bound gives the tail \(C(1+|u|)^{-1-\sigma}\). Thus FRT9 follows with the original full tail, and FRT10 is a source-paid proper-class estimate for arbitrary smooth fixed receiver weights.

No source–receiver symmetry has been inferred from increment evenness. The extra source-velocity-independence hypothesis is used exactly in FRT12.

### 4.2 A fixed weighted-symmetric extension

More generally, suppose a fixed measurable weight \(m(u)\), bounded above and below by positive constants, makes every frozen velocity operator symmetric:
\[
 m(u)K(t,x,u,u')=m(u')K(t,x,u',u).
\]
Here \(m\) is independent of \(t,x\). Use \(m(u)\psi(u)\) in FRT5. Weighted symmetry gives
\[
 \int m\psi\,\mathcal Lh=\int m h\,\mathcal L\psi.
\]
Increment evenness at each source still gives the smooth-test bound
\(|\mathcal L\psi|\le CJ\). The weight is bounded, so the same selected receiving budget pays the resulting mean. The fixed receiver identity FRT6 remains valid because no time or spatial derivative of \(m\) occurs.

For example \(k(t,x,u,w)=a(u)k_0(t,x,w)\), with positive bounded \(a\), has the fixed weight \(m=1/a\). This includes arbitrary measurable oscillations of that fixed velocity multiplier.

If a proposed invariant weight depends on \(t,x\), the chain rule acquires the additional term
\[
 \int\psi(u)\,[m_t(t,x,u)+V m_x(t,x,u)]h(t,x,u)\,du.      \tag{FRT14}
\]
It cannot be omitted. A frozen-fiber invariant density alone does not pay FRT14 on the actual path. Likewise no uniform bounded fixed symmetrizing weight is asserted for the unrestricted target row.

## 5. Relation to affine tilt and to fan expansion

For the affine-velocity tilt \(h=A(t,x)+\Phi(t,v)-a(t,x)v\), choose a signed smooth receiver weight \(\psi\) with
\[
 \int\psi=0,\qquad \int u\psi(u)\,du=0.
\]
Then
\[
 B_\psi(t,x,V)=a_x(t,x)\int u^2\psi(u)\,du,              \tag{FRT15}
\]
independently of the actual physical velocity \(V\). This recovers an integrated version of the expansion term isolated by the paired-source affine calculation. The two vanishing moments remove the common position potential.

For a general profile, \(B_\psi\) is a genuine averaged mixed transport quantity. It does not equal \(g_x\), and its signed time bound is not yet a singular-Stieltjes-mass estimate. Localizing the receiver weight around the *moving* selected velocity would create additional parameter/reselection terms. The fixed-receiver proof avoids those terms by retaining the broader observable.

The exact remaining geometric task is to connect failed SDO image coverage to a lower bound for one or more such signed receiver debits on the same actual fan, with signs and weights compatible with FRT10. That connection has not been established here.

## 6. Why an unweighted adjoint estimate is false for general even rows

The following is an algebraic off-contact calibration, not a native solution family or a fixed-future-strip counterexample. It shows that a pointwise-in-\((t,x)\) estimate like FRT9 cannot be inferred solely from an active receiving budget and increment evenness.

Fix any \(0<\sigma<2\), choose \(0<\beta<\sigma\), and let
\[
 \phi(v)=(1+v^2)^{\beta/2}-1.
\]
It is smooth, nonnegative, coercive, has its unique minimum at zero, and has a uniformly bounded full stable generator. Its full receiving integral at zero is finite.

Choose \(\chi\in C_c^\infty((2,4))\), \(0\le\chi\le1\), with \(\chi=1\) on \([5/2,7/2]\). Choose a nonnegative \(\rho\in C_c^\infty((11/4,13/4))\) with \(\int\rho=1\). Set
\[
 H_n(v)=\phi(v)+\chi(v)[2+\sin(nv)].                    \tag{FRT16}
\]
Every \(H_n\) is nonnegative and smooth, with a genuine global minimum at \(v=0\). Hence zero is also the unique proximal minimizer at center zero for every fixed \(b>0\). Its full active positive curvature obeys
\[
 P_\infty(H_n;0)\le C,                                  \tag{FRT17}
\]
uniformly in \(n\): the oscillatory term is bounded and supported a fixed positive distance from zero. Also
\[
 \int J(v)H_n(v)\,dv\le C,
\]
and the full receiving tail is the unchanged sub-\(\sigma\) growth of \(\phi\).

Let \(L\) be the constant-row stable generator. For some \(c_\sigma>0\),
\[
 L\sin(nv)=-c_\sigma n^\sigma\sin(nv).
\]
On the support of \(\rho\), the cutoff equals one in a fixed neighborhood. The difference between the cut-off oscillation and the full sine is therefore separated from that source point. Its entire generator contribution is uniformly bounded by the stable far-tail integral. It follows that
\[
 LH_n(v)=-c_\sigma n^\sigma\sin(nv)+O(1)
 \quad(v\in\operatorname{supp}\rho),                    \tag{FRT18}
\]
with uniform remainder.

Choose fixed \(a_0>\varepsilon>0\), and define the two families of admissible rows
\[
 k_n^\pm(v,w)=a_0\pm\varepsilon\sin(nv).
\]
They are even in the increment \(w\), with the same fixed ellipticity interval \([a_0-\varepsilon,a_0+\varepsilon]\). Their collision operators are \(k_n^\pm(v)L\). By FRT18,
\[
 \int\rho(v)\mathcal L_n^\pm H_n(v)\,dv
 =-c_\sigma n^\sigma
 \left[a_0\int\rho\sin(nv)
       \pm\varepsilon\int\rho\sin^2(nv)\right]+O(1).
\]
The first oscillatory integral decays faster than every inverse power of \(n\), by integration by parts, while the second tends to \(1/2\). Thus
\[
 \int\rho\,\mathcal L_n^+H_n\longrightarrow-\infty,
 \qquad
 \int\rho\,\mathcal L_n^-H_n\longrightarrow+\infty.       \tag{FRT19}
\]
Neither sign of the unweighted off-contact averaged collision is controlled by FRT17 or by the bounded receiving mean.

This does not contradict the weighted extension in Section 4.2: these particular factorized rows have the bounded fixed velocity weight \(m_n=1/k_n^\pm\), which restores the weighted adjoint cancellation. Rather, FRT19 proves that silently using the *unweighted* source–receiver cancellation under increment evenness would be invalid. A proposed variable invariant weight must also pay its actual time/space transport term.

There is no claim that FRT16–19 satisfy a two-sided original source bound throughout a fixed future strip. Such a source/time premise may carry additional information. The example only invalidates the indicated functional estimate from instantaneous active-source data.

## 7. Research consequence and exact next test

What is now paid in the proper class is the signed time integral of a fixed-receiver mixed transport observable on the same actual law, with the paired original source and all receiving tails retained. Its proof does not differentiate the selected velocity and introduces no unproved velocity-reselection trace.

For the unrestricted target, two distinct obligations remain:

1. An admissible adjoint receiver weight for the original source-velocity-dependent row, together with its time/space transport payment; or a different estimate that handles \(C_\psi\) without a false symmetry step.
2. A geometric lower bound linking the actual fan's singular endpoint image defect to the signed receiver observable covered by FRT10. An upper bound on its signed integral alone is not an endpoint theorem.

The current construction therefore gives a properly restricted integrated estimate and identifies where both the original row and the fan geometry must still be used.

## 8. Exact repository inputs

- SCJ: `scalar_ordered_fan_source_compatible_jump.md`, blob `6e9ca1a9dc27392d243974101444270f4430c4d1`.
- SDO: `scalar_endpoint_singular_defect_overlap.md`, blob `57aa440931b7dfd90fb781d14db6bafd4f4e0951`.
- CEC: `scalar_actual_center_controls_and_variation.md`, blob `197fb773018e70af70517f0f6131c9dc064deea5`.
- NSE: `research/2026-11-04-window/core_native_brownian_center_envelope_law.md`, blob `15ac751466206b6d6582058b09d1e3eaa28de537`.
- NTR: `research/2026-11-05-native-overlap/notes/native_overlap_transport_and_reselection_ledger.md`, blob `af51c920e170693817f8f039c5a21ca936f14544`.
- Current-window CT: `reselection_two_envelope_cross_transport_trace.md`, blob `8008a64afec14f15b4aaca2f4324bf5ba65f4d0c`. Its cross-transport formulation motivated this test; the FRT identities and estimates above are derived explicitly.

No historical source was modified.
