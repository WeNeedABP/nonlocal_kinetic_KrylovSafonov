# A C1 convex Cantor-Hessian counterexample to Monge--Ampere separation

Author: `/root/backward_coupling`, 2026-10-25.

Status: complete geometric candidate, author-checked; separate review
requested. It strengthens SHM by removing all gradient jumps. It does not
construct an admissible kinetic law or establish a bounded kinetic cone
or uniform fourth velocity moments.

## CHM1. Atomless singular curvature and its upper approximants

Choose a compact null Cantor set `E` inside `(-1,1)`. Let `mu` be an
atomless singular probability measure on `[-2,2]`, with full support there
and `mu(E)>0`. For example, add positive summable multiples of Cantor
probabilities supported in a countable basis of open subintervals to a
positive multiple of a Cantor probability on `E`, then normalize.
Define

\[
 g(x)=\int (x-z)_+\,d\mu(z).
\]

Thus `g` is convex and C1, `g''=mu` is entirely singular, and `g'` is
strictly increasing on `(-2,2)`. Put `E_*=E union {-2,2}`.

For `0<theta<1`, modify `mu` separately within every complementary
interval `(a,b)` of `E_*`. Replace a point `z` there by the two locations

\[
 T_a(z)=(1-\theta)z+\theta a,\qquad
 T_b(z)=(1-\theta)z+\theta b
\]

with weights `(b-z)/(b-a)` and `(z-a)/(b-a)`, respectively. Leave
`mu|E_*` unchanged. Denote the resulting measure by `mu_theta`, and
define `g_theta(x)=int(x-z)_+ dmu_theta(z)`.

Both replacement maps are affine and injective. Consequently
`mu_theta` remains atomless and singular; its carrier is a countable
union of affine images of a null carrier of `mu`. The replacement
preserves total mass and first moment in each interval, because its
conditional mean is exactly `z`. Jensen's inequality gives

\[
 g_\theta\ge g,\qquad
 g_\theta=g,\quad g_\theta'=g'\quad\hbox{on }E_*.
 \tag{CHM1.1}
\]

For every `x` in a complementary interval the inequality is strict.
Indeed, for `z` in a sufficiently small neighborhood of `x`,
`T_a(z)<x<T_b(z)` and both weights are positive, so Jensen's inequality
for the hinge at `x` is strict. Full support gives that neighborhood
positive `mu` mass.

As `theta` tends to zero, the replacement moves every point by at most
`4theta`. Since `mu` is atomless, its distribution function is uniformly
continuous; hence `g_theta'->g'` uniformly, and also `g_theta->g`
uniformly on compact intervals. Fix a sequence `theta_n->0` and write
`g_n=g_theta_n`. All these functions are C1 convex with purely singular
second derivatives.

## CHM2. A singular convex extension with a prescribed quadratic trace

Let

\[
 K_n=\{x\in[-1,1]:\operatorname{dist}(x,E)\ge1/n\}.
\]

Whenever this set is nonempty, `min_Kn(g_n-g)>0`. Choose numbers
`epsilon_n>0` and `delta_n>0` tending to zero so that

\[
 \epsilon_n+\delta_n^2/4
 <\tfrac12\min_{K_n}(g_n-g)
 \tag{CHM2.1}
\]

for every nonempty `K_n`. Empty initial sets impose no restriction.
Take a shifted grid of mesh `delta_n` covering `[-3,3]`, using grid
points in `[-4,4]`, and define

\[
 F_n(t)=\max_{a\in A_n}(2at-a^2)-\epsilon_n.
\]

The shifts can be chosen so that all grid points in the finite sets
`A_n` are distinct across different levels; at the nth step only
finitely many values of the shift are prohibited. On `|t|<=3`,

\[
 \epsilon_n\le t^2-F_n(t)
       \le\epsilon_n+\delta_n^2/4.
 \tag{CHM2.2}
\]

Set

\[
 U(t,x)=\sup_{n\ge1}[F_n(t)+g_n(x)].
 \tag{CHM2.3}
\]

All branches are convex with uniformly bounded gradients on the working
rectangle, so `U` is finite, convex, and locally Lipschitz. On
`|t|<3, x in E`,

\[
 U(t,x)=t^2+g(x).
 \tag{CHM2.4}
\]

At every `x in (-1,1)\setminus E`, CHM2.1 gives a level strictly above
`t^2+g(x)`. Since the large-level tail converges uniformly on compact
sets to that baseline, only finitely many levels can maximize locally.
Thus off `E`, `U` is locally a finite maximum of functions

\[
 2at-a^2-\epsilon_n+g_n(x).
 \tag{CHM2.5}
\]

At a point with `x in E`, any maximizing levels in a sequence approaching
the point must tend to infinity: each fixed level stays below the
baseline by the strictly positive `epsilon_n`, and `g_n-g` vanishes
at that point. The branch gradients then tend to `(2t,g'(x))`, by
CHM2.2 and uniform convergence of `g_n'`. Equivalently, sandwiching
the value between the baseline and the high-level branches gives its
first-order expansion. Hence `U` is differentiable at every such point,
with

