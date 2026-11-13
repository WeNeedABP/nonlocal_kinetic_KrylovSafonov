# Native Bellman work reduces the reproducer defect to an actual residual quadratic form

Date: 2026-11-13 UTC. Author: /root/smooth_baseline.
Abbreviation: **NHR**, version 2.
Status: proved auxiliary reduction, pending independent audit. The sign of
the resulting quadratic form is not established.

Exact sources:
- NGB v2 2c07b3240b5265ba83bfe59e03f373e114d57ef8,
  especially NGB20--21 (SAME continuous Bellman field, full D_g work
  and full actual jump energy);
- BTR v1 701e3a868a5ce6d18a5b363f59aeb35094ea7d26,
  especially BTR10--12;
- BTR-U v2 49bf86b86b85dc08703200a2a3753f6cdb52e1de;
- JBP v1 8435117a14ed78899841d99957ccb64c3d01d5e1;
- SPC v1 1e1b06e24fc87de902e1325ee228a517ba72051d, SPC6--7;
- GSR 3e8d0d10144da0b1b380ba4f0c4e7e58f1cf2cf4.

## 1. Keep both ground states and the constant cancellation explicit

Let q_s be the same original even smooth baseline. Denote the old
Student ground by g_S and its natural row by
\[
 Q_S(t,x,v,w)=q_s(t,x,v,w){g_S(v+w)\over g_S(v)} .
\]
Let F be the SAME NGB limiting Bellman field, 0<=F<=1. Write
\[
 D_{g_S}F(w)=
 {g_S(v+w)[F(v+w)-F(v)]
       +g_S(v-w)[F(v-w)-F(v)]\over g_S(v)} ,
\]
\[
 A_{g_S}F=\int |D_{g_S}F(w)|\,\nu(dw),\qquad
 \Gamma_S F=\int Q_S(w)|F(v+w)-F(v)|^2\,\nu(dw).
 \tag{NHR1}
\]
Time and position are frozen in these velocity formulas.

This definition annihilates constants EXACTLY. It is not
g_S(v)^(-1) delta_w^2(g_S F) by itself. Rather
\[
 D_{g_S}F
 ={\,\delta_w^2(g_S F)-F(v)\delta_w^2 g_S\,\over g_S(v)} .
 \tag{NHR2}
\]
Thus no unremoved ground potential enters any claim below.

On the unchanged natural law NGB20 proves
\[
 E^S\int[A_{g_S}F+\Gamma_S F]\,dt\le C d_j.             \tag{NHR3}
\]
The original finite first-source measure and its full continuation are
those used in JBP/BTR-U. The endpoint-g_S change has a bounded potential
on the fixed horizon.

At a hidden parent and fixed auxiliary samples, JBP's other ground is
\[
 G(v)=g_0(v)h(x+\tau v+\epsilon Z),
 \quad g_0(v)=e^{-\langle v\rangle^\beta},
 \quad h(y)=e^{-\langle y\rangle^\beta},
 \quad0<\beta<1 .
\]
Let \(\widehat Q=q_sG(v+w)/G(v)\), with its actual canonical small
drift. All first log derivatives of G and g_S are uniformly bounded
when 0<=tau<=H. These bounds are uniform in x,v,Z and epsilon.
Moreover
\[
 G(v)\le C g_S(v).                                    \tag{NHR4}
\]

## 2. The frozen small generator of F is paid

At points where NHR1 is finite, define the small generator by symmetric
physical truncation:
\[
 L_{\widehat Q}^{sm}F
 =\lim_{\rho\downarrow0}
     \int_{\rho<|w|\le1}
       [F(v+w)-F(v)]\widehat Q(w)\,\nu(dw).
\]
For smooth tests this is exactly the compensated small generator with
its canonical drift. No derivative of the limiting F is being assumed.

