# An explicit unrestricted-current closure criterion

Date: 2026-11-13 UTC. Author: /root/native_communication.
Abbreviation: **PRC-C**, version 1.
Status: conditional theorem. Its covariance hypothesis is NOT proved.
This note records exactly which next estimate would resolve the native
contradiction, and exactly where floor-dependent constants are allowed.

## 1. Fixed actual source geometry and established faces

Keep JBP/HBA's ORIGINAL full common law, first product births on [a,b],
latent original birth time, and artificial terminal interval
\[
 b<T_-<T_+<T_1 ,
\]
buffered before the fixed NLA reward. Every characteristic has
t=T-tau, a<=t<T, and starts from the zero population M_a=0.
Let H>=T_+-a be fixed.

Use JBP's endpoint weights and joint observation
\[
 (F,D)=(X_t+\tau V_t+\epsilon Z,V_t-Y).
\]
The Gaussian width epsilon is constant along each characteristic.
Let R(T,tau) be the UNRESTRICTED immutable-bit Bayes risk,
u its own posterior, and J its complete original physical current.
PRC-L gives, at each fixed epsilon>0,
\[
 R'=J-S,\qquad R(T,T-a)=0,                              \tag{PCC1}
\]
with S the literal first-product birth loss of this SAME posterior.

There are fixed structural constants
\[
 c_{\rm src}>0,\quad C_{\rm fine}<\infty,\quad c_f>0,
\]
and a fixed z_0 with tau_0=e^{-z_0}<T_--b, such that:

1. For every 0<epsilon<=1, the genuine source kernel and the retained
   compact two-color birth masses give
\[
 \int_{T_-}^{T_+}\int_{T-b}^{T-a}S(T,\tau)d\tau dT
                 \ge c_{\rm src}.                     \tag{PCC2}
\]
   One may reduce c_src once to absorb the already specified native
   source errors. This is the predictor-uniform source floor JBP15,
   not a lower bound for an arbitrarily continued endpoint law.

2. For every finite M>z_0, with epsilon<=e^{-M} and
   M<=c_f/alpha, the ORIGINAL spatial decoder gives
\[
 \int_{z_0}^{M}\int_{T_-}^{T_+}R(T,e^{-z})dT\,dz
                   \le C_{\rm fine}+o_j(1)
 \tag{PCC3}
\]
   in the stated native classical order. More generally retain
   exactly the existing vanishing classical/exit remainder at this
   fixed finite range. JBP17/LFB supplies a uniform C_fine.
   No posterior modulus or new receiver decoder is required.

All source/fine constants in PCC2--3 are independent of epsilon,
M and the native index, after the original structural source and
horizon choices have been fixed.

## 2. The exact missing binary-current estimate

PRC and PRC-L give
\[
 J\le C_0R-\tfrac12D_{\rm sm}-R_{\rm lg}+S_{\rm cov},
 \tag{PCC4}
\]
where
\[
 D_{\rm sm}=E_N\int_{|w|\le1}Q_G
              |u(O+A_\tau w)-u(O)|^2\nu(dw),
\]
\[
 R_{\rm lg}=E_N\int_{|w|>1}Q_G
              |I-u(O+A_\tau w)|^2\nu(dw),
\]
and the unrestricted signed covariance is
\[
 S_{\rm cov}
 =\int p(dO)\int_{|w|\le1}
   {\rm Cov}_N(I,q(x,v,w)\mid O)
                 \delta^2_{A_\tau w}u(O)\,\nu(dw).
 \tag{PCC5}
\]
C_0 is STRUCTURAL, uniform in epsilon and the native model.
PRC-L establishes the full integrability at each fixed floor.
All these terms concern the unchanged current population and its
actual posterior. The full large receiving loss is retained.

Here is one sufficient, directly testable hypothesis.

**Signed covariance hypothesis.** There is a structural C_1>=0,
independent of epsilon, M, alpha and j, with the following property.
For every fixed finite M and fixed 0<epsilon<=e^{-M}, put
C=C_0+C_1 and w(tau)=e^{-C tau}. Uniformly for
tau_f in [e^{-M},e^{-z_0}],
\[
 \begin{split}
 &\int_{T_-}^{T_+}\int_{\tau_f}^{T-a}
             w S_{\rm cov}\,d\tau dT\\
 &\qquad\le
 \int_{T_-}^{T_+}\int_{\tau_f}^{T-a}
       w\{\tfrac12D_{\rm sm}+R_{\rm lg}+C_1R\}\,d\tau dT
          +{\cal E}_{j,\alpha,\epsilon,M},
 \end{split}                                             \tag{PCC6}
\]
where the error is nonnegative and
\[
 \lim_{\alpha\downarrow0}\limsup_{j\to\infty}
           {\cal E}_{j,\alpha,\epsilon,M}=0
 \tag{PCC7}
\]
at fixed epsilon,M, with the original reward-mollification errors
removed in their authorized order.

A pointwise upper bound with an absolutely integrable vanishing
native error implies PCC6. A genuinely signed spacetime estimate
also suffices; its prefix and endpoint dependence must be exactly
as stated. There is no requirement to estimate the positive part
of S_cov if its signed integral can be paid.

