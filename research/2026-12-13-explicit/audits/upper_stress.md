# Independent adversarial review of the quantitative upper band

13 December 2026. **NO_GAP_FOUND** for the implication
$1-s\le 1/(16dR)\Rightarrow$ goodness, with the interior classical
convention in the checkpoint. This is a mathematical reading, without
formal proof checking or external peer review. The estimate is at each
fixed tuple. The argument does not give a common exponent for a range
of tuples or establish a sharp boundary.

## Scope and versions

I checked these Git blob identifiers locally.

| File | Git blob |
|---|---|
| `work/large_order.md` (reviewed text) | `777ff384fc4d4368b3be7ab49a45531af9143571` |
| `checkpoint.md` (target and convention) | `928383268f2133d7f605ad3633b8b1620af42744` |
| `research/2026-12-13-characterization/proof/overlap.tex` [O] | `bff14ffdcaf62b8cfa62d87f78c7cace50dd566c` |
| `research/2026-12-13-characterization/notes/contrast_new.md` [P] | `34420e0793ba4b2b40ff24903aa62a81cbc1833f` |
| `research/2026-12-13-thresholds/notes/nearone_new.md` [U] | `90f7b7ecb58103aae9a898bfe5c0b9bb305315bc` |
| `research/2026-12-13-thresholds/audits/audit_upper.md` | `2a15177d2900aabb3f19c2c9146cb173fa8b90fa` |

The input needed from [O] is the direction from positive recorded
time-position overlap to goodness in Theorem 1. I checked its application
and the relevant transfer arguments. I compared [P] §§4–5 and the
background in [U]. The diffusion conclusions and the earlier audit
(the last row, version checked only) are unnecessary here. In particular
the original $L^2$ projection estimate of [P] would not by itself cover
the exponents used in this proof.

## Shear, clock derivative and the Gaussian estimate

In the notation of the text, take
$D^\sigma=2d\Delta b^{-\Delta}/(\lambda|\mathbb S^{d-1}|)$.
Applying $D$ to both coordinates maps the lower Lévy measure to $Q$,
preserves flight, and sends excess annuli to excess annuli. The quotient
of the upper and lower intensities stays $R$. Changing the compensation
radius produces zero drift by evenness. The shear $X-uV$ cancels the
continuous position drift and leaves marks $L_uw$. Its use avoids any
assumption on the moments of a starting law.

Undoing the time-$u$ shear gives the scalar Gramian block
$h^\rho\left(\begin{smallmatrix}h^3/3&-h^2/2\\-h^2/2&h\end{smallmatrix}\right)$.
Its determinant is $h^{4+2\rho}/12$. The inverse acting on the current
noise gives $4h^{-1-\rho}$. Acting instead on $L_{u+t}$ at length
$12h$ gives $(12h)^{-1-\rho}(4-12z+12z^2)$ with $z=t/(12h)$.
Consequently $G_u(h)\le 4\,12^{-1-\rho}G_u(12h)\le aG_u(12h)$.
For the derivative at fixed $T=u+h$ only the lower limit of the
Gramian integral moves, in addition to the factor $h^\rho$. Gaussian
covariance $2\theta G$ therefore contributes exactly
$-\theta h^\rho L_uL_u^\top:D^2P-(\theta\rho/h)G:D^2P$.

In the adjoint jump formula the multiplication by $k$ is at the sender,
before the convolution and the translation. Pairing the translated
terms uses only $k(w)=k(-w)$ there. The $1/2$ in the Taylor term gives
$d\Delta b^{-\Delta}\int_0^{r_0}k r^{1-\sigma}dr=d h^\rho A_h$.
This confirms (2) including its signs. Away from $h=0$ the Gaussian
test and any fixed number of its derivatives have the stated uniform
$L^1,L^\infty$ bounds on the clock strip. The translated paired terms
cost $O(|w|^2)$ near zero in both norms, uniformly over bounded
multipliers. Integration in the clock gives an absolutely continuous
$L^q$ path and hence the chain rule for $H$. There is no need for
derivatives of the time-dependent rule. All identities involving a
clock derivative can be integrated first along each fixed $T$.

For the tilted law the marginal of $z$ is $P^q/H$ and the conditional
distribution of $y$ given $z$ is the usual Gaussian posterior, unchanged
by the tilt. The conditional score is $-\mathbb E[Z_1\mid z]$ and
$\partial_e^2\log P=-1+\operatorname{Var}(Z_1\mid z)$. Translation
and Hölder give $M(t)\le e^{t^2/2}$ for every real $t$, uniformly even
when the non-tilted law depends on $q$. This justifies the score
integrability and the removal of cutoffs in (3). Integration by parts
in $z$ in the tilted moment generating function then yields

