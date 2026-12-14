# A computable universal multiplier

The existence proof of [the fixed test](fixed.tex) uses compact sets
of bad parameters. There is a way to perform the construction without
being given these sets. The key is to let a finite calculation certify
either separation of the two starts or violation of **one** necessary
inequality for inclusion in the current compact set.

## Statement

Use the original problem and the local classical convention of O §1.
Write $\theta=(\sigma,\lambda,\Lambda)$, with $0<\sigma=2s<2$ and
$0<\lambda\le\Lambda<\infty$. Bad means failure of the uniform
estimate over the measurable class. For an even pattern $0\le p\le1$
write
$$
 L_\theta^p u=\int D_wu\, [\lambda+(\Lambda-\lambda)p]\,J_\sigma(dw),
 \quad J_\sigma(dw)=|w|^{-d-\sigma}dw,\quad
 D_wu=\tfrac12[u(x,v+w)+u(x,v-w)]-u(x,v).
$$
Time is the same in all three terms. Write $\mathcal T=\partial_t+v\cdot\nabla_x$.

**Theorem.** The pattern $a$ in F, Theorem 1, can be chosen computably
and uniformly in $d$. On $[0,2]\times\mathbb R^{2d}\times\{w\ne0\}$ it is smooth
with all derivatives computable locally uniformly, even in $w$ and
zero for $|w|\ge1$. For every launch $z$ the narrowly continuous
probability solution of the forward identity
$$
 \mu_T f(T)-f(0,z)=\int_0^T\mu_t(\mathcal T+L_\theta^a)f(t)\,dt
$$
for smooth phase-compact tests is unique. Its integrals against
smooth compact phase tests are computable uniformly in the tuple,
launch and $0\le T\le2$. From starts $(0,0),(e_1,0)$ the following
are equivalent.

1. The tuple is bad.
2. The laws $1_{[1,2]}(t)\,dt\,(\pi_x)_\#\mu_t$ are mutually singular.
3. The phase laws at time one are mutually singular.

Goodness is equivalent to the estimate restricted to the one
multiplier $\lambda+(\Lambda-\lambda)a(1-t,-x,v,w)$. Given a bad
tuple and any $i\ge1$, one can compute a whole-space classical
solution for that multiplier, $0\le f_i\le1$, with source
$\|h_i\|_\infty\le 2^{-i}$, and a rational $1/2<t_i<1$ with
$$
 f_i(t_i,0,0)-f_i(t_i,-e_1/i,0)>1-2^{-i}.
$$

Here reals may be supplied by rational approximations of any requested
accuracy. For continuous data on compact boxes use uniform
approximations with effective moduli of continuity, and supply a support
box for compact data. For smooth data this convention applies to each
requested derivative. Computation on parameter boxes uses
$$
 H_j=\{1/(j+1)\le\sigma\le2-1/(j+1),\quad
              1/(j+1)\le\lambda\le\Lambda\le j+1\},\qquad j\ge1.
$$
One can find such a block by strict tests on the outer bounds.
Selection of a witness uses the promise of badness and may depend on
the supplied name of the tuple. The pattern itself requires only $d$.

The following sources are pinned by Git blob under `research/`.

| Source | File | Git blob |
| --- | --- | --- |
| F | [2026-12-13-shape/proof/fixed.tex](fixed.tex) | 1a440b1d5b5b031bb5c47538196e085689e5f785 |
| A | [2026-12-13-shape/proof/optimal.md](optimal.md) | 62410b9bdfd18498ebffd3bb4477208f20a30f89 |
| O | [2026-12-13-characterization/proof/overlap.tex](../../2026-12-13-characterization/proof/overlap.tex) | bff14ffdcaf62b8cfa62d87f78c7cace50dd566c |
| T | [2026-12-13-thresholds/proof/thresholds.tex](../../2026-12-13-thresholds/proof/thresholds.tex) | 50b7746bb5cd83f07008a261c2822928fb35a93c |

We use the annular evolutions and good-case overlap bounds in F §2,
the insertion lemma F §4 (Lemma 4), A §§1–3, and the underlying
results O §§1–2, 4–5 and T §§1–5 as used there. The construction below
does not require a numerical value for any constant of the blowup,
comparison or detector arguments.

