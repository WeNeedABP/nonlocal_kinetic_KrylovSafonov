# Gaussian auxiliary entropy for a fixed Bessel potential

Status: root derivation, 2026-10-24, self-checked; independent audit pending. This is a conditional entropy rectangle for the full radial class in d=1, 1<sigma<2. It does not control its remaining mixed transport integral and does not establish the target. The positive potential equation is BP1–BP3; the arbitrary-measure gamma comparisons are BPC5. No pointwise lower bound for the new coefficient is assumed.

## GP1 — Exact equation and Gaussian smoothing

Put beta=2-sigma. Let mu_t be any of the actual killed cutoff laws, of mass at most one, with initial point and finite signed source R as in BP2. There is a measurable a with structural bounds 0<lambda'<=a<=Lambda' such that

    T mu = beta^(-1) partial_vv(a J_beta mu) + R.

Fix any m>0, set g=J_m mu, and let R_v=(1-partial_vv)^(-1). The same multiplier calculation as BP3 gives

\[
 Tg=\beta^{-1}\partial_{vv}J_m(aJ_\beta\mu)
       -m\partial_x\partial_vR_vg+J_m\mathcal R.
 \tag{GP1.1}
\]

Fix c>0. In this note G_t is the one-dimensional Gaussian whose Fourier multiplier is exp(-t eta^2), so its variance is 2t. Define the two-dimensional Gaussian convolution S_h, 0<h<=1, by

\[
 \Phi_h(\xi,\eta)
 =c\int_0^h(1-r/h)(\eta-r\xi)^2dr
 =c\left(\frac h2\eta^2-\frac{h^2}3\eta\xi
                  +\frac{h^3}{12}\xi^2\right),\qquad
 \widehat S_h=e^{-\Phi_h}.
 \tag{GP1.2}
\]

Let A_r=(partial_v-r partial_x)^2,

\[
 M_h=\frac ch\int_0^h A_rdr,\qquad
 B_h=\frac c{h^2}\int_0^h rA_rdr.
 \tag{GP1.3}
\]

Then partial_h S_h=B_h S_h and M_h-B_h is a nonnegative diffusion matrix. Set

\[
 p_h=S_hJ_m\mu,\quad q_h=S_hJ_m(aJ_\beta\mu),\quad b_h=q_h/p_h.
\]

At a zero-mass physical time every relevant expression is zero. Otherwise p_h,q_h are strictly positive smooth functions. The exact transport commutator yields

\[
 Tp_h=\beta^{-1}\partial_{vv}(b_hp_h)
      +(M_h-c\partial_{vv})p_h
      -m\partial_x\partial_vR_vp_h+S_hJ_m\mathcal R.
 \tag{GP1.4}
\]

This identity has a negative vertical Gaussian diffusion. It is retained below and is not absorbed using an unavailable pointwise lower bound for b_h. The Gaussian density has supremum C_c h^(-2) and integrable derivatives at each h>0.

## GP2 — Uniform posterior relative entropy pays the coefficient gradient

For a finite prior of mass M<=1 at a fixed physical time, put P=J_m mu and Q=J_m(aJ_beta mu). BPC5 with exponent r=2 gives

