# Power-risk control of accumulated Poisson-seed transport

**PST30 v1, 18 November 2026. Author: /root/repository_identity.**

**Status: proved auxiliary transport estimate and full unweighted dilation comparison.** This closes the accumulated-seed transport obligation left in PSC30 for the raw binary geometric power risk, after choosing sufficiently many moments for the auxiliary Student marks. It does not compare the auxiliary new-mark generator with the original kinetic row and does not resolve the Hölder target.

Fixed research window: 2026-11-18 14:15:50--22:15:50 UTC.

Sources:
RPG30 v2, `7930c902a718342621f1e93d6f68b8336f39acd0`;
PSC30 v1, `c700e70f2b6c7163011755ad58ea450544963f86`;
GMA30 v2, `8c7ffadac9ff6e1a08f14c2407714b2b68f6969f`.

## 1. Observation and the strengthened auxiliary moment choice

Fix 0<p<1/2, a=1-2p, phase dimension n=2d, and 0<sigma<2. Keep the RPG channel

\[
 Y_r=M_r Z+L B_r+L P_r,\qquad
 B_r=S_rG,\quad P_r=S_rV_\zeta,
\]

where

\[
 S_r=\operatorname{diag}(r^{1+1/\sigma}I,r^{1/\sigma}I),
 \qquad M_r=e^{rN_{\rm kin}},\qquad
 N_{\rm kin}=\begin{pmatrix}0&I\\0&0\end{pmatrix}.
\]

The fixed normalized Gaussian G has a positive definite covariance Sigma. In the compatible GMA construction,
Gamma_r=S_r Sigma S_r^T.
The common amplitude L>0 may be arbitrarily large or small; it is fixed as r varies.

The normalized seed is the sum of independent marked vectors A_u U with intensity zeta du/u on (0,1], where

\[
 A_u=u^{1/\sigma}
       \begin{pmatrix}uI&(1-u)I\\0&I\end{pmatrix},
 \qquad \|A_u\|\le C u^{1/\sigma}.
\]

Its Student mark density is
q_M(U)=c_M(1+|U|^2)^{-M/2}.
Choose an integer N>=ceil(1/p) and require

\[
 M>\max\{n+N,\ \sigma Q_{\rm hom}\},
 \qquad Q_{\rm hom}=d(1+2/\sigma).
 \tag{1}
\]

This implies all the RPG requirements used for its density floor and gives N finite auxiliary mark moments. If another argument also needs Mp>n, M may be increased further. No physical-law moment assumption is added.

Assume 0<zeta<=1. Then, for every real 1<=k<=N,

\[
 \boxed{\qquad E|V_\zeta|^k\le C_k\zeta.\qquad}
 \tag{2}
\]

Here and below constants may depend on the fixed p, chosen moments, Sigma and structural observation parameters, but not on the input prior, zeta, r, or the common amplitude L.

### Proof of (2)

Dominate the vector sum by its positive total-variation sum
Z_\zeta=sum |A_u U|. For each integer 1<=j<=N,

\[
 \int_0^1 E|A_uU|^j\,{du\over u}<\infty.
\]

First restrict u away from zero, so there are finitely many Poisson marks. Expanding Z_\zeta^N and grouping coincident indices by a set partition gives a finite sum of products of the corresponding Poisson moments, one factor zeta for each block. Each such product is O(zeta) for zeta<=1. Monotone passage to all u proves
E Z_\zeta^N<=C_N zeta, and similarly E Z_\zeta<=C zeta.

For a real k in [1,N], interpolation between its first and N-th moments gives

\[
 E Z_\zeta^k
 \le (E Z_\zeta)^{(N-k)/(N-1)}
     (E Z_\zeta^N)^{(k-1)/(N-1)}
 \le C_k\zeta.
\]

Since |V_\zeta|<=Z_\zeta, (2) follows. There is no assertion of exponential moments for the unbounded Student marks.

