# Projected-source Legendre contacts for the kinetic operator

Version KABP1, 2026-10-25. **Written auxiliary probe, self-checked only.**
The full target is unresolved. This note develops a direct backward contact
representation; it does not assume a forward occupation estimate. The
zero-exterior velocity condition below belongs to the auxiliary maximum
problem, not to the original Holder target. No novelty claim is made.

Write sigma=2s. The main formulas are stated in d=1. The contact inequality
KABP1 has the evident vector counterpart, whereas KABP3 is scalar.

## KABP1 — A velocity Legendre contact retains a projected source

Let R>0. Suppose u(t,x,v) is continuous for |v|<=R, locally C1 in t,x
and C2 in v in |v|<R, nonnegative, and zero for |v|>=R. Assume

    T u - L_k u <= g(t,x),
    T = partial_t + v partial_x,

pointwise in the interior, with k(t,x,v,w) even in w and in
[lambda,Lambda] against |w|^(-1-sigma)dw. Pointwise formulation is used
here; no essential-source exceptional-set extension is asserted in this
auxiliary lemma. Set

\[
 F(t,x,p)=\max_{|v|\le R}\{u(t,x,v)-pv\}.
\]

Fix a point where F>3R|p| and a smooth function phi touching F from
above in (t,x,p). There is a unique maximizing velocity v_*, and

\[
 v_*=-\phi_p,\qquad |v_*|<R.
\]

Uniqueness follows directly from the upper contact: every maximizing v
provides the affine lower support F(p+h)>=F(p)-hv, so differentiability
of phi forces all maximizers to equal -phi_p. The strict inequality
F>R|p| excludes the velocity boundary. Keeping p fixed gives equality
of the t,x derivatives of u(t,x,v_*) and phi(t,x,p).

At this base define the affine-contact gap

\[
 W(y)=F+py-u(t,x,y),\qquad
 C(w)=W(v_*+w)+W(v_*-w).
\]

For |y|<=R, W(y)>=0. If |w|<=2R, both receiving velocities have
absolute value at most 3R; at a receiving point outside [-R,R] one has
W(y)=F+py>=F-3R|p|>0. Consequently C(w)>=0 for |w|<=2R. If
|w|>2R, both receiving velocities are outside [-R,R] and

\[
 C(w)=2(F+pv_*)=2u(t,x,v_*)>0.
\]

Thus **every centered second difference of u at this one contact is
nonpositive**, although u is not assumed concave. Evenness gives

\[
 L_k u=-\frac12\int_{\mathbb R}C(w)k(w)|w|^{-1-\sigma}\,dw
 \le -\frac\lambda2\int_{\mathbb R}C(w)|w|^{-1-\sigma}\,dw.
\]

All integrals converge: the contact is interior and C(w) is the
negative of the centered second difference of u, so its local size is
O(w^2), while its tail is the constant 2u(t,x,v_*). In particular no
nonintegrable linear-tail subtraction is being used when sigma<=1.

It follows that

\[
 \phi_t-\phi_p\phi_x
 +\frac\lambda2\int_{|w|\le2R} C(w)|w|^{-1-\sigma}\,dw
 +\frac{2\lambda}{\sigma}(2R)^{-\sigma}u(t,x,v_*)
 \le g(t,x).                                      \tag{KABP1.1}
\]

Since u(t,x,v_*)=F+pv_*>=F-R|p|>2F/3,

\[
 \phi_t-\phi_p\phi_x
 +c_{\sigma}\lambda R^{-\sigma}F
 +\frac\lambda2\int_{|w|\le2R} C(w)|w|^{-1-\sigma}\,dw
 \le g(t,x),
 \quad c_\sigma=\frac{4}{3\sigma}2^{-\sigma}.       \tag{KABP1.2}
\]

The projected source remains evaluated at the same (t,x). In
particular there is no spatial neighborhood supremum of g. The upper
ellipticity bound is not needed for the sign comparison at this
contact; it is still part of the original admissible class.

## KABP2 — The gap has an exact convex-dual lower bound

Keep the base of KABP1 fixed and put

\[
 A(q)=F(t,x,p+q)-F(t,x,p)+qv_*.
\]

A is convex, nonnegative, and A(0)=0. For every receiving velocity y
in [-R,R], the defining maximum gives

\[
 W(y)\ge -q(y-v_*)-A(q)\quad\hbox{for every }q\in\mathbb R.
\]

Hence

