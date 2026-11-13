# Joint ballistic polynomial regression has no transport current

Date: 2026-11-13 UTC. Authors: /root (construction), with independent
derivation by /root/native_communication.
Abbreviation: **JBP**, version 1.
Status: exact no-transport polynomial ledger and positive source face;
independent audit requested. The fine polynomial-approximation gate is OPEN.

This is a different regression experiment from PGRS/SPC-G.
Its predictors are GLOBAL joint polynomials in two ballistic observations,
with coefficients depending on the known parameters, not on a continuous
output coordinate. A second subexponential endpoint weight supplies all
joint moments without adding a transport reaction.

## 1. Common physical time, actual first births, and fixed noise

At one fixed GSM classical stage use the unchanged ORIGINAL common
even row q and its complete continuation P^orig_(s,t). Keep the genuine
original first-source strip [a,b] and actual product births
\[
 B_s^{orig}(dx,dv,di)=m_{s,i}(dx)r_0(v)dv.
\]
Define the common-time population with original birth S LATENT:
\[
 M_t=\int_a^{\min(t,b)}B_s^{orig}P^{orig}_{s,t}\,ds,\qquad M_a=0.
 \tag{JBP1}
\]
The forward equation is
\(\partial_tM_t=A_t^*M_t+1_{(a,b)}B_t^{orig}\).
The source is literal and all later marks, companion branches, and
true native exit conventions remain in the original continuation.

Fix T in a buffered interval [T_-,T_+] with b<T_-, and put
t=T-tau. Let independent
\[
 Y\sim\rho,\qquad Z\sim N(0,\mathrm{Id})
\]
be fixed auxiliary samples. Here rho is a positive bounded smooth
probability density with all polynomial moments, for example
rho(y)=c exp(-<y>). Fix epsilon>0 and observe
\[
 F=X_t+\tau V_t+\epsilon Z,\qquad D=V_t-Y.
 \tag{JBP2}
\]
Neither Y nor Z nor the original birth S is revealed separately.
Only the actual common time, equivalently (T,tau), is a known parameter.

Choose 0<beta<1 and
\[
 g(v)=e^{-\langle v\rangle^\beta},\qquad
 h(f)=e^{-\langle f\rangle^\beta},\qquad
 a_0=\int r_0(v)g(v)dv>0 .
\]
Define the finite weighted observation law by the actual expectation
\[
 E_{\mathcal N_{T,\tau}}\Phi(F,D,I)
 =a_0^{-1}E_{M_t,Y,Z}
       [g(V_t)h(F)\Phi(F,D,I)] .
 \tag{JBP3}
\]
This is a positive parameterized endpoint/observation weighting of
the original law. It is NOT asserted to be a new conservative path law.
All risks below are homogeneous in its possibly varying finite mass.

## 2. Why no transport or copy derivative remains

For fixed Y,Z and a fixed polynomial test of (F,D), the reverse
parameter derivative of F is V, while reverse physical transport
contributes -V. Thus they cancel EXACTLY:
\[
 (\partial_\tau-v\cdot\nabla_x)
       [x+\tau v+\epsilon Z]=0 .
\]
D=v-Y has no explicit tau or x dependence. The same cancellation applies
to h(F). The Gaussian epsilon is fixed along the characteristic and
therefore has no separate scale generator.

Equivalently, in forward physical time with tau=T-t,
\[
 (\partial_t+v\cdot\nabla_x)
       [g(v)h(x+(T-t)v+\epsilon Z)]=0.
 \tag{JBP4}
\]
There is no transport reaction caused by this weight. Velocity jumps
still change BOTH observations:
\[
 (F,D)\longmapsto(F+\tau w,D+w).
 \tag{JBP5}
\]
Those jumps are fully retained in the collision calculation below.

## 3. Uniform SPC inequality for the frozen product ground

For fixed (T,tau,x,Z), define a velocity function
\[
 \widehat g(v)=g(v)h(x+\tau v+\epsilon Z).
\]
On a fixed horizon tau<=H it obeys, uniformly in x,Z,epsilon and tau,
\[
 |\nabla_v\log\widehat g|+|D_v^2\log\widehat g|\le C_H,
\]
\[
 \frac{\widehat g(v+w)}{\widehat g(v)}
       \ge \exp[-(1+H^\beta)|w|^\beta].
 \tag{JBP6}
\]
These are the same elementary subadditivity and bounded-log-derivative
bounds as SPC, once for each factor. The small potential is uniformly
bounded after even pairing. The large potential is the full natural
rate minus the bounded ORIGINAL large rate.

