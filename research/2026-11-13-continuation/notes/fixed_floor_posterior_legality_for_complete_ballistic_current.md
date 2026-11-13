# Fixed-floor posterior legality for the complete ballistic current

Date: 2026-11-13 UTC. Author: /root/native_communication.
Abbreviation: **PRC-L**, version 2.
Status: proved auxiliary fixed-floor legality and native replacement;
independent audit requested. The signed coefficient covariance remains open.

This note removes a model-approximation and PV-legality gate at each
FIXED positive Gaussian width. It does not furnish constants uniform
as that width vanishes, nor an estimate for PRC's signed covariance.

## 1. Fixed observation and unweighted output scores

Use PRC/JBP's finite colored original parent M on (x,v,I), with
I in {0,1}, total mass at most M_*. Fix 0<=tau<=H and epsilon>0.
Let
\[
 O=(F,D)=(X+\tau V+\epsilon Z,V-Y),
\]
where Z is standard Gaussian and Y has JBP's positive smooth density
rho. We use its actual bounds
\[
 |\partial^\alpha\rho(y)|\le C_\alpha\rho(y),\qquad
 |\nabla\log\rho(y)|\le C
 \tag{PCL1}
\]
for each of the finitely many orders used below. For example
rho proportional to exp(-sqrt(1+|y|^2)) satisfies them.

Put g(v)=exp(-<v>^beta), h(f)=exp(-<f>^beta), 0<beta<1.
Let tilde p_i be the output density of g(V)M_i with the independent
noises, and p_i=h tilde p_i. The JBP observation measure N has
output law p=p_0+p_1; its posterior is
\[
 u={p_1\over p_0+p_1}
   ={\widetilde p_1\over\widetilde p_0+\widetilde p_1}.
 \tag{PCL2}
\]
The h factor cancels exactly. If M is nonzero, tilde p is positive
everywhere because both observation noises have positive densities.
All output densities are smooth. Zero total mass can be treated
separately with u=0.

Let m_g=int g dM<=M_*. Under the NORMALIZED g-weighted prior,
the noises remain independent with their stated laws. Differentiating
the observation kernel gives relative scores consisting of Gaussian
Hermite polynomials in Z for F derivatives and bounded relative
derivatives of rho for D derivatives.

In particular, if a multiindex has k derivatives in F and l in D,
the quotient rule and conditional Holder give, for k+l<=2,
\[
 |\partial_F^k\partial_D^l u(O)|
 \le C_{k,l}\epsilon^{-k}
       E[(1+|Z|)^k\mid O] ,
 \tag{PCL3}
\]
with a harmless epsilon-dependent constant also covering k=0.
For clarity, products of conditional moments are bounded by a single
higher conditional moment:
E[A^r|O]E[A^s|O]<=E[A^{r+s}|O] for A=1+|Z|.
The first and second quotient rules therefore yield PCL3 directly.
The same argument applies to any fixed higher order if needed.

For every finite p>=1, Jensen and the genuine Gaussian moments give
\[
 \boxed{\quad
 \int\widetilde p(O)
       |\partial_F^k\partial_D^l u(O)|^p\,dO
       \le C_{k,l,p,\epsilon}\,m_g .
 \quad}                                                   \tag{PCL4}
\]
These constants are independent of the parent measure, its density,
its moments, the native index, and derivatives of the physical row.
The statement is an output-space Lp estimate, not a pointwise
uniform derivative bound for u.

## 2. Small physical translations are legal in these score estimates

For a deterministic output shift a=(a_F,a_D), let
r_a(O)=tilde p(O-a)/tilde p(O). Shift the Gaussian noise by
a_F/epsilon and Y by -a_D while keeping the original g-weighted
parent fixed. The likelihood ratio on that joint experiment has
the form
\[
 \ell_a(Z,Y)
 =\exp(a_F\cdot Z/\epsilon-|a_F|^2/(2\epsilon^2))
       {\rho(Y+a_D)\over\rho(Y)}.
\]
Its conditional expectation given O is r_a. For every r>1,
conditional Jensen and PCL1 give
\[
 \int\widetilde p\,r_a^r
 \le m_g\exp\!\left[
 {r(r-1)|a_F|^2\over2\epsilon^2}+C r|a_D|\right].
 \tag{PCL5}
\]
This is an exact shift-of-observation-noise comparison. It does not
shift the physical coefficient or the parent law.