Evenness of q_s and NHR1 give the absolutely convergent paired identity
\[
 L_{Q_S}^{sm}F
 ={1\over2}\int_{|w|\le1}q_s(w)D_{g_S}F(w)\,\nu(dw),
 \qquad |L_{Q_S}^{sm}F|\le C A_{g_S}F.                  \tag{NHR5}
\]
For |w|<=1, bounded log derivatives give
\[
 \left|{G(v+w)\over G(v)}
              -{g_S(v+w)\over g_S(v)}\right|\le C|w|.
\]
The lower small Q_S bound and Cauchy--Schwarz imply
\[
 \int_{|w|\le1}|w|\,|\Delta_wF|\,\nu(dw)
 \le C(\Gamma_S F)^{1/2}
       \left(\int_{|w|\le1}|w|^2\nu(dw)\right)^{1/2}.
\]
Consequently the difference between the two small generators is
absolutely convergent, and
\[
 |L_{\widehat Q}^{sm}F|
 \le C A_{g_S}F+C(\Gamma_S F)^{1/2}.                    \tag{NHR6}
\]
The constants contain no classical derivative of F or W_j.

This argument uses the actual canonical drift, through symmetric PV.
It does not drop the odd part of either transformed row.

## 3. The complete Gevrey receiver term is paid by the SAME full energy

Let H_v(w) be SPC/JBP's frozen reproducer kernel for the ground G.
Its verified bounds are
\[
 \int H_v=0,\qquad |H_v(w)|\le C e^{-c|w|^\gamma},
 \qquad \beta<\gamma<1 .
\]
The Student Peetre bound and ellipticity give, for ALL physical marks,
\[
 Q_S(v,w)\ge c\langle w\rangle^{-m},
 \qquad m=d+\sigma .
\]
Therefore
\[
 \sup_{v,x,Z,\tau}
 \int { |H_v(w)|^2\over Q_S(v,w)|w|^{-d-\sigma}}\,dw
 \le C.                                               \tag{NHR7}
\]
Near zero its reciprocal density behaves like |w|^(d+sigma);
at infinity the Gevrey exponential dominates the fixed polynomial.
No receiving mark is truncated.

Cauchy--Schwarz now gives directly
\[
 \left|\int [F(v+w)-F(v)]H_v(w)\,dw\right|
 \le C(\Gamma_S F)^{1/2}.                              \tag{NHR8}
\]
In particular no separate changed-law or fabricated receiver fidelity
is required for this step.

With BTR's linear frozen residual
\[
 \mathfrak D_v f
 =L_{\widehat Q}^{sm}f(v)
      -\int[f(v+w)-f(v)]H_v(w)\,dw ,
\]
we have proved the pointwise occupation-a.e. estimate
\[
 \boxed{\quad
 |\mathfrak D_v F|
       \le C A_{g_S}F+C(\Gamma_S F)^{1/2}.
 \quad}                                               \tag{NHR9}
\]
The paired PV above specifies its meaning for the continuous limiting
Bellman field. All equalities are ordinary classical identities before
that limit. NGB20, rather than an assumed uniform full curvature bound
for the classical annular sequence, justifies the limiting definition.

## 4. Integrate on the EXACT JBP weighted observation

The actual endpoint-weighted joint law is
\[
 d\mathcal N
  ={g_0(V)h(\mathsf F)\over a_0}\,
       d(M_t\otimes\rho(Y)dY\otimes\varphi(Z)dZ),
 \quad
 \mathsf F=X+\tau V+\epsilon Z,\quad D=V-Y .
\]
Here M_t is the original full first-source population, not a
new natural law for G. By NHR4 and the old bounded-potential
endpoint-g_S comparison,
\[
 \int_{\mathcal I}E_{\mathcal N}A_{g_S}F\le C d_j,\qquad
 \int_{\mathcal I}E_{\mathcal N}\Gamma_S F\le C d_j.
\]
The finite characteristic/horizon integration domain \(\mathcal I\)
has structurally bounded total mass. Cauchy--Schwarz in this actual
measure and NHR9 yield
\[
 \boxed{\quad
 \int_{\mathcal I}E_{\mathcal N}|\mathfrak D_V F|
           \le C(d_j+\sqrt{d_j}).
 \quad}                                               \tag{NHR10}
\]
The constant is independent of the bounded predictor dictionary.
It is also uniform over tau in the fixed bounded horizon and over
the auxiliary Gaussian parameter in this estimate. The separate
BTR-U approximation constants retain their stated floor dependence.

## 5. The remaining covariance is an actual residual quadratic form

