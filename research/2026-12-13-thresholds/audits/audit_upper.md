# Independent review of the near-one interval

**Verdict — NO_GAP_FOUND.** For fixed $d$ and finite $R=\Lambda/\lambda$
the argument supplies $b(d,R)<1$ and a positive Euclidean exponent
valid for $b<s<1$. The constant in the original estimate may depend on
$d,s,\lambda,\Lambda$. This suffices for the upper exclusion in the
threshold paper. I checked the derivation including the diffusion
estimates, the viscosity argument, the new geometry and the nonlocal
limit. This is a written mathematical review by a separate Codex agent,
13 December 2026.

## Scope and versions

I compared the marked target in the preceding order checkpoint (Git
blob d779c8b0231a980265cfded2359f58b02c23e9ca) with the threshold
review packet. They agree including both markers, excluding the
trailing newline, in 1508 bytes with SHA-256
6471c5b268738d6b7e19b5de5acaef919cb66a382863228ea0baac238ef8ce64.
I reviewed the following files under research/2026-12-13-thresholds/.

| File | Git blob | Scope |
| --- | --- | --- |
| notes/nearone_new.md [U] | 90f7b7ecb58103aae9a898bfe5c0b9bb305315bc | Entire argument |
| proof/thresholds.tex | 50b7746bb5cd83f07008a261c2822928fb35a93c | Problem, classical convention and use of [U] |

I read the following sources at commit
9b557aaa38d399566df570f936dc87d4e5db4812 of
lukasniebel/nonlocal_kinetic_KrylovSafonov. The first three are in
research/legacy-root/notes/2026-10-26b/ and the last is in
research/2026-10-28/manuscripts/.

| File | Git blob |
| --- | --- |
| local_kinetic_viscosity_pucci_bridge_20261026b.md (VP) | 04ffb067a9eeee263f6c70ec7e6af0c090d9b868 |
| near_local_weighted_holder_blowup_20261026b.md (NLB) | 2ff92ef6aa9d1194fdce93e7cd52a9d6e6b63879 |
| near_local_exact_target_corollary_20261026b.md (NTC) | bb2b49a6f8421da2b1f8f40affb84e95fa748009 |
| near_local_kinetic_regularity.tex (October) | 621639d6efa003c342f5ef6207654057561c1ab9 |

I used the displayed NLB version, which includes the essential-norm
argument, in place of the earlier one cited in NTC. I reconstructed
the steps of October §3 on controls and viscosity approximation,
Appendices A–B and §§4–7. The new argument in [U] replaces the
covering and level-set input in the older proof. No earlier review
verdict, external geometric theorem or strong-solution Harnack theorem
is needed for the checks below. I did not audit claims about the
wording of the external paper, the stronger weak Harnack assertion
of VP5, the other sectors or the rest of the threshold theorem.

## 1. Uniform occupation and hitting

With $lI\le A\le LI$, the change $Y=X-tV$ takes the diffusion
to a martingale in $(Y,V)$ with noise matrix $L_t\sqrt{2A_t}$,
$L_t=(-tI,I)^\top$ in block notation. The weak equation for its
law uses the matrix measure $\mathsf Q_t$ obtained by weighting by
$A_t$. Itô gives this equation before any density is known.
For $G=\int_s^{s+h}L_rL_r^\top dr$, removing the shear at $s$
leaves scalar blocks $h^3/3,-h^2/2,h$. Thus $\det G=(h^4/12)^d$,
$L_s^\top G^{-1}L_s=(4/h)I$, and $G(8h)-2G(h)$ has positive first
block $170h^3$ and two-dimensional determinant $59h^4$ per coordinate.

