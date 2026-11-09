# Absolute flux-Hessian absorption has a sharp critical clock

Date: 2026-11-09 UTC. Author: /root/scalar_endpoint.
Abbreviation: AFC.
Status: **auxiliary all-prior obstruction to one absolute-value proof criterion.**
This is not a native PDE counterexample or an obstruction to a signed posterior argument.

## 1. Relation to the inherited estimates

GRC, direct_gamma_resolvent_collision_hierarchy.md, blob 92222a04704dc070d83d1c82ebc90570c04ba934, already proves the upper absolute collision estimate \(C/t\) for a fixed kinetic stable reference and identifies its first Gamma stage as critical. That complete source was reread before this note. The statement below adds an exact lower-bound calibration for the scalar full flux and for the receiving-localized gauged flux AGF, blob dd9b3202636301eabad8732fd430dab4d4c6c083. It explains why an absolute second-derivative domination cannot replace EAS/AGF's signed posterior-curvature argument.

The finite segment identity is inherited from JSF/SSR. The positive full scalar primitive above order one is inherited from NAE; AGF supplies its all-order globally signed gauge and positive receiving localization. No priority is claimed for stable scaling or the general \(1/t\) semigroup scale.

## 2. An exact \(L^1\) lower bound for the additive reference

Fix \(d=1\), \(0<\sigma<2\), a constant positive row, and its stable generator \(L\). Let \(p_t\) be its probability density. Then
\[
                    \|Lp_t\|_{L^1(\mathbb R)}
                                 ={c_\sigma\over t},
             \qquad 0<c_\sigma<\infty.             \tag{AFC1}
\]
The constant includes the fixed normalization of the generator.

Indeed \(Lp_1\in L^1\): paired differences have \(L^1\) norm at most
\(\min\{4,\|p_1''\|_1|w|^2\}\), and this is integrable against the full stable measure. The fixed additive density has the required \(L^1\) second derivative. Its Fourier transform gives
\(\widehat{Lp_1}(\xi)=-c|\xi|^\sigma e^{-c|\xi|^\sigma}\), which is not zero, so the norm is strictly positive. Homogeneity and stable scaling then give AFC1. This proof does not require a separate tail asymptotic for \(p_1'\).

At a point prior, the full scalar flux \(J\), when \(\sigma>1\), satisfies
\[
                      \partial_v^2(J*p_t)=Lp_t.
\]
Hence its copied absolute Hessian has exactly the critical size \(c_\sigma/t\).

## 3. The same lower bound survives AGF's positive receiving localization

Take the incoming velocity to be zero and let
\[
          F_M(v)=\psi_M(v)\widetilde J_M(v)
\]
be AGF's positive receiving-localized gauged flux for the constant row. It is a finite positive measure of mass \(O(M^{2-\sigma})\).

Its inner flux \(J_{\le M}\) is supported in \([-M,M]\), where \(\psi_M=1\). Thus
\[
              \partial_v^2J_{\le M}
                                  =L_{\le M}\delta_0 .
\]
For each outer annulus \(a>M\), the cutoff gauged component has
\[
 \bigl\|\partial_v^2[\psi_M\widetilde B_a]\bigr\|_{\rm TV}
                                                    \le Ca^{-\sigma}.
 \tag{AFC2}
\]
To check this, use AGF's bounds on \(|v|\le2M\):
\[
 |\widetilde B_a|\le CMa^{-\sigma},\qquad
 |B_a'|\le Ca^{-\sigma}.
\]
The two cutoff terms have total masses at most
\(CM^{-2}\cdot Ma^{-\sigma}\cdot M\) and
\(CM^{-1}\cdot a^{-\sigma}\cdot M\).
The original regular second derivative and its central delta each have total variation \(O(a^{-\sigma})\). There are no additional atoms at the annulus endpoints.

Summing AFC2 gives a finite signed remainder \(R_M\), with
\[
             \partial_v^2F_M=L_{\le M}\delta_0+R_M,
                    \qquad \|R_M\|_{\rm TV}\le CM^{-\sigma}.
 \tag{AFC3}
\]
Also \(\|L_{>M}p_t\|_1\le CM^{-\sigma}\), because this is a finite large-jump operator acting on a probability density. Convolution contracts total variation. Therefore
\[
 \boxed{\displaystyle
 \|\partial_v^2(F_M*p_t)\|_1
       \ge {c_\sigma\over t}-CM^{-\sigma}.}
 \tag{AFC4}
\]
For \(0<t<cM^\sigma\), it is at least \(c'_\sigma/t\). This holds at EVERY scalar order, including the logarithmic order one.

The SAME joint kinetic copy has velocity marginal \(p_{A\tau}\) at its fixed positive amplitude \(A\). Integrating a copied phase Hessian in position gives the velocity Hessian above. Hence the full phase \(L^1\) norm is at least the velocity marginal norm, and AFC4 applies to the actual joint copy as well. No independent vertical noise is inserted.

## 4. What absolute domination would cost

Suppose a proposed all-prior source argument seeks finite positive receiving measures \(G_\tau\) of uniformly bounded mass and a scalar clock \(f(\tau)\) such that
\[
             |\partial_v^2(F_M*g_\tau)|
                                    \le f(\tau)G_\tau .
 \tag{AFC5}
\]
Then AFC4 forces
\[
                   f(\tau)\ge c/\tau
          \quad\hbox{for all sufficiently small }\tau,
\]
after adjustment by the uniform mass cap. Its integral down to zero diverges. Normalizing \(F_M\) into a subprobability and restoring its physical flux coefficient does not change this conclusion.

Thus a finite positive clock cannot be obtained by discarding the sign of the entire copied flux Hessian and charging it to a bounded-mass source. EAS/AGF avoid AFC5: their majorant uses the actual binary posterior, the paired second difference, and its negative quadratic terms. The exact negative birth/refit square in RBP must retain comparable signed information if it is to close the live current.

## 5. Native and paired-law limits of this diagnostic

The point prior is allowed in an all-prior birth theorem. It is not claimed to be a fixed positive-age native TSC law.

The distinction is concrete. For the genuine additive law at positive physical time \(s\), its velocity marginal is \(p_s\); after copy the full operator is applied to \(p_{s+A\tau}\). Its absolute norm is \(c/(s+A\tau)\), which stays bounded as \(\tau\downarrow0\) at fixed \(s>0\). A native argument using genuine history may therefore improve on the all-prior diagnostic; AFC does not rule that out.

Moreover, give the point prior two nondegenerate tags with identical conditional laws. Their copied posterior is constant, so the exact binary residual current is zero even while AFC1 diverges. The auxiliary absolute Hessian is therefore strictly stronger than the relevant posterior current. That pair does not have the native near-perfect common decoder required by a contradiction sequence, and no such decoder or original source-compatible sharp field is manufactured here.

AFC excludes precisely the uniform absolute-value domination route in AFC5. It does not refute AGF, RBP, the native temporal bridge, common occupation, or the target Hölder estimate.

