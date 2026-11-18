# Positive channels: exact common-flux/covariance split and a paid radial defect

Date: 2026-11-18 UTC. Author: /root/product_current.
Identifier: **CAC28**, version 1.
Status: exact finite-edge decomposition and parameter/source refinement;
independent audit requested. The leading signed covariance current remains
unpaid. No complete binary rectangle or target resolution is claimed.

## 1. Same-law setup and a two-sided shell mask

Use PCE28's original colored measures, its fixed stable-measure cell
averages \(q_j(t,\zeta)\in[\lambda,\Lambda]\), and its fixed dyadic
shell/cell dictionary. The baseline remains the full constant
\(\lambda\) stable generator. Put \(a_j=q_j-\lambda\ge0\).
Neither the original law nor its immutable bit is changed.

Write \(\kappa_h=h^{-1/\sigma}\), \(Z=1+\log(1/h_0)\), and fix
\(0<\tau<1/8\), \(B\ge2\). Make the following allowed refinement of
PCE's upper-shell mask: activate a WHOLE shell of inner radius \(a\)
only when
\[
 r_h\le a\le B/\kappa_h,\qquad
 r_h=\tau^{1/(2-\sigma)}/\kappa_h.                    \tag{CAC1}
\]
The fixed global dictionary begins at
\(r_{\min}=\tau^{1/(2-\sigma)}/\kappa_{\max}\), so it contains
every required shell. A harmless fixed dyadic endpoint convention
only changes constants.

All additional omitted inner marks have \(|w|\le C r_h\).
EWR's actual weighted paired second-derivative estimate therefore
pays their literal source by
\[
 C\kappa_h^2 r_h^{2-\sigma}
   =C\tau\kappa_h^\sigma.                            \tag{CAC2}
\]
This is the same core estimate as PCE, now applied at the current
scale rather than only at the smallest declared floor. The active
cell cancellation and the one-sided outer-tail estimate are
unchanged. In particular the complete PCE source certificate remains
\[
 C_T Z[\tau+\epsilon B^{3-\sigma}+B^{-\sigma}].        \tag{CAC3}
\]
The source vector \(b=(\lambda,a_1,\ldots,a_N)\) is fixed over \(h\).
Only the mark feature \(c_h\) changes. No auxiliary derivative of
\(b\), and no unmentioned derivative of an \(h\)-dependent potential
built from \(c_h\), is introduced.

The active marks obey the rank-free mass estimate
\[
 \sum_{j\ {\rm active}}\nu(E_j)
 \le C r_h^{-\sigma}
 =C\kappa_h^\sigma\tau^{-\sigma/(2-\sigma)}.          \tag{CAC4}
\]
The cells are disjoint; this is NOT the number of channels times a
worst-cell mass.

## 2. Exact observed flux split

At a fixed physical time, fixed observation parameter, and one
active channel, write
\[
 P_i=K_h*\mu_i,\quad P=P_0+P_1,\quad u=P_1/P,\quad U=u(1-u),
\]
\[
 N_i=K_h*(a_j\mu_i),\quad
 A_i=N_i/P_i,\quad A=(N_0+N_1)/P.
\]
The positive kernel and the original positive color masses make
\(P_i>0\). The coefficient labels obey \(0\le A_i,A\le\Lambda-\lambda\).

Define the actual conditional coefficient-bit covariance
\[
 C=U(A_1-A_0),\qquad W=PC=N_1-u(N_0+N_1).            \tag{CAC5}
\]
Then, exactly,
\[
 N_0=AP_0-W,\qquad N_1=AP_1+W.                       \tag{CAC6}
\]
These are posterior quantities of the SAME original marked measure.
There is no refitted coefficient law or replacement of the bit.

