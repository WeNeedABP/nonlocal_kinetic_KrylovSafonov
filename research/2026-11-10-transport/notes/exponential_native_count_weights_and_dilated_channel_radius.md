# Exponential native count weights and the dilated-channel generating radius

Date: 2026-11-10 UTC. Author: /root/transport_alternative.
Abbreviation: **ECW**.
Status: new weighted native estimate and quantitative limitation;
independent audit requested.

This extends CWF to a genuine exponential count weight. It gives fixed
factorial/power weights with explicit factorial growth. The small old
count rate survives in the terminal overshoot moment, but not in the
receiving-curvature coefficient. Consequently the admissible exponential
tilt remains bounded as the broad source scale R grows. Applying it to
CWL improves a lower-order native transfer factor, but leaves its
exp(Theta(R^2 log R)) scale and the existing fine-risk obstruction.

## 1. Exact old law, two distinct channel parameters, and native input

Use the original stopped CPB/CWF classical law on a fixed horizon T,
with its future buffer, immutable bit, actual true exit tau_j, and
receiving overshoot. Write H=min(W,1-W), F=clip W stopped at that exit,
G=|F-I|, and retain
\[
 dH=dM^H-dK+a_j(t)dt,\quad dK\ge c\,{\cal A}_Wdt,
 \quad d|B|\le C\,dK+h_jdt .
 \tag{ECW1}
\]
The original clipped variation is B^F, including both clipping clocks.
Set
\[
 b_j=E G_0,\qquad o_j=(E O_j^2)^{1/2},\qquad
 e_j^{\rm src}=\int_0^T a_j(t)dt .
\]
In the prescribed fixed-alpha then classical/true-exit limit,
b_j+o_j+e_j^src<=C_T alpha+o_j(1). The notation o_j for the overshoot
norm in this display is distinct from a generic vanishing error.

For the broad product channel use exactly CWL2--3:
\[
 J_R(v,dy)=g_R(v)r_R(y)dy,\quad
 g_R(v)=R^{-\sigma}g(v/R),\quad r_R(y)=R^{-d}r(y/R),
\]
\[
 K_R^{\rm ev}(v,dy)
   =g_R(v)[r_R(y)+r_R(2v-y)]dy .
\]
Let N count J_R up to the original exit, including a selected jump
that causes it. There are TWO different size parameters:
\[
 \lambda_R=\|g_R\|_\infty=R^{-\sigma}\|g\|_\infty,\qquad
 \kappa_R=\sup_{v,w\ne0}
 \frac{K_R^{\rm ev}(v,d(v+w))}{\nu(dw)} .
 \tag{ECW2}
\]
Stable scaling gives
\[
 \kappa_R=\kappa_1=:\kappa<\infty.                    \tag{ECW3}
\]
Both are proportional to the reserved channel's amplitude. Only
lambda_R decreases with R. The channel is genuine by CWL3.

For z=1+theta>=1 let A_z(t)=z^(N_t). Its old exponential moment is
\[
 E z^{aN_t}\le\exp[\lambda_Rt(z^a-1)],\qquad a>0.      \tag{ECW4}
\]
This follows by the compensated counting identity and Gronwall under
the bounded old intensity. No Poisson/state-independence assumption
is made.

Define the explicit native input
\[
 {\cal D}_{j,z,R}
   =b_j+o_j\exp\{\tfrac12\lambda_RT(z^2-1)\}
       +e_j^{\rm src}\exp\{\lambda_RT(z-1)\}.         \tag{ECW5}
\]
It is O_z(alpha)+o_j(1), uniformly in R>=1 for each fixed z.

## 2. Exact generating-function products and closure

Let
\[
 {\cal R}_z
  =E\int_0^{T\wedge\tau_j}z^{N_t}
                    \int J_R(V_t,dy)G_y\,dt,\qquad
 {\cal K}_z=E\int_0^Tz^{N_{t-}}dK_t .
\]
At a selected event,
Delta(z^N)=theta z^(N_pre). The two product terms combine into
theta z^(N_pre) H_post. Therefore the folded identity is exactly
\[
 E[z^{N_T}H_T]
   =E H_0-{\cal K}_z
        +E\int z^{N_t}a_j(t)dt
        +\theta E\int z^{N_t}J_RH_y\,dt .           \tag{ECW6}
\]
The receiving value includes a true exiting receiver. Since H_y<=G_y
and -H_T<=O_j, Cauchy-Schwarz and ECW4 imply
\[
 {\cal K}_z\le{\cal D}_{j,z,R}+\theta{\cal R}_z.       \tag{ECW7}
\]

