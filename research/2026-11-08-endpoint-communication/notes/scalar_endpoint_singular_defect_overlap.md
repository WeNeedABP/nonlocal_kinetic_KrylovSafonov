# Singular endpoint image defect: a weaker scalar overlap gate

Date: 2026-11-08. Author: `/root/scalar_endpoint`.
Abbreviation: SDO. Window: 2026-11-08 endpoint communication.

**Claim status:** proved elementary auxiliary criterion; independent audit pending.
**Native status:** the required quantitative singular-mass bound is open.
**Scope:** scalar ordered endpoint maps from the same actual retained laws. No higher-dimensional extension is asserted.

## 1. Purpose

SOF obtains a common spatial interval between two outer values of each scalar fan and then conditionally asks for absolute continuity of the same offset-to-position maps. That hypothesis would give a common component of the two occupation laws and hence a contradiction to native finite-locus exclusion.

Absolute continuity is stronger than the measure argument needs. A monotone map can have a positive singular Stieltjes part while its image still carries enough Lebesgue mass in common with another fan. The precise defect is bounded by the *total variation of that singular part*. This note gives a quantitative common-component criterion that includes both skipped jump intervals and images of singular-continuous variation.

The companion SCJ note shows that even a globally bounded one-sided original source and uniform center response bounds do not force the singular part to vanish. SDO permits a smaller target: control its total mass relative to the common spatial interval using the exact paired native source.

## 2. A deterministic monotone-map lemma

