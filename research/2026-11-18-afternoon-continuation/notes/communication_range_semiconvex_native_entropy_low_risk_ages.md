# RSE30 — Range-semiconvex native entropy and exact low-risk age payment

**18 November 2026, version 2.** A complete lower bound for the actual full stable native current and an unweighted payment of low-risk age sections. It uses the true global lower height bound, not a fitted receiving value. No curvature-clock reserve is spent. The result does not prove coercivity on the remaining moderate-risk sections.

Version 1 is preserved as `d9d89e626ee43231f2849e34f79695d2c80f86f6`. Version 2 incorporates the independently reconstructed endpoint-moment sharpening from RCG30 `66a010624f69a32bda49b54b3affccc564a20843`; the finite-mark bound, age integration, copy payment and sign identity are unchanged.

Sources: HVP30 v2 `13ea526615e62a32e0ded1a95a449a7b86fa2fc0`; RHC30 `5542ec3c38c7dcca88b003870e9fe1609bdf55b1`; OHE30 `22396f724ac817ea087d852d3bdc975b38d33e93`; OAC30 `0cc83971bd68d383e4a5af2fba6ef5ba9265dc20`; RSD30 `b97930a089b458deb5f6abd4ed54e82bea59f1c8`; GMA30 v2 `8c7ffadac9ff6e1a08f14c2407714b2b68f6969f` and RPG30 v2 `7930c902a718342621f1e93d6f68b8336f39acd0`. /root and /root/communication independently derived the range/semiconvex minimum. The exact moment and age integrations are written out here.

## 1. Actual weighted priors and full native current

