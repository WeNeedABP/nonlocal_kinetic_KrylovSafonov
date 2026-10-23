# Deterministic contact lemma and a tail-safe oscillation reduction

This file concerns the exact target in `checkpoint.md`. The research procedure
was read completely. No affirmative or negative resolution is claimed.
The results below were derived and self-checked by the `nonlocal_bridge` worker;
they have not been formally verified or independently audited.

Write `Y = partial_t + v . grad_x` and write `L_K` for the target velocity
operator. The kernel is even in the increment and satisfies exactly the target
two-sided bounds. No symmetry under exchanging the two velocities is used.

## NB1 — A contact estimate with uniform fiber abundance

**Status: CHECKED (written proof and self-check).** This is an auxiliary result
with an explicitly additional hypothesis, not the full target.

Let `0 < T <= 1`. Suppose `g >= 0` on
`[0,T] x B_1 x R^d`, is classical in the equation region, and

\[
Yg-L_Kg\geq-H\quad\hbox{in }(0,T]\times B_1\times B_1.
\]

Suppose, in addition, that for **every** `(t,x)` in `(0,T] x B_1`,

\[
|E_{t,x}|\geq\mu>0,
\qquad E_{t,x}:=\{v'\in B_1:g(t,x,v')\geq1\}.
\tag{NB1.1}
\]

Then, if `H <= c_0 mu/4`,

\[
g(t,x,v)\geq\kappa t\quad
(0<t\leq T,\ |x|,|v|\leq1/2),
\tag{NB1.2}
\]

where `c_0 = lambda 2^{-d-2s-1}` and one may choose

\[
\kappa=\min\{1/2,c_0\mu/(4C_b)\}.
\]

Here `C_b`, and therefore `kappa`, depends only on the displayed parameters and
fixed smooth cutoffs. The meaning of the pointwise condition (NB1.1) can be
weakened only after separately justifying the relevant pointwise comparison;
this file does not silently replace it with a spacetime-average hypothesis.

**Proof.** Choose `b(x,v)=b_x(x)b_v(v)` smooth, compactly supported in
`B_1 x B_1`, equal to one on `B_{1/2} x B_{1/2}`, and between zero and one.
Increment symmetry gives

\[
L_K b(t,x,v)=\frac12\int
 [b(x,v+w)+b(x,v-w)-2b(x,v)]K(t,x,v,v+w)\,dw.
\]

Using the second derivative bound for `|w|<1` and the boundedness of `b` for
`|w|>=1` yields a uniform finite bound on `|L_Kb|`. Both integrals converge:
their radial powers are `r^{1-2s}` at zero and `r^{-1-2s}` at infinity.
Thus we may choose

\[
C_b\geq1+\sup_{|v|<1}|v\cdot\nabla_xb|+
                 \sup_{(t,x,v)\in Q}|L_Kb|,
\]

uniformly over the admissible kernels. Put `w(t,x,v)=kappa t b(x,v)`.
Then `Yw-L_Kw <= kappa C_b`.

If `q=g-w` takes a negative value, take a negative minimum over the past of
`q` on the compact support of `b`. It occurs at a positive time and interior
`x,v`; outside that support `q=g>=0`. At this minimum, `Yq<=0`, and every
velocity difference `q(t,x,v')-q(t,x,v)` is nonnegative. For `v' in E_{t,x}`,

