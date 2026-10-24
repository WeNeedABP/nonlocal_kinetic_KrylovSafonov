# A terminal velocity-slab barrier for the full kernel class

**Status: COMPLETE AUXILIARY CANDIDATE, author checked; independent audit requested.** Unlike the earlier fixed-slab occupation barrier, this gives a bound at every positive deterministic terminal time, uniformly over the full position-dependent kernel class. It consequently permits an arbitrary deterministic measurable moving velocity center and direction. It does not permit a center depending on the current random position, and it does not prove projected occupation or the target Holder estimate.

Write sigma=2s in (0,2). The deterministic barrier below is pointwise and needs no process existence. The probabilistic conclusions apply to the actual constant-small-jump finite-remainder processes constructed in CB7/SK2, or to any other process for which the displayed bounded-test Dynkin formula holds. No limiting rough martingale problem is asserted.

## TVB1 — A slow selfsimilar supersolution

First work in one velocity dimension with ellipticity constants `0<ell<=L`. For a bounded smooth phi write

\[
 \mathcal M^+\phi(y)
 =\frac12\int_{\mathbb R}
   \left[L(\delta_w^2\phi(y))_+
         -\ell(\delta_w^2\phi(y))_-\right]
     |w|^{-1-\sigma}\,dw,
 \qquad
 \delta_w^2\phi(y)=\phi(y+w)+\phi(y-w)-2\phi(y).
\]

There exist structural numbers `R>=1`, `0<alpha<1`, and `1<=C_0<=2` such that for every r>0,

\[
 U_r(t,y)=C_0\left(\frac{r^\sigma}{r^\sigma+t}\right)^\alpha
 \psi\left(\frac{y}{R(r^\sigma+t)^{1/\sigma}}\right),
 \qquad \psi(z)=(1+z^2)^{-1/4},
 \tag{TVB1.1}
\]

is nonnegative, smooth for t>=0, and satisfies

\[
 \partial_t U_r-\mathcal M^+U_r\ge0,
 \qquad U_r(0,y)\ge\mathbf1_{\{|y|<r\}}.
 \tag{TVB1.2}
\]

In addition,

\[
 \|U_r(t,\cdot)\|_\infty
 \le C_0\left(\frac{r^\sigma}{r^\sigma+t}\right)^\alpha.
 \tag{TVB1.3}
\]

We prove all constants can be chosen uniformly over the measurable kernels. Put beta=1/2, so `psi=(1+z²)^{-beta/2}`, and choose `z_0=1/10`. For |z|<=z_0 every second difference of psi is nonpositive. Indeed, if |w|<=2|z|, the whole segment lies in [-3z_0,3z_0], where

\[
 \psi''(z)=\beta[(1+\beta)z^2-1](1+z^2)^{-\beta/2-2}<0.
\]

If |w|>=2|z|, both |z+w| and |z-w| are at least |z|, and psi is decreasing in absolute value. For the fixed annulus `1<=|w|<=2` the second difference is bounded above by the negative constant `2[psi(1-z_0)-psi(z_0)]`. Hence

\[
 \mathcal M^+\psi(z)\le-c_\sigma\ell
 \quad (|z|\le z_0)
 \tag{TVB1.4}
\]

for a number c_sigma>0.

There is also a constant C_sigma such that globally

\[
 \int|\delta_w^2\psi(z)|\,|w|^{-1-\sigma}dw
 \le C_\sigma\psi(z),
 \qquad
 \mathcal M^+\psi(z)\le C_\sigma L\psi(z).
 \tag{TVB1.5}
\]

Here is a direct check of the first bound. For |w|<=1, the Hessian and the values of psi at distance at most one from z are bounded by a structural constant times psi(z), so the contribution is bounded by `C psi(z) integral_0^1 w^{1-sigma}dw`. For |w|>1 it suffices to bound the convolution of psi with this truncated Levy tail. When |z|<=4 this is immediate. For `A=|z|>4`, the portion `1<|w|<=A/2` is bounded by C psi(z). On the remaining portion, if `|z+w|>A/2`, the same bound follows from `psi(z+w)<=C psi(z)` and the finite tail mass. If `|z+w|<=A/2`, then `|w|>=A/2` and

\[
 \int_{|z+w|\le A/2}\psi(z+w)|w|^{-1-\sigma}dw
 \le C A^{-1-\sigma}\int_{|u|\le A/2}(1+u^2)^{-\beta/2}du
 \le C A^{-\beta-\sigma}\le C\psi(z).
\]

