# Terminal affine-phase slabs for the full kinetic kernel class

Version TAB1, 2026-10-24. **Complete self-checked candidate; independent review pending.** This is a full-class terminal probability estimate for every deterministic affine functional of position and velocity. It also improves the arbitrary deterministic moving spatial-tube occupation bound. No closed Markov phase, coefficient regularity, or receiving-density assumption is used. Arbitrary-set projected occupation and the target Holder estimate remain unresolved.

Dependency: the explicit one-dimensional slow selfsimilar supersolution TVB1 in terminal_velocity_barrier.md, whose TVB1–TVB4 prefix was reviewed in terminal_velocity_audit.md. The scalar supersolution is restated below. All new phase projection, degenerate clock, and norm estimates are derived here.

## TAB1 — Actual processes and the statement

Let d>=1, sigma=2s in (0,2), and 0<lambda<=Lambda. Consider an actual kinetic process on a finite time interval, with exact transport
\[
 dX_t=V_t\,dt
\]
and zero velocity drift under symmetric compensation, whose jump kernel is
\[
 k(t,X_{t-},V_{t-},w)|w|^{-d-\sigma}dw,
 \qquad k(t,x,v,w)=k(t,x,v,-w),\quad
 \lambda\le k\le\Lambda.
\]
For a concrete existence class, take the coefficient equal to lambda for |w|<delta with any delta>0, and arbitrary Borel above it. This is the full additive lambda-stable baseline plus finitely many additional proposals on bounded time intervals. Every bound below is independent of delta. The same proof applies to any other process admitting the displayed bounded-test Dynkin formula; no new rough-process existence theorem is asserted.

There are structural constants alpha>0 and C<infinity such that, from every deterministic starting time s and phase point (x,v), for every T>0 in the available horizon, every xi,eta in R^d, every real c and every r>0,
\[
 \boxed{\quad
 P_{s,x,v}\bigl(|\xi\cdot X_{s+T}+\eta\cdot V_{s+T}-c|<r\bigr)
 \le C\left[\frac{r^\sigma}
  {r^\sigma+\mathfrak q_T(\xi,\eta)}\right]^\alpha,
 \qquad
 \mathfrak q_T(\xi,\eta)=\int_0^T|\eta+u\xi|^\sigma du.
 \quad}                                                   \tag{TAB1.1}
\]
The trivial bound one may be imposed as well. The formula includes xi=eta=0, when its right side is the harmless constant C>=1. For killed processes the same bound holds with survival through the terminal time added to the event. Constants depend only on d,sigma,lambda,Lambda.

This is a slab estimate. It does not bound probabilities of arbitrary small-Lebesgue-measure sets, and is compatible with highly concentrated non-uniformly-integrable terminal densities.

## TAB2 — The scalar supersolution used

Projection of the isotropic stable comparison measure onto one unit direction gives the constant
\[
 c_{d,\sigma}=\int_{\mathbb R^{d-1}}
       (1+|y|^2)^{-(d+\sigma)/2}\,dy,
\]
with c_(1,sigma)=1. Use TVB1 with scalar ellipticity bounds lambda_1=c_(d,sigma)lambda and Lambda_1=c_(d,sigma)Lambda. It provides R>=1, 0<alpha<1, C_0>=1 and
\[
 \mathcal U_r(\tau,y)
 =C_0\left[\frac{r^\sigma}{r^\sigma+\tau}\right]^\alpha
    \psi\left(\frac{y}{R(r^\sigma+\tau)^{1/\sigma}}\right),
 \qquad \psi(z)=(1+z^2)^{-1/4},
\]
satisfying
\[
 \partial_\tau\mathcal U_r-\mathcal M^+_{\lambda_1,\Lambda_1}\mathcal U_r\ge0,
 \qquad \mathcal U_r(0,y)\ge\mathbf1_{|y|<r},
 \qquad 0\le\mathcal U_r(\tau,y)
       \le C_0[r^\sigma/(r^\sigma+\tau)]^\alpha.          \tag{TAB2.1}
\]
All these tests are bounded and smooth for r>0, including at tau=0. The construction of TVB1 permits decreasing alpha, which will be useful for the occupation corollary.

## TAB3 — A deterministic time-dependent projection with no phase-closure assumption

