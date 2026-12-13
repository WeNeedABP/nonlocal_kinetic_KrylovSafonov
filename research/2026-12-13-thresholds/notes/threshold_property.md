# The critical ellipticity ratio and the closed set of failing orders

**13 December 2026.** Write $\sigma=2s$, $R=\Lambda/\lambda$ and
$T=\partial_t+v\cdot\nabla_x$. Use $D,Q$ from the original problem
and $Q_*=(1/2,1)\times B_{1/2}\times B_{1/2}$. A good tuple means
the requested positive Euclidean Hölder exponent and uniform finite
constant exist. A bad tuple is one for which they do not.

## 1. Result

There is a function $R_c(d,s)\in[1,\infty]$ with the following properties.

1. The tuple is good **if and only if** $R<R_c(d,s)$. In particular
   a finite critical ratio is bad, including equality.
2. The function is nonincreasing in $d$ and lower semicontinuous in $s$.
   The constants and some positive exponent work locally uniformly
   at every good point of the parameter space with $d$ fixed.
3. Formula (4) below gives $R_c$ by countably many explicit scalar
   tests. These involve no unknown PDE solution, coefficient or
   regularity estimate.

This gives exact upper and lower order boundaries by the sublevel
sets of a single function. It does not assert that its sublevel sets
in $s$ are intervals. The distinction matters since an intermediate
band of bad orders can coexist with two separated bands of good orders.
The last section spells out what follows with the earlier positive
results and the new counterexamples.

Use the usual interior classical regularity as in the repository's
NLB and FVO blowup arguments. The precise local uses are bounded first
derivatives on compact subsets for each individual solution, continuous
transport derivative, and continuity of the local paired extremal
integrals there. For example, continuous second velocity derivatives
suffice for the last use. More generally a locally uniform integrable
bound on the paired increments against the stable measure suffices.
For $\sigma<1$ local first derivatives alone give this bound. No
uniform derivative estimate, exterior regularity, or continuity of
the given kernel or source is used. We work with essential data norms.
The proof does not assert equivalence for an interpretation of
"classical" as a merely almost everywhere equation with only
conditional principal values and no local classical control of the
paired integrals.

The fixed-order viscosity argument in this repository appears in FVO
(27 October) and TVA (27 October, second investigation). The proof
below gives the needed joint version directly. It uses the weighted
rescaling of FVO and a variant of the TVA value-dependent equation.
We compare it to the target by doubling variables and do not require
separate regularizations of the two viscosity inequalities.

## 2. The tests

First normalize the bounds to $1,R$. To see that this is legitimate,
assume an estimate for $a,aR$ and take an input with bounds $b,bR$.
At the later point $(t_0,x_0,v_0)$ of a pair in $Q_*$ put

$$
 g(t,x,v)=f(t_0+\ell(t-1),\ x_0+\ell(t-1)v_0+\ell r x,\ v_0+rv),
 \qquad \ell=(a/b)r^\sigma.
$$

Choose $r,\ell\le1/8$. This maps the unit equation region inside the
original one and retains all receiving velocities. The new multiplier
is the old multiplier at increment $rw$ times $\ell r^{-\sigma}=a/b$.
The new source is the pullback times $\ell$. Both points of any
sufficiently close pair are in the transformed core, with its top face
included by continuity. The inverse affine map is uniformly Lipschitz
in the centers. Larger separations cost only the supremum bound.
This works in both directions and uniformly on compact parameter
ranges with $a,b$ positive and $0<\sigma<2$.

Fix once and for all a smooth velocity cutoff $0\le\chi\le1$, equal
to one on $B_2$ and zero outside $B_3$. Let $\mathcal P$ consist of
$\chi(v)p(t,x,v)$ for all polynomials $p$ with rational coefficients.
For $\phi\in\mathcal P$ define, at $z=(t,x,v)$,

$$
 \Delta_w\phi=\phi(t,x,v+w)+\phi(t,x,v-w)-2\phi(z),
 \quad
 A=\tfrac12\int(\Delta_w\phi)^+\,d\nu,\quad
 B=\tfrac12\int(\Delta_w\phi)^-\,d\nu,\quad
 d\nu=|w|^{-d-\sigma}\,dw .
$$

The two nonnegative parts use $r^-=\max(-r,0)$. The interval of possible
operator values at $z$ is