I checked the regularization and absorption in Appendix A. Fix the
right endpoint $t=s+h$ for the $s$ derivative. Convolving the law
and $\mathsf Q_s$ with the Gaussian of covariance $2\theta G$
gives $P,U$ and $B=U/P$. The derivative of the moving covariance
subtracts $\theta I$ from $B$ in the smoothed equation. For
$H=\int P^q$, integration by parts followed by completing the
square costs $dq(q-1)/(4(l-\theta))$ times the weighted sum of
squares of the directional derivatives of $B_{ij}$. For
$\mathcal F=\int P^q|B|_{\rm F}^2$, the negative $\theta$ derivative
controls the full $G$-gradient squares with factor $2(2-q)/q$.
Indeed the remaining square for $b=B_{ij}$ is
$q(q-1)|b\nabla\log P+(2/q)\nabla b|_G^2$. The score formulas
give square integrability with weight $P$, and $P^{q-1}$ is bounded
away from the covariance degeneracy $h=0$. These estimates justify
removing cutoffs at fixed $h\ge\varepsilon>0$. No time derivative of
the unsmoothed coefficient is taken.

Using $L_sL_s^\top\le4G/h$ and integrating over $l/4\le\theta\le l/2$
gives the prefactor $dq^2(q-1)/((2-q)l)$ on the functional difference
divided by $h$. Convexity of $u^2/p^{2-q}$ for $p>0$, $1<q<2$, gives
monotonicity under additional Gaussian smoothing. At each fixed $s$
the difference is therefore bounded above by $F(h)-F(8h)$ with
$F(h)=\mathcal F_s((l/4)G(h))$. Integrating against $dh/h$ from
$\varepsilon$ costs at most $F(\varepsilon)\log 8$. The density
ratio bound $2^d$ and averaging over the parameter interval give
the absorption coefficient

$$
 \frac{4d^2L^2q^2(q-1)2^{dq}\log 8}{(2-q)l^2}.
$$

It tends to zero as $q\downarrow1$. The initial law contributes
$O(H_0^{1-2d(q-1)})$ for horizon $H_0$ when $2d(q-1)<1$.
The regularized integrals are finite before absorption. Jensen,
weak compactness and testing against compactly supported continuous
functions identify the limiting space-time density. The inverse
shear has unit Jacobian. The resulting occupation norm has time
power $1-(2d+1)/p$ with $p=q/(q-1)>2d+1$. This proof is uniform
in the selected diffusion coefficients.

For the stopped velocity ball in Appendix B, the lower bound on
$A:D^2\psi/\psi$ follows by minimizing
$8l/\delta^2-(8l+4dL)/\delta$, $\delta=1-|y|^2$. The stopped
exponential times $\psi$ is a submartingale with zero contribution
at exit. This gives the required positive survival probability.
The Girsanov density for an energy-$E$ shift has second moment at
most $\exp(E/(2l))$, so Cauchy–Schwarz gives a positive tube
probability under the original law. For the quadratic control in
October §3, the energy is

$$
 12|y|^2/h^3-12y\cdot\omega/h^2+4|\omega|^2/h
 \le16(|y|^2/h^3+|\omega|^2/h).
$$

Its integral and terminal value are $y$ and $\omega$. A positive
time gap and bounded data make the energy uniform. The constant
continuation stays in the interior target ball for a uniform time,
and integrating the velocity error controls the position error.
The open stopping region can include both compact sets and a
neighborhood of these paths.

Under kinetic scaling the residence time is $\kappa r^2$ and the
volume factor is $r^{4d+2}$. The stopped occupation estimate thus
bounds the probability of missing the indicated subset on the
residence event by $C(\mu|B|)^{1/p}/\kappa$. This proves both
propagation inputs, allowing a factor two in $\mu$ to pass to
compact subsets. They only need a later interior point of the target
even when the source and target overlap.

## 2. Transfer to continuous viscosity supersolutions

The quotient in VP2 is $y\circ z^{-1}$, whose spatial component is
$y_x-x-t(y_v-v)$. A minimizing shift is small by comparison with
the zero shift. Holding that shift fixed gives an upper competitor
equal at the lower contact. A lower test transfers because left
translation commutes with $T$ and $D_v$. The common local upper
Hessian bound for the penalties gives Euclidean semiconcavity
at each fixed inf-convolution parameter.

