# Two signs, finite annuli and a quantitative test at the exact contrast

Write $b=2s$, $p=1+b$, $J_b(dw)=|w|^{-d-b}dw$ and
$D_w f=(f(x,v+w)+f(x,v-w))/2-f(x,v)$ at a common time.
Put $T=\partial_t+v\cdot\nabla_x$, $L_{b,k}f=\int kD_w f\,J_b(dw)$,
$L_b=L_{b,1}$ and $\langle Z\rangle=(1+|Z|^2)^{1/2}$.
Use the original problem
and the following repository references:

* O = `research/2026-12-13-characterization/proof/overlap.tex`,
  in particular §§1–2 and §§4–5.
* T-paper = `research/2026-12-13-thresholds/proof/thresholds.tex`,
  in particular §4.
* The quantitative comparison is related to the controlled profiles
  lemma in `research/2026-12-13-characterization/notes/connected.md`.
  Here the scale and the approximation error vary together, with
  observation at the prescribed pair and **no increase of contrast**.

Use the two launches $z_0=(0,0)$ and $z_1=(e_1,0)$, observed as
$(U,X_U)$ for independent uniform $U\in[1,2]$. Let $A_{b,K}$ be
the infimum of their common mass over the same even Borel row
$\lambda\le k\le\Lambda$ at the two launches, required to equal
$\lambda$ off a fixed closed velocity annulus $K$ of positive width
and positive inner radius. Put $K_N=\{1/N\le|w|\le N\}$, $N\ge2$.
By O, the estimate holds exactly when
$A_b=\lim_N A_{b,K_N}>0$. As in O, a pair where it fails
is called bad.

Constants below may be chosen uniformly on compact ranges
$0<a\le b\le c<2$ and $0<\lambda_-\le\lambda\le\Lambda\le\Lambda_+$,
in fixed dimension. The dependence on $K$ in the finite approximations
will be displayed.

## 1. An optimal binary feedback

Put $H=(\Lambda-\lambda)J_b(K)$, and let $S_u$ be the free kinetic
transition over duration $u$ with additive intensity $\lambda J_b$.
Choose Borel signs $h(t,x,v)\in\{-1,1\}$ and a Borel decision
$g(t,x)\in\{0,1\}$ supported at times in $[1,2]$.
For a bounded function $f$ put
$$
 B_h f(t,x,v)=(\Lambda-\lambda)
       \int_K h(t,x,v)\big(h(t,x,v)D_w f(t,x,v)\big)_+ J_b(dw).
$$
Use the unique bounded Borel solution of the backward integral equation
$$
 u(t)=\int_t^2 S_{r-t}\big(g(r)+B_hu(r)\big)\,dr.                    \tag{1}
$$
Time is part of the data of $h,g$. The Lipschitz constant of
$B_h$ is bounded by $2H$ in the sup norm, so successive substitution
converges by the factorial simplex estimate. Write $\delta u(0)$
for $u(0,z_0)-u(0,z_1)$.

**Theorem 1.** The following maximum is attained:
$$
                1-A_{b,K}=\max_{h,g}\delta u(0).                      \tag{2}
$$
A maximizing common row can be taken binary, with
$$
 k^u(t,z,w)=\lambda+(\Lambda-\lambda)1_K(w)
                              1_{\{h(t,z) D_w u(t,z)>0\}} .
$$
The signs may be chosen from the positive and negative parts of
a maximizing signed phase occupation and its observed projection.

**Proof.** For any Borel row $k$ put
$C_k f=\int_K(k-\lambda)D_w f\,J_b(dw)$.
The free formula (1) with $C_k$ in place of $B_h$ gives the expected
integral of $g$ under $k$. Indeed condition on the first extra
proposal with rate $H$. Before this time the transition is free.
Its instantaneous proposal transition, applied to any test $f$,
is $f+C_k f/H$ by symmetry. This gives the integral equation with
$e^{-H(r-t)}S_{r-t}$ instead of $S_{r-t}$ and $g+(H+C_k)u$ as
integrand, equivalent by the semigroup identity and Fubini. When
$H=0$ take the free equation. The same formula works with any
bounded Borel running source depending on time and phase.
Since $B_hu=C_{k^u}u$, (1) is realized by $k^u$ and $0\le u\le1$.

Let $\mu_k$ be the signed difference of the two phase laws for $k$,
integrated against Lebesgue time on $[0,2]$. Applying the same linear
formula with running source $g+B_hu-C_ku$ gives
$$
             \delta u(0)=\mu_k g+\mu_k(B_hu-C_ku).                    \tag{3}
