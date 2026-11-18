# RPG30 v2 — A rare-Poisson Gaussian Markov observation with legal full marks

Date: 2026-11-18. Author: /root/forecast_energy, from the rare-Poisson channel proposed by /root.
Status: proved auxiliary channel, density, entropy and parameter estimates; independent audit pending.
No complete original native-current inequality is claimed.

## 1. Definitions and the exact Markov channel

Fix 0<sigma<2, phase dimension n=2d, and set

\[
 N=\begin{pmatrix}0&I\\0&0\end{pmatrix},\quad
 M_r=e^{rN},\quad
 S_r=\operatorname{diag}(r^{1+1/\sigma}I,r^{1/\sigma}I),\quad
 Q_{\rm hom}=d(1+2/\sigma).
\tag{1}
\]

Let Gamma_r be the compatible Gaussian Gramian of GMA30 and write

\[
 {\mathsf Q}_r=\Gamma'_r-N\Gamma_r-\Gamma_rN^T.
\]

GMA30 proves

\[
 {\mathsf Q}_r>0,\qquad
 0\le\Gamma'_r\le C_\sigma{\mathsf Q}_r,\qquad
 C_\sigma=4/(2-\sigma).
\tag{2}
\]

Choose a smooth symmetric probability density on full phase space,

\[
 q_M(u)=c_M(1+|u|^2)^{-M/2},
 \qquad M>\max\{n+2,\ \sigma Q_{\rm hom}\}.
\tag{3}
\]

Let 0<zeta<=zeta_0 be fixed during the age variable r. Independently of a Gaussian process and the input prior, put Poisson marks (s,U) at intensity

\[
 \zeta\,{ds\over s}\,q_M(U)\,dU,\qquad s>0.
\tag{4}
\]

Although there are infinitely many marks near zero, the propagated sum

\[
 P_r=\sum_{s\le r}M_{r-s}S_s U_s
\tag{5}
\]

converges absolutely almost surely on each bounded interval. Indeed its expected total variation is bounded by a constant times
zeta times the integral of s^(1/sigma-1) near zero. The finite first moment of U is supplied by (3).

For any fixed L>0, define the observation channel

\[
 Y_r=M_r Z+L B_r+L P_r,
 \qquad B_r\sim N(0,\Gamma_r),
\tag{6}
\]

with the Gaussian process coupled by
dB=NB dr+sqrt(Q_r)dW. Equivalently,

\[
 dY_r=NY_r\,dr+L\sqrt{{\mathsf Q}_r}\,dW_r+dJ_r,
\tag{7}
\]

where the new mark at age r is L S_r U and its finite instantaneous rate is zeta/r. This is a genuine inhomogeneous Markov observation channel starting from Z. The physical kinetic process and its original mark row are unchanged.

## 2. Self-similarity and seed moments

For u=s/r,

\[
 A_u:=S_r^{-1}M_{r-s}S_s
 =u^{1/\sigma}
   \begin{pmatrix}uI&(1-u)I\\0&I\end{pmatrix},
 \quad \det A_u=u^{Q_{\rm hom}},\quad
 \|A_u\|\le C u^{1/\sigma}.
\tag{8}
\]

Consequently V_zeta=S_r^{-1}P_r has a law independent of r, represented by marks A_u U with intensity zeta du/u on (0,1]. The first and second moments satisfy

\[
 E|V_\zeta|\le C\zeta,\qquad
 E|V_\zeta|^2\le C\zeta.
\tag{9}
\]

For the first inequality bound the absolute sum. For the second, symmetry gives zero mean and the Poisson second-moment identity bounds it by
zeta integral_0^1 E|A_u U|^2 du/u. The same bounds hold up to fixed constants for the total variation sum, with an additional O(zeta^2) in its second moment.

Let g be the fixed nondegenerate Gaussian density of S_r^{-1}B_r. Then the normalized full noise density is