The Alexandrov quadratic with a small negative quadratic correction
is a lower test. After ordinary smoothing the derivatives converge
almost everywhere, using differentiation of the Hessian measure.
The singular part is nonpositive and has zero density almost
everywhere. The upper Hessian bound and local Lipschitz bound control
the positive part of $Tu+P^-(D_v^2u)$ uniformly in the smoothing
radius. Dominated convergence therefore gives precisely the finite
$L^p$ error required by the occupation bound.

The selector excess on an eigenvalue $h$ is
$(L-l)(|h|-h^2/\sqrt{h^2+\tau^2})/2\le(L-l)\tau/2$.
A smooth cutoff to $lI$ preserves the bounds. Stopped Itô puts
the hit contribution on the lower-bound side and subtracts the
positive residual and this excess. Nonnegativity discards the
other endpoints. Compact approximation and the successive limits
in VP4 work because the hitting probability and occupation norm
are uniform over the selectors. No limiting stochastic process
is required.

## 3. The new finite covering and earliest-time contraction

The later interior time $-1/4$ works from $S$ to $B$, and the
latest time of $W_m$ is $-1$, strictly before the interior of $S$.
For $r=r_0$ the targets $G_{a,r_0}S$ have a common interior radius
for $z\in Q$ by compactness and the bounded inverse affine maps.
Their gap from $E_1$ is positive. All paths are bounded once
$m,r_0$ are fixed. For the links within a scaled cylinder all
starting times are at least three after reducing $r_0$. For the
last link from $E_1$, intersecting the stopping region with
$\{t>-\varepsilon\}$ leaves all events from time zero or later
unchanged. One can take the approximation limits at each fixed
margin. The norm constants after those limits are independent of
the margin.

For intersecting cylinders of radii $r\le R$, connecting through
an intersection point gives time and velocity bounds $3R^2/2$
and $3R$. The spatial error includes the flight-line discrepancy
over a time at most $r^2$. It is bounded by
$R^3+2r^3+2Rr^2\le5R^3$. Hence fourfold dilation covers the
discarded cylinders, and greedy selection recovers volume fraction
$c_d=4^{-(4d+2)}$.

On a fixed line $x=y+tv$ meeting a cylinder at $t$, every time
$s$ in its predecessor interval has spatial error at most
$r^3+|s-t|r\le(m+2)r^3$. The full interval lies in a single
connected component of the stack slice. That component has length
at least $mr^2$ and its right endpoint is at least $t-r^2$.
Extending each such component on the right by its length divided
by $m$ therefore covers the original slice, including any overlaps.
The shear has determinant one. This proves $|U|\le(1+1/m)|V|$.

The order of choices matters. The near-full fraction fixes $\mu$
before $m$ is chosen. Then $\gamma=1/((1-c_d\mu)(1+1/m))>1$
is possible, and the product enclosure of all stacks tends to $Q$
in volume as $r_0\downarrow0$ for this fixed $m$. Thus the volume
lost outside $Q$ can be made at most $(\gamma-1)|Q|/4$.

If no fixed-radius cylinder succeeds, continuity of the fraction
in the radius gives a cylinder at equality for every interior point
of $E$. The strict level set and null boundary of $Q$ give full
measure to that interior in $E$. For every compact subset a finite
cover suffices. Disjoint selected cylinders miss at least $c_d\mu|U|$
of $E$ in $U$, so $|V|\ge\gamma|U\cap E|$. The strict choice
$\beta<c_1c_2(m)$ puts the whole stack union above the next level.
Taking the supremum over compact subsets and subtracting leakage
gives growth by at least $1+(\gamma-1)/2$ while $|E|\ge|Q|/2$.
This forces a fixed-radius success after a bounded number of steps.

Applying the result to both complementary shifts of a two-sided
solution, with extrema on shrinking neighborhoods, yields the
factor $1-c_*/3$. Iteration under arbitrary dilation fixes the
earliest time. Equivalently one applies the unit estimate to the
pulled-back function, so the restriction $r\le1$ in the local
construction causes no restriction on the outer radius. Growth
below $-\log(1-c_*/3)/\log A$ forces zero oscillation on each
fixed forward box starting at positive time. Reflection in both
$t$ and $x$ reverses $T$ and preserves the velocity Hessian.
This proves the precise ancient Liouville input, with continuity
giving the trace at the cap.