$$
With $h=\operatorname{sgn}\mu_k$, the last integral is nonnegative
since the feedback attains the pointwise upper or lower extremum
according to that sign. Take $g$ to be the indicator of the positive
part of the observed signed projection of $\mu_k$. Then
$\mu_k g$ is one minus the observation overlap under $k$.
This proves (2) with a supremum in place of the maximum.

Here is a quantitative compactness estimate to obtain attainment.
Let $m_k^i(t,z)$ denote the individual phase density integrated in
time, extended by zero outside $[0,2]$. Such densities exist. Indeed,
at $t\ge\eta>0$ ignoring proposals on the final $\eta$ time units
costs at most $2H\eta$ in variation. The resulting law, from any
initial distribution at $t-\eta$, has a smooth density from the
free noise. Let $\eta\downarrow0$ at each fixed $t>0$ and use
absolute continuity of the joint measure by Fubini. Write
$$
 P=1+1/a,\qquad
 \varepsilon=\min\{1/(8P),a/4,1/4\}.
$$
For either individual density and any spacetime translation $y$
whose coordinates have absolute values at most $l$, $0<l\le1$,
$$
 \|\tau_y m_k^i-m_k^i\|_1\le C(1+H)l^\varepsilon,\qquad
 \int_{|z|>L}m_k^i\le C L^{-a}\quad(L\ge2).                           \tag{4}
$$

The tails follow from the maximal estimate of O §2. To check
translations put $\eta=l^{1/(8P)}$. The free density over duration
$\eta$ has full phase gradient in $L^1$ of norm at most
$C\eta^{-P}$. Indeed, after scaling by
$(\eta^{1+1/b},\eta^{1/b})$ the unit-duration noise from normalized
marks $|w|\le1$ has uniformly Schwartz density. Its exponent is the
integral of $1-\cos((\zeta+(1-u)\xi)\cdot w)$ against
$\lambda du\,J_b(dw)$ over $0\le u\le1$ and the small ball.
Restoring the tail costs a constant and gives a uniform lower bound
$c_1|(\xi,\zeta)|^a-C_1$ by scaling and compactness on the unit
sphere. First derivatives grow at most linearly, higher derivatives
are bounded, and Fourier inversion and integration by parts give
the claim. The remaining independent convolution cannot increase
the derivative norm. This proves the gradient bound, including
from arbitrary starting laws by averaging translations. In
particular the phase translation cost at $t\ge\eta$ is at most
$4H\eta+C l\eta^{-P}$.

For forward time translation $h'\le l$ on $\eta\le t\le2-h'$,
compare to the law with no proposals between $t-\eta$ and $t+h'$,
at cost $C H(\eta+l)$. From $t$ to $t+h'$ that law evolves by
shearing $x$ by $h'v$ and convolving with free noise. Restricting
the shear estimate to $|v|\le l^{-1/4}$ costs $C l^{a/4}$ in
tails and then $C l^{3/4}\eta^{-P}$ in gradient. The sheared
density still has gradient norm at most $C\eta^{-P}$. Free noise
larger than $l^{1/4}$ costs $C l^{1-c/4}$ by O §2 and otherwise
translation costs at most $C l^{1/4}\eta^{-P}$. The time boundaries
and omitted portion cost $C(\eta+l)$ after integration. These
estimates give (4) by the triangle inequality. All bounds with
$l$ bounded away from zero follow also by the total mass.

For fixed $K$, (4) implies strong $L^1$ precompactness of the
occupations, for instance by approximation by box averages on a
large compact set. Take a maximizing sequence and pass to such
limits for both occupations. Pass also to a weak-star subsequence
of multipliers in $L^\infty(dt\,dz\,J_b|_K)$, with the same bounds
and symmetry. The limits are the occupations of the limiting row.
Indeed for a bounded Borel spacetime source $f$ let
$u^0(t)=\int_t^2 S_{r-t} f(r)\,dr$. The one-launch identity for
(3) with the free row playing the role of the tested payoff gives
for each occupation $m_i$
$$
                 m_i f=u^0(0,z_i)+m_i C_k u^0.                      \tag{5}
$$
This passes to the limit by strong times weak-star convergence.
Uniqueness follows by iterating the identity for the difference
on the right. The map $f\mapsto C_k u^0$ iterated $j$ times costs
at most $(4H)^j/j!$ in sup norm. Thus overlap converges to that of
an eligible row by strong convergence of the projections. Applying
(3) to this row gives the asserted maximum and a binary optimizer.
The signed occupation selecting $h$ need not be unique. $\square$

## 2. Two-sided approximation of the finite-annulus optimum

