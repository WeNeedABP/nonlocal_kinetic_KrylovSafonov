# Holder estimate for finitely many fixed increment regions

**Post-audit ledger, 2026-10-23.** The independent review in `finite_partition_audit.md` (Git blob `0967fe109f19d38f504036eaa57b021bc1a1cdd4`) found **NO_GAP_FOUND** for the complete proof at frozen blob `c1f131132eb2b8abd9dac27175ff265e7dca5034`, in its explicit `C1(t,x)/C2(v)` domain with constants allowed to depend on the fixed number of increment regions. This is an established partial theorem at the level of written independent-agent review, not formal verification or a full-target solution. The proof below is unchanged; its pre-audit wording is retained as history. This ledger is the only edit after the audited version.

**Status: additional complete partial-theorem candidate; written proof and self-review, independent audit pending.** This extends the mechanism in `angular_holder.md` using AE1 instead of AE5. The new ingredient is a radial-tail transport that constructs actual smooth-base processes even when the increment coefficient depends on radius. The number of increment regions enters the final constants. No uniform assertion as that number tends to infinity, and no full-target conclusion, is claimed.

## FP1 — Exact statement

Fix `d>=1`, `0<sigma=2s<2`, `0<lambda<=Lambda`, and a positive integer `N`. Let `E1,...,EN` be a fixed measurable partition of `R^d\{0}`, with each region symmetric under `w -> -w`. Regions of zero Levy measure may be ignored, and modifying null boundaries is immaterial. At every interior base point suppose

\[
K(t,x,v,v+w)=\sum_{j=1}^N a_j(t,x,v)\mathbf1_{E_j}(w)
 |w|^{-d-\sigma},
\qquad\lambda\le a_j\le\Lambda.
\tag{FP1.1}
\]

The scalar fields `a_j` may be arbitrary measurable. The regions may have arbitrary radial and angular geometry; they are independent of the base point. They need not be cones, shells, or connected sets.

In the explicit classical domain of AH1 (local `C1` in time and position and `C2` in velocity, with continuous compact-interior derivatives and bounded measurable exterior-velocity values), the exact target interior estimate holds with constants

\[
\alpha=\alpha(d,s,\lambda,\Lambda,N)>0,
\qquad C=C(d,s,\lambda,\Lambda,N)<\infty.
\tag{FP1.2}
\]

The norms of both the solution and source are essential norms, as in AH1. Constants are independent of the shapes, scales, and separation of the `E_j`, and of every modulus of continuity of the `a_j`.

The proof uses the complete AH comparison and oscillation argument at frozen proof blob `54209e05906e058ee9f1bef5db5f7d3e871734cf`, independently inspected in `angular_holder_audit.md` blob `970d13f7606982d9971a533478f544e09ca39ca6`. It changes only process construction, the entropy input, and the scale-closure verification, as detailed below. The proof of FP1 itself has not yet received an independent audit.

## FP2 — A radial-tail transport for every smooth-base stable-like coefficient

This construction applies to a jointly Borel even coefficient `b(t,z,w)` satisfying `lambda<=b<=Lambda`, provided for each fixed time it is globally Lipschitz in the base `z`, uniformly in `w`, with constant `L` on the bounded time interval in question. No radial or angular regularity is required. The Borel requirement is explicit here because the inverse map is used as a stochastic-integral coefficient; FP3 explains how the measurable theorem data supply such approximants without changing the almost-everywhere comparison problem.

For `theta in S^(d-1)`, define

\[
A_{t,z,\theta}(r)=\sigma\int_r^\infty
 b(t,z,q\theta)\frac{dq}{q^{1+\sigma}}.
\tag{FP2.1}
\]

It is continuous and strictly decreasing from infinity to zero, and

\[
\lambda r^{-\sigma}\le A_{t,z,\theta}(r)
\le\Lambda r^{-\sigma}.
\]

For every reference radius `s>0`, let `R(t,z,s,theta)` be the unique positive solution of