$$
 [M^-\phi,M^+\phi]=[A-RB,RA-B].
 \tag{1}
$$

Indeed each endpoint is realized by putting the higher coefficient
on one of the two signs, and intermediate values by convex interpolation.
All choices are increment-even. Projecting $T\phi$ to this interval
and interpolating, with the lower endpoint used if they coincide,
gives a measurable row on the unit cylinder. The least possible absolute
residual is

$$
 E_R(\phi)=\max(0,T\phi+B-RA,A-T\phi-RB).
 \tag{2}
$$

These quantities extend continuously to $\overline Q$. Define
$S_n(\phi)=[\phi]_{C^{1/n}(Q_*)}$ for integers $n\ge2$ and
$H_n(\phi)=S_n(\phi)/n-\|\phi\|_{L^\infty(D)}$. Discard tests with
$H_n\le0$. For all others set

$$
 r_n(\phi,s)=\max\left\{1,\
 \sup_{\overline Q}\frac{T\phi+B-H_n}{A},\
 \sup_{\overline Q}\frac{A-T\phi-H_n}{B}\right\}.
 \tag{3}
$$

A zero denominator means $+\infty$ for a positive numerator and
$-\infty$ otherwise. Equivalently $r_n$ is the least ratio at
which $\|E_R(\phi)\|_\infty\le H_n$, with $+\infty$ if impossible.
The pointwise inequalities can be tested on a rational dense set by
continuity before division. The formula is

$$
 \boxed{\displaystyle
 R_c(d,s)=\sup_{n\ge2}\ 
 \inf_{\phi\in\mathcal P,\ H_n(\phi)>0} r_n(\phi,s).}
 \tag{4}
$$

Empty infima are infinite. This is an exact variational description.
No finite termination or rate of computation is claimed.

The main step needed below is the following transfer.

**Transfer lemma.** At $(\sigma,R)$ suppose some $0<\beta<1$ and
finite $C$ satisfy

$$
 [\phi]_{C^\beta(Q_*)}\le
 C\big(\|\phi\|_{L^\infty(D)}+\|E_R(\phi)\|_{L^\infty(Q)}\big)
 \qquad(\phi\in\mathcal P).
 \tag{5}
$$

Then the target holds with some positive exponent and common constant
for all $(\sigma',R')$ in a relative neighborhood of $(\sigma,R)$,
at bounds $1,R'$.

The reverse implication at a single tuple is immediate by (1)–(2).
Before proving the lemma, let us finish the parameter argument.
For $R<R_c$ choose $n$ with the infimum in (4) larger than $R$.
Then (5) holds with $\beta=1/n$ and $C=n$, by the equivalence in (3)
and the discarded case. Conversely, for $R>R_c$ there is a test for
every $n$ with
$S_n\ge n(\|\phi\|_\infty+\|E_R(\phi)\|_\infty)>0$.
Any estimate with exponent $\beta>0$ would bound the same quotients
uniformly for $1/n<\beta$ by the diameter bound. Thus $R>R_c$ is bad.
If a finite $R_c$ were good, the lemma would give good ratios above it.
This settles equality. The lemma gives openness jointly and hence
lower semicontinuity, since $\{s:R_c(d,s)>R\}$ is open for each $R\ge1$.

For dimension monotonicity, suppose the estimate holds in dimension
$D'>d$ and lift the low-dimensional polynomial tests and their
realizing rows via projection $\pi$ onto the first $d$ coordinates.
Use the multiplier

$$
 c^{-1} k(t,\pi x,\pi v,\pi w),\qquad
 c=\int_{\mathbb R^{D'-d}}(1+|y|^2)^{-(D'+\sigma)/2}\,dy
$$

and value $1/c$ at $\pi w=0$. Passive integration of the stable kernel
gives the factor $c$. Fubini applies to the absolutely integrable
centered differences of each smooth test. The lifted solution and
source retain their bounds and the transport commutes with projection.
The assumed estimate, rescaled to $1/c,R/c$, implies (5) on points with
zero passive coordinates. The transfer lemma gives the estimate in
dimension $d$. This proof uses no regularity of a general lifted
principal value at a cylindrical cutoff.

## 3. Compactness if transfer fails

Fix $0<\sigma_-<\sigma<\sigma_+<2$ and

