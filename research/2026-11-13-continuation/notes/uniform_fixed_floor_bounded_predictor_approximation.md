# Uniform bounded predictors at a fixed observation floor

Date: 2026-11-13 UTC. Author: /root/native_communication.
Abbreviation: **BTR-U**, version 2.
Status: auxiliary uniform approximation and native-label replacement;
independent audit requested. The remaining posterior covariance is open.

This supplements BTR v1, 701e3a868a5ce6d18a5b363f59aeb35094ea7d26.
It makes one order-of-limits point precise: at a FIXED positive Gaussian
floor, the bounded nonlinear predictor model need not depend on the
native classical index or on alpha. Its fixed test constants can
therefore multiply a vanishing native error legitimately.

## 1. Uniform original populations on a buffered fine strip

Use the SAME JBP original first-source population M_t and its weighted
joint observation
\[
 F=X_t+\tau V_t+\epsilon Z,\qquad D=V_t-Y,\qquad
 d\mathcal N=a_0^{-1}g(V_t)h(F)\,d(M_t\otimes\rho\otimes\varphi).
 \tag{BTU1}
\]
Here g,h are JBP's fixed subexponential weights, and
rho(y)=c exp(-<y>). Let T range in its fixed interval and restrict
tau to a fixed positive compact interval on which t=T-tau lies
AFTER the entire first-source strip [a,b], with a fixed buffer.
Fix epsilon>0 before the native limit.

On this strip the original population has:
\[
 m_*\le M_t(1)\le m^*,\qquad
 \int (|x|^\beta_0+|v|^\beta_0)\,dM_t\le C,
 \quad 0<\beta_0<\min(1,\sigma).                          \tag{BTU2}
\]
These bounds are uniform in the native classical index and alpha.
The positive lower mass is the already present genuine source mass;
the original conservative continuation preserves it. For the moment
bound, original q is even and bounded above by a structural constant.
Its compensated small martingale has bounded square bracket, its
large-jump beta_0 moment is bounded because beta_0<sigma, and the
original Student receiver has the required moment. The original pre-source path starts in the fixed compact native
anchor region and has the same uniform maximal beta_0 moment on the
fixed horizon. For a genuine FIRST source, its selected multiplicity
is at most one. Hence its spatial beta_0 moment is bounded directly by
that original pre-source path supremum, without discarding any first
birth. The source changes velocity only, so its receiver X is the
same X. If an existing compact sender gate is already part of the
retained cohort, that stronger convention also suffices; no NEW
restriction is imposed here. After birth X'=V, and the original
product receiver has the stated beta_0 moment. These observations
give BTU2 for the full retained first-source population.

Consequently there is one phase radius R_0 such that
\[
 M_t\{|x|+|v|\le R_0\}\ge m_*/2                         \tag{BTU3}
\]
throughout this buffered strip. No density for M_t is asserted.
The fixed compact-mass property BTU3 is the precise input needed below.

## 2. Uniform smoothness of the OBSERVED posterior on compact sets

The exact colored joint densities are
\[
 p_i(f,d)
  ={h(f)\over a_0}
      \int g(v)\rho(v-d)
          \varphi_\epsilon(f-x-\tau v)\,M_{t,i}(dx,dv).
 \tag{BTU4}
\]
Every fixed derivative in f,d is bounded uniformly over all f,d
and all native stages, with a constant depending on epsilon and
the derivative order. Indeed derivatives of rho and of the Gaussian
are bounded, as are the required derivatives of h, and M_t has
uniform finite mass. No derivative of the physical coefficient q
or of its transition law appears.

On each fixed observation box K_R=[-R,R]^(2n), BTU3 gives
\[
 p_0+p_1\ge c_{R,\epsilon}>0.                           \tag{BTU5}
\]
Restrict the parent integral to |x|+|v|<=R_0. On that set,
g(v), rho(v-d), h(f), and the Gaussian have positive uniform
lower bounds for (f,d) in K_R and tau in the fixed compact range.
Thus the binary posterior
\[
 u(f,d)=p_1/(p_0+p_1)
\]
has a uniform Lipschitz bound L_(R,epsilon) on K_R, independent of
the native stage. Higher compact derivative bounds follow as well.
Only the observation is smoothed; the physical row and actual
parent population remain unchanged.

