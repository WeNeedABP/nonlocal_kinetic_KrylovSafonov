# A frequency-uniform gap at every fixed finite temporal degree

Version FHG1, 2026-10-24. **Complete self-checked candidate; independent review pending.** This extends the high-frequency conclusion of HEG from one harmonic to any fixed finite number of temporal harmonics. The realizing kernel may depend arbitrarily on temporal phase. The constants depend on the number of harmonics. No bound independent of that number, and no full-target conclusion, is claimed.

Put sigma=2s in (0,2), a=(1+sigma)/sigma, b=1/sigma, and
\[
 B=(aX+V)\partial_X+bV\partial_V
\]
in one spatial and one velocity dimension. Extremals range over all measurable increment-even coefficients between lambda and Lambda, against |w|^(-1-sigma).

## FHG1 — Statement

Fix an integer N>=1. Let
\[
 U(q,X,V)=F_0(X,V)+\sum_{j=1}^N\bigl(F_{j,c}(X,V)\cos(j\omega q)
                         +F_{j,s}(X,V)\sin(j\omega q)\bigr),
 \qquad \omega>0,
\]
be real and globally bounded by one in absolute value. Assume the coefficient functions are locally C^1 in X and C^2 in V, with the indicated derivatives continuous. Suppose globally, almost everywhere,
\[
 \mathcal M^-U-e\le U_q+BU\le\mathcal M^+U+e,
 \qquad e\ge0.                                             \tag{FHG1.1}
\]
Then for each compact K in phase space,
\[
 \bigl(\operatorname{osc}_{q\in\mathbb R,\ z\in K}U\bigr)^2
 \le \frac{C_{K,N}e}{\min(\omega^{4N},1)}.                  \tag{FHG1.2}
\]
In particular the square-root defect bound is uniform over every omega>=omega_min>0, even when omega tends to infinity. There are no uniform spatial derivative, support-radius, or temporal derivative assumptions. The temporal degree N is fixed.

Local regularity, boundedness, and dominated convergence make the extremals continuous in q,X,V. Thus the essential-error sandwich extends to every phase and base point before contacts or phase evaluations are used.

## FHG2 — A phase-dependent real realization and two contact energy budgets

For each (q,z), select the upper and lower bang-bang kernels according to the sign of delta_w^2 U. A convex combination realizes the projection of U_q+BU onto the interval [M^-U,M^+U]. For completeness, if that interval has positive length, take the convex weight equal to the clipped ratio
\[
 \frac{U_q+BU-\mathcal M^-U}{\mathcal M^+U-\mathcal M^-U};
\]
if its length is zero, take either extremizer. This is a measurable, even admissible coefficient k(q,z,w). For the extended generator
\[
 \mathcal A=-\partial_q-B+L_k
\]
it satisfies |A U|<=e. No autonomous realization is used.

Choose 0<p<min(1,sigma) and
\[
 \Phi(X,V)=(1+(X+V)^2+V^2)^{p/2}.
\]
Uniformly over the full coefficient class,
\[
 \mathcal A\Phi\le C_0-c_0\Phi.                            \tag{FHG2.1}
\]
This is the explicit OU Lyapunov function used in SCG and HEG. For 0<e<=1, let (q_+,z_+) and (q_-,z_-) maximize U-ePhi and -U-ePhi respectively on the compact phase circle and all phase space. At either contact the generator is nonpositive, while its lower bound is ec_0Phi-Ce. Hence both z_+,z_- belong to a fixed structural compact K_0, independent of N,omega and U. Write
\[
 c_+=U(q_+,z_+),\qquad c_-=U(q_-,z_-).
\]
If nu=osc_(q,z in K)U, global maximality gives
\[
 c_+-c_-\ge\nu-2e\sup_K\Phi.                              \tag{FHG2.2}
\]

Fix a comparison rectangle containing K_0 and all the controlled paths constructed in FHG3. Extend k by lambda outside it and replace k by lambda for |w|<=zeta. For this individual smooth periodic profile, zeta can be chosen so small that the collision replacement error on the whole phase circle and comparison rectangle is at most e. The local velocity Hessian estimate supplies the factor zeta^(2-sigma). The resulting actual process consists of the additive full lambda-stable OU process plus finitely many upper residual proposals on bounded time intervals. Its phase is q_t=q_start-t modulo the period. It retains the full small-jump lower bound. Before exit tau_R,
\[
 |\mathcal A_\zeta U|\le2e.                               \tag{FHG2.3}
\]
All comparison rectangles, time horizons, and event constants below are fixed before choosing zeta; only this harmless cutoff may depend on the individual profile.

