# A frequency-uniform gap for arbitrary-amplitude single harmonics

Version HEG1, 2026-10-24. **Complete self-checked candidate; independent review pending.** This is a one-dimensional result for globally bounded single-time-harmonic profiles. Unlike PPH it permits arbitrary complex amplitude modulation; unlike PPG its high-frequency constant is uniform. The full time-dependent target and general multi-harmonic profiles remain unresolved.

Put sigma=2s in (0,2), a=(1+sigma)/sigma, b=1/sigma, and
\[
 B=(aX+V)\partial_X+bV\partial_V.
\]
All extremals use every measurable increment-even coefficient in [lambda,Lambda], relative to |w|^(-1-sigma).

## HEG1 — The quantitative statement

Let F be a globally bounded complex function, locally C^1 in X and C^2 in V, with the indicated derivatives continuous, and suppose |F|<=1. Fix omega>0. Suppose the real profile
\[
 U(q,X,V)=\operatorname{Re}\bigl(e^{i\omega q}F(X,V)\bigr)
\]
satisfies, globally and almost everywhere,
\[
 \mathcal M^-U-e\le U_q+BU\le\mathcal M^+U+e,
 \qquad e\ge0.                                      \tag{HEG1.1}
\]
Then for every compact K in phase space,
\[
 \sup_K|F|^2\le
 \frac{C_K e}{\min(\omega^2,1)}.                    \tag{HEG1.2}
\]
The constant depends only on K,sigma,lambda,Lambda. In particular, for every omega_min>0 the square-root bound on sup_K|F| is uniform over **all** omega>=omega_min, even when omega tends to infinity and all phase-space derivatives diverge.

This excludes fixed or subpower compact oscillation with defect tending to zero for every single-harmonic family whose frequencies stay bounded away from zero. It does not say that a Fourier coefficient of a general time-periodic extremal solution separately obeys (HEG1.1).

The essential-error version is legitimate. The classical transport and the extremals of each real phase projection are continuous, by a local Hessian bound near zero, dominated convergence on bounded annuli, and bounded tails. Thus (HEG1.1) extends to every phase and base point before any phase is selected.

## HEG2 — One autonomous complex realizing kernel

At each base z define the compact convex subset of the complex plane
\[
 \mathcal C_z=\{L_kF(z): k(w)=k(-w),\
                              \lambda\le k(w)\le\Lambda\}.
\]
Compactness follows from weak-star compactness of the coefficient interval against the finite measure
\[
 |\delta_w^2F(z)|\,|w|^{-1-\sigma}dw;
\]
the vector integral is continuous for this weak-star topology. Convexity is immediate. Its support function in the unit complex direction e^(i theta) is
\[
 \sup_{c\in\mathcal C_z}\operatorname{Re}(e^{-i\theta}c)
 =\mathcal M^+\operatorname{Re}(e^{-i\theta}F)(z).
\]
All directions occur among the q phases of U. Consequently (HEG1.1) and the elementary separating-hyperplane characterization of the Euclidean distance to a compact convex set give
\[
 \operatorname{dist}(BF(z)+i\omega F(z),\mathcal C_z)\le e.
                                                               \tag{HEG2.1}
\]

Here is an explicit measurable approximate selection, so no unstated measurable-selection theorem is needed. For each rational angle theta choose the bang-bang extremizer
\[
 k_\theta(z,w)=
 \begin{cases}
 \Lambda,&\operatorname{Re}(e^{-i\theta}\delta_w^2F(z))>0,\\
 \lambda,&\operatorname{Re}(e^{-i\theta}\delta_w^2F(z))\le0.
 \end{cases}
\]
These coefficients are measurable in z,w and even in w. The closed convex hull of their complex integral values equals C_z. Indeed rational angles approximate every support direction, and the integral values are uniformly bounded for each fixed z; hence this hull has the same support function as C_z. Enumerate all finite rational convex combinations of the k_theta. Their integral values are dense in C_z. For e>0 choose the first combination whose integral is within 2e of BF+i omega F. Equation (HEG2.1) guarantees that such a combination exists. The choice is measurable since each candidate integral is measurable.

Thus an autonomous measurable even kernel k(z,w) in the same ellipticity class satisfies
\[
 AF=i\omega F+R,\qquad A=-B+L_k,\qquad |R|\le2e
 \quad\hbox{globally}.                              \tag{HEG2.2}
\]
This is stronger than selecting a different scalar realizing kernel at every temporal phase. It is valid specifically because the profile has one complex harmonic.

## HEG3 — A compact contact and a small stopped energy budget

Fix 0<p<min(1,sigma) and
\[
 \Phi(X,V)=(1+(X+V)^2+V^2)^{p/2}.
\]
The same explicit Lyapunov calculation as SCG2 gives, uniformly over admissible kernels,
\[
 A\Phi\le C_0-c_0\Phi,\qquad c_0>0.                 \tag{HEG3.1}
\]
The complex carré-du-champ identity is
\[
 A|F|^2
 =2\operatorname{Re}(\overline F\,AF)+\Gamma_k(F),
 \qquad
 \Gamma_k(F)(X,V)=\int|F(X,V+w)-F(X,V)|^2
                                  k(z,w)|w|^{-1-\sigma}dw.
\]
Hence (HEG2.2) implies
\[
 A|F|^2=\Gamma_k(F)+2\operatorname{Re}(\overline F R).
                                                               \tag{HEG3.2}
\]
The term i omega F has exactly zero real contribution.