Take a dyadic $l\in(0,1/16]$. For $h,g$ use signs on the regular
spacetime grids of side $l$ in their respective dimensions, inside
boxes of phase or position radius $L=\lceil l^{-1/4}\rceil$ in
the max norm and with the same time horizons as above. Fix defaults
outside, for example $h=1$ and $g=0$. Write $V_l(b,K)$ for the
maximum of $\delta u(0)$ over these finitely many choices.

**Theorem 2.** The exact maximum has the bounds
$$
        V_l(b,K)\le1-A_{b,K}\le V_l(b,K)+C(1+H)^2 l^\varepsilon.       \tag{6}
$$
For given computable parameters and $l$, the finite maximum can be
evaluated to arbitrary prescribed absolute accuracy.

For (6) take a maximizing occupation difference $\mu$ in (3).
Its density and the observed signed density are within
$C(1+H)l^\varepsilon$ in $L^1$ of their cell averages with
zero extension outside the boxes. This follows by averaging
translations over $[-l,l]^j$ in dimension $j$ at cost at most
$2^j$ times the maximum translation modulus in (4), and using the
tail there. For the observed density one integrates velocity first
and uses that $1,2$ lie on the time grid. Choose the signs and
decision from those averages. Errors in the decision cost at most
the indicated $L^1$ error. Where the phase sign is incorrect,
the absolute density is bounded by its difference from the signed
cell average. Thus the negative contribution in (3) costs at most
$2H$ times this $L^1$ error because $0\le u\le1$. This proves (6).
Its constant can be bounded using only the stable tail and density
estimates in (4). In the latter estimate one may use the integral
of the square of the linear frequency over $u\in[0,1]$, with lower
bound $1/16$ on the unit sphere, and the lower bound
$1-\cos v\ge v^2/4$ on $|v|\le1$ inside the radial symbol.
The derivative integrals in the Fourier estimate require only
finitely many polynomial moments against $\exp(-c_1|\xi|^a)$ in
the full frequency variables. All these bounds are effective on
compact rational parameter ranges.

For clarity, no oracle for the Bellman equation is needed.
Use $F_0(t)=\int_t^2 S_{r-t} g(r)\,dr$ and iterate
$$
 F_{j+1}(t)=\int_t^2 e^{-H(r-t)}S_{r-t}
              [g(r)+H F_j(r)+B_h F_j(r)]\,dr.                        \tag{7}
$$
The term $H F_j+B_h F_j$ is the proposal rate times the average
over the mark of the maximum or minimum of $F_j$ and the two-point
average $[F_j(v+w)+F_j(v-w)]/2$. Thus this term is $H$-Lipschitz
in sup norm. The iterates stay in $[0,1]$, and
$\|F_j-u\|_\infty\le (2H)^j/j!$ by iterating from the bound one,
or by the Poisson upper tail for more than $j$ proposals.

Here are details of evaluating a finite iterate. In each integral one
can drop durations below $\tau$ at cost $(1+H)\tau$. From a compact
set of starts, truncate the free displacement to a sufficiently large
box at a uniform cost given by O §2 and the factor $2(1+H)$.
On the remaining domain the free phase kernel has a computable
continuous density in the start, endpoint and duration. Fourier
inversion uses the explicit full exponent
$$
    c_{d,b}\lambda\int_0^u |\zeta+(u-v)\xi|^b dv,
 \qquad c_{d,b}=\int(1-\cos w_1)J_b(dw).
$$
For durations $\tau\le u\le2$ the inverse integral has an effective
integrable majorant by the same sphere lower bound and scaling as
in (4). The constant $c_{d,b}$ has effective tails from the
quadratic bound at zero and integrability at infinity. On finite
frequency boxes power functions and the integral in $v$ have
computable moduli uniformly for $b\in[a,c]$, by using a Hölder
power below $\min(a,1)$. This supplies finite quadrature and
uniform continuity bounds on every compact box. Work with the
absolute endpoint variables for the free transition. For the
output as a function of start and time, the only changes in
(7) after trimming are the integration endpoints, the kernel
and its scalar exponential weight. Boundedness of the integrand
and the kernel modulus therefore give an effective uniform
modulus of each $F_j$ on a compact set to any accuracy. For the
integration variables, split on all grid faces of $h,g$, so the
remaining variation uses only the continuous kernel and the
previous $F_j$ on an enlarged compact set (allowing marks in
$K$). Annulus boundaries can be enclosed with arbitrarily small
mark mass by elementary radial integration. These bounds give
recursive box quadrature with controlled total error for fixed
finite depth, including at $H=0$. This proves the computational
assertion.

In particular for $K_N$ the reciprocal mesh needed is bounded by
a polynomial in $N$ and the reciprocal precision on the compact
parameter ranges, since $H\le C N^c$. The number of sign patterns can still
be enormous. These estimates control the optimum at a fixed annulus,
not a uniform rate of convergence to the full optimum at good
parameters.

