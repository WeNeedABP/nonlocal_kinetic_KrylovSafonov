# AEL35 — Exponential kernel inequalities on the actual augmented height law

20 November 2026. Author: /root/duality_alternative.
**A source-calculus consequence of HSP35; independent audit requested.**
The unrestricted target remains open.

Exact inputs:

* HSP35 v2, `fe42198eb3ab21c7ab8715666a791b6ec58385e8`;
* HAT35, `e09c0f8d5240cef68dfb1918f84a290a5059cf9f`;
* SXF35 v2, `f497665753936711a9668db0f2a35b945e270f72`, independently audited in `cc32942f52964ffed8e584ab6277708c1c0235c6`;
* HGR35, `809ad71fadd6f63fecc7e025d53e942746e2c86e`, for the separately declared native height-separation premise.

The extension below does not require identifying the limiting height with a
classical original field. It tolerates the vertical diffusion, vertical jumps
and singular activity retained by HSP. It does not change the physical row or
provide the still-missing kinetic observation clock.

## A1. Actual-law assumptions and bounded height coordinates

Use HSP's realized state \((A_t,r_t)\), \(A_t=(X_t,V_t)\), with finite
\(H_t=r_t/(1-r_t)\) at every interior time. For \(R\ge1\), write

\[
H_R=f_R(r)=\frac{Rr}{R-(R-1)r}=\frac{RH}{R+H}.
\]

For every admissible ordinary control \(u\),

\[
\mathcal A_u H_R\le A,\qquad A\ge0.                 \tag{A1}
\]

The physical part of \(\mathcal A_u\) is \(v\cdot\nabla_x+L_{k_u}\),
where \(\lambda\le k_u(w)=k_u(-w)\le\Lambda\) and all stable marks are
retained. Joint jumps can attach an arbitrary admissible nonnegative
receiving height to a physical mark. Additional pure vertical jumps and
continuous vertical diffusion are allowed.

For every admissible singular control,

\[
\mathcal B_u(\hbox{physical test})=0,\qquad
\mathcal B_u H_R\le0.                              \tag{A2}
\]

These are the actual closed control constraints in HSP. Its singular random
measure need not be supported on the current particle state. The assertions
below use A2 at the state on which that measure acts, so no such locality
claim is inserted.

Fix \(\theta>0\), independent of time and observation width, and set
\(g_R=\exp(-\theta H_R)\). The ordinary and singular convex chain rules give

\[
\mathcal A_u g_R\ge-\theta A g_R,\qquad
\mathcal B_u g_R\ge0.                              \tag{A3}
\]

For jumps, the elementary inequality
\(e^s-1-s\ge(e^{s/2}-1)^2\) also shows that the nonnegative remainder in
the first inequality pays the full jump square of \(\sqrt{g_R}\).
Consequently the expected total positive exponential birth and singular
exponential birth on a finite strip are bounded by \(1+\theta AT\), up
to the actual entrance mass. This is obtained from the bounded-coordinate
martingale equation, not from a postulated field equation.

## A2. Exact positive-kernel lower bound

Let \(K(t,a)>0\) be a bounded smooth phase test on a compact time strip.
It may depend on a frozen output variable. Initially assume its material
derivative is bounded and that it belongs to the paid test class. Transported
observation kernels

\[
K(t,a)=p_{\Sigma(t)}\bigl(y-(x-tv,v)\bigr)
\]

are convenient: their material derivative contains only the displayed
covariance derivative, not an uncontrolled first velocity moment. General
kernels require their actual material derivative and cutoff payment.

Define

\[
\mathcal F_a(\ell)=
\begin{cases}
\ell,&\ell\ge-a,\\
e^{\ell+a}-1-a,&\ell<-a.
\end{cases}                                       \tag{A4}
\]