Here is the energy estimate at each one-sided contact, including the detail that distinguishes it from a norm-square contact. Start the plus process at (q_+,z_+) and set, with stopping at tau_R,
\[
 Y_t=c_+-U(q_{t\wedge\tau_R},Z_{t\wedge\tau_R}).
\]
Global maximality of U-ePhi gives
\[
 Y_t\ge-e\Phi(Z_{t\wedge\tau_R}),\qquad |Y_t|\le2.
\]
Dynkin and (FHG2.3) imply |E Y_t|<=2et. The stopped Lyapunov bound gives
\[
 E\Phi(Z_{t\wedge\tau_R})\le\Phi(z_+)+C_0t.
\]
Consequently
\[
 E|Y_t|^2\le2E|Y_t|
 =2E Y_t+4E(Y_t)_-\le C_T e\quad(0\le t\le T).            \tag{FHG2.4}
\]
The bound retains the exit overshoot; it does not assume bounded velocity after exit. A moment exponent between p and min(1,sigma) justifies localization of Phi and its removal.

The jump identity for (c_+-U)^2 is
\[
 \mathcal A_\zeta(c_+-U)^2
 =\Gamma_\zeta(U)-2(c_+-U)\mathcal A_\zeta U,
\]
where
\[
 \Gamma_\zeta(U)(q,X,V)
 =\int|U(q,X,V+w)-U(q,X,V)|^2
                         k_\zeta(q,X,V,w)|w|^{-1-\sigma}dw.
\]
Combining this identity with (FHG2.4), boundedness, and (FHG2.3) yields
\[
 E\int_0^{T\wedge\tau_R}\Gamma_\zeta(U)(q_t,Z_t)dt\le C_Te.
                                                               \tag{FHG2.5}
\]
Doob's inequality for the martingale part of U then gives
\[
 E\sup_{0\le t\le T}|U(q_{t\wedge\tau_R},Z_{t\wedge\tau_R})-c_+|^2
 \le C_Te.                                                   \tag{FHG2.6}
\]
The same proof applied to -U at its contact gives (FHG2.5) and (FHG2.6) for an independent minus process, with c_- in place of c_+. These constants do not involve U_q or omega.

## FHG3 — Many crossings with separated inverse speeds

Let n=2N+1. There are a fixed interval I=[-ell,ell], a finite time T_N, a comparison rectangle D_R, positive constants d_N,D_N,m_N,M_N,p_N, and the following controlled events, uniform over all admissible time-dependent coefficients and all sufficiently small zeta.

From every contact base in K_0, the plus process has an event E_+ with probability at least p_N on which it stays in D_R through T_N and makes n designated left-to-right monotone passages across I. Their inverse times t_j(x), x in I, are absolutely continuous and satisfy
\[
 d_N\le X'_t\le D_N
\]
on the designated passages, and, for every distinct j,l,
\[
 m_N\le |t_j'(x)-t_l'(x)|\le M_N\quad\text{a.e. on }I,    \tag{FHG3.1}
\]
with the sign of each difference fixed throughout I. The minus process independently has an event E_- of probability at least p_N, staying in D_R through T_N, with one monotone passage across I at speeds between d_N and D_N. Its inverse time is denoted s(x).

Here is a deterministic control construction verifying (FHG3.1). Choose n distinct positive speeds u_j in [1,2]. Choose small disjoint closed intervals around their reciprocals, with pairwise distance at least m_N>0. Start each designated traversal near (-2ell,-u_j), use the deterministic OU drift through a slightly larger interval than I, and select ell small enough that its spatial speed differs from u_j by less than an arbitrarily prescribed small tolerance. Indeed over each O(ell) traversal, V changes by O(ell), and aX=O(ell). Between designated traversals, prescribe a velocity flip to a fixed positive value, flow back from the right of I to the left, and prescribe the next negative velocity. These intervening right-to-left passages are not used. There are finitely many prescribed jumps and the entire trajectory remains in a fixed compact set. The traversal windows can be selected with strict endpoint-covering, speed, and inverse-speed-separation margins. A preliminary two-jump support stage takes every initial base in K_0 into a fixed sufficiently small neighborhood of the reference starting point with structural positive probability.

Prescribe the finitely many large proposal times and marks in small windows around this reference schedule, require their marks to lie in the guaranteed lambda component, and exclude other proposals above one fixed small threshold. This schedule has positive probability depending only on N and structural parameters. Conditional on the entire independent large-proposal configuration, the smaller accepted even jumps remain a martingale; their maximal quadratic variation is bounded by C Lambda T_N r^(2-sigma). Choose the fixed threshold r small enough that, with conditional probability at least one half, the linear OU convolution error in X and V is smaller than every selected margin. Then X'=-(aX+V) a.e. has the required sign and speed, including when V has infinitely many small jumps. The inverse time derivative intervals remain disjoint, proving (FHG3.1). The same construction with a single designated passage gives E_-.

This is the conditional small-martingale support argument of EP1/HEG, with finitely many extra prescribed jumps. It does not condition a hitting compensator on the successful event. The full baseline below zeta does not change the quadratic-variation estimate. The events and constants have no frequency dependence.

