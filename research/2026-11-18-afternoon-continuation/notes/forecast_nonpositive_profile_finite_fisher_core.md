# NPF30 — A complete finite-reserve/Fisher core for nonpositive height profiles

Status: proved CONDITIONAL auxiliary theorem; independent audit requested. The extra all-output profile-dominance hypothesis below is NOT known for the actual native population. This note isolates a complete small-mark core and the exact remaining bad-profile/positive-height interface.

Sources: SGH30 f0fb6074c458bc9d92cdd4846b38948139a99e5b; GFC28 2e8c26a824096a5be95171fd9fd5ecef1d4dd8dd; DFG28 6c45f5ef67f64b5b5614a29d4c998a536cff4dde.

## 1. Hypotheses, definitions, and scope

Use SGH's three slots \(\alpha_* =a=1-2p,\alpha_0=\alpha_1=p\), with \(0<p\le1/3\), integer \(m\ge3\), and \(\mu_*=\mu_0+\mu_1\). Assume every immutable height label satisfies \(h\le0\). Observe with the ACTUAL Gaussian covariance \(\Omega>0\):
\[
 \rho_j(y,dh)=\int G_\Omega(y-z)\mu_j(dz,dh).
\]
All input masses are finite, both colors have positive mass, and their negative-height \(m\)-moments are finite.

At the actual constrained minimizer,
\[
 F(y)=\sum_j\alpha_j\Phi_j(y,b_j),\quad
 \Phi_j(y,b)=\int(b-h)^m\rho_j(y,dh),\quad
 \prod_jb_j^{\alpha_j}=1,
\]
\[
 D_j(y,b):=b\int(b-h)^{m-1}\rho_j(y,dh),\qquad
 D_j(y,b_j)=K(y)>0.
\]
Write \(t_j=\log b_j\),
\[
 B(y)=\int(-h)^m\rho_*(y,dh),\quad
 \eta_j=\partial_t\log D_j(y,e^t)|_{t=t_j},\quad
 Z=\sum_j\alpha_j/\eta_j,\quad
 \beta_j=(\alpha_j/\eta_j)/Z.
\]

The additional hypothesis is the pointwise, ALL-OUTPUT condition
\[
 \boxed{\qquad K(y)\ge (\Lambda/\lambda)\,2^m B(y)
                    \quad\hbox{for every }y.\qquad}       \tag{H}
\]
It is an auxiliary premise, not a consequence of the integrated raw moment bound.

Every original physical row remains increment-even and in \([\lambda,\Lambda]\), with its true latent/history dependence retained. The height labels are held fixed in the frozen current.

## 2. Positive polynomials and exact semiconvexity of K

Because \(h\le0\) and \(m\) is an integer, \(\Phi_j\) is a polynomial in \(b\) with nonnegative Gaussian-convolved coefficients. The polynomial \(D_j\) has degrees 1 through \(m\), also with nonnegative coefficients. Therefore
\[
 (y,t)\longmapsto
 \log D_j(y,e^t)+\tfrac12y^{\mathsf T}\Omega^{-1}y
\]
is convex: it is the logarithm of a positive sum of exponentials of convex functions.

At a displacement \(v\) in output space, put \(b_v=v^{\mathsf T}\Omega^{-1}v\), and
\(g_j=\nabla_y\log D_j(y,b_j)|_{\text{fixed }b_j}\).
Joint convexity gives
\[
 \log K(y+v)-\log K(y)
 \ge v\cdot g_j+\eta_j[t_j(y+v)-t_j(y)]-b_v/2.
\]
Multiply by \(\alpha_j/\eta_j\), sum, and use the exact logarithmic constraint. Since
\(\nabla\log K=\sum_j\beta_jg_j\), this proves
\[
 D^2\log K\succeq-\Omega^{-1}.                              \tag{1}
\]
In particular,
\[
 {\cal K}_v:=\int K(y)\,[K(y+v)/K(y)-1]
                      \log[K(y+v)/K(y)]\,dy
 =-\int K\Delta_v^2\log K
 \le b_v\int K.                                            \tag{2}
\]
Also \(K\le F\), because \(\Phi_j(b_j)\ge b_jM_j=K\) for every slot.

Put
\[
 R_v(y)=\Delta_v^2\log K(y)+b_v\ge0,\qquad
 W_j(y)=\eta_j^{-1}R_v(y)-\Delta_v^2t_j(y)\ge0.
 \tag{3}
\]
The constraint implies \(\sum_j\alpha_jW_j=ZR_v\).

## 3. A global m-scaled profile Bregman estimate