The weighted observation laws are also UNIFORMLY tight. In fact
\[
 \mathcal N\{|F|>R\}\le C\sup_{|f|>R}h(f)\longrightarrow0.
\]
For |D|>R, use |V|>R/2 or |Y|>R/2. The first term is bounded by
C sup_(|v|>R/2) g(v), and the second by C P(|Y|>R/2).
These bounds use only total mass and the fixed auxiliary density.
They do not require high original X or V moments.

## 3. One finite saturated-polynomial dictionary works uniformly

For every desired squared error delta>0, there is a FINITE dictionary
of smooth bounded predictors Phi_1,...,Phi_J in BTR's saturated
polynomial class, chosen independently of alpha and the native
classical index, such that
\[
 \min_{1\le j\le J}
     \int|u-\Phi_j|^2\,d\mathcal N\le\delta              \tag{BTU6}
\]
for EVERY experiment in the fixed buffered strip.

Here is a direct construction. Choose R by uniform tightness so
the complement of K_R has sufficiently small mass. On K_R, rescale
to the unit cube and approximate each u by its tensor Bernstein
polynomial of one fixed degree N. The coefficients are sampled values
of u and belong to [0,1]. The common Lipschitz bound gives a uniform
error at most C L_(R,epsilon) R/sqrt(N), by the elementary binomial
variance bound for Bernstein approximation.

Quantize each coefficient to a fixed finite mesh. Bernstein basis
weights are nonnegative and sum to one on the cube, so coefficient
quantization adds at most the mesh size to the uniform error there.
There are finitely many quantized coefficient vectors. Extend the
corresponding polynomials to the whole space, then apply one smooth
saturation uniformly close to clipping. The predictors stay in [0,1],
so the exterior error costs only its measure. Choose N, the mesh,
and the saturation tolerance to obtain BTU6.

The dictionary may be enormous, but it is finite and structural after
R,epsilon,delta and the fixed observation strip have been chosen.
Its coefficients and all fixed polynomial derivative bounds are
therefore bounded independently of the native index. Include the
constant 1/2 explicitly.

Let E_D be the minimum risk over this dictionary. The Pythagorean
conditional-mean identity gives
\[
 B_{\rm full}\le E_{\mathcal D}\le B_{\rm full}+\delta.
 \tag{BTU7}
\]
The bound is uniform in the native family, at each parameter in the
fixed buffered strip and hence after integration in T. The same
dictionary can be run in the BTR envelope on the entire source-to-fine
characteristic; only its approximation property is needed on the
buffered fine face. At the zero initial population it still has
zero risk, and its literal source loss retains the same positive floor.

A finite minimum of the fixed-model risks is locally Lipschitz on
positive strips and has the active-model envelope derivative almost
everywhere, by the argument already given in BTR. A fixed tie rule
makes the selected predictor measurable. There is no parameter
derivative of a learned coefficient vector to estimate.

## 4. Uniform native replacement inside the reproducer defect

Let Phi be ANY member of the fixed dictionary, and freeze the actual
hidden parent and auxiliary samples. Write
\[
 \widehat\Phi(v)=\Phi(x+\tau v+\epsilon Z,v-Y),\qquad
 G(v)=g(v)h(x+\tau v+\epsilon Z).
\]
Let D_v be BTR10's frozen residual
\[
 \mathfrak D_v\widehat\Phi
   =L_{\widehat Q}^{sm}\widehat\Phi(v)
     -\int[\widehat\Phi(v+w)-\widehat\Phi(v)]H_v(w)\,dw.
\]
SPC/JBP bound the small row, true small drift, and the H_v kernel
uniformly in the hidden parent, without any physical coefficient
derivative. The fixed dictionary's first two velocity derivatives
grow at most polynomially in (f,d). Since Phi is bounded, the H_v
term is uniformly bounded. Thus for some FIXED integer k,
\[
 |\mathfrak D_v\widehat\Phi|
        \le C_{\mathcal D}(1+|f|+|d|)^k.                 \tag{BTU8}
\]