Use Holder, PCL4 and PCL5 to estimate derivatives at O+a under
the unshifted output law. For
a=s A_tau w, A_tau w=(tau w,w), |s|<=1 and |w|<=1,
all resulting constants are finite and uniform in those variables.
Since p=h tilde p<=tilde p, Taylor's integral formula gives
\[
 \|\Delta_{A_\tau w}u\|_{L^p(p)}
       \le C_{p,\epsilon}m_g^{1/p}|w|,
\]
\[
 \boxed{\quad
 \|\delta^2_{A_\tau w}u\|_{L^p(p)}
       \le C_{p,\epsilon}m_g^{1/p}|w|^2,
       \qquad |w|\le1 .
 \quad}                                                   \tag{PCL6}
\]
Only SMALL physical marks are covered by the uniform shift constant.
Gaussian likelihood moments grow exponentially in |a_F|^2/epsilon^2;
PCL5 is NOT integrated over the full stable large tail.

## 3. Global small-mark PV and unrestricted residual bounds

Freeze the original even row q with structural bounds. Set
G(v)=g(v)h(x+tau v+epsilon Z) and Q_G=q G(v+w)/G(v).
For |w|<=1, its receiving ratio is bounded and
|G(v+w)/G(v)-1|<=C|w|, uniformly in all parents and noise samples.

For each positive symmetric cutoff ell,
\[
 L_{Q_G}^{ell,sm}\widehat u
 ={1\over2}\int_{\ell<|w|\le1}q\,\delta^2_{A_\tau w}u\,\nu(dw)
 +\int_{\ell<|w|\le1}q
       [G(v+w)/G(v)-1]\Delta_{A_\tau w}u\,\nu(dw).
 \tag{PCL7}
\]
The coefficient q remains at its hidden parent. Its original
increment evenness justifies the first paired term. PCL6, Minkowski
and int_(|w|<=1)|w|^2 nu<infinity show
\[
 \|L_{Q_G}^{ell,sm}\widehat u\|_{L^p(N)}
       \le C_{p,\epsilon}M_*^{1/p}.
\]
The cutoff tails are at most C_{p,epsilon}M_*^(1/p) ell^(2-sigma).
Hence the symmetric PV converges strongly in Lp(N), in particular
in L1 and L2. This is the actual canonical small generator; no odd
drift has been dropped.

The small squared increment is integrable by the first bound in
PCL6. The relative ground potential is uniformly bounded by its
paired second-difference estimate. Therefore PRC's complete SMALL
physical action converges in L1(N), and
\[
 \int p(dO)\int_{|w|\le1}|c(O,w)\delta^2_{A_\tau w}u(O)|
          \nu(dw)<\infty                              \tag{PCL8}
\]
because c is bounded. PRC9 thus passes to ell=0 at this fixed floor,
with its SAME signed covariance term and negative square.

For the LARGE current, use ONLY the original endpoint cancellation:
\[
 E_N[-G^{-1}L_q^{lg}(G(I-\widehat u)^2)]
 =E_N[\lambda_{q,lg}(I-u)^2-\mathcal R_G^{lg}].
\]
Its absolute integral is finite since
G(v)Q_G(v,w)=q(v,w)G(v+w), G<=1, |I-u|<=1,
the original parent mass is finite and int_(|w|>1)nu<infinity.
No large-mark score or Gaussian likelihood estimate is used.

SPC's actual H_v satisfies int|H_v|<=C. Therefore its action on
bounded u is bounded pointwise. With the exact BTR residual,
\[
 \boxed{\quad
 \|\mathfrak D_G\widehat u\|_{L^2(N)}
       \le C_\epsilon M_*^{1/2}.
 \quad}                                                   \tag{PCL9}
\]
This bound is for the unrestricted posterior of its own current
population, without a finite dictionary.