Fix a physical time and keep its actual colored original measures \(\mu_i\), with masses \(M_i\le1\). Let one declared modified own or folded height for each tag satisfy
\[
 \widehat H_i(z')\ge-B_\alpha
 \quad\hbox{at EVERY true receiving phase}.
\]
Use \(\delta=c\alpha>0\), and write
\[
 \Phi_i=e^{-\widehat H_i/\delta}
       =g_*e^{-U_i},\qquad
 g_*=e^{B_\alpha/\delta},\quad
 U_i={\widehat H_i+B_\alpha\over\delta}\ge0,
\quad \nu_i=\Phi_i\mu_i,\quad V_i=\nu_i(1).
 \tag{1}
\]
Thus the actual receiving logarithmic increment satisfies
\[
 u_i(z,w)=\log{\Phi_i(z_w)\over\Phi_i(z)}\le U_i(z).
 \tag{2}
\]

Use the same Gaussian-plus-independent-seed observation and actual raw geometric risk as in OHE:
\[
 Q_{i,r}=K_r*\nu_i,\quad F_r=Q_{0,r}^{1-p}Q_{1,r}^p,\quad
 E_r=\int F_r,\quad
 b_{i,r}=F_r/Q_{i,r},
\]
\[
 C_{i,r}(z)=\int K_r(y-M_rz)b_{i,r}(y)\,dy,\qquad
 \omega_0=1-p,\quad\omega_1=p,\quad0<p\le1/2.
\]
The true first-variation sender measure
\[
 dW_{i,r}(z)=C_{i,r}(z)\nu_i(dz)
\]
has mass EXACTLY \(E_r\), for each color.

The actual paired jump current is obtained from
\[
 e^{u_i(z,w)}C_{i,r}(z_w)-C_{i,r}(z)-u_i(z,w)C_{i,r}(z)
 \tag{3}
\]
with the original increment-even row \(q_i(z,w)\le\Lambda_0\).
Any genuine favorable height-clock measure is added separately. It will not be consumed below.

All calculations begin on common finite annuli. The resulting negative-part bound is integrable over the COMPLETE stable mark measure. A possible positive infinite current is retained as such, not canceled against a separately infinite removal.

## 2. Two elementary lower bounds at the same actual mark pair

Fix a sender and suppress its indices. Put
\[
 a_\pm=\log{C(z_{\pm w})\over C(z)},\qquad
 J_\pm=e^{u_\pm+a_\pm}-1-u_\pm .
\]
For every real \(a,u\),
\[
 e^{u+a}-1-u\ge a.
\]
Consequently
\[
 {J_++J_-\over2}\ge{a_++a_-\over2}.
 \tag{4}
\]

The dual profile \(C\) is a positive mixture of Gaussian translates in the sending phase. Its output weights are held as their actual nonnegative functions. In a physical velocity direction, Gaussian log-semiconvexity gives
\[
 \delta_w^2\log C
 \ge-C_\sigma\theta^{-1}r^{-2/\sigma}|w|^2 .
 \tag{5}
\]
An independent seed only changes the translated Gaussian means and does not change this constant.

On the other hand, (2) gives the pointwise actual range bound
\[
 J_\pm\ge-1-u_\pm\ge-(1+U).
 \tag{6}
\]
Combining (4)--(6), at the SAME actual paired expression,
\[
 \boxed{\quad
 {J_++J_-\over2}
 \ge-\min\{C_\sigma\theta^{-1}r^{-2/\sigma}|w|^2,\ 1+U\}.
 \quad}                                                   \tag{7}
\]
This is where the genuine receiving lower bound matters. An unrestricted independent minimization of \(u_\pm\) would lose (6).

The full stable radial integral is
\[
 \int_{\mathbb R^d}\min\{A|w|^2,B\}|w|^{-d-\sigma}\,dw
 =C_{d,\sigma}A^{\sigma/2}B^{1-\sigma/2}.
\]
Let
\[
 \eta=1-\sigma/2\in(0,1).
\]
Using only the actual row upper bound in (7), the complete native jump current satisfies
\[
 \boxed{\quad
 {\cal N}^{\rm jump}_r
 \ge-{C\theta^{-\sigma/2}\over r}
       \sum_i\omega_i\int (1+U_i)^\eta\,dW_{i,r}.
 \quad}                                                   \tag{8}
\]
The original favorable clock remains available in full. There is no logarithm of the seed intensity in this bound.

## 3. Exact entropy estimate for the true sender weights

At the endpoint exponent \(\omega_i\), RHC's conditional Hölder calculation gives
\[
 \int e^{\omega_iU_i}\,dW_{i,r}
 \le(g_*M_i)^{\omega_i}V_{1-i}^{\omega_{1-i}} .
 \tag{9}
\]
Set
\[
 M_{\rm geom}=V_0^{1-p}V_1^p,\qquad
 H_{\rm mass}=\sum_i\omega_i\log{g_*M_i\over V_i}\ge0.
\]
Each \(W_i\) has mass EXACTLY \(E_r\). Jensen for the exponential gives
\[
 {1\over E_r}\int U_i\,dW_i
 \le \log{g_*M_i\over V_i}
       +{1\over\omega_i}\log{M_{\rm geom}\over E_r}.
 \tag{10}
\]
Concavity of \(x^\eta\), first in each color and then over the color weights, therefore yields
\[
 \boxed{\quad
 \sum_i\omega_i\int(1+U_i)^\eta\,dW_{i,r}
 \le E_r[\,1+H_{\rm mass}
                    +2\log(M_{\rm geom}/E_r)\,]^\eta .
 \quad}                                                   \tag{11}
\]
The factor 2 comes from the two colors; there is NO inverse-\(p\) constant. /root/repository_identity identified this endpoint improvement in RCG30, whose exact source is cited below.

Since \(M_i\le1\) and \(M_{\rm geom}\le g_*\),
\[
\begin{split}
 H_{\rm mass}+2\log(M_{\rm geom}/E_r)
 &=\log g_*+\sum_i\omega_i\log M_i
                 +\log M_{\rm geom}-2\log E_r\\
 &\le2\log(g_*/E_r).
\end{split}
\]
Combining (8) and (11), with the favorable clock retained or dropped,
\[
 \boxed{\quad
 {\cal N}_r\ge
 -{C\theta^{-\sigma/2}\over r}\,
 E_r[\,1+2\log(g_*/E_r)\,]^{1-\sigma/2}.
 \quad}                                                   \tag{12}
\]
This is uniform in \(p\), in the actual seed parameter, and uses every original mark. It is a nonlinear relative-entropy clock, not a fixed coefficient times \(E_r/r\).

Keeping \(H_{\rm mass}\) and \(M_{\rm geom}\) gives the sharper mass-normalized version
\[
 {\cal N}_r\ge
 -{C\theta^{-\sigma/2}\over r}E_r
 [\,1+H_{\rm mass}+2\log(M_{\rm geom}/E_r)\,]^\eta .
 \tag{13}
\]
It separates loss of observed overlap from the height weighting of each original color. It still does not bound the first logarithm uniformly at small overlap.

For provenance, version 1 used the common exponent \(p\le\omega_i\) instead of the two endpoints. Its weaker bound
\(E_r[1+p^{-1}\log(g_*/E_r)]^\eta\) is valid. The endpoint calculation here replaces that avoidable inverse-\(p\) loss.

## 4. A precise unweighted low-risk age integral

Fix the same prior while age varies on \([r_f,R]\). Suppose its actual risk has the verified OAC bound
\[
 E_r\le M_0(r^s+\zeta^p),\qquad r_f\le r\le r_0\le1,
 \quad s>0,
 \tag{14}
\]
where \(M_0\ge g_*\) absorbs the fixed OAC constant. Also \(E_r\le M_0\) for every relevant age. OAC allows \(s=4\kappa=p/(16\sigma c)\), with its stated range of ages and parameter restrictions; no uniformity in those fixed parameters is suppressed here.

Fix \(X\ge\log2\), assume \(\zeta^p\le1/2\), and call an age LOW RISK if
\[
 E_r\le\varepsilon_X:=M_0e^{-X}.
\]
Because the actual RPG observation is a common Markov age channel, \(E_r\) is nondecreasing in age. Thus the low-risk part of any interval is an initial subinterval, possibly empty. Denote its intersection with \([r_f,R]\) by \(J_X\).

Define the increasing concave function
\[
 {\mathfrak h}_\eta(x)=x[1+\log(M_0/x)]^\eta,\qquad
 0<x\le M_0,\qquad {\mathfrak h}_\eta(0)=0.
\]
It is subadditive on sums not exceeding \(M_0\). Also
\[
 E_r[1+2\log(g_*/E_r)]^\eta
       \le2^\eta{\mathfrak h}_\eta(E_r).
\]

On \(J_X\cap[r_f,r_0]\),
\[
 E_r\le M_0[\min(e^{-X},r^s)+\zeta^p].
\]
Subadditivity therefore separates an explicit seed remainder. For the other term, split at \(r_X=e^{-X/s}\). Substitution \(t=s\log(1/r)\) on \((0,r_X)\) gives
\[
 \int_0^{r_X}r^s[1+s\log(1/r)]^\eta\,{dr\over r}
 \le {C_\eta\over s}e^{-X}(1+X)^\eta .
\]
Above \(r_X\) the capped risk is \(e^{-X}\), and the logarithmic age length up to any \(r\le1\) is at most \(X/s\). On ages above \(r_0\) the risk cap alone costs \(\log_+(R/r_0)\). Consequently
\[
\boxed{\begin{split}
 &\int_{J_X}{\mathfrak h}_\eta(E_r)\,{dr\over r}\\
 &\le C_\eta M_0e^{-X}(1+X)^\eta
       \left[{1+X\over s}+\log_+{R\over r_0}\right]\\
 &\quad+M_0\zeta^p[1+p\log(1/\zeta)]^\eta
                                   \log_+{R\over r_f}.
\end{split}}                                               \tag{15}
\]
If \(J_X\) is empty the assertion is trivial. Enlarging the integration domains only bounds a nonnegative magnitude, not a signed native current.

Equations (12), (15) give a full native lower bound on every low-risk age section with an exponentially small \(e^{-X}\) loss and a separately vanishing seed remainder. The original clock is still unspent.

## 5. The actual Gaussian/fresh-seed copy is paid on the same low-risk interval

At this fixed physical time, the prior and its weights do not depend on age. GMA/RPG's genuine Markov channel gives
\[
 0\le {\cal D}_{G,r}+{\cal P}_{\rm fresh,r}
       \le C_\sigma E_r'
\]
in the measure sense. Since \(J_X\) is an initial age interval and its terminal risk is at most \(\varepsilon_X\),
\[
 \int_{J_X}({\cal D}_{G,r}+{\cal P}_{\rm fresh,r})\,dr
       \le C_\sigma M_0e^{-X}.
 \tag{16}
\]
The complete physical pure-kernel derivative also has the accumulated-seed transport. That separate signed term satisfies the actual raw-power RSD estimate
\[
 |{\cal T}_{\rm seed,r}|\le C M_0\zeta^p/r.
\]
Its integral over \(J_X\) is at most
\(CM_0\zeta^p\log_+(R/r_f)\).

Combining (12), (15)--(16) yields
\[
\boxed{\begin{split}
 &\int_{J_X}[\,{\cal N}_r-{\cal D}_{\rm kernel,r}\,]\,dr\\
 &\ge-C M_0e^{-X}
   \left\{1+\theta^{-\sigma/2}(1+X)^\eta
       \left[{1+X\over s}+\log_+{R\over r_0}\right]\right\}\\
 &\quad-C M_0\zeta^p\log_+{R\over r_f}
       \left\{1+\theta^{-\sigma/2}
                    [1+p\log(1/\zeta)]^\eta\right\}.
\end{split}}                                               \tag{17}
\]
This is the COMPLETE unweighted native-minus-kernel-copy lower bound on the declared low-risk ages. It applies separately at each physical time; integrating a uniform right side over a bounded physical strip multiplies it by that strip length.

With fixed parameters, \(r_f=e^{-\sigma KA}\) and
\(\zeta=e^{-BA}\), the seed remainder tends to zero. If \(\theta^{-1}\) grows only polynomially in X, the non-seed error is \(M_0e^{-X}\) times an explicit polynomial in X, with the displayed fixed \(s,r_0\) dependence retained.

No claim is made that the moderate-risk complement has a favorable current.

## 6. Exact sign of an adverse age weight

For clarity, suppose the complete physical-time risk ledger at fixed horizon \(T\) is
\[
 d_tE={\cal N}\,dt-{\cal D}\,dt+d{\cal S}-d{\cal B},
 \qquad r=T-t,
\]
with clocks interpreted as measures and genuine receipts included in \({\cal B}\).
Then
\[
 d_t(r^{-\gamma}E)
 =r^{-\gamma}(d_tE)+\gamma r^{-\gamma-1}E\,dt .
\]
Hence
\[
\begin{split}
 r_f^{-\gamma}E(T-r_f,T)-T^{-\gamma}E(0,T)
 ={}&\int_0^{T-r_f}r^{-\gamma}
       [\,{\cal N}-{\cal D}+\gamma E/r\,]\,dt\\
 &+\int r^{-\gamma}d{\cal S}-\int r^{-\gamma}d{\cal B}.
\end{split}                                                \tag{18}
\]
The \(\gamma E/r\) term is FAVORABLE for the fine-minus-coarse contradiction. A legitimate fixed bound
\({\cal N}-{\cal D}\ge-\Gamma E/r\) could be absorbed by \(\gamma>\Gamma\).

Equation (12) is not such a bound unless its logarithm is controlled. Nor may one choose a cutoff independent of \(c\) while applying an OAC noise cutoff whose exclusion age depends on \(c\). Those are separate parameter obligations. The present note proves (12), (17), and the sign identity (18), not a complete weighted closure.

## 7. Remaining executable obligation

The low-risk part of each actual age section is now paid in the precise unweighted sense (17). On the moderate-risk part one must still control the full original native-minus-copy current, using the actual common field, row, history and physical-time evolution. The positive curvature clock and the finite conditional output/age reserves remain available for that task.

The unrestricted target is not resolved by this lemma.