SGH's elementary differential bound gives
\[
 {dD_j\over dt}\ge {m\over2}
          [D_j-2^{m-1}B_j],\qquad B_j\le B.
\]
Integrate this differential inequality both forward and backward from a point where \(D_j=K\). For every real \(s\),
\[
 \Phi_j(y,b_je^s)-\Phi_j(y,b_j)-mK s
 \ge2[K-2^{m-1}B_j]\,\psi(ms/2),
 \quad \psi(x)=e^x-1-x.
\]
Hypothesis (H) therefore gives
\[
 \boxed{\quad
 {\cal B}_j(y;s):=
 \Phi_j(y,b_je^s)-\Phi_j(y,b_j)-mK s
 \ge K\psi(ms/2)
 \quad\hbox{for ALL }s.\quad}                              \tag{4}
\]
There is no small-decision-displacement restriction.

The same differential bound and \(h\le0\) imply
\[
 m/4\le\eta_j\le m,\qquad
 1/m\le Z\le4/m,\qquad
 \beta_0+\beta_1\le8p.                                    \tag{5}
\]

Define the full paired profile regret
\[
 {\cal D}_{j,v}
 =\int[{\cal B}_j(y;t_j(y+v)-t_j(y))
       +{\cal B}_j(y;t_j(y-v)-t_j(y))]\,dy,
\]
and \({\cal D}_v=\sum_j\alpha_j{\cal D}_{j,v}\).

Let \(C_{j,v}=\int K\Delta_v^2t_j\). The exact receiver change of variables gives
\[
 C_{j,v}
 =\int K(1-\mathfrak m)
                 [t_j(y+v)-t_j(y)],\quad
 \mathfrak m=K(y+v)/K(y).
\]
Apply GFC's scalar entropy Young inequality with
\(z=(m/2)[t_j(y+v)-t_j(y)]\), and use (4) at BOTH endpoints. For \(0<\varepsilon\le1\),
\[
 \boxed{\quad
 m|C_{j,v}|
 \le2\varepsilon{\cal D}_{j,v}
                 +{8\over\varepsilon}{\cal K}_v.
 \quad}                                                   \tag{6}
\]
This is the required generalized secant estimate. Without the all-output hypothesis, restricting it to good-good edges creates a genuine boundary-current term; that term is not omitted here.

## 4. Full finite physical current with a retained reserve

At the sending output, let \(A_j\in[\lambda,\Lambda]\) be the actual \(q\)-weighted \(M_j\)-profile divided by its unweighted \(M_j\)-profile. Taylor's identity in the logarithmic decision, with the FULL positive profile remainder, gives
\[
 J_v\ge {\lambda\over2}{\cal D}_v
       +{m\over2}\int K\sum_j\alpha_jA_j\Delta_v^2t_j.
 \tag{7}
\]
This is an exact lower bound for the original paired mark; its receiving optimizer is retained.

Let \(\overline A=\sum_j\beta_jA_j\), and
\(\Delta=\Lambda-\lambda\). By (5),
\[
 |\overline A-A_*|\le8p\Delta,\qquad
 |\overline A-A_i|\le\Delta.
\]
Using (3),
\[
 \sum_j\alpha_jA_j\Delta_v^2t_j
 =\sum_j\alpha_j(\overline A-A_j)W_j
 \ge-p\Delta[8aW_*+W_0+W_1].
\]
Since \(\eta_j^{-1}\le4/m\), equations (2), (3), and (6) give
\[
 \int mK[8aW_*+W_0+W_1]
 \le(40+80/\varepsilon)b_v\int K
       +2\varepsilon[8a{\cal D}_{*,v}
                         +{\cal D}_{0,v}+{\cal D}_{1,v}].
\]
Choose
\(\varepsilon=\min(1,\lambda/(32\Delta))\) if \(\Delta>0\).
The regret term is absorbed because
\(p[8a{\cal D}_*+{\cal D}_0+{\cal D}_1]\le8{\cal D}_v\).
Thus
\[
 \boxed{\quad
 J_v\ge{\lambda\over4}{\cal D}_v
                -pC_{\lambda,\Lambda}\,b_v E,
 \qquad E=\int F.
 \quad}                                                   \tag{8}
\]
For \(\Delta=0\), the exact constant-row current is
\((\lambda/2){\cal D}_v\), and the rate defect is zero.
The constants in (8) are independent of \(m,p\).

## 5. Exact finite-regret/Gaussian-Fisher bridge

The positive-polynomial degrees give an additional identity unavailable for a generic loss. Since \(D_j=(1/m)\partial_t\Phi_j\), for every real \(s\),
\[
 D_j(y,b_je^s)-K-\eta_jK s
 \le{\cal B}_j(y;s).                                      \tag{9}
\]
Indeed each polynomial coefficient on the left is multiplied by \(k/m\le1\), while its remainder is the same nonnegative \(\psi(ks)\).

