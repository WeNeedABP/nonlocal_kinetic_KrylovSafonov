# A canonical Legendre contact budget for the nonsmooth causal envelope

**Status.** Author-checked auxiliary result. This develops the nonsmooth
interface left open by `causal_nonlocal_contact_interface_20261025.md`, frozen
`ced858db1684c7b93219abd050586c2ef9523382`. It does not establish the geometric
height estimate for the resulting projected budget. The causal envelope is
the finite-tree least majorant of CCE1, frozen
`a8e05967a60e1445c4d611c3e30fcb98b4a2068f`.

## CLM1 — Smooth obstacle, nonsmooth envelope, and a bounded slope region

Let `u>=0` be smooth and bounded by `M`, zero at time zero, compactly
supported in space and in a velocity ball `B_r` with `r<R`. Let `Gamma` be
its least causal velocity-concave majorant on `B_R`. The conclusions below
do not assume that `Gamma` is twice differentiable.

The function

\[
 \frac{M}{R-r}(R-|v|)
\]

is a causal velocity-concave majorant of `u`. By minimality,

\[
 0\le\Gamma(t,x,v)\le C_0(R-|v|),\qquad C_0=M/(R-r).
 \tag{CLM1.1}
\]

Define its velocity Legendre function

\[
 F(t,x,p)=\max_{|v|\le R}\{\Gamma(t,x,v)-p\cdot v\}.
 \tag{CLM1.2}
\]

Then `F` is convex and `R`-Lipschitz in `p`, and

\[
 F(t,x,p)=R|p|\qquad (|p|\ge C_0).
 \tag{CLM1.3}
\]

Indeed (CLM1.1) bounds every competitor by
`C_0(R-|v|)+|p||v|<=R|p|` in this range, and the appropriate velocity
boundary point attains equality.

## CLM2 — Joint semiconvexity inherited from the finite trees

On a fixed compact time interval, the obstacle has a finite lower Hessian
bound in `(t,x)`. Extending it by zero to negative times preserves a finite
semiconvexity bound: its initial spatial derivatives vanish, and its initial
time derivative is nonnegative by `u>=0` and `u(0)=0`, so the boundary
gradient jump contributes a nonnegative Hessian measure.

The waiting-time restriction in a tree can now be removed. Any branch that
first crosses time zero can be stopped with reward zero, so allowing later
negative-time nodes does not alter the supremum. For fixed root velocity,
the set of tree controls is therefore independent of `(t,x)`.

Each fixed tree reward has the form

\[
 \sum_j\theta_j u(t-\tau_j,x-b_j,v_j),\qquad
 \theta_j\ge0,\quad\sum_j\theta_j=1,
\]

with fixed translations. It inherits the same lower `(t,x)` Hessian bound.
Taking the supremum proves that, for some finite obstacle-dependent `C`,
`Gamma(t,x,v)+C|(t,x)|^2/2` is convex in `(t,x)` for each fixed `v`.
Taking the supremum in (CLM1.2) then proves that

\[
 F(t,x,p)+\tfrac C2|(t,x)|^2
 \quad\hbox{is jointly convex in }(t,x,p).
 \tag{CLM2.1}
\]

In particular, `F` is locally Lipschitz and Alexandrov twice differentiable
almost everywhere in all its variables. No uniform bound on `C` is needed
for the contact budget proved below.

At a point of differentiability, every maximizing velocity in (CLM1.2)
equals

\[
 v_0=-D_pF.
\]

By causal monotonicity of `Gamma`, keeping this velocity fixed gives
`F(t+delta,x+delta v_0,p)>=F(t,x,p)` for positive small `delta`. Hence

\[
 A(t,x,p):=F_t-D_pF\cdot D_xF\ge0
 \quad\hbox{almost everywhere}.
 \tag{CLM2.2}
\]

## CLM3 — The canonical budget and support on actual obstacle contacts

Define

\[
 J_{\rm L}(t,x)=\int_{\mathbb R^d}A(t,x,p)\,dp.
 \tag{CLM3.1}
\]

The integrand vanishes almost everywhere outside `B_{C_0}` by (CLM1.3).
For smooth strictly velocity-concave envelopes the velocity gradient change
of variables gives

\[
 J_{\rm L}=\int_{B_R}(T\Gamma)\det(-D_v^2\Gamma)\,dv.
 \tag{CLM3.2}
\]

The Legendre definition also captures singular moving curvature, which an
ordinary almost-everywhere Hessian product can miss.

At almost every point `(t,x,p)` where `A>0`, the maximizing velocity is an
interior **actual obstacle contact**:

\[
 \Gamma(t,x,v_0)=u(t,x,v_0)>0.
 \tag{CLM3.3}
\]

**Proof.** Work at an Alexandrov point of `F`. Its quadratic Taylor
polynomial, with a sufficiently small positive multiple of the full squared
distance added, is a smooth local upper support `P(t,x,p)` for `F`.
Since `F` is convex in `p`, this polynomial can be chosen with `P_pp`
positive definite. Its partial Legendre transform

\[
 \phi(t,x,v)=\inf_{p\text{ near }p_0}\{P(t,x,p)+p\cdot v\}
\]