## 3. Uniform decay of the annulus minima on the bad set

**Theorem 3.** On the compact parameter ranges above, if the tuple
is bad, then for all sufficiently large $N$, uniformly on this bad set,
$$
 A_{b,K_N}\le C\sqrt{\frac{\log\log N}{\log N}}.                     \tag{8}
$$
The terminal phase overlap infimum with this same annulus is at most
$C(\log\log N)/\log N$. Both use the original ellipticity bounds.

### A normalized pair on a fixed strip

Fix $0<\gamma<\min(1,a)/8$, eventually small. Apply O §5 for a
sequence violating the uniform Euclidean bound at $\gamma/(1+b)$.
Here the parameters are fixed in the sequence. The following details
specify what is used from that argument.

O's backward blowup with distance
$$
 d_b((t,x,v),(t',x',v'))=
 \max\{|t-t'|^{1/b},|v-v'|,
    |x-x'-(t-t')(v+v')/2|^{1/(1+b)}\}
$$
gives $u_j$ on any preassigned bounded horizon and phase boxes of
radii $c_0 L_j$ tending to infinity. The oscillation between any
points in these boxes is bounded by $(1+o_j(1))(C d_b)^\gamma$
as in O §5.1. After the extension and annular selection there,
$|(T+L_{b,k_j})u_j|=o_j(1)$ on a slightly smaller box and
$|u_j|\le C/D_j$ globally, with $D_j^{-1}L_j^{-b}\to0$.
The reference origin has value zero. O §5.2 matches the two
launches by a background flag and obtains, at a common time
$t_j\in[2,3]$ and common velocity $v_j$, a signed gap
at least $1-C\gamma-o_j(1)$ between positions $x_{0,j},x_{1,j}$.
Here $v_j$ and the two positions are bounded uniformly. These last
constants use only the first three time units. More explicitly,
O's stopping argument discards a maximal-tail term $o_j(1)$,
bounds the expected excess over one by $C\gamma+o_j(1)$ using
a moment of order below $a$, and matches a probability bounded
below by a positive constant by flagging a fixed postvelocity ball.
The quasi-triangle constant, maximal tail bounds, postvelocity
minorization and the reciprocal of that probability can all be
bounded uniformly for the compact parameter ranges above.
No rate in $j$ is used here or below.

Let $r_j=|x_{1,j}-x_{0,j}|^{1/(1+b)}$. The same oscillation
bound gives
$$
 1-C\gamma-o_j(1)\le (1+o_j(1))(C r_j)^\gamma .
$$
Thus **both** $r_j$ and $1/r_j$ are uniformly bounded for small
$\gamma$ and sufficiently large $j$ at that $\gamma$, since
$(1-C'\gamma)^{1/\gamma}$ stays bounded below. Use a rotation
or reflection $O_j$ taking $e_1$ to the unit separation vector.
The horizon in O can be fixed larger than $3+2\sup_j r_j^b$ using
the a priori upper bound. Pull back by
$$
 (t,x,v)\mapsto
 (t_j+r_j^b(2-t),\ x_{0,j}+r_j^b(2-t)v_j-r_j^{1+b}O_jx,\ v_j+r_jO_jv).
$$
Subtract the value at $(2,0,0)$ and choose the sign so that the
result $F_j$ has positive gap at $(2,-e_1,0)$ relative to that
origin. The transformed equation and growth on $0\le t\le2$ are
$$
\begin{gathered}
 |TF_j-L_{b,\ell_j} F_j|=o_j(1),\qquad
 |F_j(z)-F_j(z')|\le(1+o_j(1))(C d_b(z,z'))^\gamma,\\
 |F_j(t,Z)|\le C\langle Z\rangle^\gamma,\qquad
 F_j(2,-e_1,0)\ge1-C\gamma-o_j(1).
\end{gathered}                                                         \tag{9}
$$
Here the first two estimates hold on a fixed smaller fraction
of the expanding boxes, $Z=(x,v)$ and $z=(t,Z)$. The third holds
on the same boxes. The transformed multiplier $\ell_j$ stays in
the prescribed bounds but its annulus is uncontrolled. The exterior
range $C/D_j$ (up to a bounded additive constant) still suffices to
discard tails beyond that box at an interior compact sender, at cost
$o_j(1)$. The time and position reflections give the forward sign
in (9).

### Fixing an annulus without enlarging the contrast

We give the quantitative version of the T-paper §4 comparison
needed here. Put $e=1/N$ and require
$$
               \log N\ge B\,\frac{\log(1/\gamma)}{\gamma}             \tag{10}
$$
for sufficiently large structural $B$. For fixed $\gamma,N$ and
large $j$, take a smooth guide $G$ by extending $F_j$ at both time
endpoints, multiplying by a phase cutoff between zero and one,
and convolving with a nonnegative unit mass mollifier at scale $e$.
The cutoff is one on $|Z|\le R_\gamma+2$ and zero beyond
$R_\gamma+3$, where $R_\gamma$ will be polynomial in $1/\gamma$.
Only values in (9) enter for large $j$.

Use the T-paper feedback with the actual bounds and the upper
cutoff $N$ as well. Namely let $d(q)$ be a smooth nondecreasing
switch from zero on $q\le0$ to one on $q\ge1$ and
$p_\eta(q)=q d(q/\eta)$ for $\eta=e^{1+b}$. Here $d(q)$ is a
scalar function, unrelated to dimension. Set
$$
 P^\pm w=\lambda L_b w\ \pm (\Lambda-\lambda)
                 \int_{K_N}p_\eta(\pm D_y w)\,J_b(dy)
$$
and solve
$$
 TW=\theta P^+W+(1-\theta)P^-W,\qquad
 \theta=d((G-W)/e),\qquad W(0)=G(0).
$$
As in §4.1 of the T-paper this has a bounded classical solution at
each fixed stage. The sheared finite-measure remainder remains
locally Lipschitz in the spatial derivative norms with linear
growth at order zero and linear dependence on the highest
derivative. All upper cutoffs only restrict that finite integral.
The right side is exactly $L_{b,k^W}W$ for a Borel even row with
the prescribed bounds and excess on $K_N$, using the two switches
$d(\pm D_y W/\eta)$. Uniformly in the stage
$|W(t,Z)|\le C\langle Z\rangle^\gamma$ by the growing barriers of
that section. The guide has this bound independently of its cutoff.

We claim $|W-F_j|\le\gamma$ on $[0,2]\times\{|Z|\le2\}$ for
all sufficiently large $j$. Choose a fixed
$q\in(\min(1,a)/4,\min(1,a))$ and
$\Psi=c_1\gamma\exp(C_q t)\langle Z\rangle^q$, with $C_q$ large
and $c_1>0$ small, so $\Psi<\gamma/4$ there and
$$
              T\Psi\ge c_1\gamma+\Lambda\int |D_y\Psi|J_b(dy).
$$
This follows by the bounded small-increment Hessian and the finite
large-mark $q$ moment. If the positive excess exceeds $\gamma$,
maximize
$$
 W(t,Z)-F_j(t,Z')-\Psi(t,Z)-k|Z-Z'|^2/2,\qquad k\ge1,
$$
over the strip with $Z'$ restricted to a sufficiently large ball.
The maximum exceeds $3\gamma/4$. By growth the maximizers obey
$|Z|+|Z'|\le R_\gamma$, with $R_\gamma=C\gamma^{-C}$ independent
of $e,k$ and of the restriction radius. Indeed
$c_1\gamma\langle Z\rangle^q+|Z-Z'|^2/2$ is bounded there by
$C(\langle Z\rangle^\gamma+|Z-Z'|^\gamma)$ and $q-\gamma$
has a fixed positive lower bound. Use this radius for the guide
and restrict $Z'$ to radius $2R_\gamma+2N$ inside (9).

Replacing $Z'$ by $Z$ bounds the penalty by
$F_j(t,Z)-F_j(t,Z')\le C|Z-Z'|^{\gamma/(1+c)}$ for distance at
most one. The growth bound first gives
$|Z-Z'|\le C\gamma^{-C} k^{-1/2}$. Choose
$k=\exp(B_1\log(1/\gamma)/\gamma)$ with sufficiently large
$B_1$ so that the penalty and the last value difference are below
$\min(c_1,1)\gamma/16$. On this same ball the guide differs from
$F_j$ by at most $C e^{\gamma/(1+c)}$ by (9), since conversion
from Euclidean to $d_b$ costs at most
$[C(1+R_\gamma)]^\gamma$ in the bound. This factor stays bounded.
Take $B$ large after $B_1$ to make the guide error below
$\gamma/16$. Thus $t>0$ and $P^-$ is active.

Differentiate along the two flights, from the left at the top time.
As in §4.2 of the T-paper the extra transport term
$k(v-v')\cdot(x-x')$ is bounded in absolute value by the penalty.
For $|y|\le e$, vary each velocity separately. This gives
$D_y W\le D_y\Psi+k|y|^2/2$ and $D_y F_j\ge-k|y|^2/2$.
For $e<|y|\le N$ simultaneous translation gives
$D_y W-D_y F_j\le D_y\Psi$. The minimum linear multiplier applied
to $D_y W$ is at most $\ell_j D_y W$ and smoothing costs at most
$(\Lambda-\lambda)\eta$ per mark. For $|y|>N$ use the growth
bounds up to the expanding box and the vanishing exterior cost
thereafter. Combining with the barrier gives
$$
 c_1\gamma/2\le C k e^{2-c}+ C e+
    C(1+R_\gamma)^\gamma N^{\gamma-a}+o_j(1).
$$
This is impossible on increasing $B$, decreasing $\gamma$ and
then taking $j$ large. Apply the same argument to $-W,-F_j,-G$
for the other excess. In that case $W<G-e$ so $P^+$ is active
and its negative is the lower smoothed operator on $-W$.
This proves the claim. There is no rate assumption on the
individual blowups for this step, because $j$ is taken large
only after $N$ and $\gamma$ are fixed.

### Terminal variation without a loss from the cutoff radius

Time reversal and reflection $U(t,x,v)=W(2-t,-x,v)$ give a
backward solution with annular row $k^W(2-t,-x,v,y)$. By O §2
its two expectations of the terminal payoff $G(0,-x,v)$ differ
by at least $1-C\gamma$ in the prescribed experiment. Instead of
using the total range on the cutoff ball, use the following bound
for any two terminal phase points $Z,Z'$:
$$
 |G(0,Z)-G(0,Z')|\le
  (1+o_j(1))\big[C(1+|Z|+|Z'|)\big]^\gamma .                           \tag{11}
$$
For contributing points of the guide convolution this follows
from (9), also comparing separately with the zero anchor at
$(2,0,0)$. Multiplication by either cutoff mixes the corresponding
value with zero, so the same diameter bound holds after weighting
and averaging. If one cutoff vanishes completely, only the bound
to the anchor is needed. This justifies (11) globally.

In any coupling of the two terminal states, the expectation of
the excess of the absolute payoff difference over one is
$O(\gamma)+o_j(1)$, by (11) and uniform boundedness of a fixed
positive moment below $a$ from O §2. For example
$w^\gamma-1\le\gamma w^\gamma\log w$ for $w\ge1$. Choose the
coupling matching their common part. Since the difference is zero
on that event, the terminal overlap is at most $C\gamma+o_j(1)$.
Consequently the annular terminal infimum is at most $C\gamma$.

O §4's square-payoff argument bounds observation overlap by a
structural constant times the square root of terminal overlap.
It holds at fixed annulus too, since the smooth compact excesses
in its proof can approximate any given annular row on its original
phase occupations **inside** the annulus. Trimming the boundaries
costs vanishing mark mass. Alternatively apply it directly after
such approximation at each stage. Thus $A_{b,K_N}\le C\sqrt\gamma$
whenever (10) holds. Taking
$\gamma=2B\log\log N/\log N$ for large $N$ proves (8).
$\square$

## 4. Exact limits and the shape question

Normalize $\lambda=1,\Lambda=R$ and write $A_N(b,R)=A_{b,K_N}$.
For each compact parameter range use for example $N_j=2^j$ and a
finite-grid approximation $a_j$ with
$|a_j-A_{N_j}|\le j^{-1}$ by Theorem 2. At each fixed pair
$$
  \text{bad}\quad\Longleftrightarrow\quad
                 a_j\le j^{-1/4}\text{ for all large }j
       \quad\Longleftrightarrow\quad
                 a_j\le j^{-1/4}\text{ infinitely often}.              \tag{12}
$$
Indeed the bad bound is $O(\sqrt{\log j/j})$, while a good pair
has $A_{N_j}\ge A_b>0$ by O. The decision in (12) is eventually
constant at each pair, including the critical ratio itself.
This does not give a stopping criterion for the first correct
decision.

For fixed $b$ one can test all $R=1+i/j$ with
$0\le i\le j^2$ at stage $j$, using bounds for the corresponding
finite parameter range, and take the least passing ratio or
$+\infty$ if none passes. These numbers converge to
$R_c(d,b/2)$ in the extended reals. Every fixed contrast below
$R_c$ has a positive full overlap, which by monotonicity
excludes every smaller sampled ratio for large $j$.
Any fixed contrast above finite $R_c$ has the bad bound, which
by monotonicity includes every larger sampled ratio for large
$j$. This proves both sides without any modulus of continuity
for $R_c$.

For the order shape fix $R$ and take a compact rational interval
$I\subset(0,2)$ containing all bad full orders in its interior,
possible by the positive endpoint criteria. Define
$$
      C_j=\{b\in I:A_{N_j}(b,R)\le j^{-1/4}\}.
$$
Each $A_N$ is continuous on $I$ by the uniform approximation
(6) and the finite-iterate construction (7), with all Fourier
and mark integrations continuous in $b$ after trimming. On a compact
subset of the good set the full overlap is uniformly positive.
Indeed the T-paper gives local uniform estimates by a finite cover,
and the positive implication in O §4 uses only these estimates
and the uniform tail, scaling and background bounds. Therefore
$C_j$ contain the bad set for all large $j$ by (8), and avoid
every compact subset of its complement eventually. If the bad set
is empty, $C_j$ are eventually empty. Otherwise they converge to
it in Hausdorff distance. The same conclusion holds for finite
unions of closed grid intervals by approximating $A_{N_j}$
uniformly within $1/j$ on each interval and using these approximations
in the threshold. Such grids are obtainable by the compact uniform
moduli in (6)–(7) for computable parameters.

For a nonempty bad set, its maximal missing interval length is
twice the limit of
$d_H(C_j,\operatorname{conv} C_j)$, since the convex hull is
Hausdorff continuous on nonempty compact subsets of the line.
The assertion of connectedness would require **zero** for this
limit for every fixed dimension and ratio. The estimates here
do not force that value. They quantify convergence at the bad
parameters and give matched upper and lower approximations at
fixed annulus, without a sharp numerical boundary or a proof of
connectedness.

## 5. What a large finite minimum certifies

Write $P_N$ for the terminal phase overlap infimum with annulus $K_N$
and $P$ for its full infimum. Here $\lambda,\Lambda$ again range over
the original compact block. Let $[\,\cdot\,]_\alpha$ denote the
Euclidean seminorm on the original core and $D(f)$ the data norm of O.

**Theorem 4.** There are structural constants $B,C_0,C_1,C_2>1$ and
$\gamma_*>0$ such that, for $0<\gamma<\gamma_*$ and $N$ satisfying
(10), either of the conditions
$$
                  P_N>C_0\gamma,\qquad
                  A_{b,K_N}>C_0\sqrt\gamma
$$
suffices to give all three estimates
$$
 [f]_{\gamma/(1+b)}\le C_1 N^\gamma D(f),\qquad
 P\ge C_1^{-1}N^{-C_2},\qquad
 A_b\ge C_1^{-1}N^{-C_2}.                                             \tag{13}
$$
Thus a finite minimum above the indicated threshold forces a
polynomial lower bound for the full overlap. For any fixed good
tuple the second condition eventually holds with
$\gamma=2B\log\log N/\log N$. The constants in this section are
structural bounds, with no numerical values asserted for a test
at a particular $N$.

### Finite normalization

Normalize $D(f)\le1$ and suppose a core pair violates the first
bound in (13). Follow O §5.1 on the capped set containing that pair.
For this paragraph only write $\rho$ for O's first zoom scale,
$D$ for its oscillation, and $L$ for the lesser boundary weight
divided by $\rho$. The weighted supremum $S$ from O satisfies
$S\ge c_0 C_1 N^\gamma$ since the weight has a uniform positive
lower bound on the core and
$d_b\le C |z-z'|^{1/(1+b)}$ there. Take a pair attaining
at least $(1-\gamma)S$. Then
$$
 2\ge D\ge (1-\gamma) S L^{-\gamma},\qquad
 L\ge N\left((1-\gamma)c_0 C_1/2\right)^{1/\gamma}.
$$
Choose $C_1$ so the parenthesis is at least two. In particular
$L\ge N 2^{1/\gamma}$ and
$$
             D^{-1}L^{-b}\le C N^{-\gamma}L^{\gamma-a}
                          \le C N^{-a}.
$$
Here and below we decrease $\gamma_*$ as needed. The growth bound
in O now has prefactor $(1-\gamma)^{-1}$ instead of $1+o_j(1)$.
The bounded-horizon residual is $O(N^{-a})$ by $\rho\le L^{-1}$
and the last display, using annular selection at precision
$N^{-a}$. No bound on the width of this selected annulus is used.
The cost of removing any of the exits in O §5.1 is $O(N^{-a})$.
Throughout (10), $N^{-a}=o(\gamma)$ uniformly as $\gamma\downarrow0$.

Consequently the stopped signed gap on the matched part in O §5.2
is at least $1-C\gamma$ after division by the fixed matched mass.
Indeed the excess-over-one estimate increases by only $O(\gamma)$
from the new prefactor, by the same moment bound. The second zoom
scale $r$ and $1/r$ are still bounded by fixed constants since
$(1-\gamma)(1-C\gamma)\le (C r)^\gamma$. In (9) we now have
residual $O(N^{-a})$, oscillation prefactor $(1-\gamma)^{-1}$,
and a box of radii at least $c_2 L$ with $c_2>0$ fixed.
It contains the comparison ball of radius $2R_\gamma+2N$ and
its mark translates of radius $N$ because $R_\gamma$ is polynomial
in $1/\gamma$ and $L/N\ge 2^{1/\gamma}$. Exterior tail costs at
bounded or $R_\gamma$-bounded senders are $O(N^{-a})$ by the same
estimate on $D^{-1}L^{-b}$. Thus the comparison contradiction of
§3 is unchanged, absorbing $O(N^{-a})$ instead of $o_j(1)$.
In (11) use prefactor $(1-\gamma)^{-1}$, again costing $O(\gamma)$
in expected excess. This gives $P_N\le C\gamma$ and
$A_{b,K_N}\le C\sqrt\gamma$. Choosing $C_0$ above both constants
proves the first bound of (13).

### A polynomial probability of reaching a small neighborhood

For every annular rule and either original launch, uniformly in
$0<\delta<1/2$, we claim
$$
      \mathbb P\{|X_1|,|V_1|\le\delta\}\ge c_3\delta^{C_3}.           \tag{14}
$$
We give the details to avoid a loss exponential in a power of
$1/\delta$ from imposing a small noise event for the whole time.

First consider any normalized start with $|x|,|v|\le1$ and duration
$h\in[1-2^{-a},1]$. There is a structural probability $m>0$ of
ending with $|X_h|\le2^{-(1+c)}$, $|V_h|\le1/2$. At
$t_1=h/4,t_2=3h/4$, the two marks
$$
      w_1=-(x+t_2 v)/(t_2-t_1),\qquad w_2=-v-w_1
$$
would end exactly at rest at zero. Their norms are bounded by a
fixed $M$. Choose small $\kappa>0$ and omit a mark of size
$\le\kappa$. Prescribe each other mark within $\kappa/4$ in both
time and velocity, using disjoint time windows inside the slab.
These choices have deterministic terminal error at most
$C(1+M)\kappa$ in each coordinate norm, which we take smaller
than $2^{-(1+c)}/4$. Exclude all other background marks and all
proposals of size greater than $\epsilon$ for a fixed
$0<\epsilon<\kappa/4$. The probability of the prescribed large
drivers, exactly one background mark in each required window,
is bounded below uniformly. Indeed each required window has
intensity at least
$\lambda_-(M+1)^{-d-c}|B_{\kappa/4}|\,\kappa/2$ with $M\ge1$,
and the total excluded and prescribed intensity is bounded by
$C\epsilon^{-c}$. Conditionally on these drivers the remaining
small-jump martingale has expected squared maximum at most
$C\epsilon^{2-c}$ by the argument of O §4. Its effect on position
is bounded by that same maximum in norm. Choosing $\epsilon$
sufficiently small gives conditional probability at least $1/2$
of an additional error at most $2^{-(1+c)}/4$. This proves the
uniform one-slab statement.

Set $r_n=2^{-n}$, $t_n=1-r_n^b$. On $[t_n,t_{n+1}]$ rescale
velocity by $r_n$, position by $r_n^{1+b}$ and time by $r_n^b$
about zero in phase. The normalized duration is $1-2^{-b}$.
The annular rule class with unrestricted annulus is invariant
under this scaling. Therefore given
$|X_{t_n}|\le r_n^{1+b},\,|V_{t_n}|\le r_n$, the probability of
the corresponding bounds at $n+1$ is at least $m$. Both starts
satisfy the initial bounds. Iterate until
$n=\lceil\log_2(1/\delta)\rceil$ and use the same step once more
on $[t_n,1]$ with normalized duration one. The success probability
is at least $m^{n+1}$, proving (14).

Finally take the backward solution in O §4 for a smooth rule,
any smooth compact terminal test of sup norm at most one and
terminal time in $[3/2,2]$. Use O's dilation to a strip of length
one ending at the comparison time one. The phase coordinate
changes are bounded uniformly on the compact parameter block.
The first estimate of (13), extended to the top by continuity,
gives difference at most
$C_1 N^\gamma(C\delta)^{\gamma/(1+b)}$ for the two time-one
states in (14), provided $C\delta<1/2$. Taking
$\delta=N^{-C_4}$ with a sufficiently large structural $C_4$
makes this at most one by (10). Thus every such pair of states
has conditional terminal overlap at least $1/2$, uniformly in
the specified terminal time. Independent comparison at time one
and (14) give terminal overlap at least
$c_3^2\delta^{2C_3}/2$. Projection and averaging over the indicated
half of the observation interval preserve at least half that lower
bound. O §2 extends it to the full infima. This completes (13),
increasing $C_1,C_2$ if necessary. $\square$
