# HAC30 — Horizon averaging defeats affine native cancellation in a two-atom Gaussian calibration

**18 November 2026, version 1.** Exact weighted local-Gaussian calculation. This is a new reason to retain the SAME native height field for every prospective horizon. It is not a full stable-mark theorem, not a general-mixture theorem, and not a claim that a pointwise near-contact gradient bound exists.

Source calibration: SCF30, blob 3401120582cbbfda9dae3f79984671181e4d4796. ODP30, blob 492b024c441655f0726463aa7a54f4a01cd3dc2e, remains an obstruction to replacing finite native increments by a pointwise gradient estimate.

## 1. Exact experiment and the common-horizon restriction

Fix a physical time. Consider two phase atoms with the SAME position and velocity difference \(v\ne0\). Their prospective free-chart separation at remaining age \(r\) is
\[
 L_r=(rv,v).
\]
Put \(\mathfrak a=2/\sigma>1\), and use the actual compatible Gaussian covariance
\[
 \Omega_r=2\theta r^{\mathfrak a}
 \begin{pmatrix}
 r^2/(\mathfrak a+2)&r/(\mathfrak a+1)\\
 r/(\mathfrak a+1)&1/\mathfrak a
 \end{pmatrix}\otimes I_d .
\]
Let \(D_r=(rI,I)^{\mathsf T}\). Direct inversion gives
\[
 d_r:=D_r^{\mathsf T}\Omega_r^{-1}L_r
        ={\mathfrak a+1\over\theta}r^{-\mathfrak a}v.
 \tag{1}
\]

For positive masses \(\pi_i\), consider the geometric Gaussian overlap
\[
 E_r=\int f_0^{\,1-p}f_1^p,\quad0<p<1,\qquad
 E_*=\pi_0^{1-p}\pi_1^p.
\]
This is the exact geometric overlap, rather than the full three-slot binary risk. Gaussian integration yields
\[
 E_r=E_*\exp(-b r^{-\mathfrak a}),\qquad
 b={p(1-p)(\mathfrak a+1)\over2\theta}|v|^2.
 \tag{2}
\]

Use local affine heights with exponential weights. Let \(A_0,A_1\in\mathbb R^d\) be their negative logarithmic weight slopes. They are arbitrary, but they must be FIXED as \(r\) varies: the actual height field at this physical time is common to every prospective horizon.

An infinitesimal physical Gaussian velocity covariance
\(c\,r^{\mathfrak a-1}I\,dt\), with \(c>0\), has the exact native physical contribution
\[
 {\mathscr P}_r
 ={c\over2}r^{\mathfrak a-1}E_r
 \left[(1-p)|A_0-pd_r|^2
       +p|A_1+(1-p)d_r|^2\right]\ge0 .
 \tag{3}
\]
This is SCF's exact Gaussian-tilt square formula in the geometric case. The actual backward covariance contributes
\[
 -{\mathscr D}_r,\qquad
 {\mathscr D}_r=\theta p(1-p)r^{\mathfrak a-1}E_r|d_r|^2.
 \tag{4}
\]
At one selected age, arbitrary unequal \(A_i\) can make (3) zero. The following result shows why that pointwise cancellation cannot automatically be used for every horizon.

## 2. A uniform weighted-variance lemma

Fix \(0\le\gamma<1\) and an interval \(r\in[r_0,R]\), with
\[
 0\le r_0\le R/2.
\]
For the weight
\[
 w(r)=r^{\mathfrak a-1-\gamma}E_r,
\]
put
\[
 I_0=\int w,\quad I_1=\int w\,d_r,\quad
 I_2=\int w\,|d_r|^2 .
\]
Minimizing the integrated square expression in (3) over the two FIXED vectors gives exactly
\[
 \inf_{A_0,A_1}\int_{r_0}^R r^{-\gamma}{\mathscr P}_r\,dr
 ={c\over2}p(1-p)
       \left[I_2-{|I_1|^2\over I_0}\right].
 \tag{5}
\]

For every fixed \(X<\infty\), there exists
\[
 \delta_{\mathfrak a,\gamma,X}>0
\]
such that
\[
 b/R^{\mathfrak a}\le X
 \quad\Longrightarrow\quad
 I_2-{|I_1|^2\over I_0}
       \ge\delta_{\mathfrak a,\gamma,X}I_2 .
 \tag{6}
\]
The constant is independent of \(p,\pi_i,v,R,r_0\).