Let Phi be a member of BTR-U's fixed finite bounded dictionary, and
freeze it in physical velocity:
\[
 \widehat\Phi(v)=\Phi(x+\tau v+\epsilon Z,v-Y),\qquad
 e(v)=F(t,x,v)-\widehat\Phi(v).
\]
Both values belong to [0,1], so |e|<=1. The same paired definition
makes D e meaningful occupation-a.e.; linearity gives
\[
 \mathfrak D\widehat\Phi=\mathfrak D F-\mathfrak D e.
\]
BTR-U's fixed-dictionary label replacement and NHR10 then imply
\[
 \begin{split}
 \int_{\mathcal I}E_{\mathcal N}
     [(I-\Phi)\mathfrak D\widehat\Phi]
 &=-\int_{\mathcal I}E_{\mathcal N}[e\,\mathfrak D e]\\
 &\quad+O\!\left(C_{\mathcal D}d_j+d_j+\sqrt{d_j}\right).
 \end{split}                                         \tag{NHR11}
\]
All expectations and the active model use the SAME observation law.
The estimate is uniform over that fixed finite dictionary and hence
also applies to its a.e. active envelope minimizer. A deterministic
bounded comparison factor such as e^(-C tau) can be inserted throughout.

At this point BTR's large receiving form still has target I; it has
NOT silently been changed to a field-receiver form. Thus BTR's full
retained physical inequality reduces to controlling
the sign/size of
\[
 \mathfrak Q_{\mathcal D}
       =-2\int_{\mathcal I}E_{\mathcal N}[e\,\mathfrak D e],
 \tag{NHR12}
\]
together with its existing negative small square and full large
receiving loss. This is a quadratic form of the ACTUAL regression
residual, not a generic arbitrary bounded predictor defect.

There is NO assertion that NHR12 is favorable. D need not be symmetric
in the actual occupation measure. Even for a constant row and a
translation-invariant reference, the high-pass part has a dissipative
Fourier sign, so -<e,De> is generally nonnegative. A naive integration
by parts or removal of the negative physical forms would not close
the ledger.

For polynomial predictors D Phi=0 exactly, and NHR11 is consistent
with the original SPC cancellation. Enlarging to a dense bounded
class transfers the unresolved issue into this quadratic form.
The observed-posterior normal equation alone does not sign it.

## 5a. Transfer the retained forms to TRUE F-receiver residuals

This additional step keeps every physical mark. Let
\[
 \Gamma_{\widehat Q,sm}e
   =\int_{|w|\le1}\widehat Q(w)|e(v+w)-e(v)|^2\nu(dw),
 \qquad
 {\cal R}_{\widehat Q,lg}(e)
   =\int_{|w|>1}\widehat Q(w)|e(v+w)|^2\nu(dw).
\]
The second quantity is a receiving squared residual, not a squared
increment. In particular e(v+w) uses BOTH the actual field receiver
F(t,x,v+w) and the shifted predictor
Phi(x+tau(v+w)+epsilon Z,v+w-Y).

For the small square, the elementary inequality
\[
 |\Delta\widehat\Phi|^2
   =|\Delta F-\Delta e|^2
   \ge\tfrac12|\Delta e|^2-|\Delta F|^2
\]
and the uniform small-row comparability \(\widehat Q\le C Q_S\)
give, after exact endpoint weighting,
\[
 -\tfrac12\int_{\mathcal I}E_{\mathcal N}
                    \Gamma_{\widehat Q,sm}\widehat\Phi
 \le-\tfrac14\int_{\mathcal I}E_{\mathcal N}
                    \Gamma_{\widehat Q,sm}e+C d_j .       \tag{NHR13}
\]

For the ENTIRE large receiving form, the original endpoint weight
cancels its outgoing denominator:
\[
 G(v)\widehat Q(v,w)=q_s(v,w)G(v+w)
 \le C q_s(v,w)g_S(v+w)
 =C g_S(v)Q_S(v,w).                                    \tag{NHR14}
\]
The constant is uniform in all auxiliary samples, since h<=1 and
g_0<=C g_S. No uniform upper bound for the full outgoing
\(\widehat Q\) rate is being assumed.