\[
A_{t,z,\theta}(R)=s^{-\sigma}.
\tag{FP2.2}
\]

The inverse is jointly Borel measurable: its superlevel sets are determined by the corresponding measurable strict inequalities for `A`. Its bounds are

\[
\lambda^{1/\sigma}s\le R(t,z,s,\theta)
\le\Lambda^{1/\sigma}s.
\tag{FP2.3}
\]

Evenness of `b` gives `R(t,z,s,-theta)=R(t,z,s,theta)`. Define

\[
F(t,z,s\theta)=R(t,z,s,\theta)\theta.
\]

Thus `F` is odd in its reference increment and has stable linear growth in that increment.

### Exact pushforward

For every output radius `r`, the reference tail mapped above `r` is

\[
\begin{aligned}
\int_{\{s:R(t,z,s,\theta)>r\}}s^{-1-\sigma}ds
&=\frac1\sigma A_{t,z,\theta}(r)\\
&=\int_r^\infty b(t,z,q\theta)q^{-1-\sigma}dq.
\end{aligned}
\tag{FP2.4}
\]

Equality of tails determines these locally finite measures away from zero. Integrating also over direction shows that `F(t,z,.)` pushes the isotropic reference measure `|w|^{-d-sigma}dw` exactly to `b(t,z,u)|u|^{-d-sigma}du`. No derivative of `b` in radius or direction was used.

### State Lipschitz estimate

Let `u=R(t,z,s,theta)` and `v=R(t,z',s,theta)`, and assume `v>=u`; the opposite order is identical after interchanging the states. The base Lipschitz assumption gives