## 4. Return to the original estimate

I used the interior classical convention in the threshold paper.
Individual compact derivative bounds ensure finiteness of the
selection seminorm. The proof also uses continuity of $Tf$ and
of the inner paired extremals. Local continuous first derivatives
and continuous second velocity derivatives suffice. The argument
requires no continuity of the original kernel or exterior values.
The wording about truncated integrals in October §1 need only refer
to these inner extremals, as specified in [U]. Existence of a
conditional principal value alone would not justify this step.

For $\sigma_n\uparrow2$, take $\sigma_n\ge3/2$ and a fixed
$0<\alpha<\min(1,\alpha_0)$. The central spatial increment in NLB2
has just two mixed time-velocity terms upon concatenation. This
gives a uniform quasi-triangle bound and the boundary-weight
comparison, with the upper cap omitted from the weight. Failure
of uniform normalized control forces $M_n\to\infty$. At a selected
pair, $a_n\ge M_n(r_n/b_n)^\alpha/2$ and $a_n\le2$. Hence
$D_n=cb_n/r_n\to\infty$, and any two points of that backward
ball rescale to points with weights bounded below by a fixed
multiple of $b_n$. The quotient bound gives a common kinetic
modulus there, hence compact convergence including the cap.
The second selected point has $|t|,|v|\le1$ and $|x|\le3/2$,
so a unit difference persists. The limiting growth is $O(R^\alpha)$
on the ancient boxes.

The rescaled source costs at most $2/M_n$. At fixed test radius
$\xi>0$, the tail up to $c'D_n$ costs
$O((2-\sigma_n)\int_\xi^\infty(1+r^\alpha)r^{-1-\sigma_n}\,dr)$.
The remaining tail costs
$O((2-\sigma_n)D_n^{\alpha-\sigma_n}/M_n)$ by the amplitude bound.
Both vanish uniformly on compact sets of senders. Clipping to the
essential bound fixes interior values and changes receiving values
on a null set for almost every $(t,x)$ by Fubini. After removing
the tail and source by uniform bounds, continuous inner inequalities
extend from almost every center to all interior contacts.

At upper contacts the paired increment of the solution is bounded
above by that of the test, with the reverse at lower contacts.
The pairing contributes $1/2$ and the normalized radial mass is
$\xi^{2-\sigma_n}$. The angular matrices for multipliers in $[1,R]$
lie between $lI$ and $RlI$ with $l=|\mathbb S^{d-1}|/(2d)$.
Thus the limit satisfies the matrix inequalities in the required
directions. The ancient Liouville result contradicts the unit gap.

Finally [U] modifies NTC by taking
$\rho=\min(1,\lambda)/16$ and $a=(2-\sigma)\rho^\sigma/\lambda$.
For $\sigma>1$, both are at most $1/16$. The pulled-back transport
is $aTf$, and the dimensionless original multiplier at increment
$\rho\zeta$ is divided by $\lambda$ since
$a\rho^{-\sigma}\lambda=2-\sigma$. The time, space and velocity
margins in NTC remain valid, including the full receiving strip.
Pairs closer than $a\rho/4$ map into the normalized core with the
later point at zero. The central displacement is
$(\Delta x-\Delta t(v_0+v_1)/2)/(a\rho)$, giving Euclidean exponent
$\alpha/(1+\sigma)\ge\alpha/3$. Boundedness controls larger pairs
and the supremum term. The center can approach time one from below
without using a uniform derivative bound there.

This verifies the required interval for every fixed dimension and
finite contrast. It provides no explicit optimal endpoint, uniform
unnormalized constant as $s\uparrow1$, or connectedness conclusion.
The review is independent written reasoning without formal
verification or external peer review.
