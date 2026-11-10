# One bounded-density striped prior with a positive product velocity and logarithmic genuine-copy risk

Date: 2026-11-10 UTC. Author: /root/transport_alternative.
Abbreviation: **BSP**.
Status: complete fixed-prior fine-data diagnostic; independent audit requested.

This strengthens LTD without replacing the genuine tempered ballistic copy. It supplies one prior, independent of every copy age and alpha, with bounded spatial density, a strictly positive smooth product velocity density with all moments, and a uniform density bound for every normalized linear phase projection. It still supplies NO actual positive-age kinetic/source history or original pointwise equation with its fixed future buffer. No signed-current derivative inequality or target counterexample is claimed.

## 1. A fixed multiscale striped spatial prior

Fix kappa>1. Put
\[
 \ell_n=C_\kappa n^{-\kappa-1},\qquad
 C_\kappa^{-1}=\sum_{n=1}^\infty n^{-\kappa-1},
 \qquad b_n=\sum_{j<n}\ell_j .
 \tag{BSP1}
\]
Thus the disjoint consecutive blocks B_n=[b_n,b_n+\ell_n) partition [0,1). Define
\[
 K_n=\max\{1,\lceil \ell_n e^n\rceil\},\qquad
 \delta_n={\ell_n\over K_n}.
 \tag{BSP2}
\]
There is a fixed c_\kappa>0 such that
\[
 c_\kappa e^{-n}\le\delta_n\le e^{-n}.
 \tag{BSP3}
\]
Indeed the upper bound follows from K_n>=ell_n e^n. Once ell_n e^n>=1, the lower bound holds with factor 1/2. The finitely many remaining indices have a positive minimum of delta_n e^n.

Divide each B_n into K_n cells of length delta_n. On the first half of each cell set the label i(x)=0; on its second half set i(x)=1. Values at endpoints are immaterial. Extend i to R by i=0 to the left of 0 and i=1 to the right of 1.

Let X be uniform on [0,1] and let I=i(X). Each cell has equal color masses, so I is fair. Independently choose a standard Gaussian V with density eta. The joint prior is
\[
 \mu(dx,dv)=1_{[0,1]}(x)\,dx\,\eta(v)\,dv,\qquad I=i(X).
 \tag{BSP4}
\]
It is one fixed product prior, and eta is positive, bounded, smooth, has all moments, and satisfies ||eta'||_1<infinity. No scale-dependent dilution or change of prior is made.

Let D be the set containing 0, 1, and every half-cell endpoint in every block. It is closed: the only possible accumulation across infinitely many blocks is 1, which is included. Put d(x)=dist(x,D).

## 2. Normalized spatial modulus and linear fidelity

For 0<alpha<=1 put a=alpha/2 and define
\[
 \theta_\alpha(x)
 ={1+(2i(x)-1)\min\{d(x)^a,1\}\over2},
 \qquad \theta_\alpha|_D=1/2,\qquad
 F_\alpha=\theta_\alpha(X).
 \tag{BSP5}
\]
Then
\[
 |\theta_\alpha(x)-\theta_\alpha(y)|\le |x-y|^a
 \quad(x,y\in\mathbb R).
 \tag{BSP6}
\]
If the labels agree, use that d is 1-Lipschitz, r^a is a-Holder with constant one, and truncation at one does not enlarge the difference. If the labels differ, a point of D lies between x and y. Hence d(x)+d(y)<=|x-y| and
\[
 {d(x)^a+d(y)^a\over2}
 \le 2^{-a}(d(x)+d(y))^a\le |x-y|^a.
\]
Truncation can only reduce the numerator. This argument includes adjacent blocks and the accumulation endpoint; it does not use only a within-block modulus.

Inside a half-cell of length h=delta_n/2, d is the distance to its two endpoints, and
\[
 {1\over h}\int_0^h\log {1\over\min(t,h-t)}\,dt
 =1+\log {2\over h}=1+\log {4\over\delta_n}.
\]
Consequently
\[
 E\log {1\over d(X)}
 =\sum_n\ell_n\left(1+\log {4\over\delta_n}\right)
 \le C_\kappa\sum_n\ell_n(1+n)<\infty .
 \tag{BSP7}
\]
Here d(X)<1 almost surely. Therefore
\[
 |F_\alpha-I|={1-d(X)^a\over2}
 \le{\alpha\over4}\log {1\over d(X)}
\]
and
\[
 E|F_\alpha-I|+
 E|\theta_\alpha(X)-I|\le C_\kappa\alpha.
 \tag{BSP8}
\]
The decoder is continuous globally. If smooth spatial decoders are required for this frozen diagnostic, positive mollification preserves BSP6 and converges uniformly for each fixed alpha; choose the mollification error o(alpha). This does not create a solution of the original kinetic equation.