For either convex clipping function p_0(u)=u^- or p_1(u)=(u-1)^+,
the analogous product has source theta z^N J_R p_k(W_y)>=0.
It has the favorable subtracted sign when solving for the weighted
clipping compensator. Thus the CWF clipping argument gives
\[
 \begin{split}
 &E\int z^{N_t}{\cal A}_fdt+
 E\int z^{N_{t-}}d|B^F|\\
 &\qquad\le C[{\cal D}_{j,z,R}+\theta{\cal R}_z].
 \end{split}                                                       \tag{ECW8}
\]
The same bound holds for raw curvature, |TW|, and |L_qW| by ECW1
and CPB's pointwise comparison. The constants depend on the fixed
structural tuple and horizon, not on R or the classical derivatives.

Binary affinity supplies the exact loss product
\[
 E[z^{N_t}G_t]
 =E G_0+E\int_0^t z^{N_{s-}}(1-2I)dB_s^F
              +\theta E\int_0^{t\wedge\tau_j}z^{N_s}J_RG_y\,ds .
\]
Consequently
\[
 \sup_{t\le T}E[z^{N_t}G_t]
       \le C[{\cal D}_{j,z,R}+\theta{\cal R}_z].       \tag{ECW9}
\]

Finally the SAME incoming even receiving identity is
\[
 \int K_R^{\rm ev}(v,dy)G_y
     =2g_R(v)G_v+(1-2I)L_{K_R^{\rm ev}}f .
\]
Since |L_K f|<=kappa A_f/2 and J_R<=K_R^ev,
\[
 {\cal R}_z
 \le2\lambda_RT\sup_tE[z^{N_t}G_t]
                     +\tfrac{\kappa}{2}E\int z^{N_t}{\cal A}_fdt
 \le B_R[{\cal D}_{j,z,R}+\theta{\cal R}_z],
 \tag{ECW10}
\]
where one may take
\[
 B_R=C_0(\kappa+T\lambda_R)                           \tag{ECW11}
\]
for a fixed structural C_0 from ECW8--9.

Thus whenever
\[
 \boxed{\quad \theta B_R<1,\qquad z=1+\theta, \quad}   \tag{ECW12}
\]
the full weighted package closes:
\[
 {\cal R}_z\le
  \frac{B_R}{1-\theta B_R}{\cal D}_{j,z,R},
\]
\[
 \boxed{\quad
 \sup_tE[z^{N_t}G_t]
 +E\int z^{N_t}({\cal A}_W+{\cal A}_f+|TW|+|L_qW|)dt
 +E\int z^{N_{t-}}d|B^F|
 \le\frac{C}{1-\theta B_R}{\cal D}_{j,z,R}.
 \quad}                                             \tag{ECW13}
\]
Choosing theta B_R<=1/2 keeps a fixed margin. A single theta>0 can be
chosen for every R>=1, but this admissible range does not grow like
R^sigma or R^(2+sigma).

All identities are first stopped at bounded count and native clocks.
The displayed absorption then bounds the localized nonnegative
quantities uniformly. Fatou removes the localizations, while ECW4
and the sharp overshoot norm pay the signed terminal terms. This
avoids presuming square integrability of an unlocalized product
martingale.

## 3. Factorial weights, optional squares, entropy and the NMS response

The exact binomial generating function is
\[
 (1+\theta)^N=\sum_{k\ge0}\theta^k {N\choose k}.
\]
Every nonnegative quantity in ECW13 therefore obeys the falling-factorial
bound
\[
 E[(N)_k\,{\cal W}]
 \le k!\,\theta^{-k}\frac{C}{1-\theta B_R}{\cal D}_{j,z,R},
 \tag{ECW14}
\]
with the appropriate incoming weight when W is an integral or jump sum.
Equivalently ordinary kth powers are bounded by
k! (log z)^(-k) times the exponential-weight estimate. This gives
quantitative constants C_k; it does not give a factor lambda_R^k
multiplying the native deficit.

