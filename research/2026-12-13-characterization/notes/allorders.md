# An obstruction to extending the two-pulse decoder above order 3/2

13 December 2026. Working argument. The reference is
`research/2026-12-13-order-transition/proof/order_transition.tex`,
blob `7e6828d4ecdc0f6866e06e81a1bce8cfe9a8d77b`, especially §§2, 3 and 6.
The claims below concern its test and an auxiliary model. Neither
claim settles interior regularity at or above $s=3/4$.

Write $P=1/(2s)$, $b$ a large integer, $R=b^P$, $r_j=R^{-j}$,
$\tau_j=b^{-j}$, $\ell_j=\tau_jr_j$, $\theta=b^{-a}$ and suppose
$0<2a<P$. This includes every $a<2P-1$ with $a>0$ when
$3/4\le s<1$. We give two results.

* For **every** choice of phases and label offsets, at almost all times
  in the sense of a small excluded measure as $b$ grows, **every**
  observed state admits a single admissible correction for each label.
  The two corrections can have the same prescribed age. Thus replacing
  the union bound in §6 by a more economical count of the same lists
  cannot cross this barrier.
* In a specified random lattice model one can pass the raw tests with
  high probability yet have nearly uniform position marginal after
  eliminating the unknown velocity. This is an example about the
  information in the tests. There is no identification of its laws
  with the actual pulse occupation measures.

## 1. A single fictitious correction can fit either label

Take any fixed $d\ge1$, $0<\eta<1/100$ and the reference's fixed
$B,M,\nu$, with $\nu>0$. For $b$ sufficiently large and then $n$
sufficiently large, there is a measurable set $E\subset [\tau_1,1]$
with
$$
 |E|\ge 1-\tau_1-C\eta^{-1}b^{2a-P}.
$$
For every $t\in E$ and every $(x,v)\in\mathbb R^{2d}$ the rule of §6
accepts both labels, hence outputs zero. This holds even if the
offsets are arbitrary, with the same set $E$ for all of them. The
only list used for each label has one background mark of index $0$,
last level $n$, and unrounded age $\alpha=\tau_n/2$. In particular the
integrated error for label 1 on $[b^{-\eta n},1]$ is at least $|E|$
for **every** law of the labelled trajectory once $n\ge1/\eta$.

### A scalar observation