Fix the terminal horizon T and the terminal covectors xi,eta. In elapsed time 0<=u<=T define
\[
 \ell(u)=\eta+(T-u)\xi,
 \qquad Y_u=\xi\cdot X_{s+u}+\ell(u)\cdot V_{s+u}.
\]
The deterministic transport drift cancels exactly:
\[
 \xi\cdot V_{s+u}+\ell'(u)\cdot V_{s+u}=0.
\]
At a velocity jump w, Y changes by ell(u) dot w. If ell(u)!=0, integrating the transverse increment coordinates gives a scalar kernel kappa_u(z) with
\[
 c_{d,\sigma}\lambda |\ell(u)|^\sigma |z|^{-1-\sigma}
 \le\kappa_u(z)
 \le c_{d,\sigma}\Lambda |\ell(u)|^\sigma |z|^{-1-\sigma}.
                                                               \tag{TAB3.1}
\]
It is even in z: simultaneous replacement of the scalar and transverse increment coordinates by their negatives uses exactly k(w)=k(-w). The factor |ell(u)|^sigma follows from the linear change z=ell(u) dot w. Centered second differences justify Fubini at zero for bounded C^2 tests. Consequently, at every original phase-space state,
\[
 L[\phi(\xi\cdot x+\ell(u)\cdot v)]
 \le |\ell(u)|^\sigma\mathcal M^+_{\lambda_1,\Lambda_1}\phi
                  (\xi\cdot x+\ell(u)\cdot v).          \tag{TAB3.2}
\]
At a time when the vector ell(u)=0, the test has no velocity increment at all, and its collision term is zero. Thus (TAB3.2) still holds with both sides zero. A vector affine function eta+(T-u)xi can vanish at at most one interior time unless xi=eta=0; neither case causes a singular change of variables in the inequality.

The projected kernel may depend on the entire original state and past. Nothing asserts that Y is a closed Markov process. The inequality (TAB3.2) is a pointwise generator inequality for a test of the actual process, which is all the proof requires.

## TAB4 — The exact remaining clock and terminal Dynkin argument

Set
\[
 Q(u)=\int_u^T|\ell(z)|^\sigma dz,
 \qquad Q'(u)=-|\ell(u)|^\sigma.
\]
This is C^1, nonnegative, and vanishes at T. It remains legitimate when its derivative is zero at an isolated time or identically zero. Use the bounded test
\[
 F(u,x,v)=\mathcal U_r\bigl(Q(u),\xi\cdot x+\ell(u)\cdot v-c\bigr).
\]
The derivative of ell(u) cancels the kinetic transport, so (TAB2.1) and (TAB3.2) give
\[
 (\partial_u+v\cdot\nabla_x+L)F
 \le |\ell(u)|^\sigma
           [-\partial_\tau\mathcal U_r
                         +\mathcal M^+_{\lambda_1,\Lambda_1}\mathcal U_r]
 \le0.                                                    \tag{TAB4.1}
\]
At ell(u)=0 this calculation is simply the zero collision and zero clock-derivative identity; no division by |ell(u)| is performed there.

Dynkin's formula and nonnegativity give
\[
 \begin{aligned}
 P(|\xi\cdot X_{s+T}+\eta\cdot V_{s+T}-c|<r)
 &\le E F(T,X_{s+T},V_{s+T})\le F(0,x,v)\\
 &\le C_0\left[\frac{r^\sigma}{r^\sigma+Q(0)}\right]^\alpha.
 \end{aligned}
\]
Here Q(0)=q_T(xi,eta) by the substitution z=T-u. This proves (TAB1.1). One may retain the additional psi factor at the initial affine value xi dot x+(eta+Txi) dot v-c if desired.

For full rigor, first stop in compact phase-space sets. The potentially unbounded separate transport terms cancel in (TAB4.1) before any expectation is taken. The test is bounded, its combined generator has the indicated sign, and actual cadlag paths and their time integrals are bounded on each finite sample horizon. Localization can therefore be removed by bounded convergence or the nonnegative stopped-supermartingale argument; an expected first velocity moment is not needed. For a killed process stop also at the killing time and discard the nonnegative exit value. This gives the asserted survival version.

## TAB5 — Clock norm, pure spatial slabs and affine velocity graphs