For completeness the full optional square is also paid. The exact
selected-event algebra for z^N G^2 has extra term
theta z^(N_pre)G_post^2>=0. Solving its product identity for the
optional square and using G^2<=G gives
\[
 E\sum_{s\le T}z^{N_{s-}}|\Delta F_s|^2
       \le C{\cal D}_{j,z,R}/(1-\theta B_R).          \tag{ECW15}
\]
Likewise the selected absolute jump sum is bounded by
\[
 E\sum_{J_R\ {\rm events}\ S\le T\wedge\tau_j}
                  z^{N_{S-}}|\Delta F_S|
 \le\lambda_RT\sup_tE[z^{N_t}G_t]+{\cal R}_z
 \le C_z{\cal D}_{j,z,R}.                            \tag{ECW16}
\]
All actual receiving marks, including the exit, appear in these sums.

NCE's entropy extends without a new source loss. Use its NONNEGATIVE
convex representative
Phi_epsilon(s)=int_0^s log(1+u/epsilon)du.
It lies between zero and L_epsilon s, and its Bregman remainder
dominates |Delta F|^2/[2(G_pre+G_post+epsilon)].
In the z^N product, the selected source is
theta z^N J_R Phi_epsilon(G_post)>=0. It has the favorable sign when
solving for entropy production. The terminal and drift terms are paid
by ECW8--9. Thus
\[
 E\int z^{N_t}\int
   \frac{|\Delta_w f|^2}{G_v+G_{v+w}+\epsilon}q\nu(dw)dt
 \le C_z{\cal D}_{j,z,R}\log[(1+\epsilon)/\epsilon].   \tag{ECW17}
\]
The even receiving second factor is paid exactly as in NCE9--10,
now with z^N. Its additional constant term is
epsilon E int z^N dt<=T epsilon exp(lambda_RT theta).

Therefore the complete NMS small/large mark split also holds with this
weight. At fixed z and fixed alpha, choose epsilon=alpha and the
audited NMS mark split before taking the original classical limit.
For every fixed bounded globally Lipschitz b(v),
\[
 E\int z^{N_t}\int|\Delta b|\,|\Delta f|q\nu(dw)dt
        \le C_z\alpha\Phi_\sigma(\alpha)+o_j(1),
 \tag{ECW18}
\]
where Phi_sigma is precisely CWL18. For b_R(v)=g(v/R), constants
are uniform in R>=1. Multiplying by R^(-sigma) gives the same
factor in Gamma_q(g_R,f) that cancels CWL's initial normalizer.

## 4. Why the curvature coefficient cannot acquire the small old rate

The loss of R^(-sigma) in the curvature coefficient of ECW10 is real
at the pointwise receiving interface. Take one smooth even function
F_*:[R^d]->[0,1], supported in a fixed annulus, nonzero, and with
F_*(0)=0. Let f_R(v)=F_*(v/R), at incoming v=0 with I=0. Then
\[
 G_v=0,\qquad
 \int J_R(0,dy)G_y
   =R^{-\sigma}g(0)\int r(z)F_*(z)dz=c_1R^{-\sigma},
\]
\[
 {\cal A}_{f_R}(0)
    =R^{-\sigma}\int|\delta_z^2F_*(0)|\nu(dz)
    =c_2R^{-\sigma},\qquad c_1,c_2>0.                \tag{ECW19}
\]
Hence no uniform pointwise replacement
J_RG_y<=C lambda_R(G_v+A_f)
can be valid: its right side here is O(R^(-2sigma)).
This is a diagnostic of the exact receiving inequality, not an
assertion that this one profile satisfies every fixed-horizon
native premise.

If the channel amplitude is reduced by a factor epsilon_g, both
kappa and a_*=int r g shrink by that factor. ECW12 may then allow
z of order epsilon_g^(-1), but the transformed marked rate
z a_* R^(-sigma) remains only O(R^(-sigma)). Reducing the reserved
amplitude does not produce the physical R^2 reset rate for free.

The theorem does not assert that a larger exponential native estimate
is impossible by every method. It identifies the precise non-small
source term in this generating-function closure and gives a sharp
pointwise test against simply inserting the missing rate factor.

## 5. Exact effect on CWL's capped accelerated transfer

Keep CWL's full actual cap convention. Let
\[
 \ell_R=R^{2+\sigma},\qquad
 K_{\rm cap}=\lceil2a_*R^2T\rceil,\qquad
 C_t^{\rm cap}
 =\ell_R^{\,N_t\wedge K_{\rm cap}}
   \exp[-(\ell_R-1)a_R(t\wedge S_{K_{\rm cap}})],
 \quad a_R=a_*R^{-\sigma}.                           \tag{ECW20}
\]
This likelihood is relative to the unaccelerated ground-state law,
where the marked rate is a_R. The original old rate was g_R(V_t);
these two compensators must not be interchanged.

