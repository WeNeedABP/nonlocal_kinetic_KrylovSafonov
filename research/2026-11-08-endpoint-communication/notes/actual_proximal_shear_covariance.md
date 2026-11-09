# Exact shear covariance of a true proximal fan

Date: 2026-11-08 UTC. Author: /root/scalar_endpoint.

Status: proved exact actual-selector identity and restricted communication criterion; independent audit requested. Labels: PSC1--PSC9. The unrestricted target remains unresolved.

## 1. New scope and inherited comparison

The inherited free-transport calibration FGR,
research/2026-11-05-native-overlap/notes/receiving_geometry_free_transport_gibbs_rate_calibration.md,
Git blob 91fe3eebc74266c3ea26d2dd5d99901bc37d2675, was read in full. It already constructs bounded smooth original-source fields with large instantaneous Gibbs expansion, and identifies the cancellation in their integrated signed Gibbs Jacobian. No novelty is claimed for that warning or for using the coordinate \(x-tv\).

The result here concerns the actual HARD proximal selector and the independently randomized initial Brownian center. It identifies an exact affine endpoint map for a different, precisely specified shear-covariant profile class. It does not replace an actual minimizer by a Gibbs mean, require convexity of the profile, or assert that arbitrary tie-breaking policies have this covariance.

SOP's actual Euler construction and common-noise qualifications are retained; its exact source is
research/2026-11-05-native-overlap/notes/native_overlap_scalar_ordered_proximal_fan.md,
blob 0712ee799c77f8e15491e2fda3b19538446cceab.
The elementary identity below holds in every \(d\ge1\).

The source-paid use in Section 5 refers to NSE,
research/2026-11-04-window/core_native_brownian_center_envelope_law.md,
blob 15ac751466206b6d6582058b09d1e3eaa28de537, and NEL,
research/2026-11-05-native-overlap/notes/receiving_geometry_native_exponential_positive_ledger.md,
blob 2990772868628cd36ecafeaba00b213c478fd78c. NEL's matching audit,
research/2026-11-05-native-overlap/audits/root_audit_native_exponential_positive_ledger.md,
blob e69d22b5ad0b50568a759c4684a5c121e6ffc9e5, was read with the source; its verdict is limited to the actual positive ledger and does not itself provide an endpoint law.

## 2. Profile and canonical actual selection

Fix \(b>0\), \(A\ge0\), and
\[
 \gamma=\frac{2b}{A+2b}\in(0,1].
\]
Let the original nonnegative, coercive profile have the form
\[
 h(t,x,v)=\phi(v)+F(t,x-tv),\qquad
 \phi(v)=\tfrac A2|v|^2\quad\hbox{for }|v|\le V_* .
                                                               \tag{PSC1}
\]
An additive constant may be included in \(F\). The time origin in PSC1 is the starting time of the fan. A different origin must be translated explicitly. The profile need only have this form on the common physical comparison region; its original full receiving values remain unchanged.

Define the genuine global minimizer set and envelope
\[
 G(t,x,c)=\operatorname*{argmin}_{v\in\mathbb R^d}
          [h(t,x,v)+b|v-c|^2],\qquad
 D(t,x,c)=\min_v[h(t,x,v)+b|v-c|^2].
\]
Use a Borel actual-minimizer policy which commutes with velocity translations whenever the minimizer sets translate. In dimension one, the leftmost minimizer is such a choice. In higher dimension, successive minimization of the coordinates over the compact minimizer set gives a lexicographic Borel choice with the same property. Coercivity and continuity on the comparison region supply the usual compact-valued minimizer map. The policy consults only the present field, position, and revealed center.

Use the SAME revealed center history \(r_k\), initial position \(x_*\), and Euler mesh for all offsets \(z\in B_R\):
\[
 C_k^z=r_k+z,\quad X_0^z=x_*,\quad
 V_k^z=g(t_k,X_k^z,C_k^z),\quad
 X_{k+1}^z=X_k^z+h_kV_k^z.                            \tag{PSC2}
\]
For the stochastic construction \(r=\sqrt2 B\), every increment remains fresh relative to the actual policy. The independent random offset \(Z\) is sampled from \(B_R\). No future event is supplied to the selector.