The clock is quantitatively equivalent to the kinetic covector norm:
\[
 c_\sigma T\bigl(|\eta|^\sigma+T^\sigma|\xi|^\sigma\bigr)
 \le\mathfrak q_T(\xi,\eta)
 \le C_\sigma T\bigl(|\eta|^\sigma+T^\sigma|\xi|^\sigma\bigr),
                                                               \tag{TAB5.1}
\]
where one may take
\[
 c_\sigma=[2^\sigma(\sigma+1)(2^\sigma+1)]^{-1},
 \qquad C_\sigma=\max\{1,2^{\sigma-1}\}.
\]
The upper bound is the elementary power triangle inequality. If |eta|>=2T|xi|, the integrand is at least (|eta|/2)^sigma throughout, and the displayed lower constant is smaller than needed. Otherwise project eta+u xi onto xi/|xi|. Among all scalar intercepts, the minimum of the integral of |a+u|^sigma over [0,T] occurs at a=-T/2 and equals T^(1+sigma)/[2^sigma(sigma+1)]. Since |eta|^sigma+T^sigma|xi|^sigma<=(2^sigma+1)T^sigma|xi|^sigma, the chosen constant follows. The case xi=0 is direct. This argument is valid for all sigma>0 and all d.

In particular, for every unit vector e,
\[
 P(|e\cdot X_{s+T}-c|<r)
 \le C\left[\frac{r^\sigma}
     {r^\sigma+T^{1+\sigma}/(1+\sigma)}\right]^\alpha.   \tag{TAB5.2}
\]
This is a terminal spatial slab estimate for the entire kernel class, not just a single-focus subclass.

There is also a useful random-center-looking corollary that is actually covered by deterministic affine covectors. For every deterministic matrix A and vector b, and every unit e,
\[
 P\bigl(|e\cdot(V_{s+T}-A X_{s+T}-b)|<r\bigr)
 \le C\left[\frac{r^\sigma}{r^\sigma+c_\sigma T}\right]^\alpha.
                                                               \tag{TAB5.3}
\]
Take eta=e, xi=-A^T e, and c=e dot b; the clock lower bound is at least c_sigma T. The constants are independent of A and b. Thus affine position-dependent velocity centers are allowed without a Burgers equation or a slope bound. This does not extend to an arbitrary nonlinear measurable center u(t,X_t).

## TAB6 — Stronger deterministic moving-tube occupation

Decrease the structural exponent alpha, if necessary, so that
\[
 \alpha(1+\sigma)<1.
\]
Fix any deterministic Borel unit direction e(t) and any deterministic Borel real center gamma(t). Apply (TAB5.2) at each terminal time with its chosen direction and center, without differentiating either function. For every finite T in the horizon,
\[
 \boxed{\quad
 E\int_s^{s+T}\mathbf1_{|e(t)\cdot X_t-\gamma(t)|<r}\,dt
 \le C\min\{T,\ r^{\sigma\alpha}
                         T^{1-\alpha(1+\sigma)}\}.
 \quad}                                                   \tag{TAB6.1}
\]
Indeed split the elapsed-time integral at r^(sigma/(1+sigma)) and integrate the power t^(-alpha(1+sigma)). If that splitting time exceeds T, the trivial bound T gives the same displayed minimum after adjusting C. All constants are structural. For T<=1 this yields C r^(sigma alpha), improving the weaker time-pair power in TVB6.

The same result holds for |X_t-Gamma(t)|<r about any deterministic Borel vector curve, by using one fixed projection. Stopped occupation is smaller and obeys the same bound. Applied separately at every terminal time, (TAB5.3) likewise allows arbitrary deterministic Borel A(t),b(t) in an affine velocity-graph tube; no time derivative of A or b enters.

Every fixed deterministic affine phase hyperplane has zero terminal mass at positive time, and every such deterministic moving family has zero expected time occupation whenever its velocity coefficient remains nonzero or its spatial coefficient is a unit direction as above. These conclusions are compatible with concentration on more complicated sets.

## Exact limitation

The argument obtains terminal slab nonconcentration from a scalar extremal barrier and a deterministic affine test. It neither closes the projected phase as a Markov process nor controls arbitrary spatial receiving sets. Fourier-decaying or Frostman measures can still be singular. In particular no uniform integrability, full projected occupation modulus, or original Holder theorem is inferred from (TAB1.1).