Choose fixed 1<z_1<z_2 with(z_2-1)B_R<=1/2 for every R>=1.
For R sufficiently large that ell_R>=z_1, the elementary pathwise bound is
\[
 \ell_R^{N\wedge K_{\rm cap}}
      \le(\ell_R/z_1)^{K_{\rm cap}}z_1^N,\qquad
 (1+N)z_1^N\le C_{z_1,z_2}z_2^N .                  \tag{ECW21}
\]
Define the EFFECTIVE NATIVE TRANSFER FACTOR
\[
 {\mathfrak B}_R=(\ell_R/z_1)^{K_{\rm cap}}.
 \tag{ECW22}
\]
It is not a new uniform pointwise bound on the full path likelihood.

CWL's exact current-time density has its endpoint g_R(V_t) and
bounded lower potential, and its inverse-intensity shot weight obeys
L_h(t-)<=C(R^sigma/h)(1+N_(t-)) even after the cap.
For predictable old work before the original exit, combine this
density, ECW21, and ECW13 at z_2. For optional jump sums use the
conditional density at the ACTUAL jump time, rather than the final
count: E_new sum U_S=E_old sum Z_S U_S. This follows first on finite
mark cutoffs by optional projection of the true density martingale,
then by monotone convergence. At a selected jump N_S=N_(S-)+1,
so only the fixed factor z_2 is lost. This retains the true exit jump.

Apply this to ECW15--16 and then compensate under the capped law.
It pays the full actual jump bracket and the additional accelerated
reset drift, with all postcap marks still present, exactly as in
CWL14--17. For the complete ground-state drift, retain the
current-time endpoint g_R before dividing by it. ECW18 for
b_R supplies R^(-sigma), which cancels the initial
R^(-sigma)a_0(R) denominator, exactly as in CWL21.

Consequently the ENTIRE work package in CWL23 obeys
\[
 E_{\rm cap}\int L_h
   ({\cal A}_W+{\cal A}_f+|TW|+|L_qW|+\Gamma_{\rm cap}f)\,dt
 +E_{\rm cap}\int L_h(t-)\,d|B^{F,\rm cap}|_t
 \le C_T{\mathfrak B}_R\,\frac{R^\sigma}{h}\,
                   \alpha\Phi_\sigma(\alpha)+o_j(1),
 \tag{ECW23}
\]
in the original limit order, with alpha,R,h fixed before j tends
to infinity. For the old work, square, and acceleration drift
separately, Phi_sigma is unnecessary.

For bounded continuation errors after the old exit, the same terminal
bound ECW21 and an old exponential count moment give
C mathfrak B_R(R^sigma/h)P_old(exit)^(1/2).
The full continued count has the same bounded old intensity, so this
does not omit postexit events. It vanishes at fixed R,h in the
original classical limit. The actual source/age equation of the
HST descendant population remains separate from ECW23.

The improvement has strictly lower order:
\[
 \log{\mathfrak B}_R
   =K_{\rm cap}[(2+\sigma)\log R-\log z_1]
   =\log{\mathfrak A}_R-K_{\rm cap}\log z_1
   =\Theta(R^2\log R).                              \tag{ECW24}
\]
Thus the exponential native weight gains exp(-cR^2), but does NOT
replace CWL's exp(Theta(R^2 log R)) scale by exp(CR^2). Its admissible
tilt is far below ell_R=R^(2+sigma). No improved fine-copy/no-reset
scale closure follows.

## 6. Scope and evidence

This proves actual exponential and factorial native count estimates,
including the complete source, clipping, optional square, entropy,
and old/new drift conventions needed for the stated capped transfer.
It does not prove a large-tilt estimate at z=R^(2+sigma), and ECW19
explains why a naive small-rate receiving replacement is false.

Sources read completely:
CWF41e902b8db9f8a77f6255e2abbb16c97e4156c9e;
CWL5b79ba1d4966e28126ace25668a0059067ff50d9;
NCJ224316496e8306991e45c30dd9b261adbc79bb2b;
NCE29007ef3adf3fde811316d60c5235b257d13a6de;
NMSdd50b8948b8b2512961c1e24f83f2c74c042882b;
CPB9c264371414cff9e6206dfe9c9abb6c36147c00d.
All are repository arguments with their archived native conventions.
The unrestricted target remains unresolved.

Written and preserved through the functioning GitHub connector after
the local executor outage. No local numerical computation is claimed.