## 4. Exact Bayes-risk chain rule along the original source population

Let M_t be JBP/HBA's original full kinetic population with its
nonnegative first-product birth measure B_t, and fix the artificial
terminal T. Put tau=T-t and keep epsilon FIXED along this
characteristic. Work on a finite physical strip. The population
mass and the total source mass are structurally bounded.

For a fixed output o=(f,d), write the unweighted observation kernel
\[
 K_t(o;x,v)=g(v)\rho(v-d)
                 \varphi_\epsilon(f-x-(T-t)v).
\]
Its explicit time derivative and kinetic transport cancel:
\[
 (\partial_t+v\cdot\nabla_x)K_t=0.
\]
The remaining forward density derivative is
\[
 \partial_t\widetilde p_i(t,o)
 =\int L_{q_t}^{v}K_t(o;x,v)\,M_{t,i}(dx,dv)
       +\int K_t(o;x,v)\,B_{t,i}(dx,dv).                \tag{PCL10}
\]

This is an L1(o) identity. Indeed the L1 norm of the paired small
kernel difference is at most C_epsilon |w|^2: derivatives of g
are relatively bounded, the Gaussian derivative L1 norms are
finite, and PCL1 controls rho derivatives. The large kernel
difference has L1 norm at most g(v+w)+g(v)<=2. Integration against
the bounded original even row proves
\[
 \|\partial_t\widetilde p_i(t)\|_{L^1}
       \le C_\epsilon M_t(1)+B_t(1).
 \tag{PCL11}
\]
The weak martingale/source identity first proves PCL10
distributionally; its integrable L1 right side supplies an
absolutely continuous L1 version. Multiplication by the fixed
h(f)<=1 gives the same assertion for p_i.

For
\[
 {\cal B}(p_0,p_1)=\int {p_0p_1\over p_0+p_1}\,dO,
\]
the pointwise concave integrand is globally Lipschitz in its two
nonnegative arguments. On positive total density its gradient is
(u^2,(1-u)^2). The L1 absolutely continuous curve obeys
\[
 {d\over dt}{\cal B}
 =\int[u^2\,\partial_t p_0+(1-u)^2\,\partial_t p_1]\,dO
 \quad\hbox{for a.e. }t.                               \tag{PCL12}
\]
One proof sandwiches difference quotients between the two concavity
gradients. At an L1 differentiability time, p(t+h)->p(t) in measure;
the bounded gradients converge in measure wherever p(t)>0.
Their pairing with the fixed L1 derivative converges by uniform
integrability. The L1 derivative remainder costs o(1).
This proves the chain rule without a false global Frechet claim.

At a zero-population initial boundary the risk is zero and continuous;
no derivative of an undefined posterior at that boundary is needed.
Intervals of zero mass contribute nothing. One-color times with
positive total mass use the same displayed gradient formula.

Insert PCL10 into PCL12. Its kernel-L1 estimate justifies Fubini.
Changing variables in the observation noises identifies the physical
term with PRC3's COMPLETE action. Reversing t=T-tau yields
\[
 \boxed{\quad
 {d\over d\tau}{\cal B}(T,\tau)
       ={\cal J}(T,\tau)-{\cal S}_{\rm birth}(T,\tau),
 \quad}                                                   \tag{PCL13}
\]
where J is PRC's full untruncated original physical current and
S_birth is the literal product-birth squared loss of the SAME
posterior u. In particular the birth loss has the same
predictor-uniform coarse lower bound as JBP, and the zero initial
population still has zero risk.

There is no derivative of u in time in this proof, and no Lp bound
for such a derivative is asserted. A signed weak-transport test
requiring time derivatives of u cannot be justified by PCL11 alone.

## 5. Native replacement without finite dictionaries