\[
 \nabla U(t,x)=(2t,g'(x)),\qquad x\in E.
 \tag{CHM2.6}
\]

Off `E`, two distinct branches can tie only on a C1 graph
`t=gamma(x)`: their t-slopes are different by the grid construction.
There are countably many such graphs. Each branch has Hessian carried
by `R times S_n`, where `S_n` is a null carrier of `g_n''`.
Away from the tie graphs the maximizing branch is locally unique.
It follows that the Hessian of `U` is carried by the union of the
countably many tie graphs and

\[
 \mathbb R\times S,
 \qquad S=E\cup\bigcup_n S_n,
 \quad |S|=0.
 \tag{CHM2.7}
\]

In particular its entire Hessian is singular. Its possible gradient
discontinuities lie only on the countably many tie graphs; there are
none on `E`.

## CHM3. A singular time convolution removes every gradient jump

Choose an atomless probability `rho` supported on a compact null Cantor
set `C` inside `(-1/10,1/10)`, and define on the smaller rectangle
`|t|<2, |x|<1`

\[
 V(t,x)=\int U(t-a,x)\,d\rho(a).
 \tag{CHM3.1}
\]

This is convex. At a fixed `(t,x)`, only countably many translation
parameters can put `(t-a,x)` on a tie graph. Thus `U` is differentiable
there for `rho`-a.e. parameter. Bounded difference quotients and dominated
convergence give
`nabla V=int nabla U(t-a,x) d rho(a)`.

For a sequence `(t_k,x_k)->(t,x)`, at each of these differentiability
points every bounded subgradient of the convex function `U` at nearby
points converges to its unique gradient. Dominated convergence therefore
also makes `nabla V` continuous. Thus `V` is C1 throughout the working
rectangle.

Its Hessian is the positive-measure average of translated Hessians of
`U`. The fixed carrier `R times S` in CHM2.7 is unchanged. The translates
of a tie graph are contained in

\[
 \{(t,x):t-\gamma(x)\in C\},
\]

a planar null set by Fubini in the t variable. There are only countably
many graphs. Hence the entire Hessian of `V` remains singular. Since
`nabla V` is continuous, this singular Hessian has no jump part.
In particular every spatial Hessian slice `D_x V_x(t,.)` is atomless.

## CHM4. Its Cantor Hessian and Monge--Ampere measure share a component

Write `bar a=int a d rho(a)` and `c_rho=int a^2 d rho(a)`.
For `x in E`, CHM2.4 and CHM2.6 give

\[
 V(t,x)=t^2-2\bar a t+c_\rho+g(x),
 \qquad
 \nabla V(t,x)=(2(t-\bar a),g'(x)).
 \tag{CHM4.1}
\]

For each fixed t, the two continuous BV functions `V_x(t,.)` and `g'`
coincide on `E`. Locality of the one-dimensional BV derivative on their
zero-difference set gives

\[
 D_{xx}V\lfloor(I\times E)=dt\,\mu\lfloor E.
 \tag{CHM4.2}
\]

This locality can also be seen directly by subtracting the derivative
masses in the complementary intervals from those in intervals with
endpoints in `E`. Continuity removes endpoint atoms. The derivatives in
the t direction, `D_t V_x` and `D_t V_t`, have the usual BV slicing in x
against Lebesgue measure; they give zero mass to `I times E` because E
is null. Consequently

\[
 D^2V\lfloor(I\times E)
       =e_x\otimes e_x\,dt\,\mu\lfloor E.
 \tag{CHM4.3}
\]

On the other hand, `g'` is a continuous strictly increasing distribution
function and sends its Stieltjes measure `mu` to Lebesgue measure on its
range. For every Borel `A subset E` and interval `I` compactly contained
in `(-2,2)`, the gradient image in CHM4.1 is a product, so

\[
 MA(V)(I\times A)
 =\mathcal L^2(\nabla V(I\times A))
 =2|I|\,\mu(A).
 \tag{CHM4.4}
\]

The identities on rectangles identify the corresponding restricted
measures. Thus `MA(V)` and the entirely singular, jump-free Hessian of
the C1 convex function V share the nonzero component
`dt mu|E`. The proposed C1/Cantor-only mutual-singularity statement is
false in general.

## CHM5. Scope still not supplied

Unlike SHM's explicit shear, this construction has not been shown to
place every Hessian direction in a uniformly bounded kinetic cone.
Although its spatial Hessian slices are atomless, no uniform fourth
velocity moment, actual martingale representation with the target jump
law, or bounded score-source equation is asserted. Those are additional
restrictions of the kinetic task. The result refutes the generic
convex-geometric implication, including its C1/no-spatial-atoms version;
it is not a counterexample to the requested Holder estimate.