\[
 k_\zeta=g*\operatorname{Law}(V_\zeta),\qquad
 K_{r,L,\zeta}(y)=L^{-n}r^{-Q_{\rm hom}}
                    k_\zeta(L^{-1}S_r^{-1}y).
\tag{10}
\]

## 3. A polynomial floor and relative Gaussian derivative bounds

The normalized seed Levy measure is

\[
 \nu_\zeta(dz)=
 \zeta\int_0^1 {du\over u}\,
       |\det A_u|^{-1}q_M(A_u^{-1}z)\,dz.
\]

For |z|>1, (8) and M/sigma>Q_hom give

\[
 c\zeta q_M(z)\le {d\nu_\zeta\over dz}(z)
                       \le C\zeta q_M(z).
\tag{11}
\]

The lower bound uses only u in [1/2,1], where A_u and its inverse are uniformly bounded. The upper bound uses
|A_u^{-1}z|>=c u^{-1/sigma}|z| and integrates
u^(M/sigma-Q_hom-1).

Split the seed into independent jumps of normalized size at most one and greater than one. The large-jump component is compound Poisson, of rate O(zeta). Its nonzero density is bounded by C zeta q_M: use the elementary convolution bound q_M*q_M<=C q_M and sum the Poisson series. It has a lower density c zeta q_M outside the unit ball from the one-jump term.

The small-jump component has all fixed moments bounded uniformly for zeta<=zeta_0. This follows from bounded jump sizes and finite first absolute Levy moment; its exponential moment in any fixed direction is finite and uniformly bounded. Convolving it with any fixed Gaussian times a polynomial gives a density bounded by C q_M. Convolution with the large-jump density preserves that bound. On a compact ball the Gaussian convolution has a uniform positive lower bound, by the uniform first moment of the small seed. Outside a larger ball the one-large-jump term supplies the polynomial floor. Hence

\[
 \boxed{\quad
 c\zeta q_M(z)\le k_\zeta(z)\le Cq_M(z).
 \quad}
\tag{12}
\]

For every fixed derivative order, Gaussian differentiation gives an absolute upper bound C_k q_M. In particular,

\[
 {|D^2 k_\zeta|\over k_\zeta}\le C/\zeta.
\tag{13}
\]

A better first-derivative estimate than the naive quotient follows from convolution Cauchy--Schwarz:

\[
 {|\nabla k_\zeta|^2\over k_\zeta}
 \le \operatorname{Law}(V_\zeta)*
              \left({|\nabla g|^2\over g}\right).
\]

The right side is another polynomial-times-Gaussian convolution and is bounded by C q_M. Thus

\[
 \boxed{\quad
 |\nabla\log k_\zeta|\le C\zeta^{-1/2},\qquad
 {|D^2 k_\zeta|\over k_\zeta}\le C\zeta^{-1},\qquad
 {k_\zeta(z+h)\over k_\zeta(z)}
       \le C\zeta^{-1}(1+|h|)^M.
 \quad}
\tag{14}
\]

All constants are independent of zeta in (0,zeta_0]. These elementary estimates are deliberately coarse; no sharp heat-kernel theorem is needed.

## 4. Complete original sigma-mark estimate

Fix a hinge power m>1 and write kappa_p=1/(m-1). Assume

\[
 M\kappa_p<\sigma.
\tag{15}
\]

At the original physical mark direction D_r w=(rw,w), normalization in (10) gives
h=L^{-1}r^{-1/sigma}w in the fixed direction D_1.

For |h|<=sqrt(zeta), the first estimate in (14) keeps neighboring density ratios bounded, and the first two estimates give

\[
 \left|
 R(h)^{-\kappa_p}+R(-h)^{-\kappa_p}-2
 \right|
 \le C_m\zeta^{-1}|h|^2,
\tag{16}
\]

where R(h) is the receiving-to-sending kernel ratio. For |h|>sqrt(zeta), the polynomial ratio bound yields

\[
 R(h)^{-\kappa_p}
 \le C_m\zeta^{-\kappa_p}(1+|h|)^{M\kappa_p}.
\tag{17}
\]

