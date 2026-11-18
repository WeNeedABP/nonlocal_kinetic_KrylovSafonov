# Interior Hölder regularity for critical-size exceptional sets in phase

**WRC29 v1, 18 November 2026.** A fixed-time comparison uses the true
rough row during its first half. Only after that dispersion does it
compare the actual continuation with a deterministic additive row.
This permits mark-dependent exceptional phase volume of precisely the
kinetic volume of one box of the mark's size. The exceptional sets can
move arbitrarily with time and mark. A separate slab version allows
infinite total phase volume. Neither condition is imposed in the
unrestricted target.

## The coefficient class

Use the original domains, classical convention, paired PV and
\(0<\lambda\le q(t,x,v,w)\le\Lambda\) for
\(q=|w|^{d+\sigma}K(t,x,v,v+w)\), \(\sigma=2s\).
Write \(D_{\rm ph}=d(2+\sigma)\), \(Q_{\rm ph}=D_{\rm ph}/\sigma\),
and \(p=1+1/\sigma\).
Suppose there is an even deterministic measurable \(m(t,w)\) in the
same bounds. At each time and each \(0<|w|\le1\), the set of phase
bases where \(q(t,\cdot,w)\ne m(t,w)\) is contained, up to phase
Lebesgue null sets, in the union of the following two measurable sets:
\[
 \begin{split}
 &E_{t,w}\subset\mathbb R^{2d},\qquad |E_{t,w}|\le D_0 |w|^{D_{\rm ph}},\\
 &\{(x,v): e_{t,w}\cdot x+b_{t,w}\cdot v\in S_{t,w}\},
       \quad |e_{t,w}|=1,\quad |S_{t,w}|\le D_0 |w|^{1+\sigma}.       \tag{1}
 \end{split}
\]
The last measure is length on \(\mathbb R\), and \(b_{t,w}\) is any
finite vector, with no uniform magnitude bound. Either exceptional
set may be empty. The assumptions may hold for almost every \((t,w)\);
the actual row retains its stipulated increment evenness. No restriction
beyond the original bounds is made on \(|w|>1\). All mark destinations
remain true destinations.

Then the exact target's interior Euclidean Hölder estimate holds with
some \(\alpha>0\) and \(C<\infty\) depending only on
\(d,\sigma,\lambda,\Lambda,D_0\). No smallness of \(D_0\) or of the
coefficient contrast is required. In particular (1) allows arbitrary
variation through the full ellipticity interval at all mark sizes
at a phase point, with no prescribed shape, connectedness or location
of the exceptional sets.

Extend \(q\) by \(m\) outside its equation region. Translations,
Galilean shears in spacetime, reflections for backward flight, and
kinetic changes \(t\mapsto r^\sigma t,\ x\mapsto r^{1+\sigma}x,\
v\mapsto rv,\ w\mapsto rw,\ 0<r\le1\), preserve (1), with at most
a corresponding measurable translation of \(S_{t,w}\) and a change
of \(b_{t,w}\). Volume scales by \(r^{D_{\rm ph}}\); the scalar
output scales by \(r^{1+\sigma}\) after renormalizing \(b\).
The mark bound on the normalized unit range follows from the
original unit range. We will rescale both the equation cylinder and
a shorter comparison duration.

## Dispersion before the reference comparison

For any actual conservative pure-jump kinetic law with a predictable
increment-even row in \([\lambda,\Lambda]\), zero continuous velocity
martingale and drift zero under symmetric truncation, consider a
one-dimensional output \(e\cdot X_t+b\cdot V_t\), \(|e|=1\),
\(b\in\mathbb R^d\). It suffices that the law exists. The estimate also
holds for any velocity coordinate \(e\cdot V_t\). For elapsed time
\(t\) in a fixed compact positive interval, every interval of length
\(r\le1\) has output mass at most \(C r^\kappa\), where
\(0<\kappa<1\) depends only on the structural tuple. The constants are
uniform in the initial law, output center, and both vectors. This is an
upper estimate; no full-phase density of the actual warm-up is used.