## 3. Full genuine ballistic observation

Work in d=sigma=1. Let S be independent of the prior, with the full symmetric TBC Levy measure
\[
 \nu_{\rm temp}(dw)
 =A_0\langle w\rangle^{-2}c_1|w|^{-2}\,dw .
\]
Let
\[
 W_\tau=\int_0^\tau r\,dS_r,\qquad
 O_\tau=X+\tau V+W_\tau .
 \tag{BSP9}
\]
This is the complete genuine tempered ballistic copy. No mark is removed, no no-jump event is imposed, and no stable replacement is used in the proof below.

Write K_tau for the density of N_tau=tau V+W_tau. It is the convolution of the scaled Gaussian eta_tau with the probability law of W_tau. Thus it is smooth, strictly positive, and
\[
 \|K_\tau'\|_1\le{\|\eta'\|_1\over\tau}.
 \tag{BSP10}
\]
The full Levy second moment is finite, because
\[
 \int w^2\nu_{\rm temp}(dw)
 =A_0c_1\int_{\mathbb R}(1+w^2)^{-1}dw<\infty .
\]
The symmetric driver is centered. The complete stochastic integral satisfies
\[
 E W_\tau^2=C\tau^3,\qquad
 E|N_\tau|\le\tau E|V|+C\tau^{3/2}\le C\tau
 \quad(0<\tau\le1).
 \tag{BSP11}
\]
In particular
\[
 P(|N_\tau|\ge r)\le\min\{1,C\tau/r\}.
 \tag{BSP12}
\]

Let p_i(tau,o) be the colored output densities, including the color prior masses. Define the immutable Brier risk
\[
 B^I(\tau)=\int_{\mathbb R}
 {p_0(\tau,o)p_1(\tau,o)\over p_0(\tau,o)+p_1(\tau,o)}\,do .
 \tag{BSP13}
\]
For z=log(1/tau) sufficiently large,
\[
 \boxed{\qquad c z^{-\kappa}\le B^I(e^{-z})
                  \le C z^{-\kappa}.\qquad}
 \tag{BSP14}
\]

## 4. Lower risk bound by a cellwise transport of the colored input

Fix a complete cell J of length delta_n. The color-zero measure on its first half and the measure (1/2)1_J dx have equal mass. The affine map expanding that half onto J transports the first measure to the second and moves each point by at most delta_n/2. The same statement holds for the color-one measure on the second half, with the corresponding affine expansion.

For any density K with integrable derivative,
\[
 \|K(\cdot-x)-K(\cdot-y)\|_1
 \le |x-y|\,\|K'\|_1.
\]
Summing the cell transports over B_n and using BSP10 gives, for each color,
\[
 \left\|
 (1_{B_n\cap\{i=i_0\}}dx)*K_\tau
 -{1\over2}(1_{B_n}dx)*K_\tau
 \right\|_1
 \le {C\ell_n\delta_n\over\tau}.
 \tag{BSP15}
\]
This is a global L1 estimate for the full convolved block. It includes every block edge and receiving tail.

Choose a fixed integer k_0 sufficiently large and put N=ceil(z+k_0). Let mu_H be uniform Lebesgue measure restricted to the union of all blocks with n>=N; its total mass is
\[
 m_H=\sum_{n\ge N}\ell_n\asymp N^{-\kappa}.
\]
Since delta_n<=e^{-n}, BSP15 summed over these blocks yields
\[
 \sum_{i=0}^1
 \|p_i^H-\tfrac12\mu_H*K_\tau\|_1
 \le C e^{-k_0}m_H .
 \tag{BSP16}
\]
The function B(r,s)=rs/(r+s), extended continuously by zero at (0,0), is coordinatewise increasing and has partial derivatives in [0,1] in the positive quadrant. Thus its integral is 1-Lipschitz with respect to the sum of the colored L1 errors. The full colored output densities dominate the high-block ones. Therefore
\[
 B^I(\tau)\ge
 \int B(p_0^H,p_1^H)
 \ge {m_H\over4}-C e^{-k_0}m_H
 \ge {m_H\over8}
 \ge c z^{-\kappa},
 \tag{BSP17}
\]
after choosing k_0 once. This lower bound needs no bulk restriction inside a block and incurs no accumulation of edge losses.

## 5. Upper risk bound by the literal global stripe classifier