Let \(H=\widetilde H_\delta\) be CSP28's fixed-density-bound monotone
repair, \(r=1+\delta\), and \(\beta_i=\partial_iH\). Its linear repair
does not affect the following identities. Put
\[
 \Delta(X)=H(X)-DH(X)\cdot X
 =X_0^r+X_1^r-2^{-\delta}(X_0+X_1)^r\ge0.           \tag{CAC7}
\]
The global bound is
\[
 0\le\Delta(X)\le(1-2^{-\delta})(X_0+X_1)^r
                 \le\delta\log2\,(X_0+X_1)^r.       \tag{CAC8}
\]

For two positive color vectors \(X,Y\), use the concavity Bregman gap
with tangent at \(Y\):
\[
 D_H(X,Y)=H(Y)+DH(Y)\cdot(X-Y)-H(X)\ge0.
\]
The exact Euler-defect identity is
\[
 [DH(Y)-DH(X)]\cdot X
       =D_H(X,Y)+\Delta(X)-\Delta(Y).                \tag{CAC9}
\]
Its reversed version is retained; replacing \(H\) by a degree-one
entropy would incorrectly discard the last two terms.

## 3. The complete finite-channel current

Let the symmetric translation generator of this finite cell be
\[
 L_jf(y)=\int_{E_j}[f(y+\mathcal Lw)-f(y)]\,\nu(dw).
\]
Here \(\mathcal L\) is the actual frozen kinetic injection for the
observation. Since the cell is even, this is equivalently its
paired second-difference convention with factor \(1/2\).

For \(X=P(y)\), \(Y=P(y+\mathcal Lw)\), and
\(A_X=A(y),A_Y=A(y+\mathcal Lw)\), the common-flux contribution is
\[
 \begin{split}
 J_{\rm common}
 &=\sum_i\int\beta_i L_j(AP_i)\\
 &=\frac12\int_{\mathbb R^{2d}}\int_{E_j}
 \big[A_XD_H(X,Y)+A_YD_H(Y,X)\\
 &\hspace{37mm}+(A_X-A_Y)(\Delta(X)-\Delta(Y))\big]
             \,\nu(dw)\,dy.                         \tag{CAC10}
 \end{split}
\]
To check the factor, start from
\[
 \sum_i\int\beta_iL_j(AP_i)
 =-\tfrac12\iint[DH(Y)-DH(X)]\cdot(A_YY-A_XX),
\]
then apply CAC9 in both orientations. The first two terms in CAC10
are nonnegative because the channel coefficient is nonnegative.

The remaining covariance contribution is also exact. Since
\[
 \beta_1-\beta_0=-rZ_\delta,\qquad
 Z_\delta=\frac{P_1^\delta-P_0^\delta}{\delta},
\]
one has
\[
 \begin{split}
 J_{\rm cov}
 &=\int(\beta_1-\beta_0)L_jW\\
 &=-r\int Z_\delta L_jW\\
 &=\frac r2\iint
 [Z_\delta(y+\mathcal Lw)-Z_\delta(y)]
 [W(y+\mathcal Lw)-W(y)]\,\nu(dw)\,dy.                \tag{CAC11}
 \end{split}
\]
Thus the FULL channel current is \(J_{\rm common}+J_{\rm cov}\).
The current has not been replaced by the absolute value of either
color current. As \(\delta\to0\), \(Z_\delta\to\log(P_1/P_0)\);
CAC11 therefore retains a leading Shannon coefficient/density
cross term. Its sign is not fixed.

At a fixed positive floor all these finite-channel pairings are
ordinary integrable pairings. The full constant baseline has
\[
 \sum_i\int\beta_i\lambda L_\nu P_i
 =\frac{\lambda}{2}\iint[D_H(X,Y)+D_H(Y,X)]\,d\nu\,dy
 \ge0,                                             \tag{CAC12}
\]
with the full small/large stable marks retained. This is understood
first on symmetric annuli; the stable smoothing and bounded
first variations at the declared floor justify the complete
current limit. No separate divergent expression is subtracted.

## 4. The shared-coefficient radial defect is paid