For a joint polynomial p(f,d) of total degree at most N, freeze x,Y,Z
and put
\[
 \widehat p(v)=p(x+\tau v+\epsilon Z,v-Y).
\]
This is a velocity polynomial of degree at most N. SPC's Gevrey
reproducing proof, with one decay exponent beta<gamma<1, now applies
uniformly to the frozen product ground. Its weighted kernel norm uses
the lower bound in JBP6 and the same gamma>beta tail domination.
Hence, with ONE C_H independent of N and p,
\[
 \boxed{\quad
 -\widehat g(v)^{-1}L_q[
            \widehat g(i-\widehat p)^2](v)
 \le C_H|i-\widehat p(v)|^2
      -\tfrac12\widehat\Gamma_{sm}\widehat p(v)
      -\tfrac12\widehat{\mathcal R}_{lg}(i,\widehat p;v).
 \quad}
 \tag{JBP7}
\]
Here the algebraic row is
\(\widehat Q(v,w)=q(v,w)\widehat g(v+w)/\widehat g(v)\);
the small form uses the full polynomial difference at JBP5, and
the large receiving form uses \(|i-\widehat p(v+w)|^2\).
This row is used for the exact weighted-generator algebra, not silently
substituted for the original physical law.

The large receiving rate cancels with the reaction BEFORE integration,
exactly as in SPC. One must not drop h(F+tau w) from the receiving ground.

## 4. All joint moments and the global finite-degree envelope

For every finite k,l,
\[
 \sup_{T,\tau}
 E_{\mathcal N_{T,\tau}}[|F|^k|D|^l]<\infty
 \tag{JBP8}
\]
on the fixed physical strip. Indeed
\[
 |F|^k h(F)\le C_k,\qquad
 |v|^l g(v)\le C_l,\qquad |v-Y|^l\le C_l(|v|^l+|Y|^l),
\]
and rho has all moments. This argument needs NO high unweighted X
moment and no high unweighted original V moment. The bounds scale
with the finite mass of M_t.

Let p_N(F,D) be the GLOBAL joint polynomial least-squares predictor
of I under JBP3, and write
\[
 R_N=I-p_N(F,D),\qquad
 E_N(T,\tau)=E_{\mathcal N_{T,\tau}}R_N^2 .
 \tag{JBP9}
\]
At every t>a and epsilon>0 its moment Gram matrix is positive definite:
for each actual parent phase the Gaussian produces a positive F density,
rho produces a positive D density, and h(F)>0. Thus the joint density
is positive everywhere. The finite coefficient vector is locally
bounded and locally absolutely continuous in tau on positive strips.

Global legality is simpler here than in SPC-G, because coefficients do
not depend on an unbounded output coordinate. At each fixed degree and
compact parameter strip, for frozen x,Y,Z the COMPLETE original test
\[
 v\longmapsto \widehat g(v)[i-\widehat p(v)]^2
\]
and its first two v derivatives are bounded uniformly in x,v,Z, with
a bound polynomial in Y. The factors g and h absorb every polynomial
in v and F, including their derivatives. The original stable generator
of this bounded C^2 test is uniformly bounded by the same polynomial
in Y, so the full original expectation is absolutely integrable.
The same bounds apply to the literal product source.

Differentiate the finite moment-matrix minimum. Coefficient derivatives
vanish against the joint polynomial normal equations. JBP4 removes
the entire transport term. The exact GLOBAL combined identity is
\[
 \begin{split}
 \partial_\tau E_N(T,\tau)
 ={}&E_{\mathcal N_{T,\tau}}
      \{-\widehat g(V)^{-1}
                  L_q[\widehat g(i-\widehat p)^2](V)\}\\
 &-1_{(a,b)}(T-\tau)\,\mathcal S_{N,T}(\tau),
 \end{split}
 \tag{JBP10}
\]
where the bracket uses the actual hidden x,Y,Z and
\[
 \mathcal S_{N,T}(\tau)
 =a_0^{-1}E_{B_{T-\tau}^{orig},Y,Z}
       [g(V)h(F)|I-p_N(F,D)|^2]\ge0 .
 \tag{JBP11}
\]
No posterior or field is changed in this source loss.