Pairing the true increment-even row on the small marks, and integrating all remaining original marks, gives

\[
 \boxed{\quad
 \left|(m-1)\int
      [R(w)^{-1/(m-1)}-1]\,
        q(w){dw\over|w|^{d+\sigma}}\right|
 \le {C_m\Lambda L^{-\sigma}
            \zeta^{-\sigma/2-\kappa_p}\over r}.
 \quad}
\tag{18}
\]

No mark is truncated. The two powers of zeta arise respectively from the small-mark radius sqrt(zeta) and the large-mark inverse ratio.

Set

\[
 c_*={1\over2}+{\kappa_p\over\sigma},\qquad
 L=L_0\zeta^{-c_*}.
\tag{19}
\]

Then (18) becomes C_m Lambda L_0^(-sigma)/r. The fixed factor L_0 can make this inverse-kernel constant as small as prescribed. This statement concerns the inverse-kernel term only; it is not a frozen physical generator inequality.

For a finite positive hinge expansion use its smallest power in (15), and then the same L works for every larger power.

## 5. Exact good dilation and the accumulated-seed transport defect

Fix any finite binary-labeled prior mu on phase and history. Absorb any horizon-independent nonnegative taper or history weight into that prior. Denote its mass by M_mu. Let E_mu(r) be the unnormalized binary Shannon Bayes risk after the observation (6).

The actual forward equation is the common Markov equation (7). Its integrated entropy derivative splits into two nonnegative productions:

\[
 E_\mu'(r)
 ={\cal E}_{{\mathsf Q},\mu}(r)+{\cal E}_{{\rm new},\mu}(r)\ge0.
\tag{20}
\]

The first is the Gaussian Q contraction with the posterior Fisher correction. The second is the production from the NEW Poisson mark generator. For each mark z it is

\[
 \int P(y)\,
       {\rm KL}(\pi(\cdot\mid y)\,\|\,\pi(\cdot\mid y+z))\,dy
\]

times that mark's rate, and is nonnegative. It must not be treated as an unpriced shifted-log-loss defect.

Differentiate the observation noise kernel with respect to age while holding the forecast means M_r Z fixed. Gaussian convolution separates this pure kernel dilation into