## 2. An input-independent noise weight for the exact seed transport

The pure-noise kernel derivative has the exact accumulated-seed transport term from RPG:

\[
 {\cal T}K_r(y)
 =-\operatorname{div}_y
       E\!\left[N_{\rm kin}LP_r
                    G_{L^2\Gamma_r}(y-LP_r)\right].
 \tag{3}
\]

It is separate from both the Gaussian covariance derivative and the NEW Poisson mark generator.

In the joint input/seed/Gaussian representation, the signed score in (3), evaluated at the observation, is

\[
 \xi_r=
  (N_{\rm kin}LP_r)^T(L^2\Gamma_r)^{-1}(LS_rG).
\]

Because

\[
 S_r^{-1}N_{\rm kin}S_r=r^{-1}N_{\rm kin},
\]

we have

\[
 r|\xi_r|\le W:=C|V_\zeta|\,|G|.
 \tag{4}
\]

The common amplitude L cancels exactly. The weight W is independent of the latent input and its color, though it is not independent of the observed output. By independence of the seed and Gaussian, (2) implies

\[
 E W\le C\zeta,\qquad
 E W^{1/p}\le C_p\zeta.
 \tag{5}
\]

A fixed small Gaussian amplitude can be included in Sigma; then the constants retain that fixed amplitude. Uniformity is claimed under a common scaling of both noises, not under an uncontrolled change of their relative amplitudes.

## 3. A conditional-noise Hölder estimate

Let mu_0,mu_1 be arbitrary finite positive input measures, with masses m_0,m_1 and total mass m=m_0+m_1. Their common observed densities are P_i(y); put P=P_0+P_1.

Define the nonnegative weighted output density w_i by including W in the joint observation law of color i. Where P_i>0, write

\[
 W_i(y)=w_i(y)/P_i(y)
       =E[W\mid Y_r=y,\ I=i].
\]

Conditional Jensen and input-independence of W give

\[
 \int P_i W_i^{1/p}\,dy
       \le m_i E W^{1/p}.
 \tag{6}
\]

This is the exact place where the independent auxiliary-noise construction is used. No independence between W and Y is assumed.

For the raw geometric power risk

\[
 R=P^a P_0^pP_1^p,\qquad a=1-2p,
\]

weighted Hölder with exponents 1/a,1/p,1/p yields, for j!=i,

\[
 \begin{split}
 \int R W_i\,dy
 &\le
    \left(\int P\right)^a
    \left(\int P_j\right)^p
    \left(\int P_iW_i^{1/p}\right)^p\\
 &\le m^a m_i^p m_j^p(EW^{1/p})^p\\
 &\le m(EW^{1/p})^p.
 \end{split}
 \tag{7}
\]

No inverse output-density floor appears in this estimate.

## 4. Absolute transport bound for the unregularized power risk

For positive color densities,

\[
 \partial_iR=a{R\over P}+p{R\over P_i}\ge0.
\]

Also R/P=[u(1-u)]^p<=1. Let T_R(r) be the actual held-prior contribution of the seed transport (3) to the integrated risk. Equations (4), (6), and (7) imply

\[
 \begin{split}
 r|T_R(r)|
 &\le a\int {R\over P}(w_0+w_1)\,dy
                 +p\sum_i\int R W_i\,dy\\
 &\le amEW+2pm(EW^{1/p})^p\\
 &\le C_p m\zeta^p.
 \end{split}
\]

Thus

\[
 \boxed{\qquad
 |T_R(r)|\le {C_p m\zeta^p\over r}.
 \qquad}
 \tag{8}
\]

This is an ordinary absolute pairing of the otherwise unbounded power first variations against the exact seed transport. If both input colors have positive mass, Gaussian convolution makes P_i positive everywhere and the displayed bound justifies the integral. If one color has zero mass, the common observation never creates that color, the risk is identically zero, and its transport contribution is zero. No undefined derivative in an inactive color is required.

