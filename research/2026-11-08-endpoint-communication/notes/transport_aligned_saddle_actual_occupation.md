# The transport-aligned saddle has an explicit actual occupation component

Date: 2026-11-09. Author: /root/scalar_endpoint.

Status: proved exact actual-selector extension and reconciliation; independent audit requested. Labels: SAO1--SAO5. This is not a general native overlap theorem or a target refutation.

## 1. Exact sources and the distinction being checked

Read in full:

- PSC, actual_proximal_shear_covariance.md, blob bc2b2605cce1decbf737a4c9561fc2789debd7e5.
- SCC, source_compatible_saddle_curvature_calibration.md, blob 66e8758d03a4442b815fed069db318a53efeaa0f.
- TAS, transport_aligned_saddle_fan_curvature_obstruction.md, blob 48975e8b05bb4e0d80439146d27d3e27dba9b5bb.

TAS proves that a source-compatible ORIGINAL straight receiver fan can have diverging full positive and negative curvature, even with fixed bounded profile heights and zero source. This note shows that its ACTUAL proximal fan nevertheless has a fixed common occupation component. The two measures are distinct; no curvature budget is transferred between them.

PSC imposed coercivity of the profile as a sufficient hypothesis for attained compact minimizer sets. For the bounded profiles below, the quadratic penalty itself supplies those properties. The original PSC bytes are unchanged.

## 2. The bounded-profile extension is globally exact

Let
\[
 h(t,x,v)=F(t,x-tv),\qquad 0<m\le F\le M_*<\infty,
\]
with sufficient continuity for the actual minimizer map. For every \(b>0\), the original objective \(h+b|v-c|^2\) is continuous and coercive in \(v\). Define its genuine global minimizer set \(G\) and height \(D\). For every \(z\in\mathbb R^d\),
\[
 h(t,x+tz,v+z)+b|v+z-c-z|^2
                   =h(t,x,v)+b|v-c|^2.
\]
Thus, globally and without a local core assumption,
\[
 G(t,x+tz,c+z)=G(t,x,c)+z,\qquad
 D(t,x+tz,c+z)=D(t,x,c).                              \tag{SAO1}
\]
Use the translation-equivariant canonical ACTUAL selector of PSC, one common center history \(C_t^z=\sqrt2B_t+z\), and one starting physical anchor \(x_*=0\). Direct induction on the actual Euler flights gives
\[
                     X_t^z=X_t^0+t z.                \tag{SAO2}
\]
The identity survives coherent joint mesh and profile limits. It is not asserted for inconsistent choices of tied minimizers across offsets.

The original global comparison with the candidate \(v=c\) also gives
\[
 m\le D\le M_*,\qquad
 |V-C|\le\delta_b:=\sqrt{(M_*-m)/b}.                   \tag{SAO3}
\]
No source estimate or artificial exit replacement is used to obtain SAO1--3. If the field was originally specified only on a physical domain, the argument first uses its stated common extension, and its application below restricts to paths that stay in the original domain.

## 3. Apply it to the same TAS fields and original source region

For TAS,
\[
 d=2,\quad \sigma=7/4,\qquad
 H_{e,\pm}(t,x,v)=M\pm\phi_e((tv-x)/4),
\]
with \(1\le H_{e,\pm}\le2M-1\). Set \(m=1\) and \(M_*=2M-1\). These are precisely the preceding class with
\(F_\pm(y)=M\pm\phi_e(-y/4)\). The same original TAS kernel makes both source terms zero on \(Q\).

Fix \(0<T_0<T\le1\), choose \(0<R<1/8\), and then fix
\[
 b\ge16(M_*-m)/R^2,\qquad
 E=\left\{\sup_{0\le t\le T}|\sqrt2B_t|\le R/4\right\}.
\]
The event has a positive probability \(p\) independent of \(e\), and is independent of a uniformly sampled offset \(Z\in B_R\). It is used only to restrict the already adapted family.

On \(E\), SAO3 gives \(|V^{\pm,0}|\le R/2\), hence
\[
 |X_t^{\pm,0}|\le tR/2.
\]
For every \(z\in B_R\), SAO2 gives
\[
 |V^{\pm,z}|\le3R/2<1,\qquad
 |X_t^{\pm,z}|\le3tR/2<1 .
\]
Consequently both colors' selected sources remain inside the ORIGINAL source region; neither a spatial nor a velocity exit is suppressed. All their actual heights remain at most \(M_*\).

Conditionally on the common residual history, SAO2 pushes the independent uniform \(Z\) to uniform density on
\[
 B_{tR}(X_t^{\pm,0}),\qquad
 \frac{1}{|B_R|t^d}.
\]
This ball contains \(B_{tR/2}(0)\). In particular, with \(J=T_0R/4\), each actual finite-height occupation satisfies the genuine measure bound
\[
 \boxed{\quad
 \nu_{e,\pm}\ \ge\
 \frac{p}{|B_R|T^d}\,
 1_{[T_0,T]}(t)\,dt\,1_{B_J}(x)\,dx .
 \quad}                                               \tag{SAO4}
\]
The constants are uniform in \(e\); the same lower bound survives every coherent retained limit. This is actual occupation domination, not merely a statement about topological support.

## 4. Reconciliation and remaining implication

At the same fixed parameters, TAS gives on the ORIGINAL straight fan
\[
 \int_0^T\int_{B_V}
      N_R[H_{e,\pm}](t,tv,v)\,dv\,dt
                         \asymp e^{-1/4}.              \tag{SAO5}
\]
SAO4 and SAO5 coexist. The large signed-cancelling curvature on that straight trace does not produce a singular endpoint image defect in the actual proximal construction. Any proposed necessity of paying all of SAO5 before obtaining communication is therefore too strong.

The family has fixed complementary height and is uniformly Lipschitz in the target variables, as TAS already proves. It is not a native \(\alpha^{-1}\)-height separation family. The new conclusion is the exact actual-law reconciliation: this particular source-compatible failure of an absolute off-contact curvature trace estimate has explicit, uniform spatial communication.

A general native argument still needs a cancellation or geometric quantity compatible both with SAO2 and with arbitrary physical position feedback. The actual source alone has not been shown to control that quantity.