\[
 \operatorname{Dil}_\mu
 ={\cal D}_{{\rm good},\mu}+{\cal T}_\mu,
 \qquad
 {\cal D}_{{\rm good},\mu}
 ={\cal E}_{\Gamma',\mu}+{\cal E}_{{\rm new},\mu}.
\tag{21}
\]

Here T_mu is only the transport of the already accumulated Poisson seed. By (2),

\[
 0\le{\cal D}_{{\rm good},\mu}
 \le C_\sigma E_\mu'(r).
\tag{22}
\]

The exact accumulated-seed kernel term is

\[
 -\operatorname{div}_y
       \int Nz\,G_{L^2\Gamma_r}(y-z)
                 \operatorname{Law}(LP_r)(dz).
\tag{23}
\]

It has not been included in the positive entropy production.

### A uniform untrimmed log-loss estimate for (23)

In the joint input/seed/Gaussian representation, the absolute score of (23), multiplied by r, is bounded by an input-independent noise weight

\[
 w=C\,|V_\zeta|\,|G_{\rm std}|.
\]

Equations (9) give E w<=C zeta and E w^2<=C zeta. For any independent noise weight w with finite E(w log_+w), relative-entropy data processing after reweighting the noise by w/Ew gives

\[
 E[w(-\log P(I\mid Y))]
 \le E w\log2+E[w\log(w/Ew)].
\tag{24}
\]

The prior may be arbitrary; the right side contains no rare-output denominator. Since w log_+w<=w^2 and x log(1/x) is increasing near zero, (9) and (24) prove

\[
 \boxed{\quad
 |{\cal T}_\mu(r)|
 \le {C M_\mu\,\zeta(1+|\log\zeta|)\over r}.
 \quad}
\tag{25}
\]

The factor L cancels between the seed displacement and the Gaussian score. Thus (25) remains valid for the large noise scaling (19).

## 6. Source-label comparison of the GOOD dilation

For two fixed priors mu and nu, of masses M_mu and epsilon, use the exact Shannon source-label chain rule of GMA30. It applies separately to each common Gaussian covariance direction and to the common new-mark generator. Each of the three resulting good productions is nonnegative and satisfies (22).

Therefore

\[
 \begin{split}
 \int_{r_0}^{r_1}
 |{\cal D}_{{\rm good},\mu+\nu}
          -{\cal D}_{{\rm good},\mu}|\,dr
 \le C_\sigma\bigg[
 \epsilon\log2
 +2(M_\mu+\epsilon)
       h\!\left({\epsilon\over M_\mu+\epsilon}\right)
 \bigg].
 \end{split}
\tag{26}
\]

Combining (25) for the relevant populations gives the full kernel comparison

\[
 \begin{split}
 \int_{r_0}^{r_1}
 |\operatorname{Dil}_{\mu+\nu}
          -\operatorname{Dil}_{\mu}|\,dr
 \le{}&C_\sigma\bigg[
 \epsilon\log2
 +2(M_\mu+\epsilon)
       h\!\left({\epsilon\over M_\mu+\epsilon}\right)\bigg]\\
 &+C(M_\mu+\epsilon)\,
       \zeta(1+|\log\zeta|)\log(r_1/r_0).
 \end{split}
\tag{27}
\]

The priors and their weights must be independent of r. A time-dependent augmentation weight needs its explicit derivative. The good-production bound (26) is unweighted in age; no singularly weighted version is asserted here.

The untrimmed formulas can be obtained from finite decision trims and monotone posterior Fisher limits as in the independent GMA audit. The polynomial shift bound (14) also makes each finite-rate new-mark log production finite: posterior ratios under a common shift have a polynomial bound, with a factor depending on zeta, and U has a finite logarithmic moment.

## 7. A compatible fine-clock and defect schedule

Let A=A(alpha) tend to infinity with A=o(log(1/alpha)). Choose m large enough that, in addition to (15),

\[
 \kappa_p<1-\sigma/2.
\tag{28}
\]

Then sigma c_*=sigma/2+kappa_p<1. More generally fix any

\[
 0\le\gamma<{1\over \sigma/2+\kappa_p}.
\tag{29}
\]

There exist positive constants B,K,k such that

\[
 B>\sigma\gamma K,\qquad
 K>c_*B+k+2.
\tag{30}
\]

Indeed the needed interval for B is nonempty because sigma gamma c_*<1; choose the strict margins first and K sufficiently large.

Set

\[
 \zeta=e^{-BA},\qquad
 r_f=e^{-\sigma KA},\qquad
 L=L_0 e^{c_*BA}.
\tag{31}
\]

The accumulated-seed defect (25), integrated with r^(-gamma), tends to zero: for gamma>0 its upper bound is C A exp[-(B-sigma gamma K)A], and for gamma=0 it is C A^2 exp(-BA).

For normalized noise G_std+V_zeta,

\[
 P(|G_{\rm std}+V_\zeta|>e^{kA})
 \le C e^{-c e^{2kA}}+C\zeta e^{-2kA},
\tag{32}
\]

by the Gaussian tail and (9). On its complement, the physical fine velocity distance is bounded by

\[
 C L_0\exp[-(K-c_*B-k)A],
\tag{33}
\]

and the spatial distance is smaller. The margin in (30) therefore gives the usual sharp-field distance power strictly below 1-2 alpha A for sufficiently small alpha.

The seed bad-noise mass, even after the weight r_f^(-gamma), vanishes by B>sigma gamma K. Gaussian bad noise is smaller. If log decisions are trimmed at epsilon_dec=exp(-D A), choose D>sigma gamma K; the one-color fine loss is O(epsilon_dec), while the bad-input loss costs only O(A). Also alpha A=o(epsilon_dec), so the live sharp-height separation remains compatible with that trim.

These are the observation, trim and accumulated-seed parts of a fine-face ledger. Original native raw tails, sources, stopping receivers and actual optimizer changes remain separate obligations.

## 8. Unweighted corollary with polynomial noise scales

For the unweighted-age application, the fixed extra factor L_0 in (19) may depend on alpha through A. It is still constant as r varies, so all Markov, convolution and entropy identities above are unchanged. Taking

\[
 L_0(A)=A^P,\qquad P\sigma>3,
\tag{34}
\]

makes the inverse-mark coefficient in (18) at most C A^(-P sigma)/r. If the relevant actual posterior log losses and live taper masses are bounded by C log A, its integral over [r_f,1] is at most

\[
 C A^{1-P\sigma}\log A=o(1).
\tag{35}
\]

Even the larger bound O(A) for the log losses gives O(A^(2-P sigma)). The factor A^P changes the fine physical logarithmic scale by only O(log A)=o(A). The good-production and accumulated-seed estimates (22), (25)--(27) are independent of L and therefore retain their constants.

There is also a simpler entirely polynomial rare-jump schedule for this unweighted use. Choose fixed B_0>1 and put

\[
 \zeta=A^{-B_0},\qquad
 L=A^{P+B_0c_*},\qquad
 r_f=e^{-\sigma K A}.
\tag{36}
\]

The inverse-mark estimate still gives (35). The integrated accumulated-seed defect is now

\[
 C\zeta(1+\log(1/\zeta))\log(1/r_f)
 \le C A^{1-B_0}\log A=o(1).
\tag{37}
\]

Choose any fixed k>0 and K>k+2. The polynomial factor L is absorbed by the strict fine-distance margin. The normalized seed bad-noise mass at e^(kA) is at most C A^(-B_0)e^(-2kA), and the Gaussian tail is smaller. A decision trim tending to zero as a fixed inverse power of A, or an immutable label noise of that order, has a vanishing UNWEIGHTED fine risk. Its O(log A) loss bound is compatible with (35).

The extra condition (28) is unnecessary for (36): it was needed only to make the stronger exponential-zeta schedule compatible with a singular age weight. For the unweighted corollary it suffices to choose the fixed hinge power so that (15) holds. The condition sigma<2 is still required for the Gaussian channel matrix and the small-mark integral.

This corollary does not upgrade (26) to a singularly weighted entropy estimate. It supplies an observation family for a genuinely unweighted exact-current argument.

## 9. Exact remaining obligations

The construction supplies all of the following simultaneously:

- a genuine Markov observation channel at every fixed alpha;
- a Gaussian/Poisson good-dilation source-label comparison without a logarithmic age factor;
- a small explicitly signed accumulated-seed transport defect;
- a legal full original sigma-mark inverse-power bound, with a prescribed small constant after fixed extra noise scaling;
- a fine observation scale compatible with the true subcritical condition sigma<2.

It does not compare the original native full receiving current with the good dilation. In particular, a positive auxiliary Markov production cannot simply be substituted for a sender-dependent original row. Nor does the unweighted source-label comparison (26) automatically pay a singular age weight when the added population mass is only an inverse power of A.

These are the concrete remaining gates. No resolution of the original all-parameter Hölder theorem is claimed.

## Sources and provenance

The rare-Poisson channel and the instruction to include its new-mark generator in the good dilation were proposed by /root in this research window. This note verifies the full density and parameter estimates and the exact seed defect.

GMA30 v2: 8c7ffadac9ff6e1a08f14c2407714b2b68f6969f.
Independent GMA audit, including the noise-reweighting log-loss estimate:
1b19c916c900cf103dc86b96ec80077921a91720.
FNH30 full receiver power identity:
dea844896c405a7027642b6d49dd67c5190eb1f7.


## Version record

Version 1 is preserved as 40bf66a9df174a67e0a7aba08349165267a10d99. Version 2 adds the unweighted polynomial L_0 corollary requested by /root and the polynomial-zeta variant (36). The channel construction, density estimates, good-dilation decomposition, and source-label comparison are unchanged.
