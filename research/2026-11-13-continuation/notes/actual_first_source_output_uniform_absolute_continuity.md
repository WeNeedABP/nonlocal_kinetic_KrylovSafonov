# Actual first-source output is uniformly absolutely continuous over time

Date: 2026-11-13 UTC. Author: /root/current_bound.
Abbreviation: BUI, version 1.
Status: proved auxiliary source-measure comparison; independent audit requested.
This is a fixed-observation-floor result. It does not sign the physical
coefficient covariance or resolve the target.

Exact inputs:
- HBA v1 1a995bcfbe23f20babad874b4c5dd4c7a3b847aa;
- JBP v1 8435117a14ed78899841d99957ccb64c3d01d5e1;
- BTR-U v2 49bf86b86b85dc08703200a2a3753f6cdb52e1de, especially
  the actual first-birth moment argument in Section 1 and the
  endpoint-weight output tightness in Section 2;
- PRC-L v2 1869d07b4d3dfd8eae17a05b2f88b0e8178f6049.

## 1. The exact conservative first-source family

Use the unchanged original HBA/JBP population M_t and its literal
nonnegative first-product source B_t dt, on one fixed finite time
interval. It starts with zero mass and evolves conservatively after
each true birth under the full original row. In particular,
\[
 m(t)=M_t(1)=\int_0^t b(s)ds,\qquad b(t)=B_t(1),\qquad
 \int b\le C.                                           \tag{BUI1}
\]
There is no killing, recent-age damping, normalized reweighting, or
replacement source in this statement. The true finite-rate first
birth has an absolutely continuous time compensator, so m is
absolutely continuous and nondecreasing.

The original row is bounded, increment-even and full stable, and
the actual pre-source path starts in the fixed native anchor.
For 0<beta_0<min(1,sigma), the BTR-U first-birth argument gives
\[
 \sup_t\int(|x|^{\beta_0}+|v|^{\beta_0})\,dM_t\le C.       \tag{BUI2}
\]
Only the lower total-mass bound in BTR-U required its buffered
postsource strip. Its proof of the UPPER moment uses the original
full-path maximal moment, first-event multiplicity at most one,
the product receiver moment and conservative continuation. That
same proof gives BUI2 on the whole source strip as well.

## 2. Fixed-floor output measures

Fix epsilon>0, a bounded horizon interval, and 0<=tau=T-t<=H.
Keep the actual JBP noises and endpoint weights:
\[
 O=(F,D)=(X+\tau V+\epsilon Z,V-Y),\qquad
 G=g(V)h(F),
\]
where g(v)=exp(-<v>^beta), h(f)=exp(-<f>^beta), and rho is the
fixed positive smooth auxiliary Y-density. Define, with the SAME
fixed positive normalization a_0,
\[
 p(t,T;f,d)
 ={h(f)\over a_0}\int g(v)\rho(v-d)
       \varphi_\epsilon(f-x-\tau v)\,M_t(dx,dv),
\]
\[
 b_O(t,T;f,d)
 ={h(f)\over a_0}\int g(v)\rho(v-d)
       \varphi_\epsilon(f-x-\tau v)\,B_t(dx,dv).          \tag{BUI3}
\]
Thus b_O is the actual birth output density, not a newly sampled
parent or a posterior refit of another law.

Let E(t,T,O) be ANY measurable function with 0<=E<=1. Its native
or auxiliary dependence is unrestricted. Put
\[
 d(E)=\int pE\,dt\,dT\,dO.
\]
Then the source comparison is
\[
 \boxed{\quad
 \lim_{d\downarrow0}\ 
   \sup_{\text{stated native families},\,d(E)\le d}
       \int b_O E\,dt\,dT\,dO=0 .
 \quad}                                                 \tag{BUI4}
\]
All parameters of the observation are fixed before this limit.
No density or regularity of M_t in phase space is assumed.

## 3. Proof: split small cumulative mass, output tails and a compact set

Fix delta>0. By monotonicity and absolute continuity in BUI1,
\[
 \int_{\{m(t)<\delta\}}b(t)dt\le\delta.                   \tag{BUI5}
\]
Since g,h<=1, the source contribution on these times is at most
C delta, including the fixed horizon integration.