\[
 W(v_*+w)\ge A^*(-w)
 \quad\hbox{whenever }|v_*+w|\le R,                 \tag{KABP2.1}
\]

where A^*(z)=sup_q(qz-A(q)). If 0<r<=R-|v_*|, then

\[
 \frac\lambda2\int_{|w|\le r}C(w)|w|^{-1-\sigma}\,dw
 \ge\frac\lambda2\int_{|w|\le r}
          [A^*(w)+A^*(-w)]|w|^{-1-\sigma}\,dw.     \tag{KABP2.2}
\]

This is a nonlinear inverse-curvature operator on the velocity-slope
variable p. It is not replaced by a pointwise Hessian without an
additional hypothesis. For example, if on |q|<=q_0 one has
A(q)<=rho q^2/2 with rho>0, then for |w|<=rho q_0 the admissible choice
q=+/- w/rho yields

\[
 A^*(w)+A^*(-w)\ge w^2/\rho.
\]

Consequently the right side of KABP2.2 is at least

\[
 \frac{\lambda}{(2-\sigma)\rho}
       \min(r,\rho q_0)^{2-\sigma}.               \tag{KABP2.3}
\]

The radius restriction is indispensable: an infinitesimal bound on
F_pp alone does not control this nonlocal gap integral.

## KABP3 — Local model: a projected source disappears from curvature

This is an exact smooth local-model calculation, **not** a nonlocal
theorem and not an assumption that the target solution is concave.
Suppose u is strictly concave in v on a region where its velocity
Legendre transform F is smooth, F_pp>0, and the maximizing velocity is
interior. For a smooth scalar coefficient a>0, suppose

\[
 u_t+v u_x-a u_{vv}=g(t,x).
\]

With a pulled back to (t,x,p), the transformed equation is

\[
 F_t-F_pF_x+\frac a{F_{pp}}=g(t,x).               \tag{KABP3.1}
\]

Put rho=F_pp. Differentiating KABP3.1 twice in p gives

\[
 \rho_t-\partial_p(F_x\rho)-\partial_x(F_p\rho)
       =-\partial_{pp}(a/\rho).                  \tag{KABP3.2}
\]

Indeed partial_pp(F_pF_x)=partial_p(F_x F_pp)+
partial_x(F_p F_pp), while partial_pp g=0. This cancellation uses
exactly the projected-source structure. The right side is a
divergence-form inverse-density diffusion; when a is constant,
-partial_p(a/rho)=a rho_p/rho^2. The drift, however, is coupled to F
and has divergence -2F_xp, with no available uniform bound. A generic
divergence-form estimate does not therefore apply to KABP3.2.

## KABP4 — Why ordinary velocity envelopes do not commute with transport

For a scalar upper concave envelope Gamma in velocity, a flat face
between contacts v_1,v_2 gives, with barycentric weights theta_i,

\[
 T\Gamma=\sum_i\theta_i T u(v_i)
              -\Gamma_{xv}\sum_i\theta_i(v_i-v)^2.\tag{KABP4.1}
\]

To check this, the same supporting affine function p(x)v+q(x)
touches both endpoint values. Differentiating their contact equations
in x gives u_x(v_i)=p_x v_i+q_x; differentiating in t gives the
corresponding barycentric formula for Gamma_t. Substitution yields
KABP4.1. This formula is local on a smooth fixed face, so no claim is
made across changes in contact topology.

The defect has neither a fixed sign nor a bound from the amplitude
alone. On a fixed compact x interval and v in [-2,2], let

\[
 u_n(x,v)=-(v^2-1)^2-a\sin(nx)v,\quad 0<a<1.
\]

Its upper concave envelope on [-2,2] is
Gamma_n=Gamma_0(v)-a sin(nx)v. On |v|<1, Gamma_0=0 and the contacts
are v_1=-1,v_2=1. At x=0,v=0, the left side of KABP4.1 minus the
weighted transport values equals an, while all u_n remain uniformly
bounded on the compact rectangle. Reversing the sign of the sine
reverses this defect.

This is an obstruction to a **transport-commutation shortcut**, not
a target counterexample: these u_n have not been shown to satisfy the
required equation with a uniformly bounded projected source. Any
attempt to control this defect using the equation must retain the
collision gap at the original contact points, which can itself be
large. Merely estimating the commutator in isolation loses that
possible cancellation.

## KABP5 — Ordinary kinetic convex-envelope contacts cannot carry a projected integral ABP estimate