On a fixed finite physical/horizon integration domain I, PCL9 is
uniform for the actual current parent at every time. Suppose the
SAME native U or F has the existing ordinary absolute fidelity
\[
 \int_I E_N|I-F_{\rm nat}|\le C d_j,\qquad 0<=F_{\rm nat}<=1.
\]
Cauchy--Schwarz on this exact observation/time/horizon measure gives
\[
 \boxed{\quad
 \left|\int_I E_N[(I-F_{\rm nat})\mathfrak D_G\widehat u]\right|
       \le C_\epsilon\sqrt{d_j}.
 \quad}                                                   \tag{PCL14}
\]
The noise samples, current prior, row and posterior are unchanged.

For the SAME NGB Bellman F, NHR's pointwise occupation-a.e.
definition of D_G F and its absolute integrated bound now give,
with e=F-u,
\[
 \int_I E_N[(I-u)\mathfrak D_G\widehat u]
  =-\int_I E_N[e\mathfrak D_Ge]
       +O(C_\epsilon\sqrt{d_j}+d_j).
 \tag{PCL15}
\]
NHR's small and full large receiving transfers apply to this
bounded posterior exactly as written. PCL6 supplies the needed
small-square integrability. Thus its residual quadratic reduction
is valid directly for the unrestricted posterior at each fixed
positive epsilon; no learned finite dictionary or approximation
defect is necessary for this step.

Alternatively, HRP's spatial receiver average barU has linear
ordinary absolute fidelity. Apply PCL14 with barU. Since barU
is constant in frozen physical velocity, D_G barU=0, and hence
\[
 \int_I E_N[(I-u)\mathfrak D_G\widehat u]
 =-\int_I E_N[(\bar U-u)\mathfrak D_G(\bar U-u)]
        +O(C_\epsilon\sqrt{d_j}).                       \tag{PCL16}
\]
This does not differentiate barU or change the original I-risk
chain rule PCL13.

In PCL16 the small negative square is exactly unchanged:
Gamma_sm(barU-u)=Gamma_sm u. The complete large I-target receiving
loss differs from the barU-target loss by at most
\[
 2|I-\bar U(t,x)|\int_{|w|>1}Q_G(v,w)\nu(dw).
\]
After multiplying by G(v), use G(v+w)<=C g_S(v+w) and GSR's
bounded COMPLETE old natural large rate. Its integrated cost is
therefore C d_j by HRP. This is a sender spatial-value estimate,
not an instantaneous receiver-energy trace.

## 6. The same fixed-floor proof gives the unrestricted harmonic-U envelope

Let U be the SAME fixed-native-stage classical NLA adjoint, 0<=U<=1,
before its fixed future reward. Define the three output moment densities
\[
 m_k(t,O)=h(F)\int U(t,x,v)^k K_t(O;x,v)\,M_t(dx,dv),
 \qquad k=0,1,2.
\]
Thus m_0=p, and the unrestricted U predictor is
\[
 u_U=m_1/m_0,\qquad
 {\cal B}_U=\int(m_2-m_1^2/m_0)\,dO .                   \tag{PCL17}
\]
For a fixed t, output derivatives still act ONLY on the observation
kernel. The target U in [0,1] replaces the indicator in the conditional
score calculation. Therefore PCL3--9 hold for u_U with exactly the
same uniform-in-native-index constants C_epsilon. No derivative of U
is used for these output estimates.

At each FIXED classical native stage, m_0,m_1,m_2 are absolutely
continuous in time as L1 output functions. Indeed their forward
derivatives are
\[
 \partial_t m_k
 =h(F)\int[K_t\,T(U^k)+L_q(U^kK_t)]\,dM_t
       +h(F)\int U^kK_t\,dB_t,\qquad T=\partial_t+v\cdot\nabla_x.
 \tag{PCL18}
\]
The kernel transport cancellation is the same as before. NLA supplies
the individual bounded first two velocity derivatives of U.
Its harmonic equation T U=-L_{Q_S}U, bounded canonical small drift,
and bounded complete large rate make T U bounded at this fixed stage.
Thus T(U^k) and the integrated kernel-generator terms have finite
L1 bounds by the same paired-small/full-large calculation. These
legality constants may depend on the classical stage. Their uniformity
is not needed and is not asserted.