Write $\|y\|=\operatorname{dist}(y,\mathbb Z)$. Set
$N=\lfloor\theta R/128\rfloor$. Call $q$ good if the first $N$
multiples $0,q,\ldots,(N-1)q$ are $\theta/8$ dense modulo one.
The bad set on the circle has measure at most $C/(N\theta)$.
Indeed partition the circle into $N$ equal intervals and compare
$N+1$ multiples. This yields $1\le h\le N$ and an integer $l$ with
$|hq-l|\le1/N$. Reduce $l/h$ to $l'/h'$. If $h'\ge16/\theta$,
the first $h'$ multiples are within $1/N$ of the $1/h'$ grid in
some order. For $b$ large, $N\ge32/\theta$, giving the claimed
density. Otherwise $q$ lies within $1/(h'N)$ of a fraction of
denominator $h'<16/\theta$. Summing lengths proves the bound.
The same density holds for any $N$ consecutive multiples of a good $q$.

Suppose $|q|\le2$ and $q$ is good. Given any interval $I$ of length
$\theta r_{j-1}/16$ and any targets $D,C'$ on the circle, there is
a subinterval of length $\theta r_j/16$ on which
$$
 \|p/r_j-D\|\le\theta/4,\qquad
 \|q p/r_j-C'\|\le\theta/4.
$$
In $I/r_j$ remove a margin $\theta/32$ at each end. There is room
for $N$ consecutive translates $m+D$ by integers $m$, since the
original length is $\theta R/16$. Use the density to approximate
$C'-qD$ by $qm$ within $\theta/8$, then take the interval of radius
$\theta/32$ around $m+D$ and rescale by $r_j$. For a bad $q$ simply
choose any subinterval of the required length, skipping its test.

### Application to §6

Use the latest start $u_{jh}=\phi_{jh}+k_{jh}\tau_j\le t$ and
$T_{jh}=u_{jh}+b^{-\nu}\tau_j$. With jump time $s_*=t-\alpha$ put
$$
 q_{jh}=(T_{jh}-s_*)/\tau_j.
$$
Its magnitude is at most two. Its fractional part is that of
$\phi_{jh}/\tau_j+b^{-\nu}-(t-\alpha)/\tau_j$, which is uniform
for $t$ uniform on $[0,1]$ because $b^j$ is integral. Restricting
$t$ to $[\tau_1,1]$ only decreases the total bad measure.
The integrated count of bad pairs is therefore at most
$Cdn b^{2a-P}$. Take $E$ where that count is at most $\eta dn$
inside $[\tau_1,1]$. Markov's inequality gives the displayed bound
without any independence assumptions.

Fix a label and a state. With $p=v-w$ its two corrected tests have
arguments
$$
 p_h/r_j-D'_{jh},\qquad
 (x_h-\alpha v_h)/\ell_j+q_{jh}p_h/r_j-A_{jh}-k_{jh}D'_{jh}.
$$
Start with a cube for $p$ centred at $v-e_1/2$ of side
$\theta/16$. For large $b$ it forces $3/8\le |w|\le5/8$, in
bin zero. Apply the subinterval observation separately along each
axis, successively from $j=1$ to $n$. The resulting cube satisfies
both tests to within $\theta/4$ on every good pair.

The one mark affects all levels, has length $n+M+1>B$ and fits the
budget $(1+\eta)n$. Round the increment and age on the meshes of
§6. The rounded age remains between zero and $\tau_n$ and the
increment remains in bin zero. Since $r_n/r_j\le1$ and
$\tau_n/\tau_j\le1$, both errors from rounding are below $\theta/10$
as in §6. At least $(1-\eta)dn$ pairs pass, enough for the acceptance
threshold $\lceil(1-12\eta)dn\rceil$. Repeat independently for the
other label. This proves the assertion.

One can also omit the first $i=\lfloor 5\eta n\rfloor$ levels,
start the cube at $v-r_i e_1/2$ with side $\theta r_i/16$, and use
a bin $i$ mark with length $n-i+M+1$. The extra $di$ untested
pairs stay within the same loss allowance. Thus even a budget
$(1-4\eta)n$ eventually suffices for this ambiguity. The argument
does not address rules weighting the plausibility of a correction
against uncorrected evidence.

## 2. A weighted model with little information in the position

The previous obstruction involves existence of corrections. Here is
a separate calculation with probability weights. It quantifies what
can go wrong if all that is known about the pre-jump law is a high
fraction of successful congruences. Fix $d$ and $0<\xi<(P-2a)/2$.
Choose $D=\lceil b^{a+\xi}\rceil$, and let
$$
 f(y)=D^{-1}\left|\sum_{k=0}^{D-1}e^{2\pi i k y}\right|^2 .
$$
This nonnegative periodic function has mean one, supremum $D$ and
degree $D-1$. For each axis $h$ and level $j=1,\dots,n$ let
$U_{jh},V_{jh}$ be independent uniform circle variables, and $q_{jh}$
independent uniform on any prescribed interval of length one, all
independent across pairs. At a fixed observation time $t\ge\tau_1$
the reference's design has exactly these independence properties
for $D',A+kD'$ and $(T-t)/\tau_j$. Two labels may share the slopes.

Let $x\in[0,1]^d$ and let $p$ range over a cube of side $0<L\le1$,
with normalized uniform measures $dx$ and $d\pi_L(p)$. Give the product
measure the weight
$$
 F(x,p)=\prod_{j,h} f(R^j p_h-U_{jh})
 f(x_h/\ell_j+q_{jh}R^j p_h-V_{jh}),\qquad
 W(x)=\int F(x,p)\,d\pi_L(p).
$$
For each design normalize $F$ by $Z=\int W(x)\,dx>0$ to obtain a
probability measure $\mu$. Positivity follows since the zero sets
of the finitely many factors have zero volume. Uniformly in $n$ and
$x$, for sufficiently large $b$,
$$
 \mathbb E W(x)=1,\qquad
 \mathbb E W(x)^2\le
 \left(1+C\frac{D^2+\log R}{LR}\right)^d.
 \tag{1}
$$
Consequently if $\Delta=[(1+C(D^2+\log R)/(LR))^d-1]^{1/2}$, then
$$
 \mathbb E\|\mu_X-dx\|_{\rm TV}\le \Delta,
 \qquad
 \mathbb E\mu\{\text{more than }\eta dn\text{ pairs fail}\}
 \le \Delta+C/(\eta D\theta).
 \tag{2}
$$
Here total variation is the supremum over events, and a pair fails
if either argument has distance greater than $\theta$ from an integer.
For both inequalities use $\mathbb E|Z-1|\le\Delta$ by (1). For the
first integrate $|W/Z-W|+|W-1|$ and divide by two. For the second,
removing normalization costs at most $|Z-1|$. Averaging the remaining
weight over offsets makes each argument have density $f$ on the circle,
with tail at most $C/(D\theta)$ by the geometric sum formula.
Bound the exceptional fraction by Markov's inequality.

### Proof of (1)

The first moment uses independent offsets. For the second, axes
factorize. Write $g(z)=\int_0^1 f(y)f(y+z)\,dy$, a nonnegative
trigonometric polynomial of degree at most $D-1$, mean one,
supremum at most $D$ and Fourier coefficients of magnitude at most one.
For a single axis the second moment equals
$$
 \int_{-L}^L H_L(z)\prod_{j=1}^n
 g(R^j z)\,\mathbb E_{q_j}g(q_jR^j z)\,dz,
 \qquad H_L(z)=(L-|z|)_+/L^2,
$$
by taking the difference $z$ of the two velocities. For $y\ne0$,
averaging a nonnegative periodic function of mean one over an interval
of length $|y|$ gives
$\mathbb E_{q_j}g(q_j y)\le\min(D,1+|y|^{-1})$.

For $G_k(z)=\prod_{j=k}^n g(R^j z)$ and any interval $I$,
$$
 \left|\int_I G_k(z)\,dz-|I|\right|\le C D R^{-k}.
 \tag{3}
$$
Indeed, in the expansion, a nonconstant term with largest nonzero
index $l$ has frequency of magnitude at least
$R^l(1-D/(R-1))\ge R^l/2$. The sum of absolute integrals is bounded
by $C\sum_{l=k}^n (2D+1)^{l-k+1}R^{-l}\le C D R^{-k}$. This also
works for nonintegral $R$. The bound for an empty product is immediate.

For $|z|\ge R^{-1}$ the slope factors have product at most
$1+C/(R|z|)$ by summing logarithms. The main term is at most
$\int H_L G_1\le 1+C D/(LR)$, applying (3) to the superlevel
intervals of $H_L$. On each dyadic region
$2^l/R\le |z|<2^{l+1}/R$, $l\ge0$, use $H_L\le 1/L$ and (3) to
bound the extra integral by $C(1+D2^{-l})/(LR)$.
Only $O(1+\log R)$ such regions meet the support.

On $R^{-k-1}\le |z|<R^{-k}$ for $1\le k<n$, the first $k$ pairs of
factors cost at most $D^{2k}$ and the remaining slope factors cost
at most a numerical constant. Integrate $G_{k+1}$ by (3) to bound
this contribution by $C(D^2/R)^k/L$. The innermost
$|z|<R^{-n}$ costs at most $2(D^2/R)^n/L$. Summing proves (1)
since $D^2/R\to0$.

### Effect of an independent broad mark

For example center the velocity cube at zero and choose
$L=b^{-\gamma}$ with $0<\gamma<P-2a-2\xi$. Add an independent
velocity mark with a fixed smooth probability density $m$ supported
in $3/8<|w|<5/8$. The expected total variation of the resulting
$(x,p+w)$ law from $dx\,m(v)\,dv$ is at most
$$
 \Delta+C_d L\|\nabla m\|_1=o_b(1)
$$
uniformly in $n$, by translating $m$ for each $p$ and applying (2).
For two labels with independent offsets and shared slopes, the
triangle inequality and (2) give deterministic designs where both
labels pass the required fraction of raw tests with high probability
and the two post-mark laws have total variation $o_b(1)$. In that
model the best equally weighted classification error is at least
$1/2-o_b(1)$. A subsequent common Markov transition cannot increase
total variation.

The weighted example leaves open additional information carried by
the feedback dynamics, including correlations of residuals across
levels. An extension through $2a<P$ using these dynamics would need
evidence beyond a high fraction of passing torus tests, or a change in
the geometry or precision of the tests.

## 3. A velocity precision bound for arbitrary feedback

Here is an independent obstruction to improving the velocity exponent
of the construction. It applies to the actual controlled martingales,
and allows arbitrary predictable, history-dependent feedback. Set
$\sigma=2s\in(1,2)$, $P=1/\sigma$. Suppose a pure-jump martingale
$V$ on $[0,1]$ has an even predictable jump density $K_t(w)$ between
$\lambda |w|^{-d-\sigma}$ and $\Lambda |w|^{-d-\sigma}$ on $|w|\le1$,
with zero density beyond. The excess pulses of the reference are
included, with fixed $b$ and $n$-independent $\Lambda$. For any set
$A$ covered by $N$ velocity balls of radius $r<1/8$ we have
$$
 \int_0^1 \Pr(V_t\in A)\,dt
 \ \le\ C(d,\sigma,\lambda,\Lambda) N^{1/d} r^{\sigma-1}.
 \tag{4}
$$
Use Borel sets or the covering union on the left. Thus a positive
amount of occupation requires at least $c r^{-d(\sigma-1)}$ balls.
We give an elementary convex test proof.

Let $z_1,\dots,z_N$ be the distinct covering centres, discarding
duplicates. There is a convex 1-Lipschitz function $\psi$ such that
the subgradient set at each $z_i$ contains a subset of the unit ball
with relative volume $1/N$. In fact for constants $a_i$ minimize
$$
 \int_{B_1}\max_i(p\cdot z_i-a_i)\,\frac{dp}{|B_1|}
 +\frac1N\sum_i a_i .
$$
The objective is invariant under common shifts. Fix $\min a_i=0$,
then it is coercive by the lower bound
$-\max_i|z_i|+\max_i a_i/N$ and attains a minimum. This gives an
unconstrained minimizer. Differentiating in each $a_i$ is legitimate
since ties have zero volume and the difference quotients are bounded.
Thus the maximizing cells have equal volume. Put
$$
 \psi(y)=\sup_{p\in\overline{B_1}}
 \{p\cdot y-\max_i(p\cdot z_i-a_i)\}.
$$
On the cell of $i$ every $p$ realizes equality $\psi(z_i)=a_i$ and
is a subgradient there.

Mollify $\psi$ at a radius $\delta<rN^{-1/d}/100$, giving
$\psi_\delta$ within $\delta$ of $\psi$ uniformly. For
$|v-z_i|\le r$ subtract the tangent affine function of
$\psi_\delta$ at $v$, with slope $q$. Pick $p$ in cell $i$
with $|p-q|\ge N^{-1/d}/2$, possible by volume. Convexity of
$\psi_\delta$ and the supporting plane of $\psi$ give
$$
 \psi_\delta(v+w)-\psi_\delta(v)-q\cdot w
 \ge (p-q)\cdot(v+w-z_i)-2\delta .
$$
For $w$ in the ball of radius $r/2$ about $3r(p-q)/|p-q|$, the
right side is at least $rN^{-1/d}/2$. Elsewhere the left side
is nonnegative. The compensator of $\psi_\delta(V)$ therefore
has time derivative at least $c_d\lambda N^{-1/d}r^{1-\sigma}$
on the union of the balls (with a uniform numerical adjustment for
$1<\sigma<2$). The smooth jump formula applies by bounded gradient,
bounded Hessian at fixed $\delta$, and the integrable squared jump
bound. Taking expectations, the net increase is at most
$\mathbb E|V_1-V_0|\le(\Lambda |\mathbb S^{d-1}|/(2-\sigma))^{1/2}$.
This proves (4), since values at jump times do not affect the time
integral. The argument also applies to predictable additional even
rates if their integrated expected squared jump is bounded uniformly.

### Consequence for moving-lattice codes

Suppose $0<a<P$, $0\le\delta_0<1$ and a fixed fraction of the time
in expectation is spent passing the raw velocity congruences
$$
 \|v_h/r_j-D_{jh}\|\le\theta
 \quad\text{on at least }(1-\delta_0)dn\text{ pairs}.
$$
The $D_{jh}$ can be arbitrary deterministic offsets, independent of
time, with no independence across indices needed. For an
$n$-independent positive lower bound as $n\to\infty$ at fixed $b$,
a necessary condition is
$$
 (1-\delta_0)a\le 2P-1+\frac{C_d}{\log b}.
 \tag{5}
$$
Indeed, by the uniform second moment bound for $V_t-V_0$, restrict
to a fixed cube around deterministic $V_0$ while keeping at least half
the assumed occupation. Start with a bounded number of unit cubes.
For a prescribed subset of required tests, refine along each coordinate
to intervals of length $\theta r_j$ at stage $j$, starting if desired
with $O(1/\theta)$ intervals per coordinate at stage zero. From one
interval of length $\theta r_{j-1}$ at most $C\theta R$ children
are needed when that coordinate test is required (at most
$\theta R+3$ translates, each of length $2\theta r_j$), and at
most $C R$ when unrestricted. Take $b$ sufficiently large that
$\theta R\ge1$. Summing over subsets costs at most $2^{dn}$.
Cover the final cubes by balls of radius $r=\sqrt d\theta r_n$.
The count satisfies
$$
 N\le C(b)(C R)^{dn}\theta^{(1-\delta_0)dn}
$$
with a new absolute constant $C$. The constant $C(b)$ can depend
on the required occupation and on the bounds of the process.
Applying (4) yields an upper bound on the retained occupation of
$$
 C'(b)\big(C b^{2P-1-(1-\delta_0)a}\big)^n,
$$
which proves (5). No power improvement of $2P-1$ for the raw
velocity precision at vanishing losses is possible by tuning the
gambling strategy alone.

The spatial forecast tests are time dependent and include the velocity.
Equation (4) does not bound their exponent by the same argument.
An asymmetric design, improving spatial accuracy alone, is still open.

## 4. What a change of precision would require

The first result extends to two tolerances $\theta_v=b^{-a_v}$ and
$\theta_x=b^{-a_x}$, with the same test counts, using the smaller
tolerance in both mesh spacings. Suppose $a_v,a_x>0$ and
$a_v+a_x<P$. Set $m=\min(\theta_v,\theta_x)$,
$M_*=\max(\theta_v,\theta_x)$, and
$h=(R m M_*)^{-1/2}$. The excluded measure in §1 becomes at most
$\tau_1+C\eta^{-1}h$.

Indeed use parent and child widths $m r_{j-1}/16$ and $m r_j/16$.
Ignore slopes with $|q|<h$ (a set of measure at most $2h$ for each
pair) and require that the first $N=\lfloor mR/128\rfloor$ multiples
be $h M_*/16$ dense. The scalar observation gives exceptional measure
$O(1/(N h M_*))=O(h)$. In the normalized parent interval remove
margins $\theta_v/8$ at both ends, leaving room for the $N$
consecutive translates $k+D$. Obtain a centre with forecast error
at most $h M_*/16$. If $M_*=\theta_v$, adjust it by at most
$h M_*/(16|q|)\le\theta_v/16$ to make the forecast exact. If
$M_*=\theta_x$, leave it unchanged. In both cases an interval of
radius $m/32$ around the final centre suffices for both tests.
The remaining argument of §1 is unchanged.

In particular, fix $3/2<\sigma<2$. Choose the raw velocity loss
$\delta_0$ sufficiently small that
$(2P-1)/(1-\delta_0)<P/2$. Then for large $b$ a construction with
the occupation required in §3 and the decoder of §1 cannot use equal
tolerances successfully. Indeed, fix
$(2P-1)/(1-\delta_0)<a_*<P/2$. Any $a\ge a_*$ already violates
(5) applied at the weaker exponent $a_*$. For any $0<a<a_*$ the
ambiguity in §1 holds uniformly, since $b^{2a-P}\le b^{2a_*-P}$.
For uniformity even at $a$ near zero one can start with the smaller
cube of side $b^{-a_*}/16$ and use §1's subinterval argument at
$a_*$, still rounding on the actual, coarser meshes.

More generally, if a sequence of such successful asymmetric designs
as $b$ increases has raw velocity losses tending to zero and fixed
decoder loss allowance $12\eta$, then necessarily
$$
 \limsup_{b\to\infty}a_v\le 2P-1,\qquad
 \liminf_{b\to\infty}(a_x+a_v)\ge P,\qquad
 \liminf_{b\to\infty}a_x\ge1-P.
$$
Here the dimension is fixed and the ellipticity bounds may depend
on $b$, but must be uniform in $n$ for each $b$. To see the middle
inequality in case one tolerance fails to shrink, on a subsequence
with $a_v+a_x\le P-c$ increase both exponents by $c/4$ for the
interpolation argument, retaining the actual meshes for rounding.
At $\sigma=3/2$ this only restricts symmetric designs to approach
the limiting exponent $P/2$. A critical-scale design depending on
constants or on losses is outside these exclusions.