The star derivative aR/P was bounded separately. Therefore (8) uses the exponent p, not min(p,1-2p), and requires no moment of order 1/(1-2p).

## 5. Full unweighted RPG dilation stability

Let mu be a binary base prior of mass m and nu an added binary prior of mass epsilon. The priors and all their weights are independent of the observation age. PSC30 gives the exact six-term positive-production comparison

\[
 \int_{r_0}^{r_1}
     |G_{\mu+\nu}(r)-G_\mu(r)|\,dr
 \le C_\sigma B_p(m,\epsilon),
 \tag{9}
\]

where G denotes the Gaussian-plus-NEW-Poisson good production and

\[
 B_p(m,\epsilon)
 =2\epsilon^{1-2p}m^{2p}
    +4\epsilon^p(m+\epsilon)^{1-p}.
\]

The full fixed-forecast-mean noise dilation is

\[
 \operatorname{Dil}_\mu=G_\mu+T_\mu.
\]

Apply (8) separately to the two actual input populations. We obtain

\[
 \boxed{\begin{split}
 \int_{r_0}^{r_1}
  |\operatorname{Dil}_{\mu+\nu}
                  -\operatorname{Dil}_\mu|\,dr
 \le{}& C_\sigma B_p(m,\epsilon)\\
 &+C_p(m+\epsilon)\zeta^p\log(r_1/r_0).
 \end{split}}
 \tag{10}
\]

The factor two from the two total masses is absorbed in C_p. The first term has no logarithmic age factor. The logarithm belongs only to the explicitly estimated accumulated-seed transport.

The good productions have the nonnegative integrated interpretation established in PSC. Their bounds and the absolute transport estimate make the full dilation comparison integrable on each positive age interval. No subtraction of unrelated infinite currents is used.

At a separate fixed physical time, arbitrary genuine history weights can be absorbed into the prior before applying (10), provided they are independent of the terminal horizon. A later physical-time integral uses the displayed masses. This is not authorization to change a physical continuation or to fit a prior separately at every age.

## 6. Useful schedules and their exact scope

For an unweighted early-taper window with log(1/r_f)=O(A), take

\[
 \zeta=A^{-B_0},\qquad B_0>1/p.
\]

Then the total transport defect in (10) is at most

\[
 C_p(m+\epsilon)A^{1-pB_0}\longrightarrow0.
 \tag{11}
\]

This choice is compatible with any common observation amplitude which is only a fixed power of A: that amplitude does not change (8), and it consumes only O(log A) in the fine physical scale. The other RPG full-mark conditions must still be imposed if they are used.

For a separate singular age weight r^{-gamma}, gamma>0 fixed, (8) itself gives

\[
 \int_{r_f}^{r_1}r^{-\gamma}|T_R(r)|\,dr
 \le {C_p m\zeta^p\over\gamma}
                  (r_f^{-\gamma}-r_1^{-\gamma}).
 \tag{12}
\]

With zeta=e^{-BA} and r_f=e^{-sigma K A}, this transport part tends to zero whenever

\[
 pB>\sigma\gamma K.
 \tag{13}
\]

Equation (12) concerns only the seed transport. It does NOT upgrade PSC's unweighted good-production difference (9) to a weighted statement. Any additional compulsory growth of the common observation amplitude must also be checked against the fine scale; (13) alone does not assert a complete weighted schedule.

## 7. What has changed

The raw power risk's unbounded first variations do not prevent control of the accumulated independent seed transport. A finite auxiliary moment of order 1/p, conditional Jensen, and a three-factor Hölder estimate give the uniform bound (8). Combining this with PSC yields the full unweighted dilation comparison (10).

The remaining native gates are unchanged: the original kinetic row, actual height-dependent receiving terms, true killings, and any singular age weight on the GOOD-production difference need their own justified estimates. The auxiliary Poisson observation is not a new physical kinetic law.
