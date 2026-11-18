# TSCF30 — Two-slot positive-polynomial clock and an exact native finite-pair identity

**18 November 2026, version 1.** Proved frozen corollary and exact native identity. The full native Fisher comparison is not claimed. This is a simpler candidate functional; it does not silently replace FPC30's already audited three-slot conditional theorem.

Sources: EXF30 6fe0555e0dee5c89d2d8d5bba56a63417317ba65; TPG30 v2 4de55ba963b0333d122f9bd733ddb7a8ed5baca5; CRF30 6155d58c3a40212084c9c2c6780911535a878a0e; REF30 v2 379379cf0fa5064782958c4bd77341b3e287677f.

## 1. Two slots and the exact mapping

Let
\[
 \omega_0=1-p,\qquad \omega_1=p,\qquad0<p\le1/2.
\]
At each output, let the two positive profiles be polynomials
\[
 \Phi_i(y,b)=\sum_{k=1}^m c_{ik}(y)b^k,\qquad c_{ik}\ge0,
\]
whose coefficients are observed positive latent measures through the actual Gaussian covariance \(\Omega\). No star slot is present. Define
\[
 F(y)=\inf_{b_0^{1-p}b_1^p=1}
       [(1-p)\Phi_0(y,b_0)+p\Phi_1(y,b_1)].
 \tag{1}
\]
All frozen-law and regularization conventions are those of EXF. In particular, the original row remains the same actual even row in \([\lambda,\Lambda]\).

At the actual optimizer, put
\[
 D_i=m^{-1}\partial_{\log b}\Phi_i,\qquad
 D_i(y,b_i)=K,\qquad
 \eta_i=\partial_t\log D_i(y,e^t)|_{\log b_i},
\]
\[
 Z=(1-p)/\eta_0+p/\eta_1,\qquad
 \beta_i=(\omega_i/\eta_i)/Z .
\]
Then
\[
 1\le\eta_i\le m,\qquad K\le F\le mK,\qquad mKZ\le F.
 \tag{2}
\]
Both \(\log K\) and \(\log F\) have the exact Gaussian semiconvexity proved in EXF. This proof uses positive decision polynomials and an affine logarithmic constraint, not the existence of a total/star slot.

The risk is concave, coordinatewise nondecreasing, and degree one in the two input measures. Both pure-color endpoints are exactly zero. For \(\Phi_i=P_i b^m\), the envelope is exactly
\[
 F=P_0^{1-p}P_1^p.                                      \tag{3}
\]
The asymmetry is intentional; a single such risk has positive coarse supply when both initial color masses are positive.

## 2. The dominant-color finite-current estimate

Use EXF's notation for a fixed output mark \(v\):
\[
 b_v=v^{\mathsf T}\Omega^{-1}v,\quad
 R_v=\Delta_v^2\log K+b_v\ge0,\quad
 W_i=\eta_i^{-1}R_v-\Delta_v^2t_i\ge0,\quad t_i=\log b_i.
\]
Then
\[
 (1-p)W_0+pW_1=ZR_v.
\]
Let \({\cal D}_{i,v}\) be the full paired logarithmic profile regret, and
\({\cal D}_v=(1-p){\cal D}_{0,v}+p{\cal D}_{1,v}\).
The global positive-polynomial estimate and scalar entropy Young bound are unchanged:
\[
 {\cal B}_i(y;s)\ge mK\psi(s),\qquad
 m\left|\int K\Delta_v^2t_i\right|
 \le\epsilon{\cal D}_{i,v}
             +{4m\over\epsilon}{\cal K}_v .
 \tag{4}
\]

For the actual row means \(A_i\in[\lambda,\Lambda]\), put
\(\overline A=\beta_0A_0+\beta_1A_1\), \(\Delta=\Lambda-\lambda\).
The exact complete frozen paired current satisfies
\[
 J_v\ge{\lambda\over2}{\cal D}_v+
 {m\over2}\int K[(1-p)A_0\Delta_v^2t_0
                                  +pA_1\Delta_v^2t_1].
\]
The dominant-color analogue of EXF's star estimate is
\[
 (1-p)\beta_1W_0\le\beta_1ZR_v=p\eta_1^{-1}R_v\le pR_v.
\]
Therefore the bracket is bounded below by
\[
 -p\Delta(R_v+W_1).
\]
Only the minority secant needs (4). Since
\[
 \int mK(R_v+W_1)
 \le m(2+4/\epsilon)b_v\int K+\epsilon{\cal D}_{1,v},
\]
the choice \(\epsilon=\min(1,\lambda/(2\Delta))\), when \(\Delta>0\), proves
\[
 \boxed{\quad
 J_v\ge{\lambda\over4}{\cal D}_v-C_{\lambda,\Lambda}mp\,b_vE,
 \qquad E=\int F .
 \quad}                                                   \tag{5}
\]
For a constant row the exact current is \(\lambda{\cal D}_v/2\).

## 3. Fisher, large marks, and kinetic clock

