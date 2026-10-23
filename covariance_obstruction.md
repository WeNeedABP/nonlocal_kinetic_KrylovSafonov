# A positive smoothed covariance error at zero outgoing label dissipation

**Status: CHECKED auxiliary obstruction; independent review found no gap.**
This note concerns the error term in RV7, not the target Hölder estimate.
It proves that the RV7 error can be strictly positive at an actual smooth
initial law even though its unsmoothed outgoing label dissipation is zero.
Consequently no estimate of that instantaneous error by a finite constant
times the instantaneous dissipation can hold uniformly up to the initial
time. No claim about a time-integrated estimate, or about times bounded
away from the initial time, is made.

## CO1 — An exact periodic computation

Work in dimension one with order \(\sigma=1\). In this note only, normalize
the reference Cauchy measure as
\(\nu_0(dw)=\pi^{-1}|w|^{-2}dw\), so its generator \(L_0\) has symbol
\(-|\eta|\). Thus coefficients in \([1,1+2\delta]\) here correspond to
the admissible raw-kernel constants \(\lambda=1/\pi\) and
\(\Lambda=(1+2\delta)/\pi\). Use the triangular smoother at \(h=1\)
with reference intensity \(c=1/2\). Its Fourier multiplier is
\[
m_{k\ell}=\exp\left[-c\int_0^1(1-r)|\ell-rk|\,dr\right].
\]
The following calculation uses periodic functions in both variables as
an algebraic device. A velocity torus is not being asserted to be a
kinetic process state space. CO2 below transfers the calculation to
ordinary probability laws on \(\mathbb R^2\).

Let \(0<\varepsilon<1/2\), \(\delta>0\), and define
\[
p(x,v)=1+\varepsilon\cos v,\qquad
b(x,v)=\frac{1+\cos x}{2},\qquad
k(x)=1+\delta(1-\cos2x).
\]
The coefficient is increment-independent, smooth, and lies in the
specified interval. Write \(S\) for this fixed smoother and put
\[
p_h=Sp,\quad A=S(p\cos x),\quad B=S(p\cos2x),\quad
D=S(p\cos3x),\quad C=\tfrac12(A+D).
\]
Then \(b_h=S(pb)/p_h=\tfrac12+\tfrac12A/p_h\). If
\(c_h=S(kpb)/p_h-[S(kp)/p_h]b_h\) is the posterior coefficient-label
covariance, direct expansion gives
\[
p_hc_h=-\frac\delta2\left(C-\frac{AB}{p_h}\right).
\]
With brackets denoting normalized average over \([0,2\pi]^2\), the
RV7 error is therefore
\[
\mathcal C_\varepsilon
=2\langle p_hc_hL_0b_h\rangle
=-\frac\delta2\left\langle
 \left(C-\frac{AB}{p_h}\right)L_0\left(\frac A{p_h}\right)
\right\rangle.
\tag{CO1.1}
\]

Write \(A=\operatorname{Re}(e^{ix}F(v))\) and
\(B=\operatorname{Re}(e^{2ix}G(v))\). Their exact coefficients are
\[
\begin{aligned}
p_h&=1+\varepsilon e^{-c/2}\cos v,\\
F&=e^{-c/6}+\frac\varepsilon2
 (e^{-c/3}e^{iv}+e^{-2c/3}e^{-iv}),\\
G&=e^{-c/3}+\frac\varepsilon2
 (e^{-c/4}e^{iv}+e^{-5c/6}e^{-iv}).
\end{aligned}
\]
The component of \(C-AB/p_h\) with spatial frequency one is
\(\tfrac12\operatorname{Re}(e^{ix}Q)\), where
\(Q=F-\overline F G/p_h\). Orthogonality of spatial frequencies gives
\[
\mathcal C_\varepsilon
=-\frac\delta8\operatorname{Re}
 \left\langle Q\,\overline{L_0(F/p_h)}\right\rangle_v.
\tag{CO1.2}
\]
The positive and negative first velocity harmonics of the linear term
in \(F/p_h\) have coefficients
\[
h_+=\tfrac12(e^{-c/3}-e^{-2c/3})>0,\qquad h_-=0.
\]
The positive first harmonic of the linear term in \(Q\) is
\[
q_+=\tfrac12(e^{-c/3}-e^{-5c/12})>0.
\]
For clarity, the cancellation in this last formula uses
\(e^{-2c/3}/2=e^{-c/6}e^{-c/2}/2\): the product involving the negative
harmonic of \(F\) cancels the denominator's linear contribution.
Since \(L_0e^{\pm iv}=-e^{\pm iv}\), and \(L_0\) has zero constant
Fourier coefficient, (CO1.2) yields
\[
\mathcal C_\varepsilon
=\frac{\delta\varepsilon^2}{32}
 (e^{-c/3}-e^{-5c/12})(e^{-c/3}-e^{-2c/3})
 +O(\delta\varepsilon^3)>0
\tag{CO1.3}
\]
for every sufficiently small positive \(\varepsilon\). The expansion is
rigorous: the displayed rational trigonometric functions are analytic
in \(\varepsilon\) in a fixed neighborhood of zero, with uniformly
bounded derivatives of every fixed velocity order. The order-one
operator \(L_0\) is continuous under convergence in bounded \(C^2\),
as follows by splitting its symmetric integral at \(|w|=1\).

## CO2 — Lift to a smooth real probability law