\[
 \int (dQ/dP)^2dP\le (\Lambda')^2 C_{m,\beta}M,
 \qquad
 C_{m,\beta}=
 \frac{\Gamma(m/2)\Gamma(m/2+\beta)}
 {\Gamma((m+\beta)/2)^2}.
 \tag{GP2.1}
\]

For phi(u)=u log u-u+1 one has 0<=phi(u)<=(u-1)^2. Thus the generalized relative entropy

\[
 \mathcal K(Q\mid P):=\int\phi(dQ/dP)dP
 \le K_* M,\qquad K_*=1+(\Lambda')^2 C_{m,\beta}.
 \tag{GP2.2}
\]

The measures need not have equal mass. Common smoothing contracts this convex functional. The diffusion matrix of B_h in the coordinates (x,v) is

\[
 D_h=c\begin{pmatrix}h^2/4&-h/3\\-h/3&1/2\end{pmatrix}.
\]

Its vertical Schur complement is c/18. The common auxiliary flow of p_h and q_h therefore gives

\[
 -\frac d{dh}\mathcal K(q_h\mid p_h)
 =\int p_h\frac{(\nabla b_h)^TD_h\nabla b_h}{b_h},
 \qquad
 \int_\varepsilon^1\!\int
 p_h\frac{|\partial_vb_h|^2}{b_h}
 \le\frac{18K_*M}{c}.
 \tag{GP2.3}
\]

For completeness this inequality requires no a priori bounded ratio: replace the initial RN label dQ/dP by min(L,max(1/L,dQ/dP)), run the smooth bounded-label identity, and let L tend to infinity. Initial relative entropies converge by dominated convergence using 1+(dQ/dP)^2. At every positive h the numerator, its derivatives, and the resulting ratios converge locally, because Gaussian kernels and their derivatives are bounded and the initial labels converge in L1(P). Fatou passes the nonnegative dissipation; discarding the nonnegative terminal relative entropy gives (GP2.3). The lower truncation does not preserve Q's original mass, but the identity allows unequal masses and each auxiliary flow preserves its own mass.

The exact one-dimensional Young inequality is

\[
 \int\partial_v(b p)\partial_v\log(1+p)
 \ge\frac12\int b\frac{|p_v|^2}{1+p}
       -\frac12\int p\frac{|b_v|^2}{b}.
 \tag{GP2.4}
\]

Indeed the cross term is p b_v p_v/(1+p), and its Young square is p^2 b_v^2/[b(1+p)]<=p b_v^2/b. Consequently all coefficient-gradient errors in the local collision term of GP1.4 have an auxiliary-time budget 9K_*M/(beta c). No pointwise coefficient ellipticity has been inserted.

## GP3 — A fixed Bessel potential pays the negative Gaussian diffusion

The Gaussian in GP1.2 factors as an independent vertical G_(ch/6) and a positive semidefinite rank-one Gaussian: subtracting ch eta^2/6 from Phi_h leaves

\[
 \frac{ch}{3}(\eta-h\xi/2)^2.
 \tag{GP3.1}
\]

Thus p_h is a probability convolution of the fixed vertical density j_m*G_(ch/6), followed by a finite prior of mass M. Conditional Jensen for its vertical score gives

\[
 I_v(p_h):=\int\frac{|\partial_vp_h|^2}{p_h}
 \le M I(j_m*G_{ch/6}).
 \tag{GP3.2}
\]

This remains valid for arbitrary singular spatial priors: disintegrate the mixture and use the convolution score identity; the final two-dimensional Gaussian makes p_h a density. The one-dimensional Bessel density j_m has finite differential entropy Ent(j_m)=integral j_m log j_m for every m>0. Near zero its possible singularity is bounded by a constant times |v|^(m-1) for m<1, logarithmic for m=1, and bounded for m>1; its tails decay exponentially. It also has second moment m. These facts follow directly from its gamma-Gaussian mixture (and elementary splitting of that integral).

The heat entropy identity, with the stated variance convention, gives

\[
 \int_0^{c/6} I(j_m*G_t)dt
 =\operatorname{Ent}(j_m)-\operatorname{Ent}(j_m*G_{c/6})<\infty.
 \tag{GP3.3}
\]

One may first integrate from a positive lower endpoint. As it tends to zero, Jensen gives the entropy upper bound by Ent(j_m); lower semicontinuity relative to a fixed Gaussian reference, together with convergence of the second moments, gives the reverse liminf. This proves the endpoint identity without assuming finite unsmoothed Fisher information. Hence

\[
 \int_0^1I_v(p_h)dh
 \le\frac{6M}{c}\left[
 \operatorname{Ent}(j_m)-\operatorname{Ent}(j_m*G_{c/6})\right].
 \tag{GP3.4}
\]

Since integral |p_v|^2/(1+p)<=I_v(p), the entire positive entropy contribution from the negative term -c partial_vv p_h in GP1.4 is bounded after integration in h, uniformly over the prior. This is the useful difference from auxiliary Gaussian smoothing without a fixed velocity potential.

## GP4 — Conditional entropy rectangle and its sole unpaid term

Let Psi(u)=(1+u)log(1+u), H(p)=integral Psi(p), and for a constant diffusion matrix D set E_D(p)=integral (nabla p)^T D(nabla p)/(1+p). For fixed positive h, apply the entropy chain rule to GP1.4 along kinetic characteristics. GP2.4 gives

\[
 \frac d{dt}H(p_h)+E_{M_h}(p_h)
 +\frac1{2\beta}\int b_h\frac{|(p_h)_v|^2}{1+p_h}
 \le\frac1{2\beta}\int p_h\frac{|(b_h)_v|^2}{b_h}
       +c I_v(p_h)
       +m\int\partial_vR_vp_h\,\partial_x\log(1+p_h)
       +\text{source cost}.
 \tag{GP4.1}
\]

All derivatives and L1 terms are finite at fixed h. The source chain rule is the finite-measure BV rule from PP5: the density bound C_c h^(-2) makes its cost at most C_c(1+|log h|) times the total variation of S_hJ_m R. This handles source atoms, including the horizon-killing atom, without evaluating an arbitrary source-time density representative.

Because B_h<=M_h and partial_h H(p_h)=-E_(B_h)(p_h),

\[
 \int_\varepsilon^1 E_{M_h}(p_h)dh
 \ge H(p_\varepsilon)-H(p_1).
 \tag{GP4.2}
\]

Integrate GP4.1 over h and physical time. The initial smoothing entropy is bounded by C integral_0^1(1+|log h|)dh even for a point start. The terminal entropy is nonnegative. H(p_1)<=C_c M, and GP2–GP3 bound the two error budgets uniformly. Therefore

\[
 \boxed{\quad
 \int_0^T H(p_\varepsilon(t))dt
 \le C_{m,\beta,c,\Lambda'}(1+T+\|\mathcal R\|_{TV})
       +\mathcal I_{m,\varepsilon},\qquad
 \mathcal I_{m,\varepsilon}
 =m\int_0^T\int_\varepsilon^1\int
       \partial_vR_vp_h\,\partial_x\log(1+p_h).
 \quad}\tag{GP4.3}
\]

The estimate is uniform in microscopic cutoff, radial complexity, deterministic interior start and epsilon. It concerns actual killed laws and the exact specified flux. Constants are finite for each m,beta>0. No assertion of uniformity as beta or m tends to zero is made for the Bessel entropy drop.

If I_(m,epsilon)<=theta integral_0^T H(p_epsilon)dt+C with theta<1 uniformly in these quantifiers, lower semicontinuity gives joint spacetime entropy of J_m mu. This implies the original projected occupation modulus: retain a fixed positive fraction of the Bessel noise inside a bounded velocity interval as in BP3.4. The existing conditional Holder bridge then applies in its stated classical domain.

Choosing m=kappa beta gives the forward and inverse posterior moments of BPC5–BPC6, while the exact mixed-flux coefficient m is small when beta is small. This is an available parameter choice, not a proof of absorption. A direct Young estimate against E_(M_h) introduces an h^(-2) loss and does not bound the displayed integral. The physical-time transport cancellation remains an open obligation.