$$
 0<\gamma<\min(1,\sigma_-)\min(\beta,1).
$$

If the lemma is false, one can choose $\sigma_j\to\sigma$ in this
interval, $R_j\to R$, and individual classical solutions $f_j$ at
these parameters with data norms summing to at most one and
unbounded seminorms at Euclidean exponent $\gamma/(1+\sigma_+)$.
Indeed otherwise that exponent works in a neighborhood. Clip the
exterior to $[-1,1]$ if needed. This changes nothing in the continuous
equation region. By Fubini it leaves the equation valid at almost
every source, which is sufficient below.

For $a\in[\sigma_-,\sigma_+]$ use the symmetric distance

$$
 d_a(z,z')=\max\left\{|t-t'|^{1/a},\,|v-v'|,\,
 |x-x'-(t-t')(v+v')/2|^{1/(1+a)}\right\}.
$$

It is invariant under the translation
$z_0\circ z=(t_0+t,x_0+x+t v_0,v_0+v)$ and scales by $r$ under
$\delta_r^a z=(r^a t,r^{1+a}x,rv)$. It satisfies a quasi-triangle
bound with common constant $C_0$. In a concatenation of two increments
the corrected spatial displacement differs from the sum by terms
bounded by the time length of either times the velocity length of the
other, at most a constant times the sum of distances to the power
$1+a$. The time powers also obey a uniform quasi-triangle bound.
On bounded sets the distances at small separation are bounded by
$C|z-z'|^{1/(1+\sigma_+)}$.

Set $E=(1/4,\infty)\times B_{3/4}\times B_{3/4}$ and
$b_a(z)=\min(1,\inf_{z'\notin E}d_a(z,z'))$. This is uniformly
positive on $Q_*$. If $d_a(z,z')<b_a(z)/(2C_0)$ then
$b_a(z')\ge b_a(z)/(2C_0)$, by the quasi-triangle bound. For each $j$
choose a cap $t_j<1$ high enough to include an offending pair in
$Q_*$. On $E\cap\{t\le t_j\}$ let $S_j$ be the supremum over distinct
pairs of

$$
 \min(b_a(z),b_a(z'))^\gamma
 \frac{|f_j(z)-f_j(z')|}{d_a(z,z')^\gamma},\qquad a=\sigma_j .
$$

We have $S_j\to\infty$ along a subsequence. Each is finite since on the
compact closure the individual first derivatives bound the differences
by $C_j d_a^{\min(1,\sigma_-)}$ at distance at most one. Choose pairs
attaining at least half the supremum. Let $z_j$ be their later point,
$r_j$ their distance, $b_j$ their lesser weight and $D_j$ their
absolute value gap. Then

$$
 D_j\ge \tfrac12 S_j(r_j/b_j)^\gamma,\qquad
 L_j=b_j/r_j\to\infty .
$$

Define on the expanding backward region

$$
 u_j(z)=\frac{f_j(z_j\circ\delta_{r_j}^{a}z)-f_j(z_j)}{D_j}.
$$

For $t\le0$ and $d_a(z,0),d_a(z',0)\le cL_j$ with small common $c$,
the original points are below the cap and have weight at least
$b_j/(2C_0)$. Thus

$$
 |u_j(z)-u_j(z')|\le C d_a(z,z')^\gamma,\quad
 u_j(0)=0,\quad
 \|\widetilde h_j\|_\infty\le r_j^a/D_j\le2/S_j .
 \tag{6}
$$

The kernel multiplier bounds are unchanged. The second rescaled
anchor has distance one and absolute value one. Local uniform
subsequential convergence on $t\le0$ therefore gives a continuous
nonconstant $u$ with $u(0)=0$ and
$|u(z)|\le C d_\sigma(z,0)^\gamma$.

For centers in any fixed compact region and $|w|\le c' L_j$, the
rescaled receiving values are bounded by $C(1+|w|^\gamma)$ by (6).
For larger marks use $2/D_j$. Their contribution is at most
$C D_j^{-1}L_j^{-a}\to0$. In particular for $K\ge1$ fixed the
limsup of the absolute operator cost of marks outside $B_K$ is at most
$C K^{\gamma-\sigma_-}$. All these estimates include the full receiving
tail.

It follows that on $t<0$

$$
                M^-u\le Tu\le M^+u
 \tag{7}
$$

in the following viscosity sense. At an upper contact of a smooth
function, use its transport derivative and insert its second difference
only on a sufficiently small velocity ball, retaining $u$ outside,
to test the upper inequality. At a lower contact use the lower one.
Indeed, on a fixed compact region and for $K$ fixed, the inner integrals
up to $K$ at each sufficiently large stage have only interior classical
receivers. The almost everywhere extremal inequalities with these
integrals, the uniform bound on the remaining tail and the essential
source bound hold everywhere there by continuity of their left and
right sides. For a strict upper contact of the limit take local maxima
of the differences from the test at approximating stages. They converge
to that contact. The transport derivatives agree there and the inner
second differences up to a small fixed radius are bounded above by the
test differences. Pass to the limit on this small ball by the quadratic
bound, using $\sigma_+<2$, and up to $K$ by uniform convergence on
compact sets. Now send $K$ to infinity using the tail estimate.
The lower case follows by sign change. Adding a vanishing strict
quadratic penalty and then removing it handles non-strict contacts.

## 4. Approximating an entire viscosity solution on a time strip

The following construction at the single fixed $(\sigma,R)$ is the
step transferring (5) to the limit. Suppose $U$ is continuous on
$[0,1]\times\mathbb R^{2d}$, satisfies (7) for $0<t<1$, and

$$
             |U(t,Z)|\le C_1\langle Z\rangle^\gamma,
 \quad Z=(x,v),\quad \langle Z\rangle=(1+|Z|^2)^{1/2}.
 \tag{8}
$$

We produce classical solutions $w_e$ of admissible homogeneous
equations on this strip, converging to $U$ locally uniformly for
$t<1$, with a common bound $C_2\langle Z\rangle^\gamma$ depending
only on the fixed parameters and $C_1$.

Choose smooth $G_e$ compactly supported in phase for each $0<e<1$
with $G_e\to U$ locally uniformly through the endpoints and
$|G_e|\le C\langle Z\rangle^\gamma$ uniformly. Extension by endpoint
values in time followed by large phase cutoffs and mollification gives
this. Take $b:\mathbb R\to[0,1]$ smooth nondecreasing, zero on
$(-\infty,0]$, one on $[1,\infty)$, and $p_\eta(q)=q b(q/\eta)$
with $\eta=e^{\sigma+1}$. Then
$0\le q^+-p_\eta(q)\le\eta$. Let
$Lw=\tfrac12\int\Delta_j w\,d\nu(j)$ and

$$
 P^\pm_e w=Lw\ \pm\ \tfrac{R-1}{2}
       \int_{|j|>e}p_\eta(\pm\Delta_j w)\,d\nu(j).
$$

For $\theta=b((G_e-w_e)/e)$ solve

$$
 Tw_e=\theta P^+_e w_e+(1-\theta)P^-_e w_e,\qquad
 w_e(0)=G_e(0).
 \tag{9}
$$

This is exactly an allowed linear equation at its current argument.
The multiplier is

$$
 1+(R-1){\bf1}_{|j|>e}
  \{\theta b(\Delta_j w_e/\eta)+(1-\theta)b(-\Delta_j w_e/\eta)\}.
$$

It is even and lies in $[1,R]$ at every sender and every nonzero mark.
At a positive excess $w_e>G_e$ the lower operator is active and at a
negative excess $w_e<G_e-e$ the upper operator is active.

### 4.1 Existence and growth

Here are details of solvability, to avoid any assumption about
regularity for measurable coefficients. Shear by $y=x-tv$, writing
$W(t,y,v)=w_e(t,y+tv,v)$. The time derivative becomes the transport
derivative. Jumps become translations by $D_t j=(-tj,j)$. In these
variables denote the baseline operator by $\mathcal A_t$ and the
remaining nonlinear part by $N_t(W)$.

The evolution $S(t,r)$ of $\mathcal A_t$ is averaging over translations
by the sum of $D_l j$ on $r<l\le t$ with Poisson intensity
$dl\,d\nu(j)$, summing small jumps on symmetric annuli. The small
series converges in $L^2$ by independence, centering and the bound
$C\int_{|j|\le a}|j|^2d\nu\le C a^{2-\sigma}$. Large jumps have finite
count. These averages compose by independent increments, contract
the supremum norm and commute with spatial derivatives. They are
strongly continuous on the spaces $X^m$ of functions with bounded
uniformly continuous derivatives through order $m$, in the sum of the
supremum norms, by continuity of the translation law in probability.
For $F\in X^{m+2}$,

$$
 S(t,r)F-F=\int_r^t\mathcal A_l S(l,r)F\,dl
$$

in $X^m$. To see this, first truncate the small jumps. Conditioning
on zero or one mark over a vanishing time interval gives the formula
for the bounded finite-rate generator. Then the omitted generator
on $X^{m+2}$ costs at most $C a^{2-\sigma}$ times the norm by the
centered difference bound and the averages converge on $X^{m+2}$
by the variance estimate. Strong continuity of $\mathcal A_l$ on
fixed inputs from $X^{m+2}$ into $X^m$ follows by dominated convergence.

The remainder uses only the finite measure on $|j|>e$. The sheared
$G_e$ is time-continuous in all $X^m$ by compact phase support. The
translations of a fixed input by $D_t j$ are strongly continuous at
each $j$. Thus $N_t$ acts continuously in time on fixed inputs,
is locally Lipschitz on $X^m$ uniformly in time for fixed $e$, and
$\|N_t(W)\|_{X^0}\le C_e\|W\|_{X^0}$, since $0\le\theta\le1$ and
$|p_\eta(q)|\le |q|$. The integral equation

$$
 W(t)=S(t,0)W(0)+\int_0^t S(t,l)N_l(W(l))\,dl
$$

has a unique local solution by contraction on bounded balls of
continuous $X^m$-valued paths. It extends to the whole strip. For
$m=0$ the stated linear growth and Gronwall give a uniform bound for
the interval of existence. At each higher order, differentiating the
integrand by the ordinary chain rule gives a bound
$C_{e,m}(1+\|W\|_{X^m})$ when the lower norms are bounded, since
the highest derivative occurs linearly. Gronwall and the local
lifespan depending only on the norm bound give continuation by
induction. The solutions agree by uniqueness in $X^0$. Differentiating
the integral equation using the preceding identity with two extra
derivatives gives the classical equation. In particular after undoing
the shear $w_e$ is $C^1$ in time and smooth in phase, with continuous
mixed derivatives using one time derivative on every compact phase set.

For $0<q<\min(1,\sigma)$ put $F_q(Z)=\langle Z\rangle^q$.
Then

$$
 |v\cdot\nabla_x F_q|+\tfrac R2\int|\Delta_j F_q|\,d\nu(j)
 \le C_q F_q .
 \tag{10}
$$

The Hessian is bounded for small increments, and for $|j|>1$ use
$F_q(Z+(0,j))\le C(F_q(Z)+|j|^q)$. A sufficiently large constant
times $\exp((C_\gamma+1)t)F_\gamma$ is a strict supersolution for
every allowed multiplier and dominates the initial values. Its
negative gives a subsolution. Comparison follows directly by taking
a positive maximum of the difference on the strip, which is attained
because each fixed $w_e$ is bounded and the barrier grows at infinity.
There the transport derivative is nonnegative and the linear jump
operator on the difference is nonpositive, also allowing the left
derivative at time one. This proves the asserted uniform growth.

### 4.2 Convergence by comparing at the same time

Fix $\gamma<q<\min(1,\sigma)$ and define

$$
 \Psi(t,Z)=a\exp((C_q+1)t)F_q(Z)+a/(1-t),\qquad a>0.
$$

It satisfies
$T\Psi\ge a+\tfrac R2\int|\Delta_j\Psi|\,d\nu(j)$ by (10).
Suppose along $e\downarrow0$ that $w_e-U$ exceeds a fixed positive
number somewhere on a fixed compact set with $0\le t<1$. Choose $a$
small so that for every $k\ge1$ the maximum of

$$
 w_e(t,Z)-U(t,Z')-\Psi(t,Z)-\tfrac k2|Z-Z'|^2,
 \qquad Z=(x,v),\quad Z'=(x',v'),
 \tag{11}
$$

is at least a fixed $m>0$ along this sequence. This follows by setting
$Z'=Z$ initially. All maximizing triples stay in a common compact set
with $t<1$ by (8), the uniform growth bound, and $q>\gamma$. In
detail $F_\gamma(Z')\le C(F_\gamma(Z)+|Z-Z'|^\gamma)$ and the
quadratic absorbs the second term. Comparing the maximum to $Z'=Z$
at the same $(t,Z)$ gives

$$
 \tfrac k2 |Z-Z'|^2\le U(t,Z)-U(t,Z').
$$

Consequently the squared penalty tends to zero as $k\to\infty$
uniformly in $e$, by uniform continuity of $U$ on this compact set.
Fix $k$ so large that $k|Z-Z'|^2<a/4$ and
$|U(t,Z)-U(t,Z')|<m/4$. For all sufficiently small $e$ the maximum
has $t>0$ since $w_e(0)=G_e(0)$, and $w_e(t,Z)>G_e(t,Z)+m/2$.
The operator in (9) at this point is $P^-_e$.

At the maximum $w_e$ has phase gradient
$\nabla_Z\Psi+k(Z-Z')$. For $U$ use the lower test

$$
 (l,Y)\longmapsto w_e(l,Z)-\Psi(l,Z)-\tfrac k2|Z-Y|^2
                     -\max(11)
$$

with $Z$ fixed. It is $C^1$ in time and smooth in phase, which
suffices for the patched test (or approximate its time function
in $C^1$ and take strict contacts). Its transport derivative at
$(t,Z')$ is
$\partial_t w_e(t,Z)-\partial_t\Psi(t,Z)+k v'\cdot(x-x')$.
Denote by $M^-_{\rm patch}U$ the lower extremal using this test on
$|j|\le e$ and the actual $U$ elsewhere. Subtracting the viscosity
lower inequality from (9) gives

$$
 T\Psi+k(v-v')\cdot(x-x')
 \le P^-_e w_e(t,Z)-M^-_{\rm patch}U(t,Z').
 \tag{12}
$$

For $|j|\le e$ the maximum in the unprimed variables gives
$\Delta_j w_e\le\Delta_j\Psi+k|j|^2$. The primed lower test has
second difference $-k|j|^2$. The contribution of this ball to the
right side is bounded above by
$\tfrac R2\int_{|j|\le e}|\Delta_j\Psi|\,d\nu+C k e^{2-\sigma}$.
For $|j|>e$, simultaneously translating both velocities in (11)
gives $\Delta_j w_e-\Delta_j U\le\Delta_j\Psi$. The scalar function
$r\mapsto r^+-Rr^-$ is increasing and $R$-Lipschitz. Smoothing the
negative part in $P^-_e$ costs at most $C\eta e^{-\sigma}=Ce$.
Thus (12) yields

$$
 a\le k|Z-Z'|^2+C k e^{2-\sigma}+Ce ,
$$

which fails as $e\downarrow0$ with $k$ fixed. For a negative excess
apply the same maximum argument to $-w_e,-U$. At its maximizing
point $w_e<G_e-e$, and $-P^+_e w_e=P^-_e(-w_e)$ there. This proves
local uniform convergence on $0\le t<1$. The comparison only uses
smooth tests at contacts of $U$. No bound on the jets of the
approximants as $e$ vanishes is needed.

## 5. Finishing transfer

Apply the strip construction for each $N\ge1$ to

$$
 U_N(t,x,v)=N^{-\gamma}
   u\big(N^\sigma(t-1),N^{1+\sigma}x,Nv\big).
$$

Kinetic scaling preserves (7) including its patched tests, while the
growth in (6) gives (8) with a constant independent of $N$. Thus the
approximants $w_e$ have a growth constant independent of $N,e$.
For each one set $\phi_e=\chi w_e$. On the whole original strip its
absolute bound is uniform. The modification is zero on the source
region and can change the operator there only on marks with $|j|>1$.
In fact $\|\phi_e\|_\infty+\|E_R(\phi_e)\|_\infty\le C'$ uniformly
by (9), since the error using its actual multiplier is bounded by

$$
 C\int_{|j|>1}(1+|j|^\gamma)d\nu(j)<\infty .
$$

Inequality (5) applies by approximation to each such $\phi_e$. On a
closed rectangular box containing $[0,1]\times\overline B_1\times
\overline B_3$, approximate $w_e$ uniformly together with its first
derivatives and its second velocity derivatives by polynomials.
For instance after affine rescaling to a unit box, tensor Bernstein
polynomials have this property. Each differentiated basis sum is a
Bernstein average of scaled grid differences of order one or two,
with factors tending to one. The scaled differences converge uniformly
to the corresponding derivative samples by integrating derivatives
over grid intervals. Uniform convergence of the averages follows by
uniform continuity and the $O(1/n)$ binomial variance in degree $n$.
Approximating the coefficients of each resulting fixed polynomial by
rationals preserves arbitrary accuracy in these finitely many norms.
After multiplying by $\chi$ we have uniform control through the full
velocity tail. The extremals converge uniformly by the Hessian bound
on $|j|\le1$ and the uniform function bound outside. This proves
the extension of (5) by passing to the limit for each pair.

Let $e\downarrow0$. On $Q_*$ we get
$[U_N]_{C^\beta(Q_*)}\le CC'$ independently of $N$.
Any two fixed points at strictly negative times in the ancient
solution map into $Q_*$ for large $N$. Their Euclidean distance
there is at most $C_{\rm pair}N^{-\min(1,\sigma)}$. Consequently
the original gap is at most

$$
 C_{\rm pair}'N^{\gamma-\beta\min(1,\sigma)}\to0 .
$$

Hence $u$ is constant at negative times, and by continuity also
at time zero. This contradicts the normalized anchors in §3, proving
the transfer lemma and all assertions in §1.

## 6. Consequences for order exponents

The deductions in this section use the earlier positive sectors and
the compact-interval counterexamples separately from §§1–5.
Assume the estimate holds at fixed dimension and ratio for sufficiently
small positive orders and for all orders sufficiently near one, as in
the repository's PPD39 with BFO39 and KOC39, and NTC1–3, respectively.
Then

$$
 B_d(R)=\{s\in(0,1): R_c(d,s)\le R\}
 \tag{13}
$$

is compact inside $(0,1)$, possibly empty. If nonempty, put

$$
 s_-(d,R)=\min B_d(R),\qquad s_+(d,R)=\max B_d(R).
 \tag{14}
$$

These are the exact end orders for the guaranteed initial and final
intervals of validity, with both endpoints bad. Formula (4) defines
them solely from scalar tests, dimension and ratio. Indeed the
estimate holds on $(0,s_-)$ and $(s_+,1)$ and fails at $s_-,s_+$.
As $R$ increases, $s_-$ is nonincreasing and $s_+$ nondecreasing.
Both are right-continuous on the nonempty range. For $R_j\downarrow R$
the nested compact sets $B_d(R_j)$ intersect in $B_d(R)$, hence the
limits of their extrema are exactly the extrema of that intersection.
The same inclusions, without a continuity claim, hold as dimension
increases.

If the bad set is nonempty for some ratio $R_0$, the least ratio
allowing any failure in that dimension equals
$\min_{0<s<1}R_c(d,s)$ and is attained. Indeed minimize on the
nonempty compact set $B_d(R_0)$ by lower semicontinuity. If the
constant-multiplier case holds at every order, this minimum is
strictly above one.

For example, at the fixed choices of $d,R$ giving
$[1/4,2/3]\subset B_d(R)$ by Theorem 1 of the order-transition proof,
$0<s_-\le1/4<2/3\le s_+<1$. In this case the *component* of
$B_d(R)$ containing that interval also has exact endpoints

$$
 \begin{aligned}
 a&=\inf\{t\in(0,1/2]:\ \sup_{t\le s\le1/2} R_c(d,s)\le R\},\\
 b&=\sup\{t\in[1/2,1):\ \sup_{1/2\le s\le t} R_c(d,s)\le R\}.
 \end{aligned}
$$

The suprema over the nondegenerate order intervals may use a dense
countable set there by lower semicontinuity. Closedness includes
both endpoints in this component. Clearly $s_-\le a\le b\le s_+$.
There is no proof here of equality of these outer and component
endpoints. In general all nonempty bad sets being intervals at
fixed $d$ would be equivalent to the additional inequality

$$
 R_c(d,s_2)\le\max\{R_c(d,s_1),R_c(d,s_3)\}
 \qquad(0<s_1<s_2<s_3<1).
$$

The scalar formula and semicontinuity alone do not give that
inequality. In particular these results do not justify a single
change from failure to validity, nor do they locate the numerical
values of the two extremal orders for specified large parameters.