The retained small and large forms are globally finite at each fixed
degree. For the large receiving form,
\[
 \widehat g(v)\widehat Q(v,w)
      |i-\widehat p(v+w)|^2
 =q(v,w)\widehat g(v+w)|i-\widehat p(v+w)|^2,
\]
whose receiving test is uniformly bounded by a polynomial in Y.
The ORIGINAL large-mark measure is finite. The small form follows
from a first-difference polynomial bound and
int_(|w|<=1)|w|^2 nu<infinity. This finiteness does not assert
separate integrability of every formal full-Gamma/reaction split.

Applying JBP7 gives the global upper ledger
\[
 \boxed{\quad
 \partial_\tau E_N
 \le C_H E_N-\tfrac12\mathcal D_{N,sm}
                -\tfrac12\mathcal R_{N,lg}
                -1_{(a,b)}(T-\tau)\mathcal S_{N,T}.
 \quad}
 \tag{JBP12}
\]
There is NO regression transport term and NO N-dependent clock.

## 5. Zero initial face and the literal positive source obligation

At t=a, M_a=0 and
\[
 E_N(T,T-a)=0.
 \tag{JBP13}
\]
The usual bounded first-source intensity gives M_t(1)<=C(t-a).
JBP8 and \(E_N\le\mathcal N_{T,\tau}(1)/4\) justify reaching this
endpoint from t>a.

The weighted source observation conditional on its original x has
joint density
\[
 K_{\tau,\epsilon}(x;f,d)
   =h(f)\tau^{-n}E_Z\!\left[
       \eta_g\!\left(\frac{f-x-\epsilon Z}{\tau}\right)
       \rho\!\left(\frac{f-x-\epsilon Z}{\tau}-d\right)
                    \right],
 \quad \eta_g=r_0g/a_0.
 \tag{JBP14}
\]
On fixed compact x,f,d, epsilon<=1, and
\(T_--b\le\tau\le T_+-a\), restrict |Z|<=1 to get a uniform positive
lower bound. The same density is bounded above there, uniformly in
epsilon, since tau stays away from zero and eta_g,rho are bounded.

Thus the unchanged genuine two-color spatial source masses yield
\[
 \int_{T_-}^{T_+}\int_{T-b}^{T-a}
       \operatorname{Risk}(I\mid F,D
                    \text{ under the weighted source})\,d\tau\,dT
       \ge c_{\rm source}>0 .
 \tag{JBP15}
\]
The source loss JBP11 is at least this full Bayes risk for EVERY
polynomial predictor and EVERY degree. The multiplier h(f) is kept
in JBP14; it is bounded below on the compact observation set used
for this lower bound. No source-mass preservation under h is asserted.

Multiply JBP12 by e^(-C_H*tau) and integrate from a fine tau_f to T-a.
The zero initial face gives
\[
 \int_{\tau_f}^{T-a}e^{-C_H\tau}
      1_{(a,b)}(T-\tau)\mathcal S_{N,T}d\tau
       \le e^{-C_H\tau_f}E_N(T,\tau_f).
 \tag{JBP16}
\]
The other nonnegative forms were only moved to the left and then
discarded with their favorable signs. Integrating T and using JBP15
gives a fixed positive LOWER bound for the averaged polynomial fine
risk, for every N, as long as tau_f<T_--b.

## 6. What the native fine classifier actually proves

The SAME ordinary spatial decoder theta_alpha has linear integrated
fidelity under the endpoint-g weighted original population by SPC19
and the old Student comparison. Since h<=1, the same nonnegative
fidelity bound remains true after the JBP3 observation weight.

For epsilon<=tau_min<=tau,
\[
 F-X=\tau V+\epsilon Z
\]
has the required fixed positive displacement moment at scale tau,
under the endpoint-g law. The native separated-level classifier of
theta_alpha(t,.) is a bounded measurable function of the observed F
and known actual time t. The usual LFB/HBA layer cake therefore gives
\[
 \int_{z_0}^{\min(c_f/\alpha,\log(1/\tau_{\min}))}
       \int_{T_-}^{T_+}
       B_{\rm full}(T,e^{-z})\,dT\,dz\le C,
 \tag{JBP17}
\]
where B_full is the UNRESTRICTED Bayes risk conditional on (F,D)
under JBP3. One can bound the chosen classifier's weighted loss by
the same endpoint-g loss BEFORE inserting h, so no unproved
moving-prior threshold substitution is hidden.