Let \(I=(a,b)\) be a bounded open interval and let \(f:I\to\mathbb R\) be nondecreasing, with finite one-sided endpoint limits
\[
 f_-=f(a+),\qquad f_+=f(b-).
\]
Values at individual discontinuity points are immaterial. Set
\[
 R_f=(f_-,f_+),\qquad V_f=f_+-f_-.
\]
The distributional derivative on \(I\) is a finite positive measure:
\[
 Df=f'_a(z)\,dz+(Df)^s,\qquad
 s_f:=(Df)^s(I)=V_f-\int_I f'_a(z)\,dz.                       \tag{SDO1}
\]
Here \(f'_a\) is the ordinary derivative at its almost-everywhere points of differentiability, set to zero on the exceptional set. The singular term includes both jump and singular-continuous parts.

Define measures on the image line by
\[
 \mu_f=f_\#(dz|_I),\qquad
 m_f(E)=\int_I {\bf1}_E(f(z))f'_a(z)\,dz.                     \tag{SDO2}
\]
Then
\[
 0\le m_f\le dx|_{R_f},\qquad m_f\ll\mu_f,\qquad
 m_f(R_f)=V_f-s_f.                                          \tag{SDO3}
\]
Consequently the nonnegative deficit measure
\[
 \rho_f=dx|_{R_f}-m_f
\]
has total mass exactly \(s_f\).

### Proof

The absolute continuity \(m_f\ll\mu_f\) follows directly: if
\(\mu_f(E)=0\), its preimage under \(f\) is Lebesgue-null, hence also null for the integrable density \(f'_a\).

For an open interval \(E=(u,v)\), its preimage under a monotone function is an interval, possibly empty or with one or both endpoint inclusions. On any compact subinterval of that preimage, the integral of \(f'_a\) is at most the total increment of \(f\), and that increment is at most \(v-u\). Exhausting the preimage gives
\[
 m_f((u,v))\le v-u.
\]
Disjoint open-interval decomposition and outer regularity then give \(m_f\le dx\) on all Borel sets. The measure \(m_f\) assigns no mass to the endpoint values \(f_-,f_+\): their preimages are intervals on which \(f'_a=0\) almost everywhere. Its support is therefore inside \(R_f\), modulo zero measure. Finally
\[
 m_f(R_f)=\int_I f'_a\,dz=V_f-s_f.
\]
This proves SDO3. The proof does not assume a change-of-variables theorem for a discontinuous or singular map.

## 3. Deterministic common mass from two maps

Let \(f_0,f_1\) satisfy the preceding assumptions, and suppose a fixed spatial interval \(J\) lies in both bracket ranges \(R_{f_0}\cap R_{f_1}\). Write
\[
 m_{f_i}|_J=r_i(x)\,dx,\qquad 0\le r_i\le1.
\]
The measure
\[
 \eta_J(dx)=\min\{r_0(x),r_1(x)\}{\bf1}_J(x)\,dx              \tag{SDO4}
\]
is absolutely continuous with respect to both \(\mu_{f_0}\) and \(\mu_{f_1}\). Moreover
\[
 \eta_J(J)
 \ge |J|-s_{f_0}-s_{f_1}.                                   \tag{SDO5}
\]
Indeed
\[
 \min(r_0,r_1)\ge r_0+r_1-1,
\]
and each deficit \(\int_J(1-r_i)\,dx\) is at most \(s_{f_i}\), by SDO3.

Thus
\[
 s_{f_0}+s_{f_1}<|J|                                        \tag{SDO6}
\]
is sufficient for a positive common measure. Neither endpoint map needs to be absolutely continuous. No uniform lower bound on the density of either pushforward is required.

The right side in SDO5 may be replaced by its positive part. A sharper but less directly geometric condition uses the actual restricted deficits \(\rho_{f_i}(J)\), which may be much smaller than the total singular masses.

## 4. Random fans and their actual occupation laws

Let \((\Omega,\mathcal F,\mathbb P)\) be the *same* retained common residual probability space for two scalar fans. It may include the Brownian path and any common retained variables. Let
\[
 f_i(t,\omega,z),\qquad i=0,1,\quad
 t\in[T_0,T_1],\ z\in I,
\]
be jointly measurable and nondecreasing in \(z\), with finite endpoint traces for almost every \((t,\omega)\).

Assume the actual initial offset has a density \(p_i(z)\) that is strictly positive for Lebesgue-almost every \(z\in I\). For example the SOF uniform initialization has this property. Assume that the actual retained occupation law is
\[
 \nu_i(A)=
 \int_\Omega\int_{T_0}^{T_1}\int_I
 {\bf1}_A(t,f_i(t,\omega,z))p_i(z)\,dz\,dt\,d\mathbb P(\omega).
                                                                    \tag{SDO7}
\]
Equality SDO7 is a law/profile hypothesis. It must not be replaced by a nearby deterministic flow or a separately constructed monotone map.

Let \(E\subset\Omega\) have probability \(p>0\). Suppose that, for almost every \((t,\omega)\) with \(\omega\in E\), both bracket ranges contain the same interval \(J\). Denote by
\[
 s_i(t,\omega)=(D_zf_i(t,\omega,\cdot))^s(I)
\]
their total singular Stieltjes masses.

There is a measure \(\eta\), absolutely continuous with respect to both \(\nu_0\) and \(\nu_1\), with
\[
 \eta([T_0,T_1]\times J)
 \ge p(T_1-T_0)|J|
 -\mathbb E\!\left[
 {\bf1}_E\int_{T_0}^{T_1}(s_0(t,\omega)+s_1(t,\omega))\,dt
 \right].                                                   \tag{SDO8}
\]
In particular a positive right-hand side proves that \(\nu_0\) and \(\nu_1\) have a nonzero common component.

### Measurability and proof

Apply SDO2 fiberwise. On the product space
\([T_0,T_1]\times\Omega\times J\), the resulting measures satisfy
\[
 \overline m_i\le dt\,d\mathbb P\,dx.
\]
The ordinary derivative can be chosen jointly measurable as a limit of difference quotients on its full-measure differentiability set. Equivalently one may first define the product measures and use the Radon–Nikodym theorem. Let \(r_i(t,\omega,x)\in[0,1]\) be their jointly measurable densities.

Set
\[
 d\overline\eta
 ={\bf1}_E(\omega)\min\{r_0,r_1\}\,dt\,d\mathbb P\,dx,
\]
and let \(\eta\) be its projection onto \((t,x)\). Since
\(\overline\eta\le\overline m_i\), it is absolutely continuous with respect to the product conditional pushforward measures from SDO7. Strict positivity of \(p_i\) makes these equivalent to the unweighted parameter pushforwards used in SDO2. Projection preserves absolute continuity, hence \(\eta\ll\nu_i\).

Apply SDO5 fiberwise on \(E\) and integrate to obtain SDO8. This use of the residual path does not change any adapted selection rule; it only disintegrates laws that have already been constructed.

One may instead use a measurable set of good pairs \((t,\omega)\), replacing \(p(T_1-T_0)\) by its \(dt\,d\mathbb P\) measure. That variant does not require a single event to work for the entire time interval.

## 5. Exact application to the SOF gate

SOF gives, on a common positive-probability event, outer parameter values with
\[
 f_i(t,\omega,-R)\le-J_0,\qquad
 f_i(t,\omega,R)\ge J_0.
\]
Use a parameter interval whose endpoints lie *outside* \([-R,R]\), such as the retained sampling interval \((-2R,2R)\), and take \(J=(-J_0,J_0)\). Monotonicity then places \(J\) inside both trace ranges even if there is a jump at one of the marked parameters \(\pm R\). Using \(I=(-R,R)\) without checking its one-sided traces would lose this safeguard.

The exact sufficient new obligation is
\[
 \mathbb E\!\left[
 {\bf1}_E\int_{T_0}^{T_1}(s_0+s_1)\,dt
 \right]
 <2J_0\,\mathbb P(E)(T_1-T_0).                               \tag{SDO9}
\]
This is strictly weaker than the former conditional absolute-continuity gate \(s_0=s_1=0\).

If SDO9 is proved for the *same original native pair and its retained actual fan*, SDO8 gives a nonzero common occupation measure. The existing original-profile receiving budgets then give finite heights for both colors at the same time and position and almost every bounded receiver, in the precise FLR sense. The existing finite-locus exclusion supplies the contradiction. SDO does not alter those receiving or limiting steps.

No bound of the form SDO9 has been proved here. In particular, order, subquadratic initialization, a finite action budget, or a bounded center Hessian do not themselves imply it. A sequence of monotone maps can be uniformly close to an affine map and still concentrate all of its variation into a singular measure; endpoint closeness alone would be insufficient.

## 6. What the new source-compatible jump tells us

SCJ constructs actual smooth proximal fans with a positive singular atom even though the original upper source is bounded, the starting point is a genuine global minimum, full receiving tails are retained, and
\[
 1/2\le\partial_c g_n\le1,\qquad
 \partial_zX_n^z(t)\ge t/2.
\]
Thus even strong inverse-compression control does not remove the singular image defect. The defect is produced by positive *position* feedback and corresponds to spatial intervals skipped by the limiting parameter map.

SCJ also identifies a premise that the exact native problem has and the calibration lacks: a lower bound on the original source derived from the other color and the exact sum identity. A promising next action is to estimate how much singular image defect can be generated by negative transport/reselection debit when that lower bound and the actual full receiving curvature budget are both imposed.

This remains a mathematical obligation, not an asserted consequence. The total defect threshold SDO9 is the quantity to test; a proof of full absolute continuity is no longer necessary for this scalar overlap route.

## 7. Provenance

This proof is elementary measure theory and was derived in the current window. It does not invoke an external regularity theorem.

Inputs and exact versions:

- SOP: `research/2026-11-05-native-overlap/notes/native_overlap_scalar_ordered_proximal_fan.md`, blob `0712ee799c77f8e15491e2fda3b19538446cceab`; matching audit `69539d33ce68aa5573be4d157432ac0f7b7d8782`.
- SOF: `research/2026-11-05-native-overlap/notes/native_overlap_scalar_source_paid_outward_fan.md`, blob `8722c1037b5281e83375a0a2b2e89c891a4c2300`; matching audit `3d40030dd07710b70cbc908dddfe8cc5355fed77`.
- FLR: `research/2026-11-04-window/challenge_native_finite_locus_reduction.md`, blob `9b1d427185a693d19b7930ff652bf8a839cddb37`.
- SCJ, current-window companion: `scalar_ordered_fan_source_compatible_jump.md`. Its claim is a one-profile method obstruction, not a native two-color counterexample.

All historical files remain unchanged.
