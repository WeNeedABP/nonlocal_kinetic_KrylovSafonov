# The common concavity defect pays live-field jumps without a fine-floor logarithm

Date: 2026-11-10 UTC. Author: /root.
Abbreviation: **CGD**.
Status: new auxiliary coercivity and native current reduction;
independent audit requested.

The BRP common-flow defect controls the change of its color derivative.
On small physical marks it can therefore absorb part of the actual
field/output jump cross. Large marks have a bounded complete natural
rate and are paid separately. This removes BLF's logarithmic dependence
on the fine copy floor, at the explicit cost of half of BRCI's common
defect. Choosing a fixed source age gives a positive source clock
without an eta loss. The heterogeneous sender remains unestimated.

## 1. Exact potential and the relevant derivative

Use BRCI's actual natural-law live densities and fixed reference:
\[
 P=P_0+P_1,\quad Q=cP+(1-c)K*P,\quad
 Y=(P_0,P_1,Q),\quad Q\ge cP .
\]
The HSR common birth restriction, true stopped field F, full actual
phase continuation, revealed birth coordinates and genuine TBC
observation are unchanged. Fix BRP's parameters 0<p<1, a>0 and gamma
in its strict concavity range. For 0<eta<=1/2,
\[
 \Psi_\eta(Y)=P H_\eta(u)f(Q/P),\quad
 u=P_1/P,\quad u_\eta=(1-\eta)u+\eta/2,
\]
\[
 H_\eta(u)=[u_\eta(1-u_\eta)]^p,\qquad
 f(r)=1+\gamma-\gamma r^{-a}.
 \tag{CGD1}
\]
Let
\[
 D(Y)=\Psi_1(Y)-\Psi_0(Y)=H_\eta'(u)f(Q/P).
\]
The reference depends only on P, so its adjoint contribution cancels
from this color difference. BRP gives
\[
 |D(Y)|\le C\eta^{p-1}.
 \tag{CGD2}
\]
The full homogeneous supporting-plane defect is
\[
 {\mathfrak D}_\eta(Y\mid Y')
   =\nabla\Psi_\eta(Y')\cdot Y-\Psi_\eta(Y)\ge0 .
 \tag{CGD3}
\]
The orientation here is the one in BRCI13: Y is the sender and Y'
is the actual copied receiving density vector.

## 2. A quantitative color-gradient consequence of the full defect

For any two actual cone vectors Y,Y' with P,P'>0,
\[
 \boxed{\quad
 {\mathfrak D}_\eta(Y\mid Y')
   \ge c_*P\,\eta^{2-p}|D(Y')-D(Y)|^2 .
 \quad}
 \tag{CGD4}
\]
The constant depends only on the fixed BRP parameters and c, not on
eta, the two density scales, or the two reference ratios.

Here is a proof which remains valid at a pure raw color.
The regularization is the linear raw-color map
\[
 P_{0,\eta}=(1-\eta)P_0+\eta P/2,\qquad
 P_{1,\eta}=(1-\eta)P_1+\eta P/2 .
\]
The unregularized BRP function is concave on its positive-color cone.
Its composition therefore extends concavely to the expanded convex
cone where P>0, Q>=cP and both P_(i,eta)>=0. This enlarged domain
allows a small signed raw-color variation even when P_i=0.

Let e=(-1,1,0), keeping P and Q fixed. For |h|<=eta P/8, every
regularized color along Y+he remains at least 3eta P/8.
The color-direction Hessian satisfies
\[
 \left|\frac{d^2}{dh^2}\Psi_\eta(Y+he)\right|
   \le C_1\eta^{p-2}/P .
 \tag{CGD5}
\]
This follows from H_eta'' and the bounded factor f; the reference
ratio is fixed along this direction. Hence
\[
 \Psi_\eta(Y+he)
 \ge\Psi_\eta(Y)+hD(Y)-\tfrac12 Lh^2,
 \qquad L=C_2\eta^{p-2}/P .
\]
Enlarge the fixed C_2 if needed so that CGD2 implies
|D(Y')-D(Y)|/L<=eta P/8.

Concavity and homogeneity on the expanded cone give
\[
 \Psi_\eta(Y+he)\le\nabla\Psi_\eta(Y')\cdot(Y+he).
\]
Consequently
\[
 {\mathfrak D}_\eta(Y\mid Y')
 \ge-h[D(Y')-D(Y)]-\tfrac12Lh^2 .
\]
Choose h=-[D(Y')-D(Y)]/L. It lies in the allowed interval and
gives CGD4 with c_*=1/(2C_2). The proof does not require a
lower bound on either raw color and does not identify Y' with
a physically transported Bernoulli field.

## 3. Absorb the SMALL-mark cross on the actual natural row

Use BRCI's structural common coefficient
a(w)=a_*ell(w), ell(w)=<w>^{-d-sigma}. Its defect integrand is
a(w)mathfrakD_eta(Y(y)|Y(y+tau w)). On |w|<=1 the natural row obeys
\[
 Q_{\rm row}(t,x,v,w)\le C a(w)
 \tag{CGD6}
\]
uniformly in v. Indeed the natural Student logarithmic derivative
is bounded, so g(v+w)/g(v) is uniformly bounded on this mark ball,
while ell has a fixed positive lower bound there.

At a fixed incoming output y and mark w, write
\[
 {\cal B}(y,w)
   =E_{\Xi_h(t)}[Q_{\rm row}|\Delta F|^2
                      k_\tau(y-X_t-\tau V_t)] .
\]
Conditional Cauchy-Schwarz and CGD6 give
\[
 \left|E_{\Xi_h(t)}
    [Q_{\rm row}\Delta F\,k_\tau(y-X_t-\tau V_t)]
          \Delta_{\tau w}D(y)\right|
 \le [C a(w)P(y){\cal B}(y,w)]^{1/2}
                           |\Delta_{\tau w}D(y)|.
\]
Applying CGD4 and Young's inequality, for every fixed theta>0,
\[
 \boxed{\quad
 |{\rm cross}(y,w)|
 \le\theta a(w){\mathfrak D}_\eta(Y(y)\mid Y(y+\tau w))
           +C_\theta\eta^{p-2}{\cal B}(y,w),
 \qquad |w|\le1 .
 \quad}
 \tag{CGD7}
\]
The field increment is its actual stopped receiving increment,
including an exiting jump and zero after the original exit.

Integrate over y,w, the revealed birth coordinates, tau and L.
The second term is the SAME actual optional-bracket compensator
paid by NCJ/LFC. The first consumes only the indicated fraction
of the common-flow defect on small marks. No estimate of a
different-law bracket or of an unbounded Doob tail ratio is used.

## 4. Pay the COMPLETE large marks separately

On |w|>1 the actual natural row has a uniformly bounded full
jump rate. Use CGD2, rather than a relative row domination:
\[
 \begin{split}
 &\int_{L_0}^{2L_0}\int_{\tau_f}^{L}
  E_{\Xi_h,{\rm copy}}\int_{|w|>1}
       Q_{\rm row}|\Delta F|\,|\Delta_{\tau w}D|\,\nu(dw)
                   \,d\tau\,dL\\
 &\hspace{15mm}\le C\eta^{p-1}\sqrt{D_j(\alpha)} .
 \end{split}
 \tag{CGD8}
\]
Cauchy-Schwarz uses the actual stopped bracket as its first
factor and the total large-mark intensity integrated over a
fixed horizon as its second. The latter is bounded independently
of tau_f. No large mark is deleted.

Combining CGD7--8 gives the full reverse live-field cross bound
\[
 \int |{\cal C}_{\Psi,F}|
 \le\theta\int{\cal D}_{\rm common}
        +C_\theta\eta^{p-2}D_j(\alpha)
        +C\eta^{p-1}\sqrt{D_j(\alpha)} .
 \tag{CGD9}
\]
All integrals here are on the preceding L,tau rectangle. The
first term could be restricted to small marks; enlarging it to
the full nonnegative defect is harmless. Crucially no
log(e/tau_f) appears.

## 5. A fixed age pays the exact full source by positivity

Choose ONE fixed age h_0 in (0,1], independent of tau and alpha.
This is the original ordinary/recent mixture
Xi_(h_0)=(1-h_0)mu+h_0 nu_(h_0), with literal physical source
B-nu_(h_0). Its extended birth carries the true receiving field.
There is no explicit h' contribution.

Let Y_B and Y_nu be the corresponding three copied color/reference
density vectors. Both lie in the same cone, and
\[
 Y-h_0Y_\nu=(1-h_0)Y_\mu
\]
also lies in that cone. A nonnegative homogeneous concave
function has
grad Psi(Y) dot Z >= Psi(Z)>=0 for every cone vector Z.
Euler's identity therefore gives pointwise
\[
 \nabla\Psi(Y)\cdot Y_\nu\le\Psi(Y)/h_0,\qquad
 \nabla\Psi(Y)\cdot Y_B\ge0 .
\]
Thus the COMPLETE reverse extended source satisfies
\[
 \boxed{\quad {\cal S}_{\Psi,F}\le{\cal E}_\eta/h_0.\quad}
 \tag{CGD10}
\]
This includes the induced K-reference source once, with the
same current gradient and the actual receiving F. No immutable
bit replacement or eta-dependent TV Lipschitz bound is needed.
It is a one-sided source estimate, which is what the comparison
argument requires. The fixed-age supporting-plane mechanism
was already present in OMI/CCS; its exact live-field use here
is displayed to avoid adding the source twice.

The natural field BV pairing remains bounded by
C eta^{p-1} alpha Phi_sigma(alpha)+o_j(1), by NMS.
HSR/BRCI pay the homogeneous plus artificial structural reference
motion by C E_eta. The fixed-age source has just been handled
jointly, so its reference part is not included again in that
homogeneous correction.

## 6. Floor-independent integrated native inequality

Write BRCI13 as
\[
 {\cal H}={\cal Z}-{\cal D}_{\rm common},
\]
where Z denotes its complete heterogeneous sender integral.
Choose theta=1/2 in CGD9. On the exact actual law, the preceding
identities imply the following integrated upper comparison:
\[
 d{\cal E}_\eta
 \le[{\cal Z}-\tfrac12{\cal D}_{\rm common}
                         +C_{h_0}{\cal E}_\eta]\,d\tau
                 +d{\cal R}_{\rm native},
 \tag{CGD11}
\]
where the positive error measure can be chosen, after the
prescribed fixed-alpha classical/true-exit passage, so that
\[
 \boxed{\quad
 \int_{L_0}^{2L_0}{\cal R}_{\rm native}([\tau_f,L])\,dL
 \le C\left[
       \alpha\eta^{p-2}
       +\sqrt\alpha\,\eta^{p-1}
       +\alpha\Phi_\sigma(\alpha)\eta^{p-1}
       \right].
 \quad}
 \tag{CGD12}
\]
The bound is uniform in the positive fine floor. Source-age
parameters and regularizers are fixed before the original
classical/exit errors are removed.

The same fixed-age count domination used by CWF/NCJ pays its
actual bracket, spatial fidelity and field variation; it incurs
no tau-dependent constant. All actual phase moments needed for
the copy are available, with RPM giving the stronger endpoint
moments if desired.

## 7. An exponential fine floor is now compatible with these errors

Choose
\[
 \eta=\sqrt\alpha,\qquad
 \tau_f=\exp(-c_f/\alpha),\qquad 0<c_f<1+\sigma .
 \tag{CGD13}
\]
CBF's exact classifier range is alpha z<=1+sigma for z=log(1/tau),
using ballistic displacement exponent one. Thus its immutable-bit
fine risk at this floor is O(alpha). The own-field Brier risk
differs by O(alpha), and BRP's comparison gives
\[
 \int_{L_0}^{2L_0}{\cal E}_\eta(\tau_f)\,dL
       \le C(\alpha^p+\eta^p)
       \le C\alpha^{p/2}.                            \tag{CGD14}
\]
The coarse product-birth face remains uniformly positive, since
W_(h_0)(0)=1 and both original color masses were retained.

With the same choice eta=sqrt(alpha), the first two terms in
CGD12 are exactly of order alpha^{p/2}. Its final term is
alpha^{(p+1)/2}Phi_sigma(alpha)=o(alpha^{p/2}).
Therefore both the fine face and all listed paid errors are
O(alpha^{p/2}), even on this exponential copy interval.

This is a genuine extension of the admissible fine-floor
interface. It does NOT make a positive C E/tau current
integrable: its amplification over this interval would be
exponential in 1/alpha and still defeats the fine face.
The unresolved estimate is now for
\[
 {\cal Z}-\tfrac12{\cal D}_{\rm common},
\]
with the indicated remaining half defect, on the actual
fixed-horizon product-started native laws. No such estimate
is proved here.

## 8. Exact sources and next use

- BRP eac97c5503aef4ae3a4c8e34e9c179c865c9896e and its audit
  2e53881f19054c0486183929a91fc4583939f371.
- BRCI f2cdcb0798bb547a06b8761f67ddaaaa61b6386a and its audit
  55493b9f4c43dde9735a3b2ef4f8070ebe8767f8:
  exact common defect, heterogeneous sender and reference signs.
- BLF ac8cd75cd6697e1f0ecc2d3b5ca778bdd5cd1a46 and its audit
  7ff11714161f7e9cd126ee1042daf4ea4cee1c1d:
  actual cross term, stopped field and source conventions.
- CWF 41e902b8db9f8a77f6255e2abbb16c97e4156c9e, NCJ
  224316496e8306991e45c30dd9b261adbc79bb2b, NMS
  dd50b8948b8b2512961c1e24f83f2c74c042882b, and LFC v2
  df1a5eba2e069c9084e513f7fdac5e80701ea37e for the actual
  fixed-age native work and full optional bracket.
- CBF 938529b7a5bb5f0cd8a5a514b8c591de0e652fa2, read in full
  for the precise alpha log(1/tau) range, not only its
  polynomial-floor corollary.
- HSR v3 567965fefe21992a33a67d75b224e5c9947b5f0b and RPM
  b4ec2916f74605a35d41ff1d3cc23f49b0e21719 for the fixed
  reference and moment scope.
- OMI v2 ff1ee2797a98e6109f83517479e6b06fcb4dbabc and CCS
  19b7c160985259fc32cea8da5ca4c97951d08a92 for the earlier
  cone source mechanism; CGD10 is proved directly here and
  does not rely on an unaudited source estimate.

Next executable action: use the explicit CGD4 coercivity only
with its actual sender density and common defect; test whether
the native heterogeneous sender can be controlled with the
remaining half defect and an acceptable comparison clock.
The exact target remains unresolved.

Written through the functioning GitHub connector during the
local executor outage. No local execution or numerical test
is claimed.