Only the last term of CAC10 is sign-indefinite besides CAC11.
Since \(0\le A\le\Lambda-\lambda\), CAC8 gives
\[
 \left|\tfrac12\iint
 (A_X-A_Y)(\Delta(X)-\Delta(Y))\right|
 \le C\delta\,\nu(E_j)\int P^r.                      \tag{CAC13}
\]
Indeed \(|\Delta(X)-\Delta(Y)|\le\Delta(X)+\Delta(Y)\);
translation invariance makes the two integrals equal. Summing
disjoint active cells and using CAC4 proves
\[
 J_{\rm approximant}
 \ge \lambda\mathcal D_H
       +\sum_{j\ {\rm active}}J_{{\rm cov},j}
       -C\delta\kappa_h^\sigma
             \tau^{-\sigma/(2-\sigma)}\int P^r.     \tag{CAC14}
\]
The nonnegative channel gaps may also be retained; CAC14 discards
them only to display the unpaid term cleanly.

For a fixed product count \(k\), its stable kernel supremum gives
\[
 \int P^r\le M_{\rm den}^{\delta}\int P
 \le C_k e^{C_k\delta Z}
\]
on the original normalized law. At a fixed physical strip,
integration over \(h_0\le h\le1\) therefore costs at most
\[
 C_{T,k}\delta Z\,\tau^{-\sigma/(2-\sigma)}
                       e^{C_k\delta Z}.            \tag{CAC15}
\]
Here \(\int\kappa_h^\sigma dh=\log(1/h_0)\).
The product's genuine block-axis channels merely change a fixed
\(k\)-dependent constant.

For example, set \(\tau=Z^{-s_0}\), \(s_0>1\), and choose
\(\delta=cZ^{-b_\delta}\) with
\[
 b_\delta>1+\frac{s_0\sigma}{2-\sigma},              \tag{CAC16}
\]
also taking \(b_\delta\) at least as large as PEA's sufficient
factor-radius exponent. Then CAC15 tends to zero and
\(\delta Z\to0\). PCE/EWR's logarithmic-gradient source payment
does not introduce a reciprocal \(\delta\), so taking this smaller
polynomial exponent does not undo CAC3. MOM's exponentially
small bulk source would also tolerate a smaller polynomial
\(\delta\), provided this two-sided mask and its paid core are
retained.

If the factor-label square radius grows like \(Z^a\), KPF's
fine-face condition becomes
\[
 (k+1)/2>a+b_\delta .
\]
One can choose this odd \(k\) once. The exponent \(b_\delta\) and
the rank exponent \(a\) do not grow with that fixed product count;
its constants may. No circular dimension-free claim is used.

## 5. What remains

The small nonhomogeneous shared-\(A\) defect has now been reduced
to a vanishing literal source. The actual leading obligation is
the signed sum in CAC11, together with the retained positive
baseline and channel Bregman terms, on the same marked original law.

CSE shows that this covariance term cannot be paid by only
within-color coefficient gradients, nor by a uniformly bounded
collection of the three unpolarized quadratic Hessians. PSO/SCB/SCG
show why certain local positive or uniformly coarse-controlled
zero-axis scalar potentials cannot complete it. Those diagnostics
do not establish a sign for its spatial integral and do not rule
out an exact integrated or observation-dependent completion.

The present note does not subtract unpolarized PEA inequalities.
It does not differentiate an \(h\)-mask inside an auxiliary
potential, turn a lower tail estimate into an upper estimate, or
claim that finite-factor approximation alone proves the target.

Sources:
PCE28 v1 559287ad7c3006b25da1517bcbae6aab5bd2a8d1;
EWR28 v2 387989a2fc5d9c5fca1d5302bcd87f450345bf3a;
CSP28 v2 63c7990674ab58bf8a66cecf64aeb09c3c618a56;
KPF28 v1 ce168742b3c4957b4f800b1abd6619c019708412;
CSE28 v1 12465788fe017c9f54ec3f781d947f972dedf161.

Fixed research deadline: 2026-11-18 04:39:15 UTC.