On times m(t)>=delta, BUI2 permits a phase radius R_delta such that
\[
 M_t\{|x|+|v|\le R_\delta\}\ge\delta/2.                  \tag{BUI6}
\]
For a fixed output compact K_R={|f|+|d|<=R}, all factors in the
kernel BUI3 have a positive common lower bound on that parent
compact, uniformly for 0<=tau<=H. Hence
\[
 p(t,T;O)\ge c_{\epsilon,R,\delta}>0
       \quad\hbox{if }m(t)\ge\delta,\ O\in K_R.          \tag{BUI7}
\]
The kernel is also bounded above. The actual first-source rate is
bounded by a structural constant: it is one retained channel of
the original bounded even completion, whose full large-jump rate
is bounded on the source strip. Equivalently the original
product first-half rate g_S(v) is bounded, and the event is selected
at most once. Thus b(t)<=C and
\[
 b_O(t,T;O)\le C_\epsilon.                             \tag{BUI8}
\]
Combining BUI7--8 bounds the compact source contribution by
C_{epsilon,R,delta} d(E).

The integrated source output tails are uniformly small. Indeed
\[
 \int_{\{|F|>R\}} b_O\le C\sup_{|f|>R}h(f)\int b(t)dt\,dT.
\]
For |D|>R, use |V|>R/2 or |Y|>R/2, obtaining
\[
 \int_{\{|D|>R\}} b_O
 \le C\left[\sup_{|v|>R/2}g(v)
                    +P_\rho(|Y|>R/2)\right]\int b(t)dt\,dT.
                                                               \tag{BUI9}
\]
No source moment is needed for BUI9. The endpoint weights and
the fixed independent noise supply the tightness. Combining the
three regions gives
\[
 \int b_O E
 \le C\delta+\omega(R)+C_{\epsilon,R,\delta}d(E),
 \qquad \omega(R)\longrightarrow0.                     \tag{BUI10}
\]
First let d(E) tend to zero with delta,R fixed; then send R to
infinity and delta to zero. This proves BUI4.

The bounded-rate hypothesis is an actual feature of this first
product source. It cannot be omitted from BUI8 without another
uniform-integrability assumption on b(t). In particular BUI4 has
NOT been asserted for arbitrary impulsive sources or the high-rate
recent populations.

## 4. The precise posterior-time source term it pays

For the binary posterior u=p_1/p, write b_i for the two actual
colored birth output densities, so b_O=b_0+b_1. Its source part is
\[
 (\partial_t u)_{\rm source}={b_1-u b_O\over p}.         \tag{BUI11}
\]
It satisfies |b_1-u b_O|<=b_O. Therefore for any E as above,
\[
 \int pE|(\partial_tu)_{\rm source}|
       \le\int b_OE\longrightarrow0
       \quad\hbox{if }d(E)\longrightarrow0.            \tag{BUI12}
\]
This remains an exact change-of-measure argument on the actual
source. It does not identify the current posterior with a
product-source posterior or expose the birth time to observation.

In particular, E can be the current-output conditional average
of |U-bar U| from HRP/HWT. Its p-integral tends to zero by the
SAME-law receiver projection. BUI12 then pays the active-birth
part of the time-active posterior test which a bare fixed-test
HWT argument did not cover. The physical part of that posterior
time derivative requires its separate bounded-mark/L1-tail
argument. The passage to a full time-dependent product rule also
requires its usual fixed-floor local approximation; neither is
replaced by BUI4 alone.

For any bounded nonbinary target, the displayed source component
has the same bound after replacing b_1 by its actual first source
moment. This says nothing by itself about that target's OTHER
time-derivative terms.

## Scope and remaining obligation

BUI is qualitative and uniform in the native stage only after
epsilon and the bounded observation strip are fixed. The constants
in BUI7 may be extremely small as epsilon or delta decreases.
No uniform vanishing-epsilon time score, power rate, total variation
of bar U, or signed coefficient-current bound follows.

The full physical source chronology is essential: cumulative mass
is monotone because actual cohorts continue conservatively. Applying
the argument to a recent law with deaths or to a changing normalized
prior would require a new proof. The actual covariance remaining
in PRC and the original target remain unresolved.