\[
|A_{t,z',\theta}(u)-A_{t,z,\theta}(u)|
\le L|z-z'|u^{-\sigma}.
\]

Both `A_(t,z,theta)(u)` and `A_(t,z',theta)(v)` equal `s^(-sigma)`. The lower coefficient bound therefore yields

\[
\begin{aligned}
\sigma\lambda v^{-1-\sigma}(v-u)
&\le\sigma\lambda\int_u^v q^{-1-\sigma}dq\\
&\le A_{t,z',\theta}(u)-A_{t,z',\theta}(v)\\
&\le L|z-z'|u^{-\sigma}.
\end{aligned}
\]

Using (FP2.3) on the last expression proves the global bound

\[
|F(t,z,w)-F(t,z',w)|
\le \frac{\Lambda^{1+1/\sigma}}{\sigma\lambda^2}
 L|z-z'||w|.
\tag{FP2.5}
\]

The coefficient is allowed to have discontinuities at every radial partition boundary: strict positivity of the radial measure, not radial differentiability, gives the estimate.

### Actual process and compensation

Use `F` in the compensated-small-mark/uncompensated-large-mark equation AH3.5. Bounds (FP2.3)--(FP2.5) give exactly the square-integrable small-mark growth and Lipschitz estimates used in AH3's Picard construction. Reference marks larger than one still have finite rate, so the same interlacing constructs a unique nonexplosive process and a measurable solution map. Restart of the reference Poisson noise gives the strong Markov property, also with negative spatial drift for backward characteristics.

The cutoffs `|w|<=1` and `|F(t,z,w)|<=1` differ only on a fixed annulus bounded away from zero, by (FP2.3). Their compensation difference is odd in `w` and hence vanishes. The pushforward (FP2.4) therefore gives precisely the original even generator with zero symmetric-compensated velocity drift and no continuous martingale covariance. Weak forward equations, narrow continuity, uniform stable tails, and stopped classical jump calculus follow exactly as in AH3.

## FP3 — Smooth approximation and the entropy input

If the theorem data are measurable in completed Lebesgue sigma fields, first choose Borel representatives. For each fixed increment cell choose a Borel representative up to a Levy-null set, make it symmetric by intersecting it with its reflection, restore disjointness by assigning overlaps to the first index, and assign the remaining symmetric Borel null set to one cell. This produces an exactly symmetric Borel partition with the same generators at every base point. Choose Borel representatives of the base fields, clipped to `[lambda,Lambda]`. Their change affects the differential inequality only on a base Lebesgue-null set, which the comparison argument already permits.

Extend each base field by an admissible constant outside the base domain and mollify only in `(t,x,v)`, obtaining `a_(j,n)` with the same bounds. Define

\[
b_n(t,z,w)=\sum_{j=1}^N a_{j,n}(t,z)\mathbf1_{E_j}(w).
\]

For each `n`, this is globally Lipschitz in the base uniformly in increments. It is even and satisfies the stable bounds. FP2 supplies an actual process for it from every initial state. Its existing weak probability law meets the hypotheses of AE1 in `angular_entropy.md`, which explicitly applies to **any finite symmetric measurable increment partition**, not only an angular partition. Thus its joint spacetime density satisfies

\[
\int_0^T\!\int(1+\rho_n)\log(1+\rho_n)
\le C(d,\sigma,\lambda,\Lambda)\,[1+(1+N)T].
\tag{FP3.1}
\]

The entropy constant is independent of the partition geometry and of `n`. AE1's finite-partition proof was independently inspected in `angular_audit.md`; the relevant source snapshot is `angular_entropy.md` blob `afbb41377b07fb255b50a9f6ea2f25b41e82cfcc`.

For completeness the resulting projected modulus on a stopped unit velocity ball is

\[
\Omega_N(q)=\min\left\{T,
\inf_{M\ge1}\left(M|B_1|q+
 \frac{C[1+(1+N)T]}{\log(1+M)}\right)\right\},
\tag{FP3.2}
\]

with a fixed normalized horizon. It tends to zero with `q`, uniformly over partition geometry and starts. Backward reflection and conditional restart work as in AH4.

## FP4 — Generator error, comparison, and scale closure

For the fixed classical compact-velocity test `G` used in AH5, let

\[
L_jG(t,x,v)=\frac12\int_{E_j}
 [G(t,x,v+w)+G(t,x,v-w)-2G(t,x,v)]
 |w|^{-d-\sigma}dw.
\]

Each is well defined. Uniform second derivatives at small increments and boundedness at large increments imply

\[
|L_jG|\le C_G\int_{E_j}\min(|w|^2,1)|w|^{-d-\sigma}dw=:C_j,
\quad \sum_j C_j<\infty.
\]

The generator error is exactly

\[
e_n=\sum_{j=1}^N(a_{j,n}-a_j)L_jG.
\tag{FP4.1}
\]

It is uniformly bounded on each compact base region and tends to zero there in `L1`, because `N` is fixed and every base coefficient converges locally in `L1`. Combining this with (FP3.1) gives the identical uniform-start error estimate from AH4.4, with entropy constant now depending on `N`.

Apply AH5's essential-norm clipping and velocity cutoff directly to the original kernel (FP1.1). Its almost-everywhere supersolution inequality is valid in the comparison region. Every approximant gives zero time occupation to the exceptional joint null set. The actual-process jump formula therefore gives the same comparison with error tending to zero uniformly on each fixed compact configuration.

AH6 now applies without modification: support and hitting constants are uniform in `n` and in partition geometry, with permitted dependence on `N` through the occupation modulus. Send `n` to infinity for each fixed comparison before obtaining the exact deterministic growth and radius statements. The geometric recurrence then gives a structural one-scale oscillation reduction, with constants depending on `N`.

Under a kinetic dilation by a velocity factor `r`, the new increment regions are `r^(-1)E_j`; they remain a symmetric fixed partition with exactly `N` pieces. Galilean changes alter only the base variables. Therefore this entire subclass, with the partition allowed to vary but its cardinality fixed, is closed under NB2's normalization. Tail clipping changes the source and not the coefficient class. The audited NB2 iteration proves (FP1.2).

No process for an unsmoothed measurable coefficient is required. No constant is asserted to remain bounded as `N` tends to infinity. In particular the many-shell invariant-density concentration examples, whose number of pieces grows, do not contradict this theorem and do not become full-target counterexamples through this result.