There is a sharper native receiver estimate than a square-root bound.
For binary I and 0<=F<=1, |F-I| is affine in F. Hence
\[
 \begin{split}
 \int_{|w|>1}Q_S(w)|I-F(v+w)|\,\nu(dw)
  ={}&\lambda_{S,lg}(v)|I-F(v)|\\
   &+{1-2I\over2}\int_{|w|>1}q_s(w)D_{g_S}F(w)\nu(dw).
 \end{split}                                          \tag{NHR15}
\]
The old full large rate is structurally bounded. Evenness of q_s and
the symmetric domain justify the last paired identity; NHR2 again
removes the constant ground potential. Therefore the NONNEGATIVE
left side is bounded above by
C|I-F(v)|+C A_(g_S)F(v).
Its time integral on the actual old natural law is O(d_j).

For each bounded predictor receiver,
\[
 \big||I-\widehat\Phi(v+w)|^2
       -|F(v+w)-\widehat\Phi(v+w)|^2\big|
 \le2|I-F(v+w)|.
\]
NHR14--15 and the bounded-potential original/natural comparison imply
\[
 \int_{\mathcal I}E_{\mathcal N}
 \left|{\cal R}_{\widehat Q,lg}(I,\widehat\Phi)
                    -{\cal R}_{\widehat Q,lg}(e)\right|
 \le C d_j.                                           \tag{NHR16}
\]
This is linear native error, independent of dictionary derivatives.
The integrability is literal: after endpoint cancellation,
q_s G(v+w)<=C and the full |w|>1 Levy mass is finite. Thus no
receiving tail has been discarded.

The sender risk also transfers with O(d_j), by
\[
 \big||I-\Phi|^2-|F-\Phi|^2\big|\le2|I-F|.
\]
Combining NHR11, NHR13 and NHR16 with BTR11 yields the following
integrated upper bound for the ORIGINAL nonconservative physical
action, still with its original I-target test on the left:
\[
 \begin{split}
 &\int_{\mathcal I}E_{\mathcal N}
       [-G^{-1}L_{q_s}(G(I-\widehat\Phi)^2)]\\
 &\quad\le C\int_{\mathcal I}E_{\mathcal N}|e|^2
       -\tfrac14\int_{\mathcal I}E_{\mathcal N}
                                \Gamma_{\widehat Q,sm}e
       -\tfrac12\int_{\mathcal I}E_{\mathcal N}
                                {\cal R}_{\widehat Q,lg}(e)\\
 &\qquad\quad
       -2\int_{\mathcal I}E_{\mathcal N}[e\,\mathfrak D e]
       +O(C_{\mathcal D}d_j+d_j+\sqrt{d_j}).
 \end{split}                                          \tag{NHR17}
\]
No equation for the limiting F is inserted into this left side.
The physical small and complete large residual forms are now explicit.
An exact kinetic/current calculation would still have to keep its
original source and envelope terms. NHR17 alone does not sign the
remaining quadratic form.

## 6. Scope and order

Fix the observation floors, finite model dictionary and its tolerance.
Use the SAME NGB continuous field obtained after its annular control
limits at each native classical stage. The paired/energy estimates
above require no limiting classical equation. Remove the original
classical/exit errors at fixed alpha, then send alpha to zero with
the dictionary fixed. The error in NHR11 vanishes.

This is a new auxiliary current reduction, not a solution of BTR's
covariance or of LCP/LFT's intermediate-age fine trace. In particular it
does not transfer the sharp spatial modulus of W/theta to F.

Provenance: this reduction arose while checking whether actual native
curvature, rather than an arbitrary scalar pulse, can pay a source
trace. /root requested an explicit check of the ground-state constant
cancellation; NHR1--2 supply it before any small-generator estimate.

Version record: v1 a8bb5ec4e942d29f4d49ce7e92085499cf7034c3 is preserved.
Version 2 adds Section 5a, at /root's suggestion, explicitly transferring
the retained I-target physical forms to the TRUE same-F receiver
residuals. The large receiver payment is sharpened from a possible
Cauchy--Schwarz square-root cost to O(d_j) using NGB's full D_g work.
The original generator estimate and the unresolved quadratic sign are
unchanged.
