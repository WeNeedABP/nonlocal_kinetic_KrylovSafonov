# Kinetic coupling probes and precise obstructions

This file investigates a direct coupling route to the exact target. None of the
results below proves or refutes the target. Write \(\sigma=2s\in(0,2)\). The
notation \((X,V)\) denotes the difference between the positions and velocities
of two kinetic processes, so that \(dX=V\,dt\). The paired reset construction
and its necessary compensation are recorded in NB3 of `nonlocal_bridge.md`.

## KP1 — An exact angular repair of the tilted cost

**Status: CHECKED by the author; geometric repair only.** Work in dimension
one. Put \(p=(1+\sigma)^{-1}\), choose \(c,\eta>0\), and take
\(M>2(c+1)\). There exists a smooth positive function \(f\) on \(\mathbb R\)
such that

\[
f(z)=\sqrt{1+\eta(z+c)^2}\quad (|z|\le M),\qquad
f(z)=|z|\quad (|z|\ge2M).
\tag{KP1.1}
\]

For example use a smooth cutoff between these two expressions, with the
coefficient of \(|z|\) supported away from zero. Positivity and compactness of
the transition region give constants \(0<a<A<\infty\), depending on
\(c,\eta,M\), such that

\[
a(1+|z|)\le f(z)\le A(1+|z|).
\]

For \(x\ne0\), define

\[
r=|x|^p,\qquad z=\operatorname{sgn}(x)v/r,\qquad
F(x,v)=r f(z),
\]

and set \(F(0,v)=|v|\). Then \(F\) is continuous, positive off the origin,
comparable to \(|x|^p+|v|\), and homogeneous under
\((x,v)\mapsto(\ell^{1+\sigma}x,\ell v)\). It is smooth off the origin:
near a point \((0,v_0)\) with \(v_0\ne0\), it agrees exactly with \(|v|\).
For \(\beta>0\), writing \(\psi=f^\beta\), direct differentiation gives