Here is a complete proof of the uniformity. Substitute
\[
 u=(r/R)^{\mathfrak a},\quad
 \ell=(r_0/R)^{\mathfrak a}\le2^{-\mathfrak a},\quad
 x=b/R^{\mathfrak a},\quad
 \eta=\gamma/\mathfrak a<1.
\]
All scalar prefactors cancel in the variance ratio. Define
\[
 J_n(x,\ell)=\int_\ell^1e^{-x/u}u^{-n-\eta}\,du,
 \quad n=0,1,2.
\]
The fraction to be bounded away from one is
\(J_1^2/(J_0J_2)\). For each nondegenerate parameter pair it is strictly less than one by strict Cauchy--Schwarz, since \(1/u\) is nonconstant on an interval of uniformly positive length.

The only singular corner is \(x,\ell\downarrow0\). Write
\(s=\max(x,\ell)\). The top part of the interval gives \(J_0\ge c>0\), uniformly for \(x\le X\). For small \(s\),
\[
 J_2\ge c\,s^{-1-\eta}.
\]
If \(\eta>0\), splitting at \(u=s\) and substituting \(x/u\) below that point gives
\(J_1\le C_\eta s^{-\eta}\). Hence
\[
 {J_1^2\over J_0J_2}\le C_\eta s^{1-\eta}\to0.
\]
For \(\eta=0\), the bound is
\(J_1\le C[1+\log(1/s)]\), giving the ratio
\(O(s[1+\log(1/s)]^2)\to0\).
Away from this corner the integrals are continuous on the compact parameter set, including the boundary \(x=0,\ell>0\). Strict Cauchy--Schwarz and compactness prove (6).

## 3. Far normalized separation has an absolute exponentially small copy budget

When \(x=b/R^{\mathfrak a}\ge X\ge1\), equation (4) gives
\[
 \int_{r_0}^Rr^{-\gamma}{\mathscr D}_r\,dr
 ={2(\mathfrak a+1)\over\mathfrak a}
          E_*R^{-\gamma}\,xJ_2(x,\ell).
\]
The substitution \(s=x/u\) yields
\[
 xJ_2=x^{-\eta}\int_x^{x/\ell}e^{-s}s^\eta\,ds
 \le C_\eta e^{-x}.
\]
Thus
\[
 \boxed{\quad
 \int_{r_0}^Rr^{-\gamma}{\mathscr D}_r\,dr
       \le C_{\mathfrak a,\gamma}E_*R^{-\gamma}e^{-X}.
 \quad}                                                   \tag{7}
\]
This is an ABSOLUTE mass bound, not a bound relative to a possibly tiny integrated risk.

## 4. A retained averaged copy fraction

Choose \(\theta/c\) so small that
\[
 {c\over2\theta}\delta_{\mathfrak a,\gamma,X}\ge2.
\]
For moderate normalized separation, (5)--(6) imply that the averaged physical contribution is at least twice the averaged copy debit. For far separation use (3) and (7). Combining both regions gives, for every pair of fixed native slopes,
\[
 \boxed{\quad
 \int_{r_0}^Rr^{-\gamma}
              ({\mathscr P}_r-{\mathscr D}_r)\,dr
 \ge
 \int_{r_0}^Rr^{-\gamma}{\mathscr D}_r\,dr
       -C_{\mathfrak a,\gamma}E_*R^{-\gamma}e^{-X}.
 \quad}                                                   \tag{8}
\]
If the local physical covariance scale is
\(c=c_0\theta^{(2-\sigma)/2}\), as suggested by a stable small-mark ball, then \(c/(2\theta)=(c_0/2)\theta^{-\sigma/2}\), so the required choice is possible with a small fixed \(\theta\). This sentence is parameter arithmetic, not a proof that the actual finite stable reserve supplies (3).

For a fixed physical time and horizons in \([H,2H]\), the available age interval is \([H-t,2H-t]\) before \(t=H\), and \([0,2H-t]\) afterward. The former lower endpoint is at most half the upper one. With a positive fine-age floor, the last physical-time strip where this fails has width comparable to that floor; any use of (8) there must retain the true floor. The factor \(R^{-\gamma}\) in (7)--(8) is integrable in the outer physical-time variable because \(\gamma<1\).

## 5. Exact scope and next extension

The result is a weighted horizon-average statement for two Gaussian atoms, common position, geometric overlap, and local affine exponential-height weights. It uses arbitrary unequal native slopes; it does not assume exact sharp contact. It shows that SCF's one-age cancellation does not by itself obstruct a SAME-law horizon average.

For the actual problem one would still need a finite original-mark reserve, the true tapered polynomial loss, arbitrary spatial separation, and the actual posterior pair weights of general populations. Such weights can depend on age and cannot be replaced by the simple two-atom overlap in (2) without proof. No native stochastic law is refitted in this calibration, and no complete stable current or PDE conclusion is asserted.