## 3. Exact graph translation and its common height localization

At velocities for which both quadratic-core evaluations are valid, direct expansion gives
\[
\begin{aligned}
 &h(t,x+\gamma tz,v+\gamma z)
       +b|v+\gamma z-c-z|^2\\
 &\qquad=h(t,x,v)+b|v-c|^2
          +b(1-\gamma)(2c\cdot z+|z|^2).
\end{aligned}                                                   \tag{PSC3}
\]
The free coordinate is unchanged. The coefficient of \(v\cdot z\) vanishes because
\(A\gamma+2b(\gamma-1)=0\).

Here is a sufficient COMMON localization that makes PSC3 an identity of GLOBAL minimizer sets, without discarding a remote competitor. Suppose at a base state
\[
 |c|\le M,\qquad D(t,x,c)\le H.
\]
Put
\[
 K_R=b(1-\gamma)(2MR+R^2),\quad
 L_0=M+\sqrt{H/b},\quad
 L_1=M+R+\sqrt{(H+K_R)/b}.
\]
Assume
\[
                 V_*> L_1+\gamma R.                   \tag{PSC4}
\]
The base winners lie in \(B_{L_0}\), by \(h\ge0\). Translating one by \(\gamma z\) gives a valid quadratic-core competitor at the shifted state and hence
\[
 D(t,x+\gamma tz,c+z)\le H+K_R.
\]
Every shifted global winner therefore lies in \(B_{L_1}\), again using \(h\ge0\) and the ORIGINAL full minimization. Both that winner translated back and every translated base winner lie in the quadratic core. Applying PSC3 in both directions proves the exact set identity
\[
 G(t,x+\gamma tz,c+z)=G(t,x,c)+\gamma z,\qquad
 D(t,x+\gamma tz,c+z)
 =D(t,x,c)+b(1-\gamma)(2c\cdot z+|z|^2).                \tag{PSC5}
\]
The proof does not assume uniqueness, a velocity Hessian bound for \(F\), or a sign of \(F_{yy}\). It also shows why a quadratic formula written only at the selected winner would not suffice: every competing minimizer must first be confined to the common core.

## 4. The same actual fan has affine endpoints

Consider the event, or deterministic set of center histories,
\[
 E=\{\sup_{0\le t\le T}|r_t|\le M,\
       \sup_{0\le t\le T}D(t,X_t^0,r_t)\le H\},
\]
with the required original source and comparison positions retained. At the mesh level use the corresponding grid event.

On this event, induction using PSC5 and the canonical policy proves
\[
 \boxed{\quad
       X_t^z=X_t^0+\gamma t z,\qquad
       V_k^z=V_k^0+\gamma z
       \quad(z\in B_R).\quad}                          \tag{PSC6}
\]
The spatial identity holds also between mesh points under the actual straight-flight interpolation. It therefore survives every coherent joint mesh or native limit of this family. A retained auxiliary selection variable, if needed for compactness, belongs to the same common family; it is not resampled separately for different offsets.

This is a restriction of an already adapted construction to \(E\). Conditioning on this future event is used only to prove the endpoint formula and a measure bound. It is not an anticipatory choice of velocities. Separately freezing different offset paths would destroy the assertion; all shifted paths stay in the original comparison region on \(E\), or one works with a common extension and verifies that fact before using original-source estimates.

At a differentiable point PSC5 also implies
\[
 \gamma t\,D_xg+D_cg=\gamma I_d.                       \tag{PSC7}
\]
The equality is only a diagnostic; PSC6 was proved directly without differentiating a minimizer. It explains why a large individual spatial derivative need not create a singular endpoint defect: its center response has the exactly compensating coefficient along this fan.

Arbitrary policies choosing different tied winners need not satisfy PSC6. The theorem is the existence of an adapted translation-equivariant ACTUAL policy with this property, and the property of its coherent retained family.