The moment cone satisfies
0<=m_2<=m_1<=m_0 and m_1^2<=m_0m_2.
On m_0>0 the concave homogeneous integrand
m_2-m_1^2/m_0 has gradient
\[
 (u_U^2,-2u_U,1),
\]
which is bounded on this cone. The same concavity-sandwich proof
of PCL12 gives its L1-curve chain rule. Inserting PCL18 and using
T U=-L_{Q_S}U yields the unrestricted version of BTR-H5:
\[
 \boxed{\quad
 {\cal B}_U'
 =E_N\!\left[
    2(U-u_U)L_{Q_S}U
       -G^{-1}L_q\{G(U-\widehat u_U)^2\}\right]
        -S_U .
 \quad}                                                   \tag{PCL19}
\]
The original population still evolves under q, while U is harmonic
under the separately specified actual Student-natural row Q_S.
The true source S_U uses the literal product birth and the SAME
unrestricted U predictor. Every large receiver is retained.

BTR-H's pointwise harmonic/ground decomposition applies at this
fixed stage. The output L2 residual estimate gives
\[
 \left|\int E_N[(U-\bar U)\mathfrak D_G\widehat u_U]\right|
       \le C_\epsilon\sqrt{d_j},
 \tag{PCL20}
\]
using HRP's ordinary value projection (or its square estimate).
The small and complete large negative receiving forms transfer
by HRP-N exactly on this law. Thus the unrestricted harmonic-U
ledger has the same spatial residual gate as HRP-N, with no finite
dictionary. Its native error at a fixed floor vanishes.

Finally the unrestricted values satisfy
|B_U-B_I|<=2E_N|U-I| by testing both infima with each other's
bounded minimizers. The same pointwise squared-loss comparison
applies at the actual product birth for ANY selected predictor.
NLA's initial error therefore preserves the positive binary
source floor for S_U, and its ordinary error preserves the fine
value comparison. No sharp spatial modulus is assigned to U.

PCL19 is established at each classical stage before using the
uniform native estimates. There is still NO claimed Lp time
derivative of u_U and no authorization to insert a time-active
posterior into a different signed weak-transport lemma.

## 7. Order and the remaining obligation

Fix epsilon>0 and the finite physical/horizon domain first. Then
remove the native errors and send d_j to zero. Only afterward
may epsilon or the fine observation floor change, with the actual
source/fine argument kept explicit. The constants above can grow
very rapidly as epsilon decreases.

PRC-L establishes the unrestricted current, its fixed-floor PV
legality, and the same-field replacement at that floor. It leaves
exactly PRC's signed conditional coefficient covariance, or
equivalently the HRP/NHR spatial residual quadratic form, unpaid.
It asserts neither a favorable sign nor a closing clock.
The original target remains unresolved.

Exact sources:
- PRC v1 bcc24c5be9d723a0ef1df376fb913221e30739fc.
- JBP v1 8435117a14ed78899841d99957ccb64c3d01d5e1.
- BTR v1 701e3a868a5ce6d18a5b363f59aeb35094ea7d26.
- NHR v2 21e461444962fbfcc2d1b0607bf0f8980812ccfa.
- HRP v1 88bfb2c9942fcfa94a5e80361bd0f81c1bd87b71.
- GSR 3e8d0d10144da0b1b380ba4f0c4e7e58f1cf2cf4.
- NLA v2 a0b78dd9cf86ae5c47327a3028c7754b878fd8e9 and
  NGB v2 2c07b3240b5265ba83bfe59e03f373e114d57ef8
  supply only their stated SAME-law value/work inputs.

Version record: v1 7131bfbaa24b07ad3d8d0a64f82bfa618ee421be is preserved.
Version 2 adds Section 6, at /root's suggestion, giving the unrestricted
SAME-U moment-envelope chain rule. Its individual classical time-legality
constants are deliberately separated from the uniform output-score and
native replacement constants. No covariance sign is added.