The finite-profile/Gaussian-score bridge is exactly EXF's:
\[
 {\cal D}_{i,v}\ge e^{-1/2}\int K(v\cdot g_i)^2
                                      -2b_v\int K,\quad b_v\le1.
\]
The optimized heat form is
\[
 {\cal V}_v=\int mKZ\operatorname{Var}_\beta(v\cdot g_i).
\]
Using color 0 as the variance center,
\[
 {\cal V}_v\le mp\int K(v\cdot g_1-v\cdot g_0)^2
            \le2mp\int K\sum_i(v\cdot g_i)^2.
\]
Since \(1-p\ge p\),
\[
 {\cal D}_v\ge {e^{-1/2}\over2m}{\cal V}_v-4p b_vE.
 \tag{6}
\]

For every large mark, the row-tilted optimizer obeys
\(|\log(b_i^q/b_i)|\le\log(\Lambda/\lambda)\).
The two-slot constraint gives
\[
 (1-p)|\log(b_0^q/b_0)|+p|\log(b_1^q/b_1)|
                  =2p|\log(b_1^q/b_1)|.
\]
The supporting-plane proof in EXF therefore yields the complete incoming bound
\[
 J_v\ge-2m\Lambda p\log(\Lambda/\lambda)\,E.
\]
Every original mark is retained. Combining it with (5)--(6) gives
\[
 \boxed{\quad
 J_{\rm full}\ge {c_*\over m}\kappa^{\sigma-2}{\cal V}_L
                         -C_*mp\,\kappa^\sigma E .
 \quad}                                                   \tag{7}
\]
The actual compatible covariance
\(\theta_m=\theta_0m^{-2/\sigma}\) then has a frozen clock
\(\Gamma_*pm^2/r\), with the same retained positive copy structure as EXF.

## 4. Existing coarse, gray, rare-flag, and tail interfaces

Take the actual loss
\[
 L_b(h)=(1-h)_+^\ell[(b+h_-)^m-h_-^m],\qquad\ell\ge m-1 .
\]
Its positive-polynomial coefficients supply the hypotheses above for every height. Its literal gray zero and exact pure-color zero are unchanged. CRF's whole-loss exponent \(m-1\) and the original-row full inverse condition \(M/(m-2)<\sigma\) are unchanged.

The compact initial COV/TPG lower bound uses (3) instead of the three-slot raw formula. It remains uniformly positive for fixed \(p>0\) and positive initial color masses. Every BGS source, stopping, and receiving estimate is per loss and positive slot weight, so the same honest original law and receiver convention apply.

REF's coefficient-floor proof also applies verbatim with two slots: the smallest weight is \(p\), the largest feasible root is at most \(\delta^{-(1-p)/p}\), and each colored record is counted with coefficient at most one. Thus its rare-flag exponent remains
\[
 \vartheta={p\over m(1-p)+p}.
 \tag{8}
\]
These statements are not a new native coercivity proof; they only identify the exact replacements needed if a future two-slot version of FPC is written.

## 5. Exact full native finite-pair identity

This section records the unsimplified native algebra, first on a finite symmetric annulus with a smooth height loss. It passes with the consistent convex convention where appropriate.

Fix a sending latent phase and height \(h\), true height receivers \(h_\pm\), output mark \(v=Lw\), and the SAME actual even row \(q(w)\). After changing the receiving output variable, put
\[
 s_{i,\pm}(y)=t_i(y\pm v)-t_i(y).
\]
Define the joint remainder
\[
 {\mathfrak B}_i(s,h,h')
 =L_{b_i e^s}(h')-L_{b_i}(h)
       -(\partial_tL_{b_i})(h)s
       -(\partial_hL_{b_i})(h)(h'-h).
 \tag{9}
\]
Then the original height/phase jump block, with its actual height tangent, equals
\[
\begin{split}
 J_{\rm joint}
 &= {1\over2}\sum_{i=0,1}\omega_i
       \int q(w)G(y-z)
          \sum_{\pm}{\mathfrak B}_i(s_{i,\pm},h,h_\pm)
               \,d\mu_i(z,h)\,dy\\
 &\quad+{m\over2}\int K[
       (1-p)A_0\Delta_v^2t_0+pA_1\Delta_v^2t_1]\,dy .
\end{split}                                               \tag{10}
\]
The favorable height-clock term and actual stopping removals are separate and must be added with BGS's true receiver convention. Identity (10) is a change of variables and Taylor subtraction, not a lower bound.

For TPG, \({\mathfrak B}_i\) is NOT automatically nonnegative: global joint convexity in logarithmic decision and height is absent. CRF gives a different, exact positive receiving decomposition in the original output coordinates. A valid native comparison must reconcile those expressions; it cannot insert the frozen \({\cal D}_v\) in (10).

For the auxiliary exponential loss \(L_b(h)=b^m e^{-kh}\), the identity simplifies exactly:
\[
 {\mathfrak B}_i(s,h,h')
       =L_{b_i}(h)\,\psi(ms-k(h'-h))\ge0.
 \tag{11}
\]
The actual height increments in (11) are independent of the observation noise and of the prospective horizon. This is the finite-reserve version of the same-law restriction explored in HAC30. Exponential tails and gray stopping are separate issues; (11) is not substituted for the actual TPG loss.

## 6. Scope

The dominant-color frozen theorem is complete and all-mark. The exact native identity (10) isolates the genuine joint remainder. Neither statement proves that its integrated TPG remainder retains the frozen Fisher form. FPC30's NC remains open until that comparison, or a different same-law coercivity argument, is proved.