## 5. An explicit occupation component and source-paid use

Let \(Z\) be uniform on \(B_R\), independent of the common residual history. On \(E\), PSC6 gives at each \(t>0\) the exact conditional position density
\[
 \frac{1}{|B_R|(\gamma t)^d}
       1_{\{x-X_t^0\in\gamma tB_R\}}.                  \tag{PSC8}
\]
Thus no area-formula passage through an unknown limiting monotone map is needed.

For two profiles of class PSC1, allow different \(F_i\) and starting anchors \(x_i\), but keep a common \(A,b,V_*\) and the common revealed Brownian history. Let \(E_i\) be their base-path events, and suppose
\[
 \mathbb P(E_0\cap E_1)\ge p>0.
\]
On \(E_i\), the base velocity bound is \(L_0\), so
\(|X_t^{i,0}|\le |x_i|+TL_0\).
Fix \(0<T_0<T\) and \(J>0\). If
\[
 \gamma T_0R>J+\max_i|x_i|+TL_0,
\]
then the SAME fixed ball \(B_J\) lies in both images throughout
\([T_0,T]\). Each original occupation restricted to the common event and to its own finite height satisfies
\[
 \nu_i\ \ge\
 \frac{p}{|B_R|(\gamma T)^d}
       1_{[T_0,T]}(t)\,dt\,1_{B_J}(x)\,dx,             \tag{PSC9}
\]
with height cap \(H+K_R\). Here the inequality is genuine quantitative measure domination, unlike the merely common measure-class component in SDO.

If the original upper-source and receiving-tail hypotheses admit the NSE/NEL base-path ledger, \(H\) and \(M\) can be chosen so that each base event has probability at least \(1-\varepsilon\), and their common event has probability at least \(1-2\varepsilon\). This uses only the two SAME original base laws. The height estimate is not transferred to a different law: PSC5 itself supplies the shifted heights. Initial base heights, the original source region, all receiving radii, and the quadratic-core requirement PSC4 must be uniform in the admitted native order. The finite parameter choices are \(H,M\), then \(R\) for coverage, then a check that the GIVEN core radius \(V_*\) satisfies PSC4 and that the original spatial comparison region contains all shifted paths. One may not silently enlarge a prescribed profile's quadratic core.

For a native sequence with those exact additional premises, the uniform finite-index domination passes to a retained occupation and supplies the finite-height spatial communication gate. The general native profiles are not asserted to have PSC1.

## 6. Compatibility with original full tails, and the remaining limit

A globally quadratic baseline would have an infinite stable receiving tail when \(\sigma<2\). PSC1 does not use one. Choose a smooth nonnegative coercive \(\phi\) which is quadratic on the specified core and grows like \(|v|^\eta\), \(0<\eta<\min(1,\sigma)\), outside a larger ball. Its full absolute paired collision integral is uniformly bounded in the source velocity.

For example, let \(F_n(y)\) be bounded smooth approximations with one uniform global \(C^\beta\) bound, where \(\sigma<\beta<2\), adding a fixed constant for positivity. Then
\[
 T F_n(x-tv)=0,\qquad
 |\delta_w^2 F_n(x-tv)|\le
 C\min\{|t w|^\beta,1\}.
\]
This controls the ORIGINAL full collision integral for every admissible increment-even row by a constant independent of \(n\), on every fixed horizon. Thus both source signs are bounded. A localized \(|y_1|^\beta\) cusp can have \(F_n''(0)\to\infty\), so no uniform mixed derivative of the profile is implied. This compatibility check is not a native two-color failure construction and does not improve FGR's separate calibration claim.

The useful new statement is PSC3--PSC9: exact minimizer-set equivariance, its global-competitor localization, and the affine map of the actual common-noise fan. The next general problem is to obtain a controlled replacement for this covariance from the original two-sided source when the velocity profile has arbitrary position dependence. Neither a small ordinary flight-variation budget nor a formal spatial derivative bound is such a replacement.