For 0<e<=1 let W=|F|^2-e Phi, and choose a global maximum z_* of W. At that maximum AW<=0, whereas
\[
 AW\ge\Gamma_k(F)-4e-eC_0+ec_0\Phi.
\]
Thus z_* belongs to a structural compact K_0, independently of omega,F and e. If nu=sup_K|F|, then
\[
 |F(z_*)|^2\ge\nu^2-e\sup_K\Phi.                   \tag{HEG3.3}
\]
When e is a fixed positive multiple of nu^2 or larger, (HEG1.2) is already immediate. Otherwise the contact amplitude is at least nu/sqrt(2).

Choose a fixed comparison rectangle D_R containing K_0 and every controlled path used in HEG4 below. Extend k by lambda outside it and replace k by lambda for |w|<=zeta. For this individual F, choose zeta so small that the complex collision error on D_R is at most e; the local velocity Hessian gives the factor zeta^(2-sigma). The resulting actual process has an additive lambda-stable OU component and a finite independent upper proposal process on |w|>zeta. Its coefficients retain both full ellipticity bounds. Before exit tau_R,
\[
 A_\zeta F=i\omega F+R_\zeta,\qquad |R_\zeta|\le3e,
 \qquad A_\zeta W\ge\Gamma_\zeta(F)-Ce.             \tag{HEG3.4}
\]
Constants and the comparison rectangle are independent of omega; only the harmless cutoff may depend on F and e.

Because W starts at its global maximum, Dynkin at t wedge tau_R gives
\[
 \mathbb E\int_0^{T\wedge\tau_R}\Gamma_\zeta(F)(Z_s)ds
 \le CeT.                                          \tag{HEG3.5}
\]
The stopped overshoot is retained. A moment exponent strictly between p and min(1,sigma) justifies the unbounded negative part -e Phi and the removal of localization. No density or uniform integrability of a return-velocity law is used.

Let
\[
 E_t=e^{-i\omega(t\wedge\tau_R)}
                 F(Z_{t\wedge\tau_R})-F(z_*).
\]
The jump martingale in this expression has expected quadratic variation equal to the left side of (HEG3.5); its finite-variation part is the rotated R_zeta. The complex martingale isometry and Doob inequality yield
\[
 \mathbb E\sup_{0\le t\le T}|E_t|^2
 \le C(eT+e^2T^2).                                \tag{HEG3.6}
\]
All factors e^(-i omega t) have modulus one, so this bound is independent of frequency.

## HEG4 — A fixed positive-probability event with two opposite crossings

There exist a fixed interval I=[-ell,ell], a time T<infinity, positive speed constants d_0,D_0, a radius R and p_E>0, depending only on the structural parameters, with the following property. From every z_* in K_0, the actual process has an event E of probability at least p_E on which:

- it stays in D_R through time T;
- in one fixed time window it crosses I strictly monotonically from left to right;
- in a later disjoint fixed window it crosses I strictly monotonically from right to left;
- on each entire crossing window its almost-everywhere speed satisfies d_0<=|X'_t|<=D_0, with the indicated sign.

Here are details ensuring that monotonicity survives the actual small jumps. First use the two-jump OU support construction to reach a fixed small neighborhood of (-2ell,-1) in a fixed bounded time. The initial set K_0 and this target are fixed compact sets, so the support probability is a structural positive number and the successful paths stay in a fixed rectangle.

From the center of that neighborhood, let the deterministic OU flow run, prescribe one positive velocity jump of size 2 near elapsed time 6ell, and then run the flow again. As ell decreases to zero, in the variable s=t/ell the position divided by ell converges uniformly on 0<=s<=12 to the polygonal path
\[
 x(s)=-2+s\quad(0\le s<6),\qquad
 x(s)=10-s\quad(6<s\le12),
\]
while the velocities converge to -1 and +1 on the two sides. Hence for a sufficiently small fixed ell, the windows
\[
 [\ell/2,5\ell],\qquad[13\ell/2,12\ell]
\]
have the stated covering and sign margins. Their corresponding deterministic spatial speeds are bounded away from zero. Choose the initial neighborhood, the flip-time window about 6ell, and the mark window about 2 small enough to preserve those strict margins.

For this second stage, require exactly the prescribed large upper proposal with its mark in the guaranteed lambda component and no other proposal above a fixed small threshold. Conditional on this complete large-proposal configuration, the smaller accepted compensated jumps remain a martingale. Its maximal second moment is bounded by C Lambda T r^(2-sigma). Decrease the fixed threshold r so that, with conditional probability at least one half, the linear OU convolution error in both X and V is smaller than every chosen margin. Since
\[
 X'_t=-(aX_t+V_t)
\]
almost everywhere, this path error also preserves the positive or negative speed lower bound throughout the two windows, despite the infinitely many small velocity jumps. The large-proposal event has fixed positive probability. Conditional restart after the first support stage proves the complete assertion.