The term with z-w is identical. This proves TVB1.5.

The dilation drift has a strictly positive lower bound relative to psi outside the core:

\[
 -\frac z\sigma\psi'(z)
 =\frac\beta\sigma\frac{z^2}{1+z^2}\psi(z)
 \ge d_0\psi(z)
 \quad(|z|\ge z_0),
 \quad d_0=\frac\beta\sigma\frac{z_0^2}{1+z_0^2}>0.
\]

Choose R>=1 so large that `C_sigma L R^{-sigma}<=d_0/4`. Choose

\[
 0<\alpha\le\min\{1/2,d_0/4,c_\sigma\ell R^{-\sigma}/2\}.
 \tag{TVB1.6}
\]

In the core, TVB1.4 and psi<=1 give
`-alpha psi-(z/sigma)psi'-R^{-sigma}M^+psi>=c_sigma ell R^{-sigma}/2`.
Outside the core, TVB1.5 gives the lower bound `(d_0-alpha-d_0/4)psi>=d_0 psi/2`. Thus this bracket is nonnegative everywhere. Differentiation and stable scaling now yield

\[
 (\partial_t-\mathcal M^+)U_r
 =C_0r^{\sigma\alpha}(r^\sigma+t)^{-\alpha-1}
 \left[-\alpha\psi(z)-\frac z\sigma\psi'(z)
                   -R^{-\sigma}\mathcal M^+\psi(z)\right]\ge0,
 \quad z=\frac{y}{R(r^\sigma+t)^{1/\sigma}}.
\]

Finally choose `C_0=1/psi(1/R)<=1/psi(1)<2`. Then TVB1.2 and TVB1.3 follow. Notice that R is fixed structurally; it is not an additional cutoff or a hypothesis on coefficient oscillation.

## TVB2 — Projection and terminal probability bound

Let d>=1 and let the actual kinetic kernel satisfy the full target increment-even bounds globally, with normalized coefficient k(t,x,v,w) in [lambda,Lambda]. Fix a unit vector e. For any smooth bounded one-dimensional test phi, integrating the remaining d-1 increment coordinates gives

\[
 L[\phi(e\cdot v-a)]
 =\operatorname{P.V.}\int_{\mathbb R}
 [\phi(e\cdot v-a+z)-\phi(e\cdot v-a)]\,\kappa_{t,x,v,e}(z)\,dz,
\]

where kappa is even and

\[
 c_{d,\sigma}\lambda |z|^{-1-\sigma}
 \le\kappa_{t,x,v,e}(z)
 \le c_{d,\sigma}\Lambda |z|^{-1-\sigma}.
 \tag{TVB2.1}
\]

The factor is the integral of `(1+|q|²)^{-(d+sigma)/2}` over `R^{d-1}`, with factor one in d=1. Increment-evenness gives evenness after changing all perpendicular coordinates to their negatives. Using the symmetric second difference justifies Fubini at zero; the bounded Hessian and stable upper bound make it absolutely integrable.

Apply TVB1 with `ell=c_d,sigma lambda` and `L=c_d,sigma Lambda`. For a process started at an arbitrary deterministic time s and phase point (x,v), the bounded smooth test