\[
q(t,x,v')-q(t,x,v)\geq1-\kappa T\geq1/2.
\]

Since both velocities are in `B_1`, ellipticity therefore gives

\[
L_Kq(t,x,v)\geq\lambda 2^{-d-2s-1}|E_{t,x}|
\geq c_0\mu.
\]

Consequently,

\[
-H\leq Yg-L_Kg
       =Yw-L_Kw+Yq-L_Kq
       \leq\kappa C_b-c_0\mu
       \leq-3c_0\mu/4,
\]

contradicting `H<=c_0 mu/4`. This proves (NB1.2). A minimum can equivalently
be obtained with a strict time penalization and then a limit. No integral over
the receiving variable `v` is performed, so no adjoint cancellation is needed.

**What is missing for the target.** A large measure of low values in a kinetic
spacetime cylinder gives neither (NB1.1) nor its uniform-in-`x` version.
Transport must transfer that information. Trying to replace `mu` by a local
fiber mass `a(t,x)` leads to a barrier depending on `m(t,x)`; then
`v . grad_x m` has no sign or controlled magnitude. This is a precise failure
of the direct fiberwise barrier, not a counterexample to the target.

## NB2 — One-scale oscillation suffices, including the nonlocal tails

**Status: CONDITIONAL for the target.** The implication below is proved.
Its premise (OS) is explicitly unproved and contains the central difficulty.
It is useful to specify a correct interface; it is not a resolution in new
notation.

For a center `z_0=(t_0,x_0,v_0)`, set

\[
Q_r(z_0)=\{t_0-r^{2s}<t\leq t_0,\quad |v-v_0|<r,\quad
 |x-x_0-(t-t_0)v_0|<r^{1+2s}\}.
\]

Write `Q_r=Q_r(0)`; negative times here are only translated coordinates.

### The exact missing premise OS

There exist `rho in (0,1)`, `delta in (0,1)`, and `epsilon_0>0`, depending
only on `d,s,lambda,Lambda`, such that every classical solution

\[
Yu=L_Ku+h\quad\hbox{in }Q_1,
\qquad |h|\leq\epsilon_0,
\]

with `|u|<=1` on `[-1,0] x B_1 x R^d` satisfies

\[
\operatorname{osc}_{Q_\rho}u\leq2(1-\delta).
\tag{OS}
\]

The assertion is for precisely the target kernel class. It does not assume
continuity, exchange symmetry, a cancellation bound, or small oscillation of
the coefficients. OS has not been proved in this file.

### Proof that OS implies the target

Put `r=rho/2`. Choose `0<beta<min(1,2s)` so small that

\[
\theta:=r^\beta\geq1-\delta
\tag{NB2.1}
\]

and

\[
T(\beta):=2^{d+2s+1}\Lambda |\mathbb S^{d-1}|
\left(\frac{r^{-\beta}}{2s-\beta}-\frac1{2s}\right)
\leq\epsilon_0/2.
\tag{NB2.2}
\]

Such a beta exists because the parenthesis tends to zero as beta tends to zero.

Start with a solution `u_0` bounded by one on the full velocity strip,
solving the equation in `Q_1` with `|h_0|<=epsilon_0/2`.
Construct nested closed intervals

\[
I_k=[m_k-a_k,m_k+a_k],\qquad a_k=\theta^k,
\qquad I_0=[-1,1],
\]

containing `u_0(Q_{r^k})`. Suppose they have been constructed through k.
Define

\[
u_k(t,x,v)=
\frac{u_0(r^{2sk}t,r^{(1+2s)k}x,r^kv)-m_k}{a_k}.
\]

It satisfies `|u_k|<=1` in `Q_1`; kinetic scaling preserves both kernel
bounds and increment symmetry. Its source has size at most

\[
\epsilon_0 r^{(2s-\beta)k}/2\leq\epsilon_0/2.
\tag{NB2.3}
\]

The nested intervals imply the following global velocity envelope on the
time-space projection of `Q_1`:

\[
|u_k(t,x,v)|\leq
  2r^{-\beta}\max(1,|v|)^\beta-1.
\tag{NB2.4}
\]

For completeness, when `r^k|v|<1<|v|`, choose
`j in {0,...,k-1}` with `r^{j+1}<=r^k|v|<r^j`. The corresponding original
point lies in `Q_{r^j}`: its time and space components are already in the
smaller `Q_{r^k}` projection. Nesting gives

\[
|u_0-m_k|\leq2a_j-a_k,
\qquad
|u_k|\leq2r^{(j-k)\beta}-1
\leq2r^{-\beta}|v|^\beta-1.
\]

When `r^k|v|>=1`, global boundedness and `|m_k|<=1-a_k` give the stronger
bound `|u_k|<=2/a_k-1`, which also implies (NB2.4). The case `|v|<=1`
follows directly from `|u_k|<=1` in `Q_1`.

Clip `u_k` to `[-1,1]` at all velocities, calling the result `bar u_k`.
It is unchanged in `Q_1`, hence classical in the interior of that cylinder.
At `|v|<1/2`, the only change in its equation comes from `|v'|>1`.
There `|v'-v|>=|v'|/2`, and (NB2.4) gives

\[
|L_K\bar u_k-L_Ku_k|
\leq\Lambda 2^{d+2s}
\int_{|v'|>1}2(r^{-\beta}|v'|^\beta-1)|v'|^{-d-2s}\,dv'
=T(\beta).
\tag{NB2.5}
\]

Thus `bar u_k` has a source of size at most `epsilon_0` in `Q_{1/2}`.
Rescale that cylinder to `Q_1`; the source acquires the additional factor
`2^{-2s}`, while the global bound is one and ellipticity is unchanged.
Applying OS gives

\[
\operatorname{osc}_{Q_{\rho/2}}u_k
\leq2(1-\delta)\leq2\theta.
\]

An interval of length `2theta` contained in `[-1,1]` can therefore be chosen
to contain these values. Scaling it back defines `I_{k+1} subset I_k`.
This completes the induction and proves

\[
\operatorname{osc}_{Q_q}u_0\leq C q^\beta
\quad(0<q\leq1),
\tag{NB2.6}
\]

where `C` depends only on `r,beta`; for radii between consecutive powers
use monotonicity of oscillation.

To apply this at any target point `z_0` with
`1/2<t_0<1`, `|x_0|,|v_0|<1/2`, fix

\[
R=\min\{1/4,8^{-1/(2s)}\}.
\]

Every `Q_R(z_0)` lies in the original equation cylinder: its time decrement
is at most `1/8`, its velocity displacement at most `1/4`, and its position
displacement at most `R^{1+2s}+|v_0|R^{2s}<=1/4+1/16<1/2`.
The whole velocity strip above this time-space projection lies in `D`.
If `M=||f||_infinity` and `H=||h||_infinity`, normalize by

\[
A=M+2R^{2s}H/\epsilon_0
\]

(the case `A=0` is immediate), and use the Galilean map

\[
(t,x,v)\mapsto
(t_0+R^{2s}t,\ x_0+R^{1+2s}x+R^{2s}t v_0,\ v_0+Rv).
\]

Then (NB2.6) gives a uniform intrinsic oscillation bound at every target
point, with amplitude bounded by a constant times `M+H`.

Finally, for two target points, order their times so `t>=t'` and use the
later point as the cylinder center. If their Euclidean distance is `ell<=1`,

\[
\max\{ |t-t'|^{1/(2s)},\ |v-v'|,
 |x'-x+(t-t')v|^{1/(1+2s)}\}
\leq C_s\ell^{1/(1+2s)}.
\]