Define
\[
 Q_{j,v}={1\over2}\int
 [D_j(y+v,b_j(y))+D_j(y-v,b_j(y))-2K(y)]\,dy.
\]
A receiver change of variables, (9), and (3) give
\[
 Q_{j,v}\le\tfrac12{\cal D}_{j,v}
                         +\tfrac12 b_v\int K.             \tag{10}
\]
For fixed \(b_j(y)\), the \(D_j\)-profile is a Gaussian convolution. Its Gaussian semiconvexity gives
\[
 Q_{j,v}\ge {e^{-b_v/2}\over2}
                     \int K(v\cdot g_j)^2
                     -(1-e^{-b_v/2})\int K.
\]
Therefore, for \(b_v\le1\),
\[
 {\cal D}_{j,v}
 \ge e^{-1/2}\int K(v\cdot g_j)^2-2b_v\int K.              \tag{11}
\]

SGH's exact optimized heat form is
\[
 {\cal V}_v=\int mKZ
         \operatorname{Var}_{\beta}(v\cdot g_j).
\]
By (5), choosing the star score as a variance center gives
\[
 {\cal V}_v\le64p\int K\sum_j(v\cdot g_j)^2.
\]
Since \(a\ge p\), summing (11) proves
\[
 \boxed{\quad
 {\cal D}_v\ge {e^{-1/2}\over64}{\cal V}_v
                         -6p b_v E,\qquad b_v\le1.
 \quad}                                                   \tag{12}
\]
This is a complete finite-shift/Fisher bridge with the correct small-\(p\) defect and constants uniform in \(m\).

## 6. All original stable marks and the actual kinetic copy

For \(v=Lw\) and \(\kappa=\|\Omega^{-1/2}L\|\), integrate (8) and (12) over \(|w|\le1/\kappa\). The exact isotropic ball integral yields
\[
 J_{\rm small}
 \ge c_{d,\sigma,\lambda}\kappa^{\sigma-2}{\cal V}_L
          -pC_{d,\sigma,\lambda,\Lambda}\kappa^\sigma E.
\]
On all larger marks, SGH's bounded-row optimizer comparison has NO additive baseline under (H): its good branch gives \(J_v\ge-CpK\), and \(K\le F\). Thus
\[
 \boxed{\quad
 J_{\rm full}
 \ge c_*\kappa^{\sigma-2}{\cal V}_L
                  -pC_*\kappa^\sigma E.
 \quad}                                                   \tag{13}
\]
Every original large mark is included.

At the actual compatible kinetic covariance
\[
 \Omega(t,T)=2\theta\int_t^T
          (T-u)^{2/\sigma-1}L_uL_u^{\mathsf T}\,du,
\]
the Gaussian derivative is exactly
\(-\theta(T-t)^{2/\sigma-1}{\cal V}_{L_t}\).
Choose a sufficiently small structural \(\theta\), independent of \(m,p\), to absorb it with (13). If the hypotheses, including (H), hold throughout the frozen-law interval, then
\[
 {dE\over dt}\ge
 \theta(T-t)^{2/\sigma-1}{\cal V}_{L_t}
                   -{p\Gamma_*E\over T-t}.                \tag{14}
\]
This is a complete conditional frozen kinetic clock.

## 7. Finiteness and the precise unsolved extension

For fixed \(m,p\), (H) also gives ordinary Gaussian finite-shift integrability. The binomial bound gives
\[
 2^{-m}K\le P_jb_j^m\le K,\qquad
 R_{\rm raw}\le K\le2^mR_{\rm raw},
\]
where \(R_{\rm raw}=P^aP_0^pP_1^p\).
The shifted profile costs are bounded by a fixed \(C^m\) multiple of
\(R_{\rm raw}P_j(y+v)/P_j(y)\), plus a shifted negative-height moment profile. GFC's Gaussian exponential-moment/Hölder argument makes these finite, without a latent spatial moment. Equations (6) and (10)--(12) then pay the needed secants and scores. Alternatively localize first and retain the nonnegative remainders before passage. Full stable currents have the same lower extended interpretation as DFG, with ordinary positive regularization available before the limit.

The new result is deliberately conditional. The actual native population has positive heights and does not satisfy (H) at every output merely because its INTEGRATED negative-height moment is small. Extending (8), (12), and (13) across those bad outputs requires a genuine additive-baseline estimate, including boundary edges where only one endpoint is good. Pointwise Gaussian kernel positivity pays a bad-output current only in its original receiving-output orientation; it cannot silently remove the different sender-output boundary terms in this proof.

The complete native height drift, jump change, and true stopping receivers are also separate. No unrestricted Hölder resolution is claimed.