This obstruction is stronger than a failure of a particular determinant
calculation. Fix the constant admissible kernel k=lambda, or any fixed
bounded even admissible coefficient. There are smooth nonnegative functions
u_n, zero on the initial slice and near the spatial/velocity boundary of
[0,1] times [-1,1]^2, and smooth nonnegative projected sources g_n(t,x),
such that:

1. sup u_n=1 and ||g_n||_(L^p(dt dx)) tends to zero for every finite p.
2. T u_n-L_k u_n<=g_n at **every upper affine contact in (x,v)**, at
   every time.

An upper affine contact means that for some (q,p),

    u_n(t,x,v)-q x-p v

attains its global maximum over [-1,1]^2 at the stated point. The
conclusion therefore also holds on any smaller contact set selected by
an additional past-time condition. In particular passing to the kinetic
coordinates (x-tv,v) does not remove this obstruction: affine functions
of those coordinates are precisely affine functions of (x,v) at each
fixed t.

### Construction and proof

Choose nonnegative smooth cutoffs eta,phi,psi, bounded by one. Let eta
vanish near t=0 and equal one on some interior time interval. Let phi
and psi be supported in (-1/4,1/4), with phi(0)=psi(0)=1. Set

\[
 u_n(t,x,v)=\eta(t)\phi(nx)\psi(v),
\]