$$
 |M'(t)-tM(t)|\le(q-1)q^{-1/2}e^{t^2}.
$$

This proves convergence on compact $t$ intervals to the normal moment
generating function. The exponential moments give tightness and uniform
integrability at every fixed exponential rate. In particular the result
applies to the squared Taylor remainder divided by $\gamma^6$, including
along $\gamma\to0$ since $J_\gamma(z)/\gamma^3\to z/8-z^3/24$.
Taking any sequence of $q$ tending to one and extracting a convergent
subsequence of $\gamma\in[0,2]$ proves the needed uniformity.

The normal calculation cancels the first power in the weighted
$\sinh(tt'\gamma^2)$ series. At $\gamma=2$ the ratio from term $m$
to term $m+1$ is $16(2m+2)/((2m+3)(2m+4)^2)$, below $1/6$ for
$m\ge3$. Thus the normalized second moment is at most

$$
 1/96+16/4320+(6/5)256/322560
   =2279/151200=1/64-167/302400.
$$

The strict margin is essential in transferring the inequality to
$q>1$. It survives without choosing $q$ explicitly.

## Remainder and directional entropy

For a large translation, the lower multiplier contributes a nonpositive
term. For $S=P_w-P$, transfer the translation from $S$ to $P^{q-1}$.
With $t=P(z+L_uw)/P(z)$, the pointwise upper bound on the excess
integrand before the factor $q$ is
$(q-1)c_q(R-1)P(z)^{q-1}P(z+L_uw)$. This uses both $S\ge0$ and
$S\le(R-1)P$. Hölder and the mass $2d\Delta/(\sigma b^2 h)$ yield the
second part of (5). The maximum of $(t^{q-1}-1)/t$ is attained at
$t=(2-q)^{-1/(q-1)}$ and is $(q-1)c_q$.

For the small translations, differentiating $T_w$ gives the claimed
paired difference minus the quadratic term. The ratio of the shifted
Gaussian at $+tL_uw$ to the unshifted one is
$\exp(-t\gamma Z_1-t^2\gamma^2/2)$, confirming the minus sign before
the hyperbolic sine. The coefficient remains inside the conditional
expectation. Conditional Jensen bounds the $P^q$-weighted norm of
$T_w/P$ by $R\gamma^3\sqrt H/8$. The score cost in direction $L_uw$
is at most $\gamma\sqrt{H/q}$. This yields the claimed bound after
discarding $q^{-1/2}\le1$. Direct integration gives

$$
 \int_{|w|\le r_0}\gamma^4 Q(dw)
 =\frac{8d\Delta b^2}{(4-\sigma)\theta^2 h}.
$$

Here $\gamma^2\le12/5$. Applying (3) in all $2d$ normalized directions
gives $\int P^q|\nabla\log P|_G^2\le dH/(q\theta)$, confirming the
additional covariance cost $d(q-1)\rho H/h$. The integrations by parts
are legitimate with cutoffs by the same bounds and Gaussian derivative
integrability.

For the coefficient functional write $U=PB$. In a variation
$(\delta P,\delta U)=(Pz,Uz+Py)$ the Hessian of $P^q f(U/P)$ divided
by $P^q$ has quadratic form
$q(q-1)fz^2+2(q-1)f'zy+f''y^2$. The relation
$B(f')^2\le2f$ gives the lower bound $(2-q)y^2/(qB)$ including the
endpoint $B=R$ where $f=f'=0$. This proves convexity on the required
cone. Applying the same quadratic form to spatial derivatives gives
(6) because $P,U$ have the same heat generator in $\theta$. For rigor,
the weighted first derivatives of $U$ divided by $P$ are square
integrable by conditional Jensen with the factor $A_h\le R$. The
first derivatives of the entropy integrand in $(P,U)$ are bounded by
$C P^{q-1}$ on $1\le U/P\le R$. These bounds control boundary terms
and differentiation of the integral on $[a,1]$.

The mixed gradient contribution to $\dot H$ in one direction costs
at most $|D_\omega B|^2/(4(B-\theta))$ before the stated factors and
phase integration. The factor four cancels the inverse Gramian bound.
Using $B-\theta\ge(1-\theta)B$ cancels the averaging weight and (6)
then gives $dq^2(q-1)/((2-q)Zh)$. The endpoint $\theta=1$ has zero
weight. Also $\overline{\theta^{-2}}=(2-\log3)/Z$. This recovers (7).

The comparison in (8) must freeze $A_h$ while changing covariance.
Convexity and (1) permit precisely this. At the new covariance the
conditional coefficient using $A_{12h}$ is at least $12^{-\rho}$
times that using $A_h$, by positivity of the enlarged radial integral.
Since $-rf'(r)\le R/e$ for $0<r\le R$, even a decrease by that whole
factor costs at most $(R/e)\rho\log12$ per unit of $P^q$. The new
$H$ is bounded by $H_{u,h,a}$ by contraction. This yields the sign
and constant in (8), without monotonicity of the rule in mark size.

## Integrability and the numerical threshold

Let $\kappa=d(2+\sigma)/\sigma$. At a fixed finite proposal rate, the
longest free interval conditioned on the proposal schedule has length
at least $u/(n+1)$. Its location is independent of the background
increments. Conditioning on acceptance decisions would compromise this
argument and is avoided. The free characteristic exponent dominates
$c l(|\eta|^\sigma+|l\xi|^\sigma)$ by homogeneity and compactness, so
the corresponding density is bounded by $Cl^{-\kappa}$. Subsequent
fixed proposals split and translate incoming submeasures, costing at
most two per step. The Poisson moment in §5 is finite on the whole
fixed time interval. This proves the preliminary integrability for
$\kappa(q-1)<1$. The determinant computation above gives the matching
bound $CT^{-\kappa(q-1)}$ at the initial endpoint.

At the terminal boundary the map $(T,\varepsilon)\mapsto
(u,h)=(T-\varepsilon,\varepsilon)$ has unit Jacobian. The initial
boundary instead receives $T^\beta/\beta$, so its integral is finite.
The interior integration in $\varepsilon$ gives $h^\beta/\beta$.
Both terms of the signed scale difference are integrable before
absorption. Changing variables to $12h$ in the negative term and
dropping the extra upper interval gives the factor $1-12^{-\beta}$.
For $H_{u,h,a}$ use $G_u(h/12)\le aG_u(h)$, which costs $12^\beta$
upon integration. This reproduces $D_q$ exactly. Since
$(q-1)/\beta=q\sigma$, its limit divided by $dR\Delta$ is (9).
The sum of the last two terms there is a convex combination of
$2/(eb^2)$ and $1$. The displayed elementary majorant in the text is

$$
 \frac{5/2}{(27/10)Z}+\frac{b^2}{Z}
      +\frac{2}{(27/10)b^2}=\frac{2111}{270}<8 .
$$

Hence even when $dR\Delta=1/8$ the limit is strictly below one.
All smallness requirements on $q-1$ can be imposed together for
the fixed tuple. The constant obtained after absorption has no
dependence on the annulus or the starting law.

## Projection and strong compactness

I checked especially the very small gain as $q$ approaches one.

1. Undo the shear in $2\theta G_u(h)$. The exponents of its two
   diagonal scales are $3+\rho$ and $1+\rho$, with
   $\sigma(3+\rho)=2p$ and $\sigma(1+\rho)=2$. Positivity bounds
   the cross term by the sum of the diagonal contributions, allowing
   an extra factor two. Thus for $h\in[\delta r^\sigma,2\delta
   r^\sigma]$ with a fixed small $\delta$, additional convolution
   yields the product Gaussian at $(r^p,r)$. The slice lies within the
   triangle for $u\le2$, $T_0=3$, and has weighted length comparable
   to $r^{\sigma\beta}$. This proves the first bound in (10).
2. The transport commutator has the velocity **difference** in front
   of the spatial Gaussian derivative. Its size is controlled by
   $C(r/r^p)\phi_{2r}$. The small paired marks are controlled by
   $C|w|^2r^{-2}\phi_{2r}$, and large translated terms by Minkowski
   and $\nu_{u,w}\le R\nu_u$ for the weighted law. Both cost
   $Cr^{-\sigma}$. No moment of the full velocity is needed, since
   the distributional testing of the convolution has Gaussian decay
   at the sender. This proves the second bound in (10).
3. The $L^1$ operator estimate for $\mathcal T$ uses
   $\|\check\chi\|_1\|\psi\|_\infty$ and translation invariance.
   For $L^2$, the time-space transform has the weight
   $\int_0^1 w_0(b)e^{-ibh(\tau+v\cdot\xi)}db$. Its squared modulus
   integrated on the support of $\psi$ is $O((h|\xi|)^{-1})$ by
   the velocity slice in direction $\xi$. This also holds for $d=1$.
   On the shell $|\xi|\asymp r^{-p}$ the bound is $O(r)$.
   Interpolation with parameter $2(1-1/q)$ therefore gives the norm
   $O(r^{1-1/q})$ between the indicated spaces of different dimensions.
4. In the flight frame, the distributional derivative of
   $m_r(u,x+uv,v)$ is the corresponding pullback of the transport
   derivative. Both functions are in $L^q$ on the time strip so the
   scalar fundamental theorem holds on almost every characteristic.
   Averaging the backward identity gives the source weight $1-t/h$
   and outside factor $h$. Zero extension in the Fourier estimate
   creates no boundary term since all backward windows stay in
   $[0,2]$ almost everywhere on $[1,2]$. The resulting gain is
   $(q-1-\sigma\beta)/q=(q-1)^2/q^2>0$.
5. The inverse Gaussian multiplier is used only on a fixed annulus
   after scaling, so its new kernel has a uniformly bounded $L^1$
   norm. The velocity test becomes a Gaussian average, with uniform
   error $O(r^2)$ even beyond its original compact support. The
   resulting signed spatial measure has variation $O(r^2)$ at each
   clock. Its shell in $L^q$ costs $Cr^{2-pd(1-1/q)}$, another
   positive power for the same $q$ close to one. Thus the dyadic
   tails are summable in norm, however small the first gain. The
   distributional dyadic decomposition identifies the resulting
   $L^q$ function with the cutoff occupation measure.
6. On every fixed low-frequency and velocity cutoff the spatial kernel
   has bounded derivatives, and the velocity cutoff bounds transport.
   The jump generator costs $C\int\min(1,|w|^2)Q(dw)<\infty$, giving
   time equicontinuity by the integrated jump formula. Uniform spatial
   continuity follows from the kernel gradient. Local compactness of
   the smoothed functions and the uniform high-frequency remainder
   yield local $L^1$ precompactness. To pass to global $L^1$, tightness
   is used on the genuine cutoff measures, so the low-frequency
   convolution kernels need not be positive. Formula (11) and the
   flight integral furnish both position and velocity tightness
   from tight starting laws. Increasing nonnegative velocity cutoffs
   to one removes them with arbitrarily small uniform $L^1$ error.
   In particular the full occupations are absolutely continuous.
   Only the cutoff $L^q$ estimate, valid for arbitrary starts, is
   needed for the small launch windows below.

## Positive limits and the time observation

Predictable thinning on eligible states has kernel
$c h^\sigma d\ell\,\mathrm{Unif}_{B_{D/h}}(dU)$ since the lower
background density is at least $c'h^{d+\sigma}$ on the required
increments. Near $w=0$ this uses an integrable selected intensity even
though the underlying process has infinitely many small jumps. Marks
are labels only. The survival indicator before the first such jump
is predictable. Its intersection with eligibility has probability at
least $1/2-ch^\sigma\ge1/4$ at each clock for small $h$. Compensation
gives the first-selection time bounds and conditional uniformity of
the post-velocity given prehistory. Independent future noise after the
stopping time allows (11), giving a conditional probability at most
$2CB^{-\sigma}$ of failing the retention test. Since at most one observation
window is used, its pathwise density in time is at most $1/h$, giving
the factor $ch^{1+\sigma}$ in the domination of $\zeta_h$.

The restriction to paths staying near $U$ is a submeasure. No
conditioning on that future event is made when applying the
unrestricted occupation bound. For each launch and each velocity cube
the scaled start has position zero and velocity bounded by $\sqrt d/2$.
Subtracting the center flight and scaling by $(h,hr,r)$ preserves
the deterministic annular rule class, as $hr^{-\sigma}=1$. The
restricted scaled law is dominated by an unrestricted occupation
with a fixed smooth nonnegative velocity cutoff. In $(t,x)$ coordinates
the $q$-power therefore costs at most $C(hr)^{-d(q-1)}$. The tubes
have radius $O(hr)$ and at each $t\in[1,2]$ their centers are separated
by at least $hr$. The overlap multiplicity is bounded independently of
$h$. Thus the cost after mixing is bounded using
$\sum p_j^q\le(\max p_j)^{q-1}\le C(hr)^{d(q-1)}$.
Averaging over prehistory is a contraction by Jensen. The normalized
launch density is at most one. The change $(\ell,t)\mapsto(u,t)$
with $u=\ell+ht$ has unit Jacobian. Integrating over $1<t<2$ gives
the uniform $L^q$ norm of the recorded time-position density.

The ideal flight at fixed $\ell,t$ is uniform on a ball of radius
$Dt$ centered at $X_\ell$, covering $B_{M+1}$ with density uniformly
bounded below. Retention has probability at least half even given
$U$. Position error on retention is at most $2Bhr$. For any compactly
supported nonnegative test the time margins cover its whole support
when $h$ is sufficiently small. This proves the displayed lower bound
for tests with a constant independent of the rule and $h$. One can
first fix a continuous compactly supported approximation to the
trimmed indicator in $L^1$ and $L^{q/(q-1)}$, then choose a single
$h$ for all processes. The dual exponent is finite. Consequently the
original occupations give every fixed positive-measure set uniformly
positive mass, with the lower bound allowed to depend on the set.
Any zero set of positive measure for a strong limit would contradict
this after restriction to a bounded interior band.

## Transfer to the exact estimate

The time in [O] is recorded, uniform on a band of length one. The
occupations just proved precompact are exactly those probabilities.
The common dilation sends the original starts to $0,De_1$ at rest
and preserves common mass by an invertible map on recorded time and
position. A transformed dyadic excess need only be Borel and annular.
Tightness holds for the two fixed starts. Along any minimizing sequence,
successive subsequences give simultaneous strong limits, both positive
almost everywhere. Their minimum has positive integral and
$|\min(a,b)-\min(c,d)|\le |a-c|+|b-d|$ passes the mass to the limit.
This rules out a zero infimum, including if $R=1$.

I also checked the following points of [O] in the direction used.

* The smooth-rule reduction there approximates the acceptance
  probability against the sum of the two pre-state occupation
  measures times the finite annular jump measure. Counting the first
  disagreement under common drivers controls the observed laws. The
  binary reduction uses independent bits on fresh time slices and a
  repeat probability tending to zero at each fixed rate. In fact
  the upper-band proof bounds the infimum over **all** annular rules,
  so it does not need preservation of binary grids by scaling.
* For a smooth terminal classifier, the sum of the two wrong-side
  expectations can be made arbitrarily close to terminal overlap.
  The jump formula for its square and the complementary square controls
  both current squared errors and integrated squared jumps. For
  $|V|\le H$, jumps into $B_H$ have density at least
  $\lambda(2H)^{-d-\sigma}$. Averaging the squares in this ball costs
  $C H^\sigma$ times terminal error, plus $C H^{-\sigma}$ for the
  pre-velocity tail. The two velocity averages sum to at least $1/2$.
  This proves the needed implication from zero phase infimum to zero
  recorded position infimum.
* The blowup in [O] §§2 and 5 uses the interior classical convention
  of the checkpoint. Clipping exterior exceptional values preserves
  the residual almost everywhere by Fubini. The actual exterior
  receivers beyond a growing buffer cost $O(L_j^{-\sigma}/D_j)$.
  Continuity of the paired inner extremals and transport extends
  residual bounds to all interior senders. Restricting the excess
  to an annulus approximates the extremals uniformly on each compact
  sender region and a single even interpolated rule serves both starts.
  The normalization gives $D_j\gtrsim S_jL_j^{-\gamma}$, so this
  cost and the cost of removing the stop including its overshoot
  vanish at fixed $\gamma<\sigma$. No uniform derivative bounds on
  the solutions or regularity of the original kernel are used.
* The weighted near-maximizing pair gives the unit gap and bounds
  the expected excess over one by $C\gamma+o(1)$ for arbitrary
  couplings on a fixed horizon, using moments strictly below $\sigma$.
  Flagged background jumps couple a fixed positive mass in time and
  velocity with bounded positions, giving a deterministic simultaneous
  pair with equal velocities and gap $1-O(\gamma)-o(1)$. Its positive
  separation is bounded above, which suffices to fix the future
  horizon. Rotation, flight and kinetic scaling preserve the common
  annular rule. Terminal matching for the prescribed pair then bounds
  its infimal phase overlap by $C\gamma$ after the sequence limit.
  Failure at every positive Euclidean exponent allows $\gamma\downarrow0$.
  The time cap remains strictly inside the classical region and the
  kinetic distance on the bounded core is controlled by Euclidean
  distance to the power $1/p$, as required.

These checks connect the contradiction to the bounded solution on
the full velocity exterior, the essential data norms and the Euclidean
interior estimate of the target. I found no material gap in this
version under those conventions.