This does NOT bound E_N from above. Its predictor class is now only
global joint polynomials. Let u=E[I|F,D] under the actual weighted law
and let H_poly be the L2 closure of all joint polynomials. Exactly,
\[
 E_N=B_{\rm full}
          +\inf_{p\in\mathcal P_N}\|u-p\|_{L^2(\mathcal N)}^2,
\]
\[
 E_\infty:=\lim_NE_N
       =B_{\rm full}+\operatorname{dist}_{L^2(\mathcal N)}
                                      (u,H_{\rm poly})^2 .
 \tag{JBP18}
\]
The last term is the precise remaining fine-approximation defect.

A sufficient closing premise would be a sequence of deterministic fine
floors tau_f, positive epsilons <=tau_f, and finite degrees N such that
\[
 \int_{T_-}^{T_+}E_N(T,\tau_f)\,dT\longrightarrow0
\]
in the prescribed native limit. JBP16 forbids it. Alternatively an
integrated logarithmic estimate for the polynomial defect in JBP18,
small enough to extract such a fine face, would close this route.
Neither premise is proved here.

All moments, a positive smooth joint density, and local polynomial
approximation do not establish this premise for a subexponential
weight. As a generic calibration, take a positive subexponential
density w and a nonzero Gevrey inverse Fourier transform psi whose
Fourier support avoids zero and whose decay exponent is larger than
the exponent of w. Then psi/w is in L2(w), is nonzero, and is
orthogonal to every polynomial because all moments of psi vanish.
This is a nondensity example, not a claim that the actual JBP prior
or its native binary posterior realizes that example.

## 7. Why a Gaussian h does not preserve the uniform Gevrey proof

Replacing h(f) by e^(-|f|^2) could improve moment determinacy, but
it changes the physical proof. At any fixed tau>0 and frozen x,Z,v,
the receiving ground then has a Gaussian upper tail in w:
\[
 \widehat Q(v,w)\le C_{x,Z,v,\tau}e^{-c\tau^2|w|^2}
\]
for large |w|, up to a harmless adjustment of constants.

SPC's small-generator reproducing kernel H_v has compact Fourier
support, since it is a frozen small generator applied to psi with
compact Fourier support. It is nonzero because that generator is
nondegenerate and psi_hat=1 near zero. If the Gaussian-weighted
kernel norm required by the SPC Cauchy--Schwarz argument were finite,
H_v would have Gaussian weighted L2 decay. Its Fourier transform
would then extend to an entire function. An entire function with
compact real Fourier support is identically zero by the identity
theorem, a contradiction. Equivalently, no integrable Gaussian-decay
reproducer can have Fourier transform identically one near zero
and vanish outside a compact frequency set.

Thus the uniform Gevrey mechanism in JBP7 is lost with Gaussian h.
This argument does not exclude a different physical estimate, but
such an estimate must be proved. Compact support of h likewise cannot
be inserted into the positive-tail weighted reproducer for free.

The new reduction has therefore removed transport at the price of
an explicit polynomial fine-approximation obligation. The exact
original Hölder target remains unresolved.

Exact dependencies:
- SPC 1e1b06e24fc87de902e1325ee228a517ba72051d and its audit
  3a29c1e0905034fa5076f0f29f3d6a774a54cfdd.
- SPC-G e489322fab3867442e0928e481de3d1d6f650e41 and its audit
  2a0fef3c532d21c6a61c37103b1269a33454da73.
- HBA 1a995bcfbe23f20babad874b4c5dd4c7a3b847aa.
- NLA v2 a0b78dd9cf86ae5c47327a3028c7754b878fd8e9 and GSR
  3e8d0d10144da0b1b380ba4f0c4e7e58f1cf2cf4, through the unchanged
  original cohort and SPC19's endpoint fidelity domination.
- LFB c70dd6a3dca90da8b3718f11048982872a779bbe for the sharp native
  level-set classifier, used only for unrestricted risk JBP17.

Provenance: /root proposed the joint ballistic polynomial experiment and
the additional h(F) weight. The author reconstructed the frozen product
ground, global combined-generator legality, source density, exact
polynomial-closure defect, and Gaussian-reproducer obstruction.