For every physical mark \(w\), every actual receiving height \(H_R'\ge0\),
and \(a=\theta H_R\), minimization over
\(s=\theta(H_R'-H_R)\ge-a\) gives

\[
\frac{K'}K e^{-s}-1+s
 \ge \mathcal F_a\!\left(\log\frac{K'}K\right).       \tag{A5}
\]

The full joint generator product formula, with the physical linear
compensation retained, therefore gives

\[
\begin{split}
(\partial_t+\mathcal A_u)(g_RK)
 \ge {}&-\theta A g_RK+g_R(\partial_t+v\cdot\nabla_x)K\\
 &+g_RK\,\operatorname{PV}\int
 \mathcal F_{\theta H_R}
 \!\left(\log\frac{K(t,x,v+w)}{K(t,x,v)}\right)
 k_u(w)\nu(dw).
\end{split}                                       \tag{A6}
\]

The integral is paired using the SAME even physical source row. Before
pairing its integrand includes
\(-\chi(w)w\cdot\nabla_v\log K\); that linear term has zero symmetric
integral. Pure vertical jumps correspond to \(K'/K=1\) and have a
nonnegative remainder. Continuous vertical diffusion also has a nonnegative
exponential remainder. Neither contribution is removed before checking its
sign.

For singular controls, physical coordinates do not move. Thus

\[
\mathcal B_u(g_RK)=K\,\mathcal B_u g_R\ge0.           \tag{A7}
\]

This remains true when the singular activity is not path-local.

Equation A6 is valid at every stable order \(0<\sigma<2\) whenever its
paired integral is finite. For positive bounded smooth super-Gaussian
kernels, finiteness follows as in SXF: the small-mark paired remainder
is quadratic, while \(\mathcal F_a\ge-1-a\) controls the full negative
tail. No separate, possibly divergent \(L\log K\) is introduced.

## A3. Passage to the finite unbounded height

Apply A6 first to the actual bounded coordinates \(H_R\). Their test
equations are part of HSP's core extension. Physical cutoffs can be
removed using the transported cutoffs and finite activity in HAT.
For a fixed positive observation floor, kernel derivatives are bounded;
after integration in the output, their required polynomial noise moments
are finite.

The functions \(e^{-\theta H_R}\) converge uniformly for \(H\in[0,\infty)\)
to \(e^{-\theta H}\). For example, first restrict to \(H\le M\), and on
the complement use \(H_R\ge RM/(R+M)\), then send \(R\) and \(M\) to infinity
in that order.

The negative terms in the SXF lower bounds are uniformly integrable in
this passage: exponential weight bounds every fixed power of
\(1+\theta H_R\), and the observation has finite polynomial noise
moments. Nonnegative source and score terms pass by Fatou. Equations
A3 and A7 also bound the total positive exponential activity, so any
activity concentration in the limit remains favorable.

Therefore A6 holds in the actual expected weak physical-time sense with

\[
g=e^{-\theta H},\qquad a=\theta H,                 \tag{A8}
\]

and with a nonnegative retained singular source. The conclusion uses the
actual joint law and its full mark marginal. It is not a formal substitution
of a limiting nonsmooth height into a classical PDE.

## A4. The actual super-Gaussian coercivity consequence

For \(1<\sigma<2\), a velocity observer

\[
K_e(y-v)=Z_p^{-1}e^{-d}
 \exp\!\left[-(1+|(y-v)/e|^2)^{p/2}\right],\quad p\ge2,
\]

has the literal SXF estimate on this law:

\[
\begin{split}
(\partial_t+\mathcal A)(gK_e)\ge {}&
-\theta A gK_e+g(\partial_t+v\cdot\nabla_x)K_e\\
&+e^{-\sigma}gK_e
 \left[c(1+\theta H)^{1-\sigma}|\nabla\Phi((y-v)/e)|^\sigma
       -C(1+\theta H)^{1-\sigma/p}\right].
\end{split}                                       \tag{A9}
\]

Here \(e^{-\sigma}\) means the negative power of the observation width.
All original physical marks remain. For a full phase ellipsoid the exact
SXF transverse term and the actual material/covariance derivative remain
present; A9 does not assert that a velocity observer alone is hypoelliptic.

For any frozen output loss \(0\le T\le1\), let
\(dW=gKT\,d\mu\,dy\), \(E=\int dW\), and let the underlying particle mass
be at most \(M\). The same elementary exponential-tail argument as in SXF
gives

\[
\int(1+\theta H)^r\,dW
 \le C_r E[1+\log(M/E)]^r.                           \tag{A10}
\]

This argument is valid for the random HSP height itself. It does not require
a deterministic representation \(H=H(t,a)\). At
\(p=\sigma/(\sigma-1)\), the explicit negative full-tail/transverse terms
therefore cost at most

\[
C e^{-\sigma}E[1+\log(CM/E)]^{2-\sigma}.              \tag{A11}
\]

The positive coefficient in A9 is still
\((1+\theta H)^{1-\sigma}\). It is not replaced by a constant.

## A5. Two weighted colors and the favorable singular contribution

Take two HSP laws, with immutable labels \(i=0,1\), and their actual
weighted phase measures
\(\gamma_i(t,da)=\pi_i E[e^{-\theta H_t^i};A_t^i\in da]\).
After one common positive observation, let their densities be \(P_i\).
For the Brier overlap

\[
\mathcal E(P_0,P_1)=\int\frac{P_0P_1}{P_0+P_1}\,dy,
\]

the two first variations are nonnegative and bounded:
\(T_0=(P_1/(P_0+P_1))^2\) and
\(T_1=(P_0/(P_0+P_1))^2\).
On every fixed positive observation band, A6 can therefore be integrated
against these genuine frozen losses in the ordinary-time chain rule.
A7 contributes a nonnegative measure. At an atom of positive singular
input, coordinatewise monotonicity of the Brier functional gives the same
sign without replacing a finite jump by its derivative.

This statement retains the full ordinary physical current and the actual
observer derivative. It does not claim that the two rows coincide, that
a frozen loss solves a kinetic equation, or that A11 already controls
all terms of that current.

## A6. Native fine face and the still-open clock

Suppose the native all-time trace and quantitative same-time height
separation hold on the declared source carrier: opposite sources with
HSP heights at most \(M\) are separated in the observed phase metric by
at least \(c e^{-CM}\). This follows from HGR's unit-sharp bound and
HSP's own-height epigraph comparison at its stated native scope.

A nearest-low-height-set classifier then has error bounded by the sum of
the weighted high-height mass \(2e^{-\theta M}\) and the actual observation
noise tail at distance \(c e^{-CM}\). Super-Gaussian observations yield
arbitrarily large fixed fine powers by taking \(M\) proportional to
\(\log(1/e)\) and then choosing a sufficiently large fixed \(\theta\).
Every source exit, spatial cutoff and metric comparison must remain within
the declared carrier. This paragraph does not infer a global uniform
comparison from a merely local one.

At a fixed coarse observation width, positive finite-height masses give a
strictly positive overlap. Thus the actual source and both weighted faces
are now meaningful on the same augmented particle laws.

The unresolved step is still the kinetic clock. Matching the positive
score coefficient at height \(L\) requires a real scale
\(\tau\asymp e^\sigma(1+L)^{\sigma-1}\). The explicit price A11 then
becomes \(C E(1+L)/\tau\), and changing \(L\) has its own observation
derivative. HSP's favorable singular activity does not remove this
coefficient or supply that missing estimate. The new conclusion is the
rigorous actual-law lifting of the full-tail exponential source calculus,
including its singular-height sign.