Taking a slightly larger cylinder and using (NB2.6) proves the target with

\[
\alpha=\beta/(1+2s)\in(0,1).
\]

Pairs farther apart are controlled by `2M`, and the norm's supremum term is
also at most `M`. Every constant has only the allowed dependencies, provided
the constants in OS do.

### Audit points for this conditional bridge

- The clipping error is estimated only for `|v|<1/2`; estimating it up to
  `|v|=1` would create an uncontrolled near-boundary singularity.
- The ratio `r=rho/2`, rather than `rho`, accounts for that loss.
- `beta<2s` is required both for tail integrability and source rescaling.
- The envelope uses nested intervals, including all earlier velocity scales;
  a bound solely on the current cylinder is insufficient for iteration.
- The source amplitude is normalized before iteration.
- Equation and coefficient assumptions are used only on cylinders contained
  in the target equation domain; large velocities enter only as bounded tails.

## A rejected shortcut

Prescribing two finite stable jumps separated in time provides ballistic
controllability of open balls. Bounding the other jumps by a small pathwise
error does not by itself give a lower probability of hitting an arbitrary
measurable set of a specified volume: such a set can oscillate on a much
smaller scale than the error. A quantitative occupation or hitting estimate
is still necessary. This objection invalidates that proposed implication;
it is not a proof that the required hitting estimate is false.

## Precise next obligation

Prove OS for the target kernel class, or prove a kinetic measure-to-point
lemma strong enough to imply OS. NB1 handles genuinely uniform fiber
abundance, but the transfer from general spacetime measure remains absent.
The conditional iteration is already complete and need not be rediscovered
if that missing lemma is supplied.

## NB3 — Coupling reset calculation and a failed homogeneous cost

**Status: CHECKED calculations; unresolved coupling route.** The following
tests a proposed new mechanism. It does not establish a coupling estimate.
Put `a=2s`. Use `X=X_1-X_2` and `V=V_1-V_2`; a joint jump of the two velocity
processes by `(w,w+d)` sends `V` to `V-d`. Thus choosing
`d=V-phi(X)` resets the velocity difference exactly to `phi(X)`.

### NB3.1 A reset sub-intensity and its compensator

For `d!=0`, write `nu(w)=|w|^{-d_dim-a}`, where `d_dim` denotes the spatial
dimension in this paragraph, and set, for example,

\[
q_d(w)=\lambda\min\{\nu(w),\nu(w+d)\}
                 1_{\{|w+d/2|\leq |d|\}}.
\tag{NB3.1}
\]

Both marginal sub-intensities are dominated by the given kernels:
`q_d(w)<=lambda nu(w)<=K_1(w)` and
`q_d(w'-d)<=lambda nu(w')<=K_2(w')`. Its finite total rate is

\[
R_d=\int q_d(w)\,dw=c_{d_{dim},a}\lambda |d|^{-a}>0.
\]

Reflection about `-d/2` preserves `q_d`, so its first moment is

\[
\int w q_d(w)\,dw=-\tfrac12 dR_d.
\tag{NB3.2}
\]

All these integrals are finite: the minimum removes the singularities at
`0,-d`, and the support is bounded. In particular this calculation is valid
for every `0<a<2`, without appealing to a stable process's global first moment.