is smooth near `(t_0,x_0,v_0)`, majorizes `Gamma`, and touches it there.
Indeed `Gamma<=F(t,x,p)+p dot v<=P(t,x,p)+p dot v` for every local `p`.
At the contact,

\[
 D_v^2\phi=-(P_{pp})^{-1}<0,
 \qquad T\phi=F_t+v_0\cdot F_x=A.
 \tag{CLM3.4}
\]

If `Gamma>u` and `A>0`, these are strict margins on a small neighborhood.
Make the upper contact strict by adding a still smaller positive quadratic
term, keeping its velocity Hessian negative. Lower this upper test by a
small constant and replace `Gamma` locally by its minimum with that lowered
test. The new function remains above `u`, is strictly smaller at the
central point, and agrees with `Gamma` near the neighborhood boundary.

The minimum of two concave functions is concave (its hypograph is the
intersection of their convex hypographs). The minimum of two functions
nondecreasing along a free characteristic is again nondecreasing. Thus the
patched function remains a causal velocity-concave majorant, contradicting
minimality. This excludes `A>0` at off-contact interior maximizers.

If the maximizing velocity lies on the velocity boundary, its reward is
zero and `F=R|p|` at the point. Since `F>=R|p|` everywhere and it is
differentiable, its `(t,x)` derivatives vanish, giving `A=0`. If an interior
maximizer has `Gamma=0`, the same conclusion holds: for `p!=0` a boundary
velocity is strictly better, while at `p=0` the nonnegative function
`F(t,x,0)` has value zero and therefore zero `(t,x)` derivatives. This
proves (CLM3.3).

For a simple illustration of why (CLM3.1) is needed, take, without spatial
dependence, `Gamma(t,v)=min(t,1-|v|)` for `0<t<1`, `|v|<1`. Its ordinary
a.e. product `Gamma_t(-Gamma_vv)` is zero. But for `|p|<=1`,
`F=t+(1-t)|p|`, so

\[
 J_{\rm L}=\int_{-1}^1(1-|p|)\,dp=1.
\]

The positive budget is carried by the moving velocity corners.

## CLM4 — Full-class nonlocal source estimate without a smooth envelope

Assume now

\[
 r\le\kappa R,\qquad
 \kappa=\tfrac18\sqrt{\lambda/\Lambda},\qquad
 Tu-\mathcal M^+u\le g(t,x)\quad\hbox{a.e.},\quad g\ge0.
\]

Then

\[
 J_{\rm L}(t,x)
 \le C_{d,\sigma,\lambda,\Lambda}
       R^{d(\sigma-1)}g(t,x)^{d+1}
 \quad\hbox{for almost every }(t,x).
 \tag{CLM4.1}
\]

To prove this, restrict to spacetime fibers where the source inequality
holds for every velocity (continuity of the smooth velocity extremal
operator after Fubini) and where the Alexandrov conclusions above hold for
almost every `p`. At a point where `A>0`, (CLM3.3) gives a positive obstacle
contact in `B_r`.

At a contact of a smooth function from below with a concave function, every
supergradient of the concave function equals the gradient of the smooth
one. Thus

\[
 p=D_vu(t,x,v_0),\qquad A=Tu(t,x,v_0),
\]

the second identity following from the smooth upper test in (CLM3.4).
The nonlocal gap of `Gamma` is finite at this contact: locally its negative
second differences are bounded by those of the smooth lower obstacle, while
its positive differences vanish as long as both receivers remain in `B_R`.
The tails are bounded.

Global domination of all receivers, the central-tail absorption of CNC2,
and the source inequality give

\[
 0<A\le g,\qquad
 N_\Gamma(t,x,v_0)\le4g/\lambda.
 \tag{CLM4.2}
\]

Choose one such contact if the set of positive `A` has positive measure.
The convex supporting-plane gap argument of CNC3 uses only convexity and
finite differences, so it remains valid for this nonsmooth envelope. It
bounds **every supergradient** of `Gamma` at every point of `B_r` inside
a ball of radius `C(kappa R)^{sigma-1}g`, centered at the chosen contact
gradient. All `p` with `A>0` lie in that ball by (CLM3.3). Therefore

\[
 J_{\rm L}=\int_{\{A>0\}}A\,dp
 \le g\,|\{A>0\}|
 \le C R^{d(\sigma-1)}g^{d+1}.
\]

If `A=0` almost everywhere on the fiber, the conclusion is immediate.
This proof does not require a determinant change of variables, an
approximation of the envelope, or a chosen trace of `T Gamma` on its
singular curvature measure.

## CLM5 — Exact geometric obligation

The proposed projected ABP route is now reduced, within the smooth compact
obstacle setting above, to a geometric estimate for the canonical budget
`J_L=integral_p(F_t-F_p dot F_x)` of the causal envelope. Its source bound
(CLM4.1) is proved here. A suitable geometric estimate controlling the height
of `Gamma`, and the subsequent extension from smooth auxiliary obstacles to
the original classical problem and its projected occupation bridge, remain
unproved. The fast-burst and critical logarithmic obstructions to small
integrability exponents must be respected. No target resolution is claimed.