The same construction works with a full additive baseline below zeta. The small martingale estimate uses only the upper stable bound; the prescribed large marks are always accepted. Choose zeta below the fixed thresholds after F and e have been fixed. No event constant depends on that cutoff or on omega.

On E, let t_1(x) and t_2(x), x in I, be the inverse crossing times for the two passages. They are absolutely continuous and bi-Lipschitz. Almost everywhere,
\[
 t_1'(x)\in[1/D_0,1/d_0],\qquad
 t_2'(x)\in[-1/d_0,-1/D_0].
\]
Therefore
\[
 H(x)=t_2(x)-t_1(x),\qquad
 -2/d_0\le H'(x)\le-2/D_0.                         \tag{HEG4.1}
\]
This uses the usual inverse derivative formula for a strictly monotone absolutely continuous map whose derivative is bounded away from zero.

## HEG5 — Energy converts the two crossings into a frequency-uniform contradiction

Define the fixed receiving-velocity average
\[
 g(x)=\frac12\int_{-1}^1F(x,v')\,dv'.
\]
At every base with |V|<R, the lower kernel bound and Jensen give
\[
 \Gamma_\zeta(F)(X,V)
 \ge \lambda(R+1)^{-1-\sigma}
       \int_{-1}^1|F(X,v')-F(X,V)|^2dv'
 \ge c_R|g(X)-F(X,V)|^2.                           \tag{HEG5.1}
\]
The full small-jump lower bound retained in HEG3 is important here.

Let C_1,C_2 be the two crossing time intervals, restricted to their actual passages through I, on E. Equations (HEG3.5), (HEG3.6) and (HEG5.1) imply
\[
 \mathbb E\!\left[
  \mathbf1_E\sum_{j=1}^2\int_{C_j}
       |g(X_t)-e^{i\omega t}F(z_*)|^2dt\right]
 \le Ce                                              \tag{HEG5.2}
\]
for 0<e<=1, after absorbing the fixed horizon T. This is an unconditional expectation estimate. It does not transfer a compensator to the conditional law given E.

For each successful path, change variables from time to x separately on the two monotone passages. The speed upper bound gives
\[
 \begin{aligned}
 \sum_{j=1}^2\int_{C_j}|g(X_t)-e^{i\omega t}F(z_*)|^2dt
 &\ge\frac1{D_0}\int_I
   \left(|g(x)-e^{i\omega t_1(x)}F(z_*)|^2
        +|g(x)-e^{i\omega t_2(x)}F(z_*)|^2\right)dx\\
 &\ge\frac{|F(z_*)|^2}{2D_0}
          \int_I|1-e^{i\omega H(x)}|^2dx .
 \end{aligned}                                    \tag{HEG5.3}
\]

The last integral has a path-independent lower bound. By (HEG4.1), changing variables h=H(x) costs at most the factor 2/d_0, and H(I) has length at least
\[
 L_0=2|I|/D_0>0.
\]
For any interval J of length L_0,
\[
 \int_J|1-e^{i\omega h}|^2dh
 \ge2L_0-\frac4\omega|\sin(\omega L_0/2)|
 =2L_0\left(1-\frac{|\sin u|}{u}\right),
 \qquad u=\omega L_0/2 .
\]
The elementary estimate
\[
 1-\frac{|\sin u|}{u}\ge c\min(u^2,1),\qquad u>0,
\]
follows by Taylor's estimate on (0,1] and by monotonicity of sin(u)/u on [1,pi], followed by |sin u|/u<=1/pi for u>=pi. Consequently, uniformly over every successful path,
\[
 \int_I|1-e^{i\omega H(x)}|^2dx
 \ge c\min(\omega^2,1).                             \tag{HEG5.4}
\]
The constants may depend on the fixed crossing geometry but not on omega. In particular very rapid rotation cannot make both opposite passages agree with the same spatial function g.

Combining (HEG5.2)–(HEG5.4) and P(E)>=p_E gives
\[
 e\ge c\min(\omega^2,1)|F(z_*)|^2.
\]
Use (HEG3.3), separating the already trivial case e>=c_K nu^2, to obtain (HEG1.2). For e>=1 boundedness suffices. For e=0 apply the proved statement with every positive error and pass to zero.

## Exact scope

The autonomous complex realization and the energy identity are specific to a single time harmonic. For a general periodic U, the kernel may couple its temporal Fourier modes, and a Fourier coefficient need not satisfy the same scalar extremal sandwich. No such reduction is assumed.

The geometric step uses one spatial dimension: opposite traversals cover the same interval and give bi-Lipschitz inverse time functions. In higher spatial dimension two controlled curves need not cover a common positive-volume spatial set. No extension of this argument to d>=2 is claimed.

The theorem gives a frequency-uniform obstruction to the proposed rapid single-harmonic counterexample mechanism. It does not establish the original time-dependent Holder estimate, an all-horizon coupling, or projected spacetime nonconcentration for arbitrary kernels.