## FHG4 — A positive-measure set of well-separated temporal samples

Fix any successful plus path. For each pair j<l put H_jl(x)=t_j(x)-t_l(x). By (FHG3.1) it is monotone, its derivative in absolute value lies between m_N and M_N, and its image interval has length at most M_N|I|. For 0<delta<pi, define the bad set
\[
 B_{jl}=\{x\in I:\operatorname{dist}(\omega H_{jl}(x),2\pi\mathbb Z)<\delta\}.
\]
The change of variables h=H_jl(x) and counting intervals of length 2delta/omega give
\[
 |B_{jl}|\le\frac1{m_N}
       \left(\frac{\delta M_N|I|}{\pi}+\frac{4\delta}{\omega}\right).
                                                               \tag{FHG4.1}
\]
Choose a fixed sufficiently small c_N>0 and put
\[
 \delta=c_N\min(1,\omega).
\]
The union bound over fewer than n^2/2 pairs then gives
\[
 G=I\setminus\bigcup_{j<l}B_{jl},\qquad |G|\ge|I|/2.      \tag{FHG4.2}
\]
This set may depend on the actual plus path. Its measure bound holds for every successful path, and is sufficient below; no independence between G and the minus path is asserted or needed.

At each x in G the n phase points
\[
 z_j(x)=\exp\bigl(i\omega(q_+-t_j(x))\bigr)
\]
have pairwise chordal distance at least 2delta/pi. Define the receiving-velocity average
\[
 g(q,x)=\frac12\int_{-1}^1U(q,x,v')dv'.
\]
For each fixed x, this is a real trigonometric polynomial of degree at most N in theta=omega q. Lagrange interpolation of z^N(g(theta,x)-c_+), an ordinary polynomial of degree at most 2N, yields for every q
\[
 |g(q,x)-c_+|^2
 \le C_N\delta^{-4N}\sum_{j=1}^n
        |g(q_+-t_j(x),x)-c_+|^2,\qquad x\in G.           \tag{FHG4.3}
\]
Indeed each Lagrange numerator factor has modulus at most two and each denominator factor has modulus at least 2delta/pi. Cauchy--Schwarz completes the stated square bound. The interpolation constant is uniform over all sample locations satisfying the separation; no temporal derivative estimate is invoked.

## FHG5 — Comparing the upper and lower traversals

On bounded-velocity portions of either controlled event, full lower ellipticity and Jensen give
\[
 \Gamma_\zeta(U)(q,X,V)\ge c_R|U(q,X,V)-g(q,X)|^2.
\]
Using (FHG2.5), (FHG2.6), and changing time to x along each designated crossing,
\[
 E\left[\mathbf1_{E_+}\sum_{j=1}^n\int_I
      |g(q_+-t_j(x),x)-c_+|^2dx\right]\le C_N e,          \tag{FHG5.1}
\]
\[
 E\left[\mathbf1_{E_-}\int_I
      |g(q_--s(x),x)-c_-|^2dx\right]\le C_N e.            \tag{FHG5.2}
\]
These are unconditional estimates restricted to successful events, not estimates under an altered conditional jump law.

Construct the plus and minus processes independently. On E_+ intersect E_-, apply (FHG4.3) at q=q_--s(x). For every x in G,
\[
 |c_+-c_-|^2
 \le 2C_N\delta^{-4N}\sum_{j=1}^n
       |g(q_+-t_j(x),x)-c_+|^2
      +2|g(q_--s(x),x)-c_-|^2.
\]
Integrate over G, use |G|>=|I|/2, and then take expectations. On the right enlarge G to I, drop one successful-event indicator, and use (FHG5.1)--(FHG5.2). On the left P(E_+ intersect E_-)>=p_N^2. It follows that
\[
 |c_+-c_-|^2\le C_N\delta^{-4N}e.                         \tag{FHG5.3}
\]
Finally (FHG2.2), boundedness, and e<=1 imply
\[
 \nu^2\le C_{K,N}\delta^{-4N}e
 \le C_{K,N}\frac{e}{\min(\omega^{4N},1)}.
\]
For e>=1 the conclusion follows from boundedness; for e=0 apply the positive-error argument with every e'>0. This proves (FHG1.2).

## Exact scope and remaining issue

The kernels here may depend on q and need not realize the Fourier coefficient equations separately. Thus the local two-harmonic obstruction MHR does not obstruct this proof: interpolation is applied to actual profile values after the scalar energy estimates, not to collision vectors.

The constants deteriorate with N through the number of controlled jumps, the inverse-speed separation, and the interpolation factor. No estimate uniform as N tends to infinity has been derived. Therefore genuinely unbounded temporal complexity remains outside this theorem. The proof also uses one spatial dimension, where many controlled passages traverse the same interval of positive spatial measure. It does not establish the original arbitrary time-dependent Holder estimate or a counterexample.