\[
 (u,x',v')\longmapsto U_r(T-u,e\cdot v'-a),
 \qquad 0\le u\le T,
\]

has nonpositive drift. It has no x derivative, and its velocity collision term is at most M^+U_r. Dynkin's formula and nonnegativity therefore imply

\[
 \boxed{\quad
 \mathbb P_{s,x,v}(|e\cdot V_{s+T}-a|<r)
 \le C\left(\frac{r^\sigma}{r^\sigma+T}\right)^\alpha,
 \qquad T>0.
 \quad}
 \tag{TVB2.2}
\]

All constants are structural, uniformly in a, the initial phase point, arbitrary measurable time/position/base-velocity dependence, and the microscopic cutoff of an actual CB7 process. One can also retain the sharper initial-point factor from TVB1.1. The trivial bound one may always be imposed on the right side.

For a killed process the same argument stopped at `T wedge exit`, discarding the nonnegative exit value, proves TVB2.2 with the event additionally restricted to survival through T. The sign of spatial transport is immaterial. No uniform joint density estimate, receiving-set bound beyond a slab, or limit as the microscopic cutoff vanishes is used.

## TVB3 — Arbitrary deterministic moving velocity slabs

Let e(t) be a deterministic Borel unit vector and a(t) a deterministic Borel real function on `(s,s+T]`. Apply TVB2.2 separately at each terminal time with its chosen e(t),a(t). Neither function is differentiated: during that one application both are fixed terminal parameters. If `0<r^sigma<=T`, Tonelli and alpha<1 give

\[
 \begin{aligned}
 \mathbb E\int_s^{s+T}
  \mathbf1_{\{|e(t)\cdot V_t-a(t)|<r\}}dt
 &\le C\int_0^T\min\{1,(r^\sigma/u)^\alpha\}\,du\\
 &\le C r^{\sigma\alpha}T^{1-\alpha}.
 \end{aligned}
 \tag{TVB3.1}
\]

For `r^sigma>T` the trivial bound T is sufficient. In particular, for each positive deterministic terminal time the velocity law charges no affine hyperplane, and every deterministic moving hyperplane has zero time occupation. These statements remain uniform in the cutoff, even though general velocity receiving densities may concentrate on much more complicated sets.

The center is allowed to depend on time arbitrarily, but **not on the actual current position or velocity**. Substituting a random center `a(t,X_t)` into TVB2.2 would condition on a correlated state variable and is not justified. This is exactly why TVB3 does not discharge the monokinetic singular-projection or full PO obligation.

## TVB4 — Exclusion of countably many deterministic trajectories

There is a limited geometric consequence for the actual paths. Let `gamma_j:[s,s+T]->R^d`, j=1,2,..., be deterministic absolutely continuous curves. Then

\[
 \mathbb E\int_s^{s+T}
 \mathbf1_{\{X_t\in\{\gamma_1(t),\gamma_2(t),\ldots\}\}}dt=0.
 \tag{TVB4.1}
\]

To see this for one curve, X is absolutely continuous with derivative V almost everywhere. The absolutely continuous function `X-gamma_j` has derivative zero at almost every point of its zero set; this follows componentwise from the corresponding elementary fact for an absolutely continuous real function. Hence, up to a pathwise time-null set, `X_t=gamma_j(t)` implies `V_t=gamma_j'(t)`. A deterministic Borel representative of the derivative can be used outside its deterministic null set. TVB3, using any one fixed projection e and center `e dot gamma_j'(t)`, gives zero expected occupation. Countable subadditivity proves TVB4.1. The backward transport sign merely changes the derivative center to `-gamma_j'`.

This does not exclude a singular projected occupation supported on an uncountable family of paths or on a higher-dimensional null set. In particular it does not turn the monokinetic conclusion MI2 into absolute continuity. The terminal slab bound and its stated consequences are auxiliary full-class restrictions, not a solution of the target.

## TVB5 — Terminal Burgers-center bound with a one-sided derivative hypothesis

**Post-audit extension.** TVB1–TVB4 above are preserved verbatim from the independently reviewed source `4cebc4e2f9960f0110a8a9d7d3a7a65ba4abbe32`; `terminal_velocity_audit.md` initially reviews precisely that prefix. The following two claims are later additions and have their own review status.

Here d=1. Let u be C1 on an open time-space domain and suppose

\[
 u_t+u u_x=0,\qquad u_x\le L,
 \qquad L\ge0.
 \tag{TVB5.1}
\]

For the **forward** actual kinetic process with `dX=V dt`, kill upon leaving the domain where u is defined, and if desired at any additional spatial/velocity exit. Denote this lifetime by zeta. Then, for every deterministic initial point and time s,

\[
 \mathbb P_{s,x,v}\left\{
 s+T<\zeta,\ |V_{s+T}-u(s+T,X_{s+T})|<r\right\}
 \le C_0\left(\frac{r^\sigma}{r^\sigma+b_L(T)}\right)^\alpha,
 \tag{TVB5.2}
\]

where alpha,C_0 are those of TVB1 for lambda,Lambda, and

\[
 b_L(T)=
 \begin{cases}
 (1-e^{-\sigma LT})/(\sigma L),&L>0,\\
 T,&L=0.
 \end{cases}
\]

In particular, on a fixed horizon the bound is at most
`C_0 exp(sigma alpha L T)[r^sigma/(r^sigma+T)]^alpha`.
No lower bound for u_x enters this forward statement.

To prove it, let

\[
 q'=1+\sigma Lq,\qquad q(0)=r^\sigma,
 \qquad A'/A=-\alpha/q,\qquad A(0)=C_0.
\]

These have the exact solutions

\[
 q(\tau)=e^{\sigma L\tau}[r^\sigma+b_L(\tau)],\qquad
 A(\tau)=C_0\left[\frac{r^\sigma}{r^\sigma+b_L(\tau)}\right]^\alpha.
\]

Define `W(tau,y)=A(tau) psi(y/[R q(tau)^(1/sigma)])`. With
`z=y/[R q^(1/sigma)]`, direct differentiation gives

\[
 \begin{aligned}
 W_\tau-\mathcal M^+W+y u_x W_y
 =\frac A q\bigg[
 -\alpha\psi-\frac z\sigma\psi'
       -R^{-\sigma}\mathcal M^+\psi
       +q(u_x-L)z\psi'\bigg]\ge0.
 \end{aligned}
 \tag{TVB5.3}
\]

The first three terms are the nonnegative TVB1 bracket; the last is nonnegative because `u_x-L<=0` and `z psi'(z)<=0`. In particular this argument does not insert a lower bound for u_x.

Along the forward process the relative velocity `y=V-u(t,X)` has deterministic drift `-y u_x`, by the Burgers identity. Consequently the time-dependent test
`W(T-theta,V_(s+theta)-u(s+theta,X_(s+theta)))` has nonpositive drift before exit. Its initial terminal-data profile dominates the desired slab indicator. Localize in compact subsets of the u-domain to justify its C1 derivatives, apply Dynkin, and discard the nonnegative exit value. Fatou's lemma removes the compact stops and gives TVB5.2. The bound for its initial value is simply `W(T,anything)<=A(T)`.

The transport orientation matters for this extension. For the comparison process with decreasing physical time and `dX=-V dtheta`, the relative velocity instead has drift `+y u_x`. The identical estimate then requires the **lower** one-sided bound `u_x>=-L`. Equivalently, changing V to -V and reversing the time coordinate changes the Burgers field to `-u` and its spatial derivative to `-u_x`. We do not use the forward upper-bound hypothesis for this different orientation. The general random conditional velocity center in MI2 is known to satisfy neither required classical Burgers equation nor either one-sided bound.

## TVB6 — Arbitrary deterministic moving spatial tubes

Return to any d>=1. Fix a unit vector e and any deterministic Borel real function gamma(t), with no continuity or variation bound. For every `0<T<=1`, `0<r<=1`, and deterministic initial phase point at time s, the actual full-kernel process satisfies

\[
 \boxed{\quad
 \mathbb E_{s,x,v}\int_s^{s+T}
 \mathbf1_{\{|e\cdot X_t-\gamma(t)|<r\}}dt
 \le C r^\theta,
 \qquad \theta=\frac{\sigma\alpha}{32(1+\sigma)}>0.
 \quad}
 \tag{TVB6.1}
\]

The constants depend only on d,sigma,lambda,Lambda, and are independent of gamma, the cutoff, the initial point, and T<=1. The same conclusion holds for a Euclidean tube `|X_t-Gamma(t)|<r` about any deterministic Borel vector path, by one fixed projection. It also holds for stopped occupation and for backward physical-time comparison paths. This strengthens TVB4 quantitatively without differentiating the prescribed curve.

First, the actual velocity increments obey, conditionally on the history at any deterministic time t,

\[
 \mathbb P\left\{\sup_{0\le u\le h}|V_{t+u}-V_t|>\eta
          \,\middle|\,\mathcal F_t\right\}
 \le C h\eta^{-\sigma},\qquad h,\eta>0.
 \tag{TVB6.2}
\]

To verify this uniformly in the cutoff, split velocity jumps at size eta/2. The conditional probability of a larger jump is at most `C Lambda h eta^{-sigma}` by the bounded intensity. The centered smaller-jump sum has conditional quadratic variation at most `C Lambda h eta^{2-sigma}`. Evenness cancels its drift, including the finite-annulus compensators. Conditional Doob inequality at threshold eta gives the same upper bound. On the absence of a larger jump this small-jump martingale is the whole velocity increment. No independence between accepted jumps and future states is assumed.

Translate the initial time to zero for notation. Put

\[
 I_t=\mathbf1_{\{|e\cdot X_t-\gamma(t)|<r\}},
 \qquad M=\int_0^T I_tdt,
 \qquad \kappa=\sigma\alpha.
\]

If both I_t and I_(t+h) equal one, then

\[
 \left|\frac1h\int_t^{t+h}e\cdot V_u du
       -\frac{\gamma(t+h)-\gamma(t)}h\right|<\frac{2r}h.
\]

Outside the increment-error event in TVB6.2, the average velocity differs from `e dot V_t` by at most eta. Therefore, for `t>=a_0>0`, `h_0<=h<=H`, and `t+h<=T`, TVB2.2 applied at terminal time t with the deterministic center `[gamma(t+h)-gamma(t)]/h` implies

\[
 \mathbb E[I_t I_{t+h}]
 \le C a_0^{-\alpha}(r/h_0+\eta)^\kappa
       +C H\eta^{-\sigma}.
 \tag{TVB6.3}
\]

The event I_t has been discarded in this upper bound; thus no conditioning of TVB2 on a random position is hidden here. The difference quotient may be arbitrarily large or oscillatory, but the terminal slab bound is uniform in its deterministic center.

For completeness, the time-pair lower bound is pathwise. Suppose `0<H<=1` and partition [a_0,T] into N consecutive intervals of length at most H, where `N<=2/H` since T<=1. If this interval is empty, the eventual result follows directly from M<=a_0. Otherwise set `m_j=integral_(interval j) I_tdt` and `M_late=sum_j m_j`. The ordered pair integral

\[
 J=\int_{a_0}^T\int_0^H
       \mathbf1_{\{t+h\le T\}}I_t I_{t+h}\,dh\,dt
\]

contains all ordered distinct pairs from each partition interval. Its within-interval contribution is `m_j^2/2`; the diagonal has two-dimensional Lebesgue measure zero. Cauchy--Schwarz consequently gives

\[
 J\ge\frac12\sum_{j=1}^N m_j^2
       \ge\frac{H}{4}M_{\rm late}^2.
 \tag{TVB6.4}
\]

The portion h<h_0 has expectation at most h_0 T<=h_0. For the remaining h use TVB6.3 and the time integration length at most one. Combining these facts and then using Cauchy--Schwarz yields

\[
 \mathbb E M
 \le a_0+C\left[
 \frac{h_0}H+a_0^{-\alpha}(r/h_0+\eta)^\kappa
                   +H\eta^{-\sigma}\right]^{1/2}.
 \tag{TVB6.5}
\]

Take, for 0<r<1,

\[
 h_0=r^{1/2},\quad H=r^{1/4},\quad
 b=\frac1{8(1+\sigma)},\quad
 \eta=r^b,\quad a_0=r^{\sigma b/2}.
\]

Then `h_0<=H`, `r/h_0<=eta`, and the three exponents inside the brackets are respectively 1/4, `kappa b/2`, and `1/4-sigma b>=1/8`. After the square root, the smallest relevant exponent is `kappa b/4=theta`; it is also no greater than `sigma b/2`, the exponent of a_0, since alpha<=1/2 in TVB1. This proves TVB6.1. At r=1 use the trivial bound T<=1. For backward physical transport the integrated velocity has a minus sign; replace the deterministic difference quotient center by its negative, and the same argument applies.

One can equivalently bound the time-averaged concentration function:

\[
 \int_s^{s+T}\sup_{a\in\mathbb R}
       \mathbb P_{s,x,v}(|e\cdot X_t-a|<r)\,dt
 \le C r^\theta.
 \tag{TVB6.6}
\]

Indeed approximate the supremum over real centers and radius r by the supremum over rational centers and radius 2r. The latter is a countable supremum of Borel functions of t. Choose at each t the first rational center within 1/n of that supremum; this gives a deterministic Borel curve, to which TVB6.1 applies. Let n tend to infinity and absorb the factor two in the radius. For r>=1/2 the trivial bound suffices.

The result concerns a single prescribed moving tube or the corresponding concentration function. It does not bound occupation of arbitrary small-measure spacetime sets: a thin slice can have many components, and differences of two such slices can have large size even when their Lebesgue measures are small. Replacing the deterministic difference quotient in TVB6.3 by a random center chosen from the current state would again be invalid. Thus the full PO and Holder obligations remain open.