Let g_S be the old Student ground state of GSR/NLA. The elementary
weight bounds
\[
 h(f)(1+|f|)^k\le C_k,\qquad
 g(v)(1+|v|)^k\le C_k g_S(v)
\]
and the fixed rho moments imply the following pointwise noise-averaged
bound, uniform over the dictionary:
\[
 \int g(v)h(f)
        |\mathfrak D_v\widehat\Phi|\,\rho(Y)\varphi(Z)
                \,dY\,dZ
       \le C_{\mathcal D} g_S(v).                       \tag{BTU9}
\]
The native value U(t,x,v) and label I are independent of these
auxiliary samples once the physical parent is fixed. Therefore
\[
 \left|E_{\mathcal N}
          [(I-U)\mathfrak D_V\widehat\Phi]\right|
 \le C_{\mathcal D}
       E_{M_t}[g_S(V)|I-U(t,X,V)|].                     \tag{BTU10}
\]
No independence between U/I and the physical row is used.

The old bounded-potential Student change of law, with the SAME
original product source, compares the right side to NLA's actual
native fidelity. Integrating over the fixed physical/horizon strip
therefore gives
\[
 \int
 \left|E_{\mathcal N}
          [(I-U)\mathfrak D_V\widehat\Phi]\right|d\tau\,dT
       \le C_{\mathcal D}d_j.                           \tag{BTU11}
\]
The same assertion holds for a bounded native Bellman field whose
same-law absolute fidelity is supplied by PCB/NGB. It is an
ordinary-time fidelity comparison, not a new curvature trace at an
instantaneous product birth.

Since the estimate is uniform over the FINITE dictionary, it also
holds for the active minimizer in its envelope. In particular,
\[
 \int E_{\mathcal N}
     [(I-\Phi)\mathfrak D_V\widehat\Phi]
 =
 \int E_{\mathcal N}
     [(U-\Phi)\mathfrak D_V\widehat\Phi]
       +O(C_{\mathcal D}d_j).                           \tag{BTU12}
\]
This is a genuine native-label replacement with fixed test constants.
It does not assert that the remaining covariance on the right vanishes.

## 5. Order of limits and remaining gate

Fix a finite logarithmic fine range, positive epsilon and copy floor,
and then fix the approximation tolerance and the resulting finite
dictionary. Remove the native classical/exit errors at fixed alpha.
One may then send alpha to zero with this dictionary held fixed, so
C_D d_j tends to zero. Only afterward enlarge the logarithmic range
or refine the observation and dictionary parameters.

The constants are not claimed uniform as epsilon tends to zero or
as the dictionary grows. Such uniformity is unnecessary for BTU11
in the stated order, but any different diagonal limit must check its
own constants.

The remaining native problem is still a signed bound for
\[
 E_{\mathcal N}
   [(U-\Phi)\mathfrak D_V\widehat\Phi]
\]
together with BTR's retained small square and large receiving loss.
The mere posterior normal equations, boundedness, and finite-model
approximation do not supply it. BTU12 only removes the avoidable
obstacle of multiplying a native error by uncontrolled j-dependent
predictor derivatives.

Exact sources:
- BTR v1: 701e3a868a5ce6d18a5b363f59aeb35094ea7d26.
- JBP v1: 8435117a14ed78899841d99957ccb64c3d01d5e1.
- SPC v1: 1e1b06e24fc87de902e1325ee228a517ba72051d, especially SPC19.
- GSR: 3e8d0d10144da0b1b380ba4f0c4e7e58f1cf2cf4.
- NLA v2: a0b78dd9cf86ae5c47327a3028c7754b878fd8e9.
- PCB v1: baf9ee27beb960309a751597b31b319747d9d51a.
- STB v2: 8a30f8d9d82ae97508e65ba65730ba696582dc91, for the related
  elementary maximal-moment argument; BTU2 here concerns the ORIGINAL
  bounded even row, not the Student natural-row moment formula.

Version record: v1 was b965ec43a5ee8f53ea12e429c5f7c73ece36f049,
audited at f99f6fa0ac86e20ae8987cdc5d18b2244a001d04. Version 2
clarifies that the original first-source spatial moment follows from
the pre-source path supremum and first-event multiplicity even when
source tails are retained. An existing compact sender gate suffices
where it was already chosen. No new gate, law, target, or conclusion
is introduced; every later argument needs only BTU2--3.
