# Interior Hölder continuity under a time-integrated radial contrast bound

**TRA29 v1.** 18 November 2026. This is a proper-class theorem for the
original classical problem, with a norm on the time and mark variables.
The unrestricted theorem does not assume that norm.

Write $\sigma=2s$, $\nu(dw)=|w|^{-d-\sigma}dw$, and
$q(t,x,v,w)=K(t,x,v,v+w)|w|^{d+\sigma}$. Retain the exact domain,
source, original increment evenness, classical convention, and both
ellipticity bounds from the saved problem. Assume additionally that
there are even measurable functions $a(t,w)\in[\lambda,\Lambda]$,
$e(t,w)\in[0,\Lambda-\lambda]$ with
$|q(t,x,v,w)-a(t,w)|\le e(t,w)$ at every admissible base and
increment. The hypothesis needed below is
$$
 {\cal A}=\sup_{0\le t_*<1}
 \int_{t_*}^1\!\int e(t,w)^2
       \min\{1,\,|w|^2(t-t_*)^{-2/\sigma}\}\,\nu(dw)\,dt
       \le B<\infty .                                               \tag{1}
$$
Then the target Euclidean interior Hölder estimate holds with constants
depending only on $d,\sigma,\lambda,\Lambda,B$. The baseline may vary
arbitrarily with time and mark. In particular (1) does not require a
uniform spatial regularity modulus, finite radial rank, or a uniform
pointwise-in-time square-Dini bound.

## Raw common endpoint mass

Extend the original multiplier outside its local base cylinder by
$a(t,w)$. For any $\delta>0$ use the same $\lambda$ on $|w|<\delta$
at all bases and the extended original row otherwise. This has
spatial sender contrast at most $2e(t,w)$ on each fixed time and
mark. It has an actual backward kinetic law from every deterministic
anchor: use a spatially homogeneous symmetric $\lambda$-stable
truncated small-jump process and independent finite-rate
$\Lambda\nu$ proposals on $|w|\ge\delta$, accepting by the
measurable ratio of the declared row to $\Lambda$. Between proposals
the velocity and its integral are explicit. This construction permits
an independent fresh start at any deterministic intermediate time.

Use backward time $s$ (the original PDE sample time decreases), with
$X'=-V$; an $x$ reflection gives TKH29's free chart. At common
absolute terminal PDE time $t_*$, the remaining age is $h=t-t_*$.
For any two unit initial laws evolved to that common earlier time,
apply PBS29 to the actual centered smoothed colors with equal
unnormalized priors. At $s$ the coefficient covariance second energy
has the upper bound
$$
 {C\over\ell}\int e(t,w)^2
      \min(1,|w|^2h^{-2/\sigma})\,\nu(dw)
                         \int P\,u^2(1-u)^2,                         \tag{2}
$$
where $\ell=\lambda-c>0$ is TKH's residual floor for any fixed
$0<c<\lambda$. This follows from the two pointwise bounds before
radial integration in PBS29 section 2. Center each fixed mark's
coefficient by its infimum, or by $a-e$ (use the known common
constant on the small cutoff marks). The harmless factor two from
the contrast belongs to $C$. The centered coefficient numerators
are nonnegative bounded multiples of their color density.
Since $u(1-u)\le1/4$, (1)--(2), the true paired positive production
and Gronwall give
$$
 B_{\rm endpoint}\ \ge\ e^{-C B}\, B_{\rm initial\ observer},       \tag{3}
$$
with uniform constants for every $\delta$. The left is the harmonic
overlap $\int xy/(x+y)$ of the actual unsmoothed endpoint laws,
defined relative to their sum for possibly singular laws. To remove
the observation floor, the TKH noise tends to zero in probability.
The raw paths have no deterministic-time velocity jumps by the
time-absolutely-continuous compensator and a countable annular union.
Hence the two observed endpoint sublaws converge weakly to the raw
laws. Harmonic overlap is upper semicontinuous under this convergence:
it is the infimum, over bounded continuous $f$ with $0\le f\le1$,
of $\int f^2\,d\mu_0+\int(1-f)^2\,d\mu_1$. Continuous tests attain
the same infimum as measurable tests by finite Radon measure
approximation. Thus the lower bound survives the endpoint limit.
The actual common mass $\int\min(d\mu_0,d\mu_1)$ is at least the
harmonic overlap. No endpoint density bound is needed for (3).

## One-scale oscillation in the classical equation

