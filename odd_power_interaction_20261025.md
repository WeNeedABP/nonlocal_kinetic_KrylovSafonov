# Odd velocity powers and a signed two-particle interaction

Written by `/root/backward_coupling`, 2026-10-25. Status: author-checked
auxiliary identity; no projected occupation estimate or target solution.
The sign observation was discussed with `/root/signed_flux`, who independently
checked the odd-concavity argument and the displayed second derivative.

Write `sigma=2s`. This note is one-dimensional. Fix
`0<beta<min(1,sigma)` and `epsilon>0`, and put

\[
 h_\epsilon(a)=a(a^2+\epsilon^2)^{(\beta-1)/2}.
\]

## OPI1 — An increment-by-increment sign, including jumps across zero

The function `h_epsilon` is smooth, odd, increasing, and concave on `(0,infinity)`:

\[
 h_\epsilon'(a)=(\epsilon^2+\beta a^2)
 (a^2+\epsilon^2)^{(\beta-3)/2}>0,
\]
\[
 h_\epsilon''(a)=(\beta-1)a(a^2+\epsilon^2)^{(\beta-5)/2}
 (3\epsilon^2+\beta a^2)<0\quad(a>0).
 \tag{OPI1.1}
\]

For every odd increasing function `h` that is concave on the positive half-line
and vanishes at zero, every `a>0`, and every `w`,

\[
 h(a+w)+h(a-w)-2h(a)\le0.
 \tag{OPI1.2}
\]

For `0<=w<a` this is ordinary concavity. For `w>=a`, oddness and the decreasing
positive increments of a concave function give

\[
 h(a+w)+h(a-w)=h(w+a)-h(w-a)\le h(2a)-h(0)\le2h(a).
\]

Evenness in `w` and oddness in `a` finish the proof. In particular, the inequality
is not restricted to jumps that preserve the sign of velocity.

Let `k(w)=k(-w)` satisfy `ell<=k<=L`, with `ell>0`, and define

\[
 \mathcal L_k h(a)=\frac12\int_{\mathbb R}
 [h(a+w)+h(a-w)-2h(a)]k(w)|w|^{-1-\sigma}\,dw.
\]

The integral for `h_epsilon` is absolutely convergent in symmetric-second-
difference form: near zero use smoothness and `sigma<2`; at infinity use
`beta<sigma`. Therefore

\[
 \mathcal L_k h_\epsilon(a)=-\operatorname{sgn}(a)q_{k,\epsilon}(a),
 \qquad q_{k,\epsilon}(a)\ge0.
 \tag{OPI1.3}
\]

The function `q` is allowed to depend on the full predictable state through `k`.
No regularity of that dependence is used.

## OPI2 — Quantitative inverse-power scale

There are positive constants `c,C`, depending only on `beta,sigma`, such that

\[
 c\ell\,|a|(|a|+\epsilon)^{\beta-\sigma-1}
 \le q_{k,\epsilon}(a)
 \le CL\,|a|(|a|+\epsilon)^{\beta-\sigma-1}.
 \tag{OPI2.1}
\]

Here both sides vanish at `a=0`. By OPI1, it is enough to prove the claim for
`k=1`. Scaling gives
`q_{1,epsilon}(a)=epsilon^(beta-sigma)q_{1,1}(a/epsilon)`.
For `0<a<=1`, differentiate the absolutely convergent symmetric integral:

\[
 q_{1,1}'(0)=\int_{\mathbb R}[h_1'(0)-h_1'(w)]|w|^{-1-\sigma}\,dw>0.
 \tag{OPI2.2}
\]

Indeed `h_1'(w)<h_1'(0)=1` for `w!=0` by OPI1.1, and the integrand is integrable
at zero because `h_1'(0)-h_1'(w)=O(w^2)`. The derivative is continuous near zero,
by the same local second-difference domination. Strict negativity of the second
difference for `a>0,w!=0`, continuity, and compactness then imply
`c a<=q_{1,1}(a)<=C a` on `[0,1]`.

For `a>=1`, scale by `a` instead. On the annulus `2<=|z|<=3`,

\[
 -\delta_z^2 h_\rho(1)\ge c>0,\qquad 0\le\rho\le1,
\]

where `h_0(z)=sgn(z)|z|^beta`. Strict concavity gives positivity and compactness
gives a uniform minimum. This proves the lower bound `c a^(beta-sigma)`.
For the upper bound, split `|z|<=1/2` and its complement. On the first part,
`|delta_z^2 h_rho(1)|<=C z^2` uniformly in `rho<=1`, since the arguments stay
away from zero. On the complement,
`|delta_z^2 h_rho(1)|<=C(1+|z|^beta)`, which is integrable against
`|z|^(-1-sigma) dz` there. This proves the upper bound and OPI2.1.