The residual first marginal is `K_1-q_d`; the second is
`K_2-q_d(.-d)`. They are generally **not even**. Consequently the paired
reset cannot be treated as a free deterministic steering term plus two even
stable residual operators.

For example, if `|d|<2/3`, both paired increments have norm below one.
For a differentiable test cost `Psi(X,V)`, the paired component in the
usual compensated jump generator is exactly

\[
R_d\{\Psi(X,V-d)-\Psi(X,V)
                  +\nabla_V\Psi(X,V)\cdot d\}.
\tag{NB3.3}
\]

Equivalently, using uncompensated finite jumps displays a reset drift
`-dR_d`; the two residuals together supply the opposite first-moment term
`+dR_d`. This follows directly from (NB3.2) and evenness of the original
kernels. Dropping that residual term creates a steering force not justified
by the prescribed marginals.

There is a drift-free alternative, but it resets only on one of two branches.
Use `q_d/2` for the paired shift `+d` and `q_{-d}/2` for the paired shift
`-d`. The total removed intensity in each marginal is even and still
dominated by `lambda nu`. The paired part of the difference generator is

\[
\tfrac12R_d
\{\Psi(X,V-d)+\Psi(X,V+d)-2\Psi(X,V)\}.
\tag{NB3.4}
\]

The residual marginals are then even. A putative proof based on this
alternative must control the second branch `V+d=2V-phi(X)` as well as the
desired reset branch.

### NB3.2 Small exponents do not by themselves dominate residual errors

Let `F>0` at two distinct difference states with `X!=0`, and set `Psi=F^beta`.
For a finite positive ratio `b=F(X,phi(X))/F(X,V)`,

\[
\Psi(X,\phi(X))-\Psi(X,V)
 =F(X,V)^\beta\{\beta\log b+O(\beta^2)\}.
\tag{NB3.5}
\]

Thus the useful reset term is also of order beta in that regime. Merely
bounding the bad residual by `C beta` and sending beta to zero does not
prove dominance. An actual coefficient comparison or angular Lyapunov
construction is needed. When the ratio tends to zero with the state, the
expansion is not uniform; that special regime requires a separate analysis.

### NB3.3 Exact test of a natural tilted homogeneous cost in one dimension

For `x>0`, set `p=1/(1+a)`, `r=x^p`, `z=v/r`, and try

\[
F(x,v)=r\sqrt{1+\eta(z+c)^2},\qquad \eta,c>0.
\tag{NB3.6}
\]

This is homogeneous under `(x,v)->(ell^{1+a}x,ell v)` and is minimized
over v at the desired steering velocity `v=-cr`.
Writing `psi(z)=(1+eta(z+c)^2)^{beta/2}`, direct differentiation gives

\[
v\partial_x F^\beta
 =p r^{\beta-a}z\{\beta\psi-z\psi'\}
 =p\beta r^{\beta-a}\psi(z)z
       \frac{1+\eta c(z+c)}{1+\eta(z+c)^2}.
\tag{NB3.7}
\]

At `z=-c`, this is `-p beta c r^{beta-a}`, a favorable sign. At that
velocity minimum an even stable residual of coefficient A contributes

\[
A r^{\beta-a}\eta^{a/2}J_a(\beta),\qquad
J_a(\beta)=\int_{\mathbb R}
((1+y^2)^{\beta/2}-1)|y|^{-1-a}\,dy>0
\tag{NB3.8}
\]

for `0<beta<a`. Dominated convergence and an integration by parts show

\[
\lim_{\beta\downarrow0}\frac{J_a(\beta)}\beta
=\tfrac12\int_{\mathbb R}\log(1+y^2)|y|^{-1-a}\,dy
=\frac{\pi}{a\sin(\pi a/2)}.
\tag{NB3.9}
\]

Consequently large c can beat a fixed residual bound **at the minimum**.
This does not extend to all states. For fixed `v!=0` and `x->0+`,
`|z|->infinity` and the expression in (NB3.7) is asymptotic to

\[
p\beta c\eta^{\beta/2}|v|^\beta r^{-a}>0,
\tag{NB3.10}
\]

which diverges. The reset rate is of order `|v|^{-a}` in this regime;
its finite-jump cost does not have this `r^{-a}` blow-up. Hence this natural
cost cannot satisfy the desired global negative-generator inequality.
It must be modified near the angular region `|v|>>|x|^{1/(1+a)}`, for
example by an angular cutoff, before it can support a coupling argument.
No such repaired global inequality is supplied here.

The paired-intensity construction remains an available tool. The checked
objections above reject an omitted-compensator argument and one particular
cost, not all possible kinetic couplings.