Let \(L\) tend to infinity through integers. Choose
\(0\le\chi_L\le1\) smooth, supported in
\(\Omega_L=[-\pi L,\pi L]^2\), and equal to one at points at distance
at least one from its boundary. With a fixed positive smooth Gaussian
probability density \(g\), set
\[
Z_L=\int\chi_L(x,v)(1+\varepsilon\cos v)\,dx\,dv,\qquad
p_L=(1-L^{-10})\frac{\chi_L(1+\varepsilon\cos v)}{Z_L}
       +L^{-10}g.
\]
These are smooth strictly positive probability densities, and
\(Z_L/|\Omega_L|\to1\). Keep exactly the preceding globally defined
functions \(b(x)\) and \(k(x)\). Define \(p_{L,h},b_{L,h},c_{L,h}\)
by the same convolution and posterior formulas, now on \(\mathbb R^2\).
Then
\[
2\int_{\mathbb R^2}p_{L,h}c_{L,h}L_0b_{L,h}\,dx\,dv
\longrightarrow\mathcal C_\varepsilon.
\tag{CO2.1}
\]
Here are details controlling the noncompact operator and the quotient.
The positive triangular density \(g_h\) satisfies
\(|\partial_v^j g_h|\le C_jg_h\) for \(j=1,2\), by the N13 score
bound and its convolution-factor second-derivative argument in RV7.
Thus every smoothed label with values in \([0,1]\) has uniformly
bounded first two velocity derivatives. Consequently
\[
|L_0b_{L,h}|\le C,\qquad |c_{L,h}|\le C\delta,
\qquad |2p_{L,h}c_{L,h}L_0b_{L,h}|\le C\delta p_{L,h}.
\tag{CO2.2}
\]
All constants here are independent of \(L\).

Take a boundary width \(M_L=\sqrt L\). On points of \(\Omega_L\)
at distance at least \(M_L\) from its boundary, the convolutions of
\(p_L,p_Lb,p_Lk,p_Lkb\), multiplied by \(Z_L\), converge uniformly
to the corresponding periodic convolutions, together with their first
two velocity derivatives. Indeed, the convolution tail outside radius
\(M_L-1\) tends to zero, and the derivative tails obey the same bound
by \(|\partial_v^j g_h|\le C_jg_h\). The Gaussian term, after this
rescaling, is bounded by \(C Z_LL^{-10}\to0\). The periodic denominator
is bounded below by \(1-\varepsilon\), so the same local convergence
holds for all posterior quotients and their derivatives.

To pass \(L_0b_{L,h}\), first restrict to \(|w|\le R\) for fixed
\(R\), use convergence on a slightly narrower bulk region and the
second-derivative bound, and then let \(R\to\infty\). The omitted
large-jump integral is at most \(C/R\), uniformly in \(L\).
Finally the \(p_{L,h}\)-mass outside the bulk of width \(2M_L\) tends
to zero: the original mass within distance \(3M_L\) of the boundary
is \(O(M_L/L)\), and a convolution displacement larger than \(M_L\)
has probability tending to zero. Bound (CO2.2) controls this discarded
region. The remaining bulk averages of the periodic integrand converge
to its period average. These observations prove (CO2.1).

Fix a sufficiently small \(\varepsilon>0\) in CO1, then a sufficiently
large finite \(L\). The smooth probability law \(P_0=p_L\,dx\,dv\)
and subprobability \(Q_0=bP_0\) have strictly positive RV7 covariance
error. Their actual outgoing dissipation is nevertheless exactly zero:
\[
\mathcal E(P_0,b)
=\int P_0(dx\,dv)\int k(x)
 |b(x,v+w)-b(x,v)|^2\nu_0(dw)=0.
\tag{CO2.3}
\]

These laws can be initial laws of an actual shared-kernel evolution.
For example, take a symmetric standard Cauchy process \(Z_t\) and solve
\(dX_t=V_tdt\), \(dV_t=k(X_{t-})dZ_t\). The coefficient \(k\) is
bounded, positive and globally Lipschitz. The usual direct construction
uses the compensated jumps of size at most one, whose second moment
integral is finite, and interlaces the finitely many larger jumps on
each compact time interval; boundedness prevents explosion. The jump
change of variables gives precisely \(k(x)\nu_0(dw)\), and symmetry
gives zero compensated drift. Propagate \(P_0,Q_0\) by this same
transition law. No singular prior or two different kernels is involved.

The conclusion is limited but exact: at time zero of a smooth admissible
shared evolution, the positive RV7 covariance error is not controlled by
its instantaneous outgoing dissipation. A macroscopic label estimate
must use additional information from evolution over time. This example
does not exclude such an estimate and is not a counterexample to the
backward Hölder statement.

## Independent review record

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Independent written reconstruction
by the `proof_route` worker, with inherited research context. That worker
authored RV7 but did not author CO1–CO2. No formal proof assistant or
numerical calculation was used.

CANDIDATE_VERSION: `covariance_obstruction.md`, Git blob
`6335263cc0c9a0f9b981f6e59e41aa4d9a41a6e7`, before this review record
and status-only change.

VERDICT: NO_GAP_FOUND for CO1–CO2. The reviewer independently recomputed
the six triangular Fourier coefficients, the vanishing negative
harmonic, the positive harmonic cancellation and the coefficient
\(\delta\varepsilon^2/32\). The scaled bulk convergence, positive
denominator, \(C/R\) jump tail and vanishing boundary probability
justify the real-law lift. The normalized Cauchy SDE has exactly the
claimed kernel and zero transformed drift by symmetry.

SCOPE_CHECKED_AND_NOT_CHECKED: Strictly positive instantaneous RV7
error at zero outgoing dissipation for a smooth real initial law and
one actual shared smooth-kernel evolution. No positive-time interval
inequality, time-integrated obstruction or target counterexample is
asserted or audited.