The same estimates hold for a finite lower jump cutoff, with the *same sign*.
The two-sided bound OPI2.1 requires the full kernel; with a cutoff `delta`, the
lower bound remains valid whenever `delta<=2|a|`. For `|a|>=epsilon` use
the annulus `[2|a|,3|a|]` above; for `|a|<=epsilon` use
`[2epsilon,3epsilon]`. On the latter annulus the negative second difference
divided by `|a| epsilon^(beta-1)` has a positive continuous extension at
`a=0`, by `h_1'(0)>h_1'(w)`. Compactness supplies the lower bound. No
uniform lower bound is asserted for `|a|,epsilon` both much smaller than
`delta`.

## OPI3 — Exact actual-path interaction

Let `(X,V)` and `(Y,W)` be independent actual kinetic jump processes, on a time
interval `[0,T]`, with `dX=V dt,dY=W dt`. Each velocity jump compensator is even
and lies between `lambda|w|^(-1-sigma)` and `Lambda|w|^(-1-sigma)`. Dependence on
time and the particle's own state may be arbitrary. Put `D=X-Y,A=V-W`.
The difference jump compensator, conditional on the pair state, is the sum of
the two even marginal compensators; thus its coefficient lies between
`2lambda` and `2Lambda`. Independence ensures there are no simultaneous jumps.

Let `phi_delta` be any smooth, nonnegative, even spatial probability density,
and set

\[
 \Theta_\delta(x)=\int_0^x\phi_\delta(y)\,dy,
 \qquad |\Theta_\delta|\le\tfrac12.
\]

Assume the expected suprema of `|V|^beta+|W|^beta` on the stopped interval are
finite, or first localize so that all following expectations and Dynkin formulas
are justified. For fixed `epsilon,delta`, the exact identity is

\[
 \begin{aligned}
 &\mathbb E\int_0^T\phi_\delta(D_t)
 A_t^2(A_t^2+\epsilon^2)^{(\beta-1)/2}\,dt\\
 &=\mathbb E[\Theta_\delta(D_T)h_\epsilon(A_T)]
 -\mathbb E[\Theta_\delta(D_0)h_\epsilon(A_0)]\\
 &\quad+\mathbb E\int_0^T\Theta_\delta(D_t)
 \operatorname{sgn}(A_t)q_{t,\epsilon}(A_t)\,dt.
 \end{aligned}
 \tag{OPI3.1}
\]

This follows from the generator of the smooth function
`Theta_delta(D)h_epsilon(A)`. Transport contributes the nonnegative first
integrand, and velocity jumps contribute `-Theta_delta(D)sgn(A)q`. The
compensated small-jump linear terms cancel by evenness. For fixed epsilon,
`q` is bounded, so the collision expectation itself has no singular
integrability issue. Velocity localization can be removed under the stated
moment assumptions using the upper-tail stable bound and standard stopped
Dynkin approximation; alternatively the identity can be retained at the
localized stopping time, including its exit jump.

The last term has the sign of `D A`: it is positive for separating pairs and
negative for approaching pairs. Its magnitude has the inverse-power scale
in OPI2.1. It has **not** been discarded or claimed bounded uniformly as
epsilon tends to zero.

For independent copies of the same law `mu_t`, the left-hand side is a
spatially localized pairwise velocity-dispersion moment. Formally, as
epsilon tends to zero its integrand tends to
`phi_delta(X-Y)|V-W|^(1+beta)`. This positive term would strengthen the usual
quadratic interaction at small velocity separations, but OPI3.1 alone does
not bound it: the separating-pair charge on the right remains uncontrolled.
Any passage epsilon to zero must additionally justify this signed charge.

## OPI4 — Killing and the exact scope

If both particles are killed at bounded rates `q_1,q_2<=Q`, set the interaction
to zero after the first killing and integrate against the surviving pair law.
The generator gains `-(q_1+q_2)Theta_delta(D)h_epsilon(A)`. Thus OPI3.1 gains

\[
 \mathbb E\int_0^T\mathbf1_{\mathrm{both\ alive}}
 (q_1+q_2)\Theta_\delta(D)h_\epsilon(A)\,dt
\]

on its right side. Its absolute value is at most
`Q int E[1_bothalive |V-W|^beta] dt`. Endpoint terms are bounded by half the
corresponding beta moments. Killing does not change the alignment sign of the
collision term and does not solve its epsilon-uniform control.

This note establishes a stronger signed interaction quantity, not a positivity
argument for its full right side. It uses only actual pair paths, increment
evenness and stable bounds; it does not identify forward occupation with
Lebesgue measure or infer any regularity of the conditional velocity center.