Use i(O_tau) as a binary classifier. If |N_tau|<d(X), the observation remains in the same connected component of R\D as X, and the label is unchanged. Thus its error is at most
\[
 E\min\{1,C\tau/d(X)\}.
 \tag{BSP18}
\]
On a half-cell of length delta_n/2, direct integration gives the average bound
\[
 C\min\left\{1,\,
 {\tau\over\delta_n}
 \left[1+\log_+\!\left({\delta_n\over\tau}\right)\right]\right\}.
 \tag{BSP19}
\]
Changing the fixed constant inside the logarithm only changes C.

For n<=z/2, BSP3 implies delta_n>=c_kappa e^{-z/2}. Their combined contribution to BSP18 is at most C(1+z)e^{-z/2}. The remaining blocks have total mass at most C z^{-kappa}. Since optimal Brier risk is no larger than the squared error of a binary classifier, this proves the upper half of BSP14.

All block ends and the accumulation point belong to D. Consequently BSP18 already accounts for every possible interblock crossing; there is no omitted boundary term.

## 6. Uniform power concentration of all phase projections

The uncolored spatial density has L-infinity norm one and the independent Gaussian velocity density is bounded. For real a,b with a^2+b^2=1, at least one of |a| or |b| is at least 1/sqrt(2). Conditioning on the other independent coordinate gives
\[
 \left\|{d\mathcal L(aX+bV)\over dy}\right\|_\infty
 \le \sqrt2\max\{1,\|\eta\|_\infty\}.
 \tag{BSP20}
\]
This includes a=0 or b=0 and both signs. Therefore, uniformly over all normalized linear phase projections and all centers,
\[
 P(|aX+bV-y|\le r)\le C r .
 \tag{BSP21}
\]
Adding an independent copy preserves the density bound. Colored submeasures are dominated by the uncolored measure and inherit the same upper bound.

Thus this prior satisfies a stronger frozen projection-concentration property than a positive Frostman power. Unlike LTD, it does not put logarithmically excessive mass near one spatial point. Its logarithmic Brier risk is caused by the distribution of stripe scales across a bounded spatial density.

## 7. Fine budgets, positive coarse risk, and exact limitation

At a fixed sufficiently small coarse age tau_0, BSP14 gives B^I(tau_0)>0. For the live field define exactly
\[
 u_\alpha(\tau,O)=E[F_\alpha\mid O_\tau],\qquad
 B^F_\alpha(\tau)=E[u_\alpha(1-u_\alpha)].
\]
The 1-Lipschitz property of u(1-u) and conditional contraction imply
\[
 |B^F_\alpha(\tau)-B^I(\tau)|\le E|F_\alpha-I|\le C\alpha.
 \tag{BSP22}
\]
Since kappa>1, for every fixed c*>0 and z_0 sufficiently large,
\[
 \int_{z_0}^{c*/\alpha} B^F_\alpha(e^{-z})\,dz\le C_{c*},
 \qquad
 \liminf_{\alpha\downarrow0}B^F_\alpha(\tau_0)>0.
 \tag{BSP23}
\]
The same native range has the pointwise C/z bound. The immutable risk itself has a finite integral over all z>=z_0. There is one common latent prior and one copy family throughout.

The Gaussian velocity supplies every finite moment. The field is independent of v, so its frozen velocity curvature is zero. None of these facts supplies the missing actual chronology. In particular there is no constructed physical process retaining this joint prior at positive physical age under a full stable base generator, no genuine reset-source history, and no original pointwise kinetic equation with a fixed future interval. A static spatial decoder generally has nonzero v partial_x transport and does not solve that equation.

BSP14 is a two-sided order estimate. It is NOT a derivative asymptotic and does not imply any inequality for the actual heterogeneous signed current. This source does not prove or refute the critical reciprocal-logarithmic clock in LFB/GAC. It shows that the normalized modulus, linear phase/spatial fidelity, all finite velocity moments, bounded phase-projection densities, genuine product velocity, and complete tempered-copy fine data alone do not force the coarse risk to vanish.

Relevant exact sources: LTD 27ffe014e354e1a40c5df8150bf05b9be2958754 and independent audit 9605028419d26a0e002b130d3bb40966c8996b0f; TBC f23d3bc7796fb18dc49b423d1a43ad40fd456cfc; LFB v2 c70dd6a3dca90da8b3718f11048982872a779bbe. The proof above directly establishes every stated convolution, modulus, and projection estimate; it imports no unproved current estimate.

Saved through the functioning GitHub connector. No local execution, physical-process realization, or complete target resolution is claimed.