Use NB2's normalized backward cylinder $Q_1$, source
$|h_{\rm PDE}|\le\epsilon_0$ in essential norm, and scalar solution
bounded by one on the full velocity strip. Time translation replaces
the endpoints in (1) by the corresponding original times. For
kinetic rescaling at radius $r$ the product $dt\,\nu(dw)$ is
unchanged and $|w|(t-t_*)^{-1/\sigma}$ is invariant. Thus the bound
for every normalized cylinder is at most the same $B$.
Spatial translation, kinetic shear, and the $x$ reflection do not
change the prescribed time/mark envelope.

Fix a small time length $H>0$, and two arbitrary starts in the
late cylinder $Q_\rho$, with $\rho^\sigma\le H/8$. Put the common
earlier terminal PDE time at $-H$ in these translated coordinates.
Evolve the later start to the earlier start time with its actual
cutoff law, then compare from this common physical time. Its
remaining age $h$ lies in $[7H/8,H]$. With a uniform positive
probability the warmed-up phase is in a fixed compact set in kinetic
$H$ units about the origins of the two starts. Indeed over the time
difference at most $\rho^\sigma$, split velocity jumps at a fixed
large multiple of $\rho$. The large-jump probability and the
small compensated martingale squared maximal inequality give
$\Pr(\sup|\Delta V|>L\rho)\le C L^{-\sigma}$ for $L$ large; annular
drifts vanish by evenness. The position displacement in the warmup
is bounded by its duration times the velocity supremum, and its
initial $x,v$ lie in $Q_\rho$. The other start already lies in this
compact set. The same fact can be expressed in the common-time
physical chart to avoid any dependence on the absolute time in a
free-phase shear.

TKH29's strictly positive continuous unit kernel and scaling then
give $B_{\rm initial\ observer}\ge b_*>0$ independently of $H$,
$\rho$, $\delta$, and the two starts under the above ratio. For
example, on one fixed normalized output ball the contribution from
the retained input compact is bounded below for each color; both
coordinate densities use the same determinant factor. Thus their
raw endpoints at $-H$ share mass at least
$b=b_*\exp(-C B)>0$.

Stop each path at the first exit from the inner phase box
$|x|,|v|<3/4$, keeping its actual terminal velocity even at an
overshoot. For $\rho$ small the probability of any such exit by
$-H$ is at most $C H$ for each start: split the full velocity marks
at a fixed small radius, use the maximal bound on the compensated
smaller marks and its finite larger-jump count, and on a bounded
velocity event use $|\Delta X|\le H\sup|V|$. Constants are uniform in
the cutoff. Choose $H$ small enough that $2CH\le b/2$ and then
$\rho$ with the stated constraints. The two endpoint submeasures
from paths that never exited still share at least $b/2$; removing
mass from either input reduces common mass by at most that removed
mass. The full stopped evaluations may include their different
actual exit times, but the common part refers to the identical
interior endpoint phase at the single earlier time $-H$.

For fixed $\delta$ the unrestricted laws have full-phase densities
at every positive duration. Conditional on all exterior proposal
times before that duration, the final strictly positive interval
contains only the independent truncated stable small-jump motion.
Its position/velocity characteristic function is integrable. In
fact the small-jump exponent satisfies
$\psi_\delta(\eta)\ge c|\eta|^\sigma-C_\delta$, by subtracting the
bounded exterior stable exponent from the untruncated one. For
every interval of length $l>0$,
$\int_0^l|\eta-u\xi|^\sigma du\ge c_l(|\xi|^\sigma+|\eta|^\sigma)$
by homogeneous norm equivalence (strict positivity on the unit
sphere). Fourier inversion gives the desired density conditional
on the previous accepted phase. The deterministic case of no
proposal is included. The stopped occupation before exit is
dominated by the unrestricted occupation. Thus a representative of
the essentially bounded PDE source can be used in the classical
Dynkin calculation regardless of exceptional spacetime null sets.

On the inner box the cutoff generator differs from the original
one by $o_\delta(1)$ for this fixed classical solution, after
restricting $\delta$ to a fixed interior margin: the centered
second difference is bounded by its compact $v$-Hessian times
$|w|^2$. At the upper time boundary one can first test cylinder
times inside the open regularity domain. At a true exit evaluate
the actual bounded solution; a smooth localized test coinciding
on an inner neighborhood, followed by the finite exterior-jump
compensator for overshoots, gives the usual stopped formula for
measurable receiving values outside the equation region. This is
the same classical interface as HHC28's cutoff-law argument. The
time and space derivatives along the stopped interior path are
the classical ones with the backward $X'=-V$ sign. Therefore each
starting value differs from the expectation of its true stopped
receiving value by at most $H[\epsilon_0+o_\delta(1)]$.