Constants C_epsilon or C_(epsilon,M) are allowed in the ERROR, for
example C_epsilon d_j^theta or C_(epsilon,M) times a vanishing
classical remainder. They are NOT allowed to replace C_1 as a risk
clock without a separate quantitative argument. The latter would
make the source lower floor deteriorate with the observation scale.

## 3. Proof that this estimate closes the native contradiction

Combine PCC1, PCC4 and PCC6. For each admissible tau_f,
\[
 \int_T\int_{\tau_f}^{T-a}
     w(R'-CR)\,d\tau dT
 \le-\int_T\int_{\tau_f}^{T-a}wS\,d\tau dT
          +{\cal E}_{j,\alpha,\epsilon,M}.
\]
The left side is exactly
\[
 -w(\tau_f)\int_{T_-}^{T_+}R(T,\tau_f)dT,
\]
because the upper endpoint has zero population.
Every genuine birth time lies inside this integration domain,
since tau_f<T_--b. As 0<=tau<=H, PCC2 gives
\[
 \boxed{\quad
 w(\tau_f)\int_{T_-}^{T_+}R(T,\tau_f)dT
    \ge e^{-CH}c_{\rm src}
                 -{\cal E}_{j,\alpha,\epsilon,M}.
 \quad}                                                   \tag{PCC8}
\]
In particular, since w<=1, the unweighted averaged fine risk has
the same lower bound.

Fix M and epsilon<=e^{-M}. Perform the native classical passage
at fixed alpha, then send alpha to zero. For every fixed M,
the constraint M<=c_f/alpha eventually holds. PCC7 makes the error
uniformly vanish for all the fine levels z in [z_0,M].
Integrating PCC8 over those levels and using PCC3 yields
\[
 (M-z_0)e^{-CH}c_{\rm src}\le C_{\rm fine}.               \tag{PCC9}
\]
Now let M increase AFTER that native limit, choosing a fresh fixed
positive epsilon resolving each finite range. All constants in
PCC9 are structural. The inequality is impossible for sufficiently
large M.

Equivalently, once C is known one may choose a single finite
M>z_0+2e^{CH}C_fine/c_src, then choose epsilon, and finally take
the native parameters small. This is the same order, with no
unjustified simultaneous diagonal.

Thus PCC6--7 would rule out the saved contradiction sequence and
complete the existing target reduction. They have not been proved.

## 4. Equivalent same-U formulation

PRC-L Section 6 also gives the unrestricted NLA U-envelope:
\[
 B_U'=J_U-S_U,\qquad B_U(T,T-a)=0.
\]
BTR-H has the structural upper ledger
\[
 J_U\le C_0^U B_U-\tfrac12D_U-\tfrac12R_U^{\rm rec}
           +C_{\rm hp}
           +C\,E_N\Gamma_{Q_S}U,
 \tag{PCC10}
\]
where
C_hp=2E_N[(U-u_U)D_G u_U], and both negative forms use the
TRUE U receiving field. The ordinary native Gamma_U time integral
is O(d_j).

Therefore an estimate of the form PCC6 with
\[
 (S_{\rm cov},\tfrac12D_{\rm sm},R_{\rm lg},R)
 \quad\hbox{replaced by}\quad
 (C_{\rm hp},\tfrac12D_U,\tfrac12R_U^{\rm rec},B_U)
\]
and a structural risk clock is also sufficient.
HRP-N/PRC-L may equivalently express it with the spatial receiver
residual barU-u_U, while retaining the differentiated U ledger.

The U source is bounded below by the binary predictor-uniform
source floor minus the actual NLA initial error. The unrestricted
fine values differ by at most 2E_N|U-I|. On any fixed logarithmic
range, its integrated cost is at most C M d_j and vanishes in
the prescribed order. These are actual same-law comparisons;
the sharp modulus belongs only to the original theta decoder.

## 5. Immediate next executable action and nonclaims

The next mathematical action is to establish PCC6 for the exact
conditional coefficient covariance in PCC5, or the equivalent
same-U residual in PCC10, using the fixed future reward, genuine
source chronology, and original selected/control structure.

The pointwise selector test PRC-S shows that a local payment solely
by vanishing folded-field work cannot replace that spacetime task.
KEC/KEF distinguish a shrinking future reward from the actual fixed
future averaging. Neither calibration disproves PCC6 in its full
native scope.

PRC-C is a conditional closure theorem. No claim is made that its
covariance hypothesis, or the original mathematical target, has
been resolved.

Exact sources:
- JBP: 8435117a14ed78899841d99957ccb64c3d01d5e1,
  JBP1, JBP14--17.
- PRC: bcc24c5be9d723a0ef1df376fb913221e30739fc.
- PRC-L v2: 1869d07b4d3dfd8eae17a05b2f88b0e8178f6049.
- BTR-H: 45286c29866f9e90c407c830de4563570dc5a5e6.
- HRP-N: ea92bb8dddbfe9e244d35bf8a21f6d1ea6081534.
- NLA v2: a0b78dd9cf86ae5c47327a3028c7754b878fd8e9.
- LFB: c70dd6a3dca90da8b3718f11048982872a779bbe.
- PRC-S v2: a2fa538586a985a5fd984c9af00d4bddefb30d23.