and extend it by zero to all v. Its sup is one. At a positive upper
affine contact, necessarily |x|<1/(4n), |v|<1/4. Comparison with the
point (x',v), where x'=-sign(q), gives

\[
 1\ge u_n(t,x,v)\ge |q|(1-|x|),\qquad |q|\le4/3.
\]

At this interior smooth contact u_(n,x)=q, so

\[
 |T u_n|\le\|\eta'\|_\infty+1/3.
\]

The velocity integral is uniformly bounded, independently of n:

\[
 |L_k u_n|
 \le\frac\Lambda2\int_{\mathbb R}
    |\psi(v+w)+\psi(v-w)-2\psi(v)|\,|w|^{-1-\sigma}dw
 \le C_{\psi,\sigma,\Lambda}.
\]

The final inequality follows from the global Hessian bound for |w|<=1
and boundedness for |w|>1. Thus T u_n-L_k u_n<=C at every positive
contact, for one fixed C. At a contact where u_n=0, all first
derivatives vanish by nonnegativity (also at the box boundary, where
u_n vanishes in a neighborhood). Moreover L_k u_n>=0 there because
all receiving values are nonnegative. Hence T u_n-L_k u_n<=0 at
every zero contact.

Choose a smooth cutoff chi supported in (-1/2,1/2), equal to one on
[-1/4,1/4], and set g_n(t,x)=C chi(nx). This proves the contact
inequality everywhere. The support has projected spacetime measure at
most 1/n, and the amplitude is C, proving the claimed convergence of
every finite projected Lp norm.

The same argument works for the local constant-coefficient collision
operator a partial_vv: its value on u_n is uniformly bounded. Thus the
obstruction is specifically kinetic transport/contact geometry, not
just the failure of integral ABP in nonlocal elliptic equations.

These u_n do **not** satisfy the target equation with uniformly bounded
source throughout the cylinder. At any fixed nonzero v with psi(v)>0
and a point nx where phi' is nonzero, v partial_x u_n grows linearly
in n, while the remaining terms stay bounded. The construction
therefore refutes only a contact-localized maximum-principle premise.

KABP1 is not invalidated by KABP5: its envelope is in velocity alone
and retains the original x variable. The no-go applies when x is also
convexified and the equation is subsequently used only at the joint
affine contacts. Any successful geometric proof must either retain
information away from those contacts or use a different contact class.

## KABP6 — A contact gap budget forces slope spread when sigma>=1

At one KABP1 contact assume that r_0<=R-|v_*| and

\[
 \int_{|w|\le r_0}C(w)|w|^{-1-\sigma}dw\le B,
 \qquad 0<B<\infty.                              \tag{KABP6.1}
\]

Let q>0 and write

\[
 S=F(p+q)+F(p-q)-2F(p)=A(q)+A(-q)\ge0.
\]

For 0<w<=r_0, KABP2 gives

\[
 W(v_*+w)\ge q w-A(-q),\qquad
 W(v_*-w)\ge q w-A(q).
\]

Since the two gaps are nonnegative, C(w)>=max(0,2qw-S).
If S<q r_0, integration over S/q<=w<=r_0 gives

\[
 B\ge2q\int_{S/q}^{r_0}w^{-\sigma}dw.            \tag{KABP6.2}
\]

For 1<sigma<2 this implies

\[
 S\ge q\left(r_0^{1-\sigma}
                  +\frac{(\sigma-1)B}{2q}\right)^{-1/(\sigma-1)}.
                                                               \tag{KABP6.3}
\]

The same lower bound also holds when S>=q r_0 because the bracket is
at least r_0^(1-sigma). Thus KABP6.3 is valid for every q>0. In
particular, for 0<q<=B r_0^(sigma-1),

\[
 S\ge c_\sigma B^{-1/(\sigma-1)}q^{\sigma/(\sigma-1)}.
                                                               \tag{KABP6.4}
\]

At sigma=1, KABP6.2 gives instead the all-q bound

\[
 S\ge q r_0\exp[-B/(2q)].                       \tag{KABP6.5}
\]

If S=0, the divergent integral in KABP6.2 contradicts finite B in
both these parameter ranges, so the preceding division is justified
by first treating that case separately. These are second-difference
bounds on the convex function F, not pointwise lower bounds on F_pp.

The margin r_0 is also quantitatively available when the **entire**
gap integral is bounded and F is bounded away from zero. For example,
put d_*=R-|v_*|. If d_*<R/2, then in the outward velocity direction
and for 2d_*<=w<=R the receiving point is outside [-R,R], and its
gap is at least F-2R|p|>F/3. The companion gap is nonnegative. Hence

\[
 B_{\rm full}:=\int_{\mathbb R}C(w)|w|^{-1-\sigma}dw
 \ge\frac{2F}{3\sigma}
           [(2d_*)^{-\sigma}-R^{-\sigma}].        \tag{KABP6.6}
\]

This gives a positive lower bound for d_* in terms of R,F and
B_full. If d_*>=R/2 the margin is already fixed. At a contact where
the transport derivative phi_t-phi_p phi_x is nonnegative, KABP1
gives B_full<=2g/lambda; this last observation is conditional on that
transport sign, which is not present at arbitrary velocity contacts.

### The order-one threshold is real for this particular inference

For 0<sigma<1 no vanishing-q slope-spread modulus follows from a
uniform budget of the form KABP6.1 alone. Let U(v)=(1-|v|)_+ and
smooth it by a nonnegative symmetric mollifier of width epsilon.
Use the smoothed functions as zero-exterior functions on [-2,2].
They are smooth, nonnegative, compactly supported, and their
Lipschitz constants are at most one. At their centered maximum,
the full centered gap integral is bounded independently of epsilon:
the gap is at most 2min(|w|,1), which integrates against
|w|^(-1-sigma) precisely for sigma<1. Their Legendre transforms
converge uniformly on bounded p sets to max(1,2|p|), when the
maximization is over [-2,2]. For every fixed 0<q<1/2 the centered
second difference at p=0 therefore tends to zero. The contact has a
fixed velocity-boundary margin and fixed positive height.

This does not refute regularity below order one. It refutes only an
attempt to infer an infinitesimal dual-slope curvature modulus from
the one contact-gap budget. A finite-scale contact mechanism could
still use the same budget.

## Exact remaining obligation

KABP1--KABP2 give a direct equation in (t,x,p) with the projected source
unmoved and a positive convex-dual collision term. To obtain a
projected maximum estimate one would need a quantitative measure
estimate for this equation that controls F(t,x,0) from the measure or
integrability of g(t,x), uniformly over the underlying u. Such an
estimate has not been proved. One must also handle the actual
Dirichlet/value-function regularization and essential-source
interfaces before using it in the stochastic conditional bridge.

The first-order inequality obtained by discarding the positive gap
is insufficient: an arbitrary bounded effective velocity can track
a thin receiving tube. The gap must enter any successful argument.
Neither KABP3's local calculation nor KABP4's commutator obstruction
discharges this obligation.

## Source/interface recheck

The primary text <https://arxiv.org/html/2610.13921v1>, Sections 1, 3
and 7, was re-opened during this probe. Its full rough-coefficient
local Aleksandrov argument uses adjoint entropy. It does not provide
a direct nonlocal contact theorem to substitute for the missing
estimate above. The source was already indexed in source_checks.md;
this recheck changes no previously frozen source verdict. All
displayed KABP calculations above are derived in this note.