Since the two stopped evaluations agree on their common endpoint
measure of mass $b/2$, the difference of their expected scalar
values is at most $2(1-b/2)$. Send $\delta\downarrow0$, then take
$2H\epsilon_0\le b/2$. This proves
$\mathrm{osc}_{Q_\rho}u\le2-b/2$. All constants in this one-scale
estimate depend only on the declared tuple and $B$. NB2's proved
full-velocity-tail iteration now gives the claimed interior kinetic
and Euclidean Hölder estimate, since its clipping and rescaling
preserve the original coefficient class and (1). The estimate on
the open interior follows with the same uniform constants.

## Time-sparse rough rows with unbounded instantaneous complexity

Fix $\lambda<\Lambda$. For $n\ge2$ put $s_n=2^{-n-4}$,
$t_n=3/4+s_n$, $\tau_n=s_n^2$, $r_n=\tau_n^{1/\sigma}$.
Use arbitrary spatially varying even marks only for
$t\in I_n=[t_n,t_n+\tau_n]$, $r_n\le|w|\le1$, and a deterministic
midpoint elsewhere. The envelope amplitude may be a fixed positive
constant on all these sets. Its contribution from $I_n$ to (1) is
bounded by
$C\int_{I_n\cap(t_*,1]}\min(\tau_n^{-1},(t-t_*)^{-1})dt$.
It is at most $C$. If $t_n>t_*$ one also has the bound
$C\tau_n/(t_n-t_*)$. The sum is uniform in $t_*$: for
$t_*\le3/4$ it is dominated by $C\sum s_n$; for $x=t_*-3/4>0$,
those $s_n\ge2x$ obey the same sum, at most a fixed number of
dyadic $s_n$ lie between $x/2$ and $2x$, and smaller intervals end
before $t_*$. The unweighted spacetime integral of the squared
envelope against $dt\,\nu(dw)$, in contrast, diverges since each
sufficiently large $n$ contributes a fixed positive amount.

Actual instantaneous Hilbert-plus-square-Dini complexity can also
be unbounded in this example. Let $N_n$ be the largest power of
two at most $n$. Split the radial range $[r_n,1]$ into $N_n$
equal-log-length bins, each of $|w|^{-d}dw$ mass bounded below
structurally. Split a phase box of positive measure into $N_n$
sender cells of positive measure. At times in $I_n$ put the
centered multiplier on cell $a$, bin $b$ equal to $\delta_0 H_{ab}$,
where $H$ is the Walsh-Hadamard sign matrix of order $N_n$ and
$0<\delta_0\le(\Lambda-\lambda)/2$. This is an even original row
after adding the fixed midpoint. If it had an EDH Hilbert factor of
uniform product norm $R_H$ plus a rowwise square-Dini remainder of
norm $D$, average that decomposition independently over the sender
cells and over the radial bins at a good time in $I_n$. The averaged
factor matrix $A$ has nuclear norm at most $N_n R_H$ by its two
Hilbert-Schmidt factorizations; the fixed midpoint has nuclear norm
at most $N_n(\lambda+\Lambda)/2$. Jensen and the lower bin mass give
the averaged error matrix Frobenius norm at most $C\sqrt{N_n}D$.
Pairing with $H$, whose operator and Frobenius norms are
$\sqrt{N_n}$ and $N_n$, respectively, yields
$\delta_0\sqrt{N_n}\le R_H+(\lambda+\Lambda)/2+CD$.
This is impossible as $n$ increases. The construction is therefore
covered by (1) even when a time-uniform EDH budget fails. It is a
proper regime only; unrestricted marked contrasts can make (1)
infinite on every nontrivial time interval.

Sources: PBS29 v1 208b71a3c871059dfeadddb36c26dec525af736c and audit
ca80879166b6ef1474bf3a34ba39da3a66b0ab80; TKH29 v2
5ed5d24c8d0f77d25510feb963c16cd8cf63296e and audit
ff838e81c9fa62bafcd9774251ddf90a675771b4; NB2 in
research/legacy-root/notes/undated/nonlocal_bridge.md for the
tail-safe passage from OS to the target; HHC's finite-cutoff
classical interface and EDH for its stated comparison class.