## 1. Compact requirements and finite calculations

Let $A_N$ be the infimum in A of time-position overlap with excess
restricted to $K_N=\{1/N\le|w|\le N\}$ and rest starts $0,e_1$.
Use the original intensities without normalization. Set
$$
 C_j=\{\theta\in H_j:\ A_{2^n}(\theta)\le n^{-1/4}
                      \text{ for every integer }n\ge j\}.
 \tag{1}
$$
The sets are nested and compact by continuity at fixed annulus.
They consist of bad tuples since a good tuple has a strictly positive
lower bound for all $A_N$ by O. Each bad tuple belongs to every
sufficiently late $C_j$ by A, Theorem 3, since
$O(\sqrt{\log n/n})=o(n^{-1/4})$. Only this eventual assertion is
needed. At a finite stage we will test strict violations of finitely
many of (1) on the full rational block $H_j$.

Here are details ensuring that all calculations used below are
effective. On any block put $m=\min\sigma$, $M=\max\sigma$,
$U=\max\Lambda$, $\Omega=|\mathbb S^{d-1}|$. From O §2, for any
annular rule and $r\ge1$,
$$
 \Pr\{\sup_{t\le2}|V_t-V_0|>r\}
 \le D r^{-m},\qquad
 D=2U\Omega(1/m+4/(2-M)).
 \tag{2}
$$
Indeed count accepted jumps above $r$ and use the squared maximal
inequality on the martingale of jumps at most $r$. For the rest
starts of norm at most one, $|Z_t|_\infty>L$ at any time costs at
most $B(L)=D((L-1)/2)^{-m}$ for $L\ge3$, since $X_t=X_0+\int_0^t V_l\,dl$.