Here is a proof. With \(X'=\pm V\), the exact martingale coordinate
at intermediate time \(s\) is
\(Y_s=e\cdot X_s+(b\pm(t-s)e)\cdot V_s-y\).
Its projected jump compensator has the one-dimensional stable
measure \(|j|^{-1-\sigma}dj\) with an even multiplier in a structural
positive interval, times \(|b\pm(t-s)e|^\sigma\). This follows by
rotation, scaling and integration over the perpendicular marks, also
conditionally on the prehistory. The null coefficient gives zero
jumps in this coordinate. Symmetric truncation leaves zero drift
by evenness. For velocity alone use the constant coefficient \(e\).
The total operational time has a structural lower bound when \(t\)
has the stated positive lower bound, since
\(\int_0^t |b\pm(t-s)e|^\sigma ds\ge c_\sigma t^{1+\sigma}\)
for every \(b\). Orthogonal projection onto \(e\) and minimization
over a scalar translation of a unit interval prove this last bound.

Set \(P(z)=(1+z^2)^{-1/4}\). For the projected generator \(L\)
there are \(A>0,\ 0<\kappa<1\) such that
\[
 L P+(A/\sigma)(\kappa P+zP')\le0                                  \tag{2}
\]
for every admissible projected row. At zero the integral is uniformly
strictly negative by ellipticity. Paired Taylor estimates at small
marks, bounded tails, and dominated convergence in the second
differences give \(LP\le-c\) on a fixed ball uniformly over rows.
Everywhere \(LP\le C P\): for \(|z|=R\ge2\), inner paired Hessian
terms \(|j|<R/2\) cost \(C R^{-1/2-\sigma}\); intermediate
\(R/2\le|j|\le2R\) arrivals cost at most
\(C R^{-1-\sigma}\int_{|u|\le3R}P(u)du\le C R^{-1/2-\sigma}\);
the far tail obeys the same bound. Outside the fixed ball,
\(-zP'/P=z^2/[2(1+z^2)]\) has positive infimum. First choose \(A\)
large there after requiring \(\kappa\) less than half this infimum,
then shrink \(\kappa\) to absorb \(A\kappa P/\sigma\) on the small
ball. This proves (2). Put
\(R_s^\sigma=r^\sigma+A\int_s^t |b\pm(t-l)e|^\sigma dl\).
The test \(R_s^{-\kappa}P(Y_s/R_s)\) has nonpositive drift by (2).
On positive floors it is bounded and smooth, so the compensator
formula/localization applies. Its initial expectation is bounded
uniformly by \(R_0^{-\kappa}\). Its terminal value on
\(|Y_t|\le r\) is at least \(P(1)r^{-\kappa}\). For the velocity
projection replace the scalar rate in \(R_s\) by one. This proves
the claimed dispersion.

## The switched reference law has integrable full mark discrepancy

Normalize a short comparison duration to one. A warm-up performed
with the actual row for a duration in a fixed compact subinterval
of \((0,1)\) has a resulting phase distribution \(\mu\) with the
preceding projection bounds. These conclusions are uniform in the
inner cutoff introduced below. Switch at that time to the additive
multiplier \(m\), independently conditionally on the warm state, and
denote the resulting law by \(R\). At a time \(\tau\in(0,1]\) later,
\[
 \|\operatorname{Law}_R(X,V)\|_\infty\le
                  C\tau^{-Q_{\rm ph}+\kappa/\sigma},\qquad
 \|\operatorname{Law}_R(e\cdot X+b\cdot V)\|_\infty
                    \le C\{1+\tau^{-p(1-\kappa)}\}.                \tag{3}
\]
These are density bounds. The coefficient \(m\) may vary in physical
time and mark. Split off its constant isotropic \(\lambda\) part by
independent Poisson drivers; the remaining additive noise is an
independent translation of the joint or projected endpoint. The
unforced warm state is transported by the exact free shear.

For the joint bound the characteristic function of the unit-time
isotropic kinetic increment is
\(\exp[-c\int_0^1|\eta\pm l\xi|^\sigma dl]\).
The integral is bounded below by \(c'(|\eta|^\sigma+|\xi|^\sigma)\)
by homogeneity and strict positivity on the unit sphere.
This Fourier transform and its weak derivative in \(\eta_1\) are
integrable. Indeed the latter is bounded in integral by a constant
times the integral of
\(e^{-c'(|\eta|^\sigma+|\xi|^\sigma)}\int_0^1
|\eta\pm l\xi|^{\sigma-1}dl\). For \(\sigma<1\) use the unit ball
around \(\eta=\mp l\xi\) and its complement, retaining decay in
\(\xi\); the negative power is locally integrable for every \(d\ge1\).
For \(\sigma\ge1\) only polynomial growth is involved. The derivative
statement follows also by smoothing \(|\cdot|^\sigma\) first and
local \(W^{1,1}\) convergence. Fourier inversion and integration by parts
therefore bound the unit density by \(C/(1+|v_1|)\), uniformly in the
other coordinates. At age \(\tau\) the determinant factor is
\(\tau^{-Q_{\rm ph}}\) and this denominator becomes
\(1+|v_1|/\tau^{1/\sigma}\). Under the warm law, the probability of
any \(v_1\)-interval of radius \(\ell\) is at most \(C\ell^\kappa\)
(the bound is enlarged for \(\ell\ge1\)). Summing the near interval
and the dyadic annuli gives the extra factor \(\tau^{\kappa/\sigma}\)
because \(\sum_{j\ge0}2^{-j(1-\kappa)}<\infty\). The free shear does
not change the velocity coordinate.

For the scalar bound the free shear replaces the warm observable by
\(e\cdot X+(b\pm\tau e)\cdot V\), to which the same uniform dispersion
applies. The isotropic reference increment in the output is a scalar
stable random variable of scale
\(a=(c\int_0^\tau|b\pm l e|^\sigma dl)^{1/\sigma}\ge c'\tau^p\).
Fourier inversion and its first derivative, now for
\(\exp(-|\eta|^\sigma)\), bound its density by
\(C a^{-1}(1+|y|/a)^{-1}\). For \(a\le1\), the dyadic summation
as above yields a density bound \(C a^{-(1-\kappa)}\). For \(a>1\)
the density is at most \(C\). This proves (3) without an upper bound
on \(b\).

Write \(Q^\delta\) for the original multiplier except that marks
\(|w|<\delta\) use the same \(m(t,w)\). The switch and warm-up use
these genuine full-path processes. The mean quadratic action of
the difference on the *second* leg under \(R\) is bounded by
a structural constant depending on \(D_0\):
\[
 E_R\int\!\int |Q^\delta(t,Z_{t-},w)-m(t,w)|^2\,\nu(dw)\,dt
                                                          \le B_0.    \tag{4}
\]
Indeed put \(\rho=|w|\le1\). For the first set of (1), the probability
at time \(\tau\) is at most
\(\min(1,C D_0\rho^{D_{\rm ph}}\tau^{-a_1})\), with
\(a_1=Q_{\rm ph}-\kappa/\sigma>1\).
Its \(\tau\)-integral is \(O_{D_0}(\rho^{D_{\rm ph}/a_1})\) and
\(D_{\rm ph}/a_1>\sigma\). For the second set use
\(\min(1,C D_0\rho^{1+\sigma}(1+\tau^{-a_2}))\),
\(a_2=p(1-\kappa)<p\). Choose \(b_2\) strictly between
\(\max(1,a_2)\) and \(p\). Majorize by
\(\min(1,C' D_0\rho^{1+\sigma}\tau^{-b_2})\) and integrate to obtain
\(O_{D_0}(\rho^{(1+\sigma)/b_2})\), again with exponent greater than
\(\sigma\). Both resulting radial integrals against
\(\rho^{-1-\sigma}d\rho\) converge. The large marks have integrable
total intensity. The actual value of the multiplier on the sets can
be arbitrarily measurable. Phase-null exceptions have zero ordinary
occupation by (3) and Tonelli.

## Raw endpoints, exits and the classical equation

Choose two starts in a normalized late \(Q_{\rho_0}\) as in TRA29,
and a fixed common earlier PDE time \(-H\), with
\(\rho_0^\sigma\le H/8\). In backward time warm each actual cutoff
law down to PDE time \(-H/2\). In units of \(H\) the warm-up durations
are between \(3/8\) and \(1/2\), and the remaining duration is \(1/2\).
The centers of the starts are in a fixed kinetic compact in these
units. The uniform maximal bound \(P(\sup|\Delta V|>L)\le C L^{-\sigma}\)
and \(X'=-V\) give a fixed compact having uniformly positive warm
mass for each law. Under the switched reference each raw endpoint
at \(-H\) therefore dominates a uniform common mass \(c_*>0\)
on a central phase box in \(H\)-units. In detail the independent
nonnegative remainder \(m-\lambda\) has bounded displacement with
probability bounded below by the same maximal argument. The isotropic
kinetic \(\lambda\) component has a strictly positive continuous
density with positive infimum on each fixed compact at age \(1/2\).
For this elementary property one may split off TKH29's independent
tempered driver over this fixed age (choose its multiplier bounded
above by \(\lambda/2\)); its strictly positive continuous endpoint
density and tightness of the independent remainder suffice. The
Jacobian cancels on returning to the original box.

Let \(P_i\) be the actual *unrestricted* cutoff law of each color
before doing any physical killing, and \(R_i\) the law with the same
warm-up and the switched second leg. On this leg the inner additive
driver agrees. A finite Poisson change of intensity on
\(|w|\ge\delta\), or the finite-rate path likelihood conditioned on
the common inner driver, yields
\[
 D(R_i\Vert P_i)=E_{R_i}\int
 [m\log(m/Q^\delta)-m+Q^\delta]\,\nu(dw)\,dt\le C B_0 .             \tag{5}
\]
Here equality holds for the canonical full marked paths, or the
upper bound under projection if a larger driving space was used.
The compensator of the log likelihood is calculated under the
reference law on the second leg. Both rows are positive, bounded
and even, giving comparability with the squared difference and
zero annular drift. For fixed cutoff the total proposal rate is
finite on these marks and the processes are constructed by
interlacing an additive small-jump driver with finitely many
proposals. There is no assertion about a likelihood between the
two untruncated original laws. The change of variables to \(H\)-units
preserves \(dt\,\nu(dw)\), hence the bound (5) is independent of
\(H,\rho_0,\delta\).

For any endpoint classifier \(A\), the two reference error masses
\(R_0(A^c)\) and \(R_1(A)\) sum to at least \(c_*\). On a color
where the reference error is at least \(c_*/2\), write \(p\) for the
corresponding actual error. Binary entropy contraction gives
\(C B_0\ge(c_*/2)\log(1/p)-\log2\). Thus the two raw *actual*
endpoint laws share mass at least
\(b_0=\exp[-2(CB_0+\log2)/c_*]>0\), by taking the infimum over
all classifiers. The entropy direction is essential to this
application. Both colors use their own true initial half.

The rest is TRA29's audited single-cylinder classical comparison:
the probability of an exit from the inner three-quarters phase box
before \(-H\) is at most \(C H\), uniformly for both starts and
cutoffs. Choose \(H\) so \(2CH<b_0/2\), then \(\rho_0\) sufficiently
small. The sublaws of the actual common-time, never-exited endpoints
share at least \(b_0/2\). The true stopping comparison evaluates any
overshoot at its actual receiving velocity. For fixed cutoff the
additive small-jump law contains a truncated isotropic stable part.
Conditional on the finite exterior proposal times, the last positive
interval of this driver gives full phase densities as in TRA29. This
removes occupation of the exceptional spacetime null set in the
essential source bound. The original classical paired small-mark
error is \(o_\delta(1)\) on the equation compact for the fixed
solution, by its local velocity Hessian or the uniform absolute
second-difference testing convention. On every comparison scale,
take that cutoff to zero after the stopped inequality. Oscillation
shrinks by the uniform common mass for a sufficiently small
normalized forcing. NB2's available full-velocity-tail oscillation
iteration then gives the stated Euclidean estimate, exactly as in
TRA29. Its changed source and solution keep the same coefficient;
(1) persists under each rescaling. The local testing and tail
conventions here are those of the matching TRA29 review.

## Why the initial half matters

For example, take an interior spatial/velocity origin, a fixed
midpoint baseline \(m_0\) and a fixed nonzero admissible perturbation
on
\(\{|x|<|w|^{1+\sigma},\ |v|<|w|,\ |w|<1\}\), restricted to the
equation region, and zero perturbation elsewhere. This satisfies
(1). Under the plain additive \(m_0\) law from the origin, at any
sufficiently small age \(l>0\), with uniform positive probability
\(|X_l|\le C l^p,\ |V_l|\le C l^{1/\sigma}\) by stable scaling.
On these states the squared unweighted discrepancy integrated over
\(C' l^{1/\sigma}<|w|<c<1\) is at least \(c'/l\). Its mean action
from that deterministic anchor is infinite. The complete reference
Kato condition of KQH with this very baseline fails. The same
example has separated phase values for every small mark throughout
an interior time interval, so no phase-supremum discrepancy envelope
for any deterministic time/mark baseline can satisfy TRA29 (1)
there. This diagnoses the gain from the true initial dispersion.
It makes no assertion that every other earlier coefficient class
fails on this example.

Inputs: SFB29 f59f3ef98ad76cebb2c74072f73eb5d89923dd6e (forecast
coordinate and maximal bound); TKH29 v2
5ed5d24c8d0f77d25510feb963c16cd8cf63296e (positive fixed-age
tempered density); TRA29 and its audit
c8c7eb869867d54e6fce86c518a3b7050cffe79f (stopped classical
interface and NB2); KQH e73a5d4ce6ca4801ca17d75a5edf3389830396ff
(reference Kato condition for comparison). The unrestricted estimate
remains open.