\[
v\partial_xF^\beta
=p r^{\beta-\sigma} z\{\beta\psi(z)-z\psi'(z)\}.
\tag{KP1.2}
\]

The angular expression in braces vanishes identically for \(|z|\ge2M\),
because \(\psi(z)=|z|^\beta\) there. Thus the fixed-velocity, \(x\to0\)
positive transport divergence in NB3.10 is removed exactly.

For \(0<\beta<\sigma\), every velocity second-difference integral of this
cost is finite at points off the origin. For example, at \(x\ne0\), smoothness
gives integrability near zero, and growth \(O(|w|^\beta)\) gives integrability
at infinity; kinetic scaling gives a factor \(r^{\beta-\sigma}\). At
\(x=0,v\ne0\), local smoothness near \(v\) and the same tail bound apply.

The exact linear tail in (KP1.1) matters. Replacing it by
\(\sqrt{1+\eta z^2}\) leaves a transport term of size
\(r^{1-\sigma}|v|^{\beta-1}\) at fixed nonzero \(v\), which still diverges
when \(\sigma>1\). An asymptotic linear tail without a quantified rate is
therefore insufficient.

**Unresolved obligation.** On the compact angular region \(|z|\le2M\), one
still needs a single choice of \(f\), reset control and \(\beta>0\) such that
the sum of transport, paired jump term, and worst admissible residual terms
has the desired negative sign. KP1 establishes no such inequality. In
particular, increasing \(c\) improves the transport at the steering minimum
but can worsen it elsewhere; it is not a proof of a global comparison.

## KP2 — Suppressing a stable residual path cannot give exact coupling at fixed cost

**Status: CHECKED elementary probability calculation.** Suppose a proposed
coupling leaves an independent residual symmetric stable process \(R\) in its
velocity difference, with Lévy density \(a|w|^{-d-\sigma}\), where \(a>0\).
For fixed \(T>0\),

\[
\mathbb P\left(\sup_{0\le t\le T}|R_t|\le\varepsilon\right)
\le\exp\{-c_{d,\sigma}aT\varepsilon^{-\sigma}\}.
\tag{KP2.1}
\]

Indeed, on the event on the left, both values immediately before and after
any jump lie in the closed \(\varepsilon\)-ball, so no jump has size greater
than \(2\varepsilon\). Such jumps form a Poisson process of rate
\(a\int_{|w|>2\varepsilon}|w|^{-d-\sigma}dw
=c_{d,\sigma}a\varepsilon^{-\sigma}\). The probability of no such jump is
the right-hand side. The same estimate holds when this residual is explicitly
realized as an independent stable component of a larger noise.

Consequently an argument that first obtains approximate steering by demanding
an \(\varepsilon\)-small residual *path*, and then sends \(\varepsilon\to0\)
with \(T\) fixed, does not retain a positive uniform probability of success.
This does not exclude feedback corrections, multiscale coupling, or endpoint
coupling. It also does not assert that every coupling has such an independent
residual component.

## KP3 — A finite-rate reset cannot be scheduled at a transverse position crossing

**Status: CHECKED under the explicit semimartingale assumptions below.** Let
\(X\) be continuous and adapted, and let \(\tau\) be a predictable stopping
time at which \(X_\tau=0\). Let a proposed reset mechanism be a point process
\(N\) with an absolutely continuous compensator
\(\int_0^t r_u\,du\), locally finite after stopping. Then

\[
\mathbb P(\Delta N_\tau\ne0,\ \tau<\infty)=0.
\tag{KP3.1}
\]

To prove this, localize so that the compensator is integrable, and use the
compensation identity for the predictable process
\(1_{\{t=\tau\}}\):
\(\mathbb E\Delta N_\tau=\mathbb E\int1_{\{t=\tau\}}r_tdt=0\).
Then remove the localization. For a first hitting of zero by a continuous
position difference started away from zero, the crossing time is predictable:
the first entries into \(\{|X|\le1/n\}\), with the usual localization if
needed, announce it.

In NB3 the rate for an exact reset of a nonzero velocity difference is
\(c\lambda|V|^{-\sigma}\). If \(|V_{\tau-}|>0\), this is locally finite
near \(\tau\). Thus the literal instruction “wait until the position
difference crosses zero, then perform the ordinary reset jump at that exact
instant” does not define a coupling with the prescribed jump compensators.
A singular accumulation of reset attempts as \((X,V)\to(0,0)\) is outside
this argument and remains possible in principle.

## KP4 — Full-path changes of stable intensity can be singular

**Status: CHECKED direct calculation.** Let \(L^{(a)}\) be a symmetric stable
process with Lévy density \(a|w|^{-d-\sigma}\), and fix \(T>0\). For
\(j\ge1\), let \(N_j\) count its jumps with
\(2^{-j-1}<|\Delta L|\le2^{-j}\) during \([0,T]\), and put

\[
m_j=T\int_{2^{-j-1}<|w|\le2^{-j}}|w|^{-d-\sigma}dw
=C_{d,\sigma}T2^{j\sigma}.
\]

Then \(N_j\) is Poisson with mean \(a m_j\), so

\[
\mathbb P(|N_j/m_j-a|>\epsilon)
\le a/(\epsilon^2m_j).
\]

The sum over \(j\) is finite. Borel–Cantelli gives
\(N_j/m_j\to a\) almost surely. Therefore the full càdlàg path laws for
two distinct intensities \(a\ne b\) are mutually singular: their measurable
sets specified by these limits are disjoint. Endpoint laws can nevertheless
overlap.

This rejects a general proof based on an absolutely continuous full-path
change of noise from one admissible stable intensity to another. It does not
reject a coupling of endpoint laws or the existence of a useful coupled
process. In particular, ellipticity alone does not supply a finite
change-of-measure cost for every synchronous-noise proposal.

## KP5 — What a Brownian coupling construction does and does not transfer

**Status: CHECKED source interface; no theorem application to the target.**
Kendall and Price, *Coupling Iterated Kolmogorov Diffusions*, Electronic
Journal of Probability 9 (2004), 382–410, Section 3.1 and Theorem 3.1,
describe an adapted coupling of Brownian motion and its first integral.
Primary full text:

<https://www.maths.tcd.ie/EMIS/journals/EJP-ECP/article/download/201/201-494-1-PB.pdf>

The relevant control alternates reflection with exact synchronous holding.
During a holding interval the velocity difference is constant; the position
difference then moves linearly until its next zero. This produces successive
half-cycles whose velocity scales decrease, and their durations have summable
bounds. This is an actual finite-time accumulation mechanism, not a single
jump at a position crossing.

For the target class, exact holding cannot be assumed while the two base
points differ. If their prescribed instantaneous velocity jump measures
differ, a constant velocity difference would force identical jump increments
and hence identical jump measures. Even the constant pair
\(\lambda|w|^{-d-\sigma}\) and \(\Lambda|w|^{-d-\sigma}\), with
\(\lambda<\Lambda\), cannot be held synchronously on a positive time
interval. Thus the paper's holding step is unavailable uniformly for the
full measurable-coefficient class. A successful adaptation needs a substitute
that controls residual motion during each falling phase and still forces
summable coupling scales. That substitute is unresolved here.

The cited Brownian result is used only to identify this exact interface and
to prevent the erroneous claim that finite-time accumulation couplings are
impossible. It is not used to assert any regularity theorem for the target.

## KP6 — A sharper exact coupling and its angular inequality

**Status: CHECKED algebra by the author; sufficient inequality unresolved.**
In dimension one, at two fixed base points write the even jump densities as
\(K_1(w),K_2(w)\), each between \(\lambda\nu(w)\) and
\(\Lambda\nu(w)\), where \(\nu(w)=|w|^{-1-\sigma}\). For a nonzero reset
size \(a\), use the full overlap

\[
q_a(w)=\lambda\min\{\nu(w),\nu(w+a)\}.
\]

Its finite mass is explicit:

\[
R_a=\int q_a(w)dw
=\frac{2^{1+\sigma}\lambda}{\sigma}|a|^{-\sigma}.
\tag{KP6.1}
\]

For \(a>0\), split the integral at \(-a/2\); on the right the minimum
is \(|w+a|^{-1-\sigma}\), and reflection gives the identical left half.
This proves (KP6.1); the negative case follows by symmetry.

Use two coupled branches: jumps \((w,w+a)\) at density \(q_a(w)/2\), and
\((w,w-a)\) at density \(q_{-a}(w)/2\). The intensity removed from *each*
marginal is the same even function

\[
m_a(w)=\tfrac12\{q_a(w)+q_{-a}(w)\}\le\lambda\nu(w).
\]

The equality of the second marginal follows from
\(q_a(u-a)=q_{-a}(u)\) and \(q_{-a}(u+a)=q_a(u)\). Couple the remaining
common intensity \(\min(K_1,K_2)-m_a\) synchronously. The only remaining
unmatched marginal intensities are \(K_i-\min(K_1,K_2)\); these are even.
Consequently, for a smooth cost depending only on the velocity difference,
the exact coupled velocity generator is

\[
\frac{R_a}{2}\,\delta_a\psi(V)
+\frac12\int_{\mathbb R}\delta_w\psi(V)
                    |K_1(w)-K_2(w)|\,dw,
\quad
\delta_a\psi(z)=\psi(z+a)+\psi(z-a)-2\psi(z).
\tag{KP6.2}
\]

There is no missing first-moment drift: the aggregate marginal densities
removed and left unmatched are even, so all symmetrically truncated
compensation terms vanish. Although \(q_a\) has an unbounded tail, it is
finite, and each branch changes the difference by the fixed amount \(\mp a\).
Thus (KP6.2) is valid for the costs of KP1 with \(0<\beta<\sigma\).

After kinetic scaling to \(r=1\), a sufficient universal upper bound is

\[
\begin{split}
\mathcal G_\beta(z)={}&p z\{\beta\psi(z)-z\psi'(z)\}\
&+\frac{2^\sigma\lambda}{\sigma}
\min\left(0,\inf_{a\ne0}|a|^{-\sigma}\delta_a\psi(z)\right)\
&+\frac{\Lambda-\lambda}{2}
\int_{\mathbb R}(\delta_w\psi(z))_+|w|^{-1-\sigma}dw.
\end{split}
\tag{KP6.3}
\]

The zero option is complete synchronization of the common intensity.
The positive-part upper bound follows from
\(|K_1-K_2|\le(\Lambda-\lambda)\nu\). In particular, this construction
does not leave two full independent residual kernels: the common part of
those residuals can still be synchronized. This substantially improves the
earlier crude bound.

For any fixed positive smooth \(f\) as in KP1 and \(g=\log f\), division by
\(\beta\) and \(\beta\downarrow0\) gives the formal logarithmic sign test

\[
\begin{split}
\mathcal G_0(z)={}&p(z-z^2g'(z))\
&+\frac{2^\sigma\lambda}{\sigma}
\min\left(0,\inf_{a\ne0}|a|^{-\sigma}\delta_ag(z)\right)\
&+\frac{\Lambda-\lambda}{2}
\int_{\mathbb R}(\delta_wg(z))_+|w|^{-1-\sigma}dw.
\end{split}
\tag{KP6.4}
\]

For a fixed \(z\) and fixed reset \(a\), dominated convergence justifies
these limits: use smoothness at zero and logarithmic growth at infinity.
To turn an optimized numerical (KP6.4) into (KP6.3), one would still need a
uniform angular margin and uniform control of the optimizing reset choices;
no such passage is claimed.

There is also an exact one-sided comparison, useful for rejecting a proposed
profile without relying on a small-exponent expansion. Since
\(e^u\ge1+u\),

\[
\frac{\delta_a(f^\beta)(z)}{\beta f(z)^\beta}
\ge \delta_a(\log f)(z).
\]

Taking the positive part, integrating, and taking the infimum in the reset
term preserves this lower bound. The normalized transport term is already
exact. Hence

\[
\frac{\mathcal G_\beta(z)}{\beta f(z)^\beta}
\ge \mathcal G_0(z).
\tag{KP6.5}
\]

Thus a positive value of the logarithmic bound at a rigorously checked point
rules out every \(\beta>0\) for that fixed profile within this sufficient
inequality. Decreasing the exponent cannot repair such a sign defect.

### KP6a — First reproducible numerical sign probe

`coupling_grid_probe.py` and `coupling_grid_results.json` record an executed
floating-point probe of (KP6.4), normalized to \(\lambda=1\). The 324
profiles use \(\sigma\in\{.5,1,1.5\}\),
\(\Lambda/\lambda\in\{1,2,10\}\), \(c\in\{.25,1,4,16\}\),
\(\eta\in\{.1,1,10\}\), and
\(M/(c+1)\in\{1.25,2,4\}\). A quintic smooth cutoff implements KP1.1.
The code minimizes over a logarithmic reset grid plus the jump landing at
the core minimum, and uses logarithmic quadrature for the positive integral.

No tested profile has a nonpositive sampled maximum. The smallest maxima
at equal coefficients are approximately \(.315,.234,.297\), respectively
for the three values of \(\sigma\). At contrast two, the smallest maxima
are approximately \(8.22,2.64,2.56\); their worst point is at or near the
steering minimum, where no symmetric reset gives a negative second
difference. At contrast ten, all three smallest maxima exceed twelve.

This is **uncertified numerical evidence about this finite profile family**.
The grid misses reset sizes and angular points, quadrature is not interval
certified, and the small-jump endpoint is truncated. It is neither a proof of
failure of every profile in this family nor an obstruction to other costs or
couplings. Its concrete conclusion is that the simplest angular cutoff does
not presently supply a plausible global inequality, even at equal coefficients.

## KP7 — The velocity-axis inequality does close

**Status: CHECKED by the author.** At a difference state \(X=0,V\ne0\),
KP1's exact tail gives \(F(0,V)^\beta=|V|^\beta\) and zero transport
derivative. Choose reset size \(a=V\) in KP6. Its contribution is

\[
\frac{2^\sigma\lambda}{\sigma}
 (2^\beta-2)|V|^{\beta-\sigma}.
\tag{KP7.1}
\]

For \(0<\beta\le\min(1/2,\sigma/2)\), the residual bound satisfies

\[
\int_{\mathbb R}
\bigl(|V+w|^\beta+|V-w|^\beta-2|V|^\beta\bigr)_+
 |w|^{-1-\sigma}dw
\le C_\sigma\beta |V|^{\beta-\sigma}.
\tag{KP7.2}
\]

After scaling take \(V=1\). For \(0\le w\le1/2\), concavity of
\(t^\beta\) makes the second difference nonpositive. For \(w\ge1/2\),
its positive part is at most
\(2\beta\log(1+w)(1+w)^\beta\): use
\(a^\beta-1\le\beta\log(a)a^\beta\) for \(a\ge1\), while the term
\(|1-w|^\beta-1\) is nonpositive when \(|1-w|\le1\). The integral of
\(\log(1+w)(1+w)^{\sigma/2}w^{-1-\sigma}\) on \([1/2,\infty)\) is
finite. Evenness supplies the other half-line and proves (KP7.2).

Since \(2^\beta-2\le\sqrt2-2<0\), (KP7.1) dominates the residual in
KP6.3 if \(\beta\) is at most a sufficiently small multiple of
\(\lambda/\Lambda\), with the multiple depending only on \(\sigma\).
The resulting upper bound is strictly negative at every nonzero velocity-axis
state. It is uniform over all pairs of admissible kernels.

This establishes an exact boundary condition for the angular problem, not
a global cost. At \(x\ne0\), no velocity jump can send \((X,V)\) to the
origin, and the order-one gain in (KP7.1) becomes only order \(\beta\)
for a fixed positive ratio of costs. The compact angular transition still
requires a separate argument.

## KP8 — An asymmetric reset with exact compensating reflection

**Status: CHECKED marginal and generator algebra by the author; angular sign
unresolved.** The following differs from the invalid uncompensated single
reset in NB3. It keeps its desired reset and realizes the full required
compensation through an explicit second family of jumps.

For \(a>0\), use \((w,w+a)\) at density \(q_a(w)\) from KP6, so the
difference jumps by \(-a\) at rate \(R_a\). On \(w>0\) set

\[
A_a(w)=q_{-a}(w)-q_a(w)\ge0,
\]

and use the reflection pair \((w,-w)\) at density \(A_a(w)dw\). This
changes the difference by \(+2w\). The intensity removed from each marginal
is \(\max(q_a,q_{-a})\): for the first marginal, on \(w>0\) it is
\(q_a+A_a=q_{-a}\), while on \(w<0\) it is \(q_a\); the second
marginal is identical by reflection. This removed intensity is even and at
most \(\lambda\nu\). Couple
\(\min(K_1,K_2)-\max(q_a,q_{-a})\) synchronously, and leave only the
same even mismatch intensities as in KP6. This is an admissible coupling.

Its exact difference generator is

\[
R_a[\psi(V-a)-\psi(V)]
+\int_0^\infty A_a(w)[\psi(V+2w)-\psi(V)]dw
+\tfrac12\int_{\mathbb R}\delta_w\psi(V)|K_1-K_2|(w)dw.
\tag{KP8.1}
\]

For negative \(a\), reflect the construction, replacing the compensating
jump by \(2\operatorname{sgn}(a)w\) and using \(A_{|a|}\). In particular,
the compensating jumps cannot be omitted from (KP8.1).

The scaled density \(A_a(w)=\lambda a^{-1-\sigma}A_1(w/a)\), with the
coefficient \(\lambda\) omitted from \(A_1\), is

\[
A_1(u)=
\begin{cases}
(1-u)^{-1-\sigma}-(1+u)^{-1-\sigma},&0<u<1/2,\\
u^{-1-\sigma}-(u+1)^{-1-\sigma},&u\ge1/2.
\end{cases}
\tag{KP8.2}
\]

It is integrable at zero and infinity and has finite first moment, since it
is \(O(u)\) at zero and \(O(u^{-2-\sigma})\) at infinity. Direct integration
of the three powers gives

\[
\int_0^\infty A_a(w)dw
=R_a(1-2^{-\sigma}),
\qquad 2\int_0^\infty wA_a(w)dw=aR_a.
\tag{KP8.3}
\]

For the second identity there is also a robust marginal proof: the finite
joint jump measure just constructed has identical marginal measures, so the
integral of the difference of bounded clipped identity functions is zero.
Let the clipping level increase. The difference of two clipped identities
is bounded by the absolute difference of its arguments, which is integrable
here because \(aR_a+2\int wA_a(w)dw<\infty\). Dominated convergence shows
that the mean difference jump is zero, giving (KP8.3). No nonexistent first
moment of an individual stable marginal is subtracted.

Thus the desired reset occurs with relative probability
\(1/(2-2^{-\sigma})>1/2\) among these finite coupled events, balanced by
rarer, larger jumps in the opposite direction. This provides an alternative
control to the equal-probability symmetric reset of KP6.

For the logarithmic angular cost, the controlled term replacing the second
line of KP6.4 is

\[
\lambda\inf_{a\ne0}|a|^{-\sigma}
\left\{
\frac{2^{1+\sigma}}{\sigma}[g(z-a)-g(z)]
+\int_0^\infty A_1(u)[g(z+2au)-g(z)]du
\right\},
\tag{KP8.4}
\]

with synchronization also allowed. The residual positive-part term is
unchanged. The exact exponential comparison behind KP6.5 applies to this
coupling as well. The policy-search script has an `--coupling asymmetric`
option implementing (KP8.4), with positive quadrature and recorded zeroth-
and first-moment diagnostics. Its output remains uncertified numerical
evidence, not a continuum sign certificate.

## KP9 — Spline-policy probe: one plausible small-contrast candidate

**Status: NUMERICAL CANDIDATE ONLY.** `coupling_policy_probe.py` uses a
\(C^2\) compactly supported cubic-spline correction to a smooth log-cost
which is exactly \(\log|z|\) outside a bounded interval. Each fixed reset
policy gives a linear program in the spline coefficients and positive-part
majorants. The policy is then updated by minimizing the reset term over a
finite set. This is not a global optimization proof.

The first symmetric-reset run at \(\sigma=1,\Lambda/\lambda=1\) appeared
feasible on its optimization grid, but the separate script
`coupling_policy_recheck.py` found a positive value about \(2.12\) between
those nodes. That candidate is rejected. At contrasts \(1.1\) and \(2\),
symmetric policy searches remained positive; denser rechecks gave maxima
about \(.0807\) and \(.9893\) for the stored shifted and unshifted
candidates, respectively. The finer search at contrast \(1.1\) still had
positive optimization maximum about \(.0393\).

The asymmetric control KP8 gives a stronger result. The command

```text
python coupling_policy_probe.py --sigma 1 --ratio 1.1 --init-c 2 --density 4 --coupling asymmetric
```

produced a negative optimization-grid maximum about \(-.1531\). Its exact
spline coefficients are stored in
`coupling_policy_sigma1_ratio1.1_init2_dense4_asymmetric.json`.
The separate script `coupling_asymmetric_recheck.py` then selected an
admissible reset at each of 2,413 denser angular nodes, reevaluated that reset
using 500 positive Gauss nodes, and used 4,000 logarithmic nodes for the
residual integral. It checked both the logarithmic expression and the
normalized finite-exponent expression
\(\mathcal G_\beta/(\beta f^\beta)\).

| Exponent \(\beta\) | Largest sampled normalized generator |
|---|---:|
| logarithmic limit | \(-0.0201314\) |
| \(0.001\) | \(-0.0200541\) |
| \(0.01\) | \(-0.0193741\) |
| \(0.05\) | \(-0.0166681\) |

All four maxima occurred at the farthest positive tail sample \(z=1300\).
The computed compensation quadrature mass and first moment agree with the
exact values \(2\) and \(4\) to about \(10^{-15}\); this is an accuracy
diagnostic, not an error certificate for the cost integral. The results are
stored in `coupling_asymmetric_recheck_results.json`.

At contrast \(2\), the corresponding asymmetric policy search remained
positive, with optimization maximum about \(.7302\). This is not a
nonexistence result for that contrast.

**What is still missing even for the small-contrast candidate:** a certified
continuum inequality between the sampled angular nodes; rigorous quadrature
error bounds; analytic control of all tail angles; and the deterministic
doubling-variable or stochastic coupling argument converting the cost into
the required localized parabolic Hölder estimate. The computation supplies
none of these automatically. In addition, the exact target requires every
ellipticity ratio, whereas the surviving numerical candidate only tests
\(\sigma=1\) and contrast \(1.1\).

Independent `coupling_algebra_audit.md` checks KP6 and KP8's marginal and
generator algebra at its recorded frozen source hash. It expressly excludes
these numerical sign tests and every global regularity conclusion.

## Current next obligation

Construct a quantitative multiscale feedback coupling which tolerates the
unavoidable residual motion while the base points differ, or prove a global
compact-angular Lyapunov inequality after KP1's repair. Any successful
construction must retain the prescribed marginals, include NB3's compensation,
and supply a quantitative coupling/exit bound strong enough to imply an
oscillation reduction. None of KP1–KP5 supplies that missing result.