**Free transitions.** For positive rational $\tau$, the free phase
density $S_h(z,z')$ for $\tau\le h\le2$ has effective uniform moduli
on compact boxes in all variables, including parameters. Use A §2,
Fourier inversion of the centered characteristic function
$$
 \exp\left(-\lambda c_{d,\sigma}\int_0^h|\eta+u\xi|^\sigma du\right),
 \qquad c_{d,\sigma}=\int(1-\cos w_1)J_\sigma(dw),
$$
and translate by $(x+hv,v)$. In $c_{d,\sigma}$ the tails inside
$r<1$ and outside $R>1$ cost at most
$\Omega r^{2-M}/(2(2-M))$ and $2\Omega R^{-m}/m$. For an effective
frequency tail, minimize
$\lambda c_{d,\sigma}\int_0^\tau|\eta+u\xi|^\sigma du$
on the block and the unit sphere. The integrand is computable
continuously, including at zero by the bound $x^m$ for $0\le x\le1$.
Finite nets and quadrature therefore find a positive rational lower
bound, since a nonzero affine vector cannot vanish throughout the
interval. For frequencies of norm $r\ge1$ the resulting majorant
$\exp(-c r^m)$ has effective tails, for instance by
$e^x\ge x^k/k!$ with $km>2d$. These procedures use rational nets
of the blocks and normalized nets of the sphere. The same conclusions
hold when $d=1$.

**Finite annulus.** A, Theorem 2, gives computability of $A_N$.
For clarity the following alternative choice of its grid gives a
modulus on the whole block using just (2) and the free calculation.
Use a computable upper bound $H$ for the extra proposal rate on $K_N$,
for example
$$
 H=U\Omega\left(\int_{1/N}^1 r^{-1-M}dr+\int_1^N r^{-1-m}dr\right).
$$
For either launch let $m_k(t,z)$ be the density of its phase
occupation under a Borel annular row $k$, extended by zero outside
$[0,2]$. Existence follows by ignoring proposals over a final
interval of vanishing length as in A §1.

For any translation by $(h,y)$ of max norm at most
$l\le\tau\le1/2$ and integer $L\ge4$ an $L^1$ translation bound is
$$
 E=2\tau+3l+12H\tau+8B(L-1)+2(2L)^{2d}\omega_{\tau,L}(l).
 \tag{3}
$$
Here $\omega_{\tau,L}$ is an effective upper modulus for the free
density as duration and endpoint vary by at most $l$ on
$[\tau,2]$ and the box of radius $L+1$, with start of norm at most
$L$ in the max norm. It can be chosen to tend to zero by the preceding
calculation. To verify (3), reverse the translation if necessary so
$h\ge0$. Omit times outside $[\tau,2-h]$ at cost at most $2\tau+3l$.
For each remaining $t$ omit endpoints $|z|_\infty>L$ at cost
$2B(L-1)$. Compare the densities at $(t,z)$ and $(t+h,z+y)$ by
ignoring proposals from $t-\tau$ onward at cost
$2H(2\tau+h)$ in $L^1$ for the pair. Both free mixtures now start
from the same distribution at $t-\tau$. Dropping its part outside
the start box costs at most $2B(L)$ for the pair. On the rest use
the density modulus times the endpoint volume and integrate in time.
For the time-position density projected and restricted to $[1,2]$
one may use $E+2l$, allowing for the two ends of the window.

Take the dyadic cells of A §2 with side $l$ inside the box of
integer radius $L$ and zero extensions of averages outside it.
For the signed phase and signed observed densities respectively,
the $L^1$ errors of cell averaging are at most
$$
 E_p=2^{2d+2} E+4 B(L),\qquad
 E_x=2^{d+2}(E+2l)+4 B(L).
$$
Indeed average the absolute translation errors over the difference
cube $[-l,l]^k$, dividing by $l^k$ in the corresponding dimension
$k$, and add the tails of both launches. The sign argument of
A (3), (6) bounds the difference between $1-A_N$ and the finite
grid maximum by $E_x+2H E_p$. In detail, choose the decision from
the positive observed cell averages and the phase sign from the
signed phase cell averages. The decision loses at most $E_x$.
Where the sign is wrong the absolute signed density is bounded by
its averaging error, and the two excess operators on a payoff in
$[0,1]$ differ by at most $2H$. This applies to every competing
row. Conversely each grid payoff is realized by an admissible row.
Choose $\tau$ small, then $L$ large, then dyadic $l$ small to meet
any strictly positive target error.

For each of the finitely many sign patterns use A (7), with the
actual rate and with $(2H)^k/k!$ as the iteration error at depth
$k$. Duration trimming, (2), the free calculation and splitting on
the fixed grid faces give the uniform box quadrature in A §2.
All remaining parameter dependence is via continuous operations
on compact boxes, including the mark density on $K_N$ and the
positive part. Annulus boundaries can be enclosed in shells of
arbitrarily small mass. Thus the finite maximum and hence $A_N$
have effective uniform approximations on $H_j$, also at equal
intensities. This argument needs no estimate of how fine a grid
is economical.

## 2. Enumerating experiments and protecting payoffs

Use finite descriptions of smooth $[0,1]$-valued compact tests
and annular additions. One explicit enumeration takes tensor
Bernstein polynomials with rational coefficients in $[0,1]$ in
the Bernstein basis on rational boxes. Multiply by smooth cutoffs
supported inside the box in the unbounded variables, equal to one
on a smaller box. For time-position tests cut off time inside
$(1,2)$ too. For additions use the whole interval $[0,2]$ and
a radial cutoff in $|w|^2$ supported strictly between prescribed
positive rational radii, with a smaller plateau annulus. Take
the mark box symmetric, containing the outer ball in its interior,
and average under $w\mapsto-w$. All supports have specified bounds.
Use rational transition intervals with the switch
$$
 \frac{\psi(x)}{\psi(x)+\psi(1-x)},\qquad
 \psi(x)=1_{\{x>0\}}\exp(-1/x)
$$
where the expression for $\psi$ at $x\le0$ is defined as zero.
All derivatives are computable, by polynomial times exponential
bounds at zero. Vary boxes, cutoffs, degrees and coefficients.
Uniform density for our purposes follows from Bernstein approximation
of the continuous target on a box and rational approximation of the
sampled coefficients, taking the plateaus to contain its support.
Only the specified annular region is used for an addition. Uniform
approximation of an addition there gives uniformly small errors
in the experiments on each block, by counting differing decisions
under common proposals as in O, Lemma 2. The probability cost per
launch is at most twice the proposal rate on the fixed containing
annulus times the sup error.

For a finite prefix $p$ and smooth compact terminal and running
tests $g,q$, let
$$
 u(t,z)=\mathbb E_{t,z}^p\left[g(Z_T)+\int_t^T q(l,Z_l)\,dl\right],
 \qquad T\le2 .
$$
By O §2 this is classical and $(\mathcal T+L_\theta^p)u=-q$.
The following explicit bounds will also give a procedure for
computing its values. In sheared coordinates $(y,v)=(x-tv,v)$ use
the maximum over sup norms of phase partial derivatives of orders
zero through two. Let $P,G,Q$ bound the norms of the sheared
coefficient and data, uniformly in time and marks as applicable.
These are effective by their known supports and formulas. For $p$
supported on $e\le|w|\le1$ put
$$
 J_*=\Omega\int_e^1 r^{-1-M}dr,\qquad
 C=8U J_*P,\qquad W=(G+2Q)\exp(2C).
$$
For the zero prefix any $0<e<1$ works. The free transitions
contract this norm because the sheared increments are translations.
The excess operator has norm at most $C$ by Leibniz's rule
(factor at most four) and the paired difference (factor two).
The series of O §2 therefore bounds the sheared payoff norm by
$W$. Undoing the shear gives each second velocity partial bounded
by $9W$. Consequently for any continuation $a'$ agreeing with $p$
on $|w|\ge r$, $0<r<1$,
$$
 \|(L_\theta^{a'}-L_\theta^p)u\|_\infty
 \le \frac{9d U\Omega W}{2(2-M)}\,r^{2-M}.
 \tag{4}
$$
Here $|D_wu|\le(9d W/2)|w|^2$. The estimate is global in phase
and uniform in $T$, and uses no derivatives of $a'$.

For computability, truncate the same integral series at order $k$
in the excess, with error bounded by
$(G+2Q)\sum_{l>k}(2C)^l/l!$. Each free transition on bounded
continuous data with known global bound and effective local
moduli is computable on compact start boxes, uniformly down to
duration zero. For durations bounded away from zero use (2) and
the free density calculation. Near zero, for any $0<r<1$ and
duration $h$, the proof of (2) gives probability at most
$(D/2)h r^{-M}$ of a velocity displacement above $r$ anywhere
in the interval. Otherwise the excess position displacement over
flight is at most $hr$. The local modulus on an enlarged box and
the global bound give the required approximation by deterministic
flight. One may blend the two approximations on overlapping
duration intervals to any accuracy. Each excess integration has
finite mass on a known annulus and bounded shifts. Time integrals
over variable intervals can be rescaled to the unit interval.
These operations recursively give uniform quadrature and moduli
on each compact input box for the finite series, using the above
norm bounds for intermediate terms. For smooth data one can also
compute phase derivatives by differentiating the sheared series,
replacing the factor four by $2^k$ at derivative order $k$ and
using the corresponding data norms. The time derivative follows
from the equation by quadratic small-mark and bounded large-mark
tails. In particular every finite payoff used below is computable
continuously on the parameter block.

## 3. Searching for one prefix

Start with $p_0=0$, $r_0=1/2$. At stage $j$ set
$\delta=2^{-j-4}$ and use the block $H_j$. Choose an integer
$R\ge1$ with $2D R^{-m}<\delta/8$ by (2). Write $\chi_R(v)$ for a
computable smooth compact cutoff between zero and one, equal to
one on $|v|\le R$. For the difference of expectations from rest
starts $0,b e_1$ in that order, write $\Delta_b^p$. Use the scores
$$
 X_b(p,g)=\Delta_b^p\int_1^2 g(t,X_t)\chi_R(V_t)\,dt,\qquad
 Y_b(p,f)=\Delta_b^p f(Z_1).
$$
We suppress the parameter in these functions. Removing $\chi_R$
changes the first score by less than $\delta/8$ on the entire
block for every annular rule. The integral gives the same score
as evaluation at an independent uniform time on $[1,2]$.

Enumerate a single addition supported strictly in $0<|w|<r_{j-1}$,
giving $p=p_{j-1}+\text{addition}$, and nonempty finite lists
$\mathcal G,\mathcal F$ of time-position and phase tests from §2.
Allow the zero function. For each candidate form the continuous
function
$$
 S(\theta)=
 \min_{1\le i\le j}
 \min\left\{
   \max_{g\in\mathcal G}X_{1/i}(p,g),\quad
   \max_{f\in\mathcal F}Y_{1/i}(p,f)
 \right\}-(1-\delta).
$$
Search also over integers $k\ge j$. Accept the first certified
choice satisfying
$$
 \min_{\theta\in H_j}
 \max\left\{ S(\theta),\quad
      \max_{j\le n\le k}\big[A_{2^n}(\theta)-n^{-1/4}\big]
      \right\}>0.
 \tag{5}
$$
This is a strict test on a computable continuous function over
a rational compact polytope. For example use rational product
nets, sorting the two intensities, and subtract the uniform
approximation and net errors from the minimum over the net.
Interleave all finite candidates, integers and precision levels
by a fixed effective order, so a failed test never blocks a later
one. By (1) acceptance implies $S>0$ throughout $C_j$.

**Termination.** First prove existence of a candidate with $S>0$
on $C_j$. When $C_j$ is empty this is vacuous. Otherwise apply
F, Lemma 4, successively for $b=1/i$, $1\le i\le j$, on this
compact subset of the bad set. Require uncut loss less than
$\delta/8$ at each insertion. Before inserting the next separation,
leave an inner radius below which all further changes together
alter each newly obtained **cut** score by less than $\delta/8$.
Indeed the running test is compact in phase, and (4) followed
by the expectation identity of O §2 costs at most four times
the residual for a difference of two expectations over length two.
This existence argument works for arbitrary smooth compact
insertions. No description of those insertions is required.

The resulting common prefix has, at each tuple in $C_j$ and each
listed separation, a cut score greater than $1-3\delta/8$.
This score is also a difference of expectations of a single
function of $Z_1$ taking values in $[0,1]$, by the Markov property
and the unit window length. By regularity of finite measures we
can replace that function by a smooth compact phase test with
score greater than $1-\delta/2$. The new test works on a relative
neighborhood by continuity of the finite-rule payoffs. Compactness
and finiteness of the separations give a finite phase list. All
insertions together form one smooth compact addition within the
permitted open annulus. Uniform approximation from §2 of this
addition and both lists, keeping the old prefix exactly fixed,
gives an enumerated candidate with $S>0$ on $C_j$.

Now the open set $\{S>0\}$ and the open sets
$\{A_{2^n}>n^{-1/4}\}$ for $n\ge j$ cover $H_j$. A finite
subcover gives some $k$ for which the continuous maximum in (5)
is positive everywhere and hence has strictly positive minimum.
This proves termination even if $C_j$ is empty. The algorithm
never tests that emptiness, equality of reals or membership
in the bad set.

**Next radius.** Set $p_j=p$ for the certified choice. Fix once
and for all the enumerated sequence of phase tests of §2, dense
in the $[0,1]$-valued part of $C_0(\mathbb R^{2d})$. Choose a
positive dyadic $r_j$ strictly below $2^{-j}$, $r_{j-1}$ and the
known support lower bound of $p_j$ (use the declared radii even
for zero coefficients). Require the right side of (4) to be less
than $\delta$ for each of the following backward payoffs of $p_j$.

* For each $g\in\mathcal G$ use running test $g(t,x)\chi_R(v)$,
  terminal zero and horizon two.
* For each $f\in\mathcal F$ use terminal test $f$ at time one.
* For the first $j$ members of the dense sequence use each as
  terminal test at any $T\le2$.

The last two cases have running test zero. The bounds are independent
of $T$ and strictly positive tolerances can always be met since
$M<2$. This completes a finite stage.

## 4. Forward laws and the reflected examples

Define $a=\lim p_j$. All later changes lie below $r_j<2^{-j}$,
so every compact region separated from the jump diagonal stabilizes
at an effectively known stage, including all derivatives. Disjoint
radial supports preserve the range and symmetry.

Put $\delta_j=2^{-j-4}$. For any fixed block and launch, the
integrals at time $T$ against any of the first $j$ dense tests
under $p_j$ and any later prefix differ by at most $2\delta_j$
once $H_j$ contains that block. This follows by integrating the
residual bound (4) up to $T\le2$. The estimate is uniform in
$T$ and the start. By (2) and the flight relation there is
uniform tightness for each bounded set of launches. Thus the
pointwise limits are probabilities and the convergence for each
$C_0$ test is uniform in time by density and linear combinations.
The limit is narrowly continuous, since all prefix curves are
and tightness holds. For a smooth phase-compact forward test the
generators converge uniformly by the quadratic estimate on
$|w|<r_j$ with the test's own Hessian. Their limit is bounded
continuous. Narrow convergence and dominated convergence in time
therefore give the forward identity.

To compare **any** narrowly continuous probability solution with a
prefix, one may use the backward payoffs as tests as in F §5.
For completeness multiply by a smooth phase cutoff $\chi(z/L)$,
one near zero. For each $L$ smooth approximation on the compact
support through the first time and second phase derivatives gives
admissible tests, using a slight contraction of the time interval
before mollification. For horizons less than two one can first
test up to a strictly earlier time and then pass to the horizon.
As $L\to\infty$ the extra transport term is bounded by a constant
times $|v|/L$ on $|z|\le C L$, hence uniformly bounded and
pointwise vanishing. The transport derivative of the original
payoff is bounded by its equation. Uniform sup and second velocity
derivative bounds for the products dominate the paired integrals.
This proves the comparison by dominated convergence without a
velocity moment assumption. The cost on the first $j$ dense
tests is again at most $2\delta_j$, which forces uniqueness.

For a requested dense test the same bound gives a stopping rule
for computing its expectation by §2. For any given smooth
compact phase test, approximate its positive and negative parts,
after scaling, by the enumerated tests in sup norm. The
approximation is effective by searching for a strict sup error
on the union of the known support boxes. This proves the asserted
weak computation of the forward laws. It also computes the
observation integrals for smooth compact time-position tests by
velocity truncation using (2), uniform phase approximation and
time quadrature. The tail estimate passes to each limit marginal
on the open velocity tail by weak convergence.

At a bad tuple all sufficiently large $j$ satisfy (1). For $b=1$
the chosen phase score passes to the limiting laws with cost at
most $2\delta_j$ for the two starts over unit time. The chosen
cut observation score passes at cost at most $4\delta_j$ by the
running payoff, and removing the velocity cutoff costs less than
$\delta_j/8$. Thus both kinds of limiting laws admit $[0,1]$-valued
tests with differences tending to one. This is mutual singularity
in each case by the common-mass formula. At good tuples the two
positive bounds for common mass in F §2 are uniform over the
prefixes and pass to the limits by testing with bounded continuous
functions. This proves both equivalences.

Finally, given $i$ and a bad tuple, search over $j\ge i$ and its
finite phase list for a test with
$Y_{1/i}(p_j,f)>1-\delta_j$, requiring also that the tuple fit
strictly inside the outer bounds of $H_j$. Interleave the strict
tests. They succeed eventually by (1) and (5). With the corresponding
terminal payoff $u$ at time one, set
$$
 f_i(t,x,v)=u(1-t,-x,v),\qquad
 h_i(t,x,v)=[(L_\theta^{p_j}-L_\theta^a)u](1-t,-x,v).
$$
Indeed the transport derivative equals $-(\mathcal T u)(1-t,-x,v)$,
and reflection leaves the velocity differences unchanged.
The values lie in $[0,1]$ and (4) gives $\|h_i\|_\infty\le\delta_j$
on the whole strip. The formula in §2 computes $u$ locally
uniformly, with its classical derivatives. The source can be
evaluated by the small-ball integral bound in the proof of (4)
on a discarded inner ball and uniform quadrature on the remaining
annulus using effective stabilization. At $t=1$ the gap is
greater than $1-\delta_j$. Search over rational $1/2<t_i<1$ by
strict comparison for a gap greater than $1-2\delta_j$, possible
by continuity. Since $j\ge i$ these bounds imply the stated ones.
The core pairs for $i>2$ contradict every uniform positive exponent.
The converse follows by restriction of the good estimate.
$\square$

## Scope

The stage search has no practical complexity bound here. The proof
uses the bad-set rate solely to show eventual coverage in (1).
It supplies neither a stopping rule for deciding the tuple nor
an implication from singularity at two orders to singularity at
an intermediate order. In particular computability of smooth
test integrals does not by itself compute total variation.
