# Native Bellman work reduces the reproducer defect to an actual residual quadratic form

Date: 2026-11-13 UTC. Author: /root/smooth_baseline.
Abbreviation: **NHR**, version 1.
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

Thus BTR's full retained physical inequality reduces to controlling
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
