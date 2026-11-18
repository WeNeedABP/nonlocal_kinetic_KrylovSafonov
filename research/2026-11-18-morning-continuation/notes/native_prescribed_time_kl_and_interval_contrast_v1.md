# Prescribed-time relative entropy and interval-averaged radial square contrast

**RKT29 v1.** 18 November 2026. The first estimate compares an actual
kinetic law at a prescribed terminal time with the actual translation-
invariant law of a deterministic, possibly time-dependent mark row.
It costs the original sender's squared contrast against that row.
The classical corollary allows its reference to be selected separately
for each physical time interval and requires a squared radial bound
only **after** averaging over that interval. The unrestricted target
remains open.

## A real reference endpoint and the sender-side cost

Write $\sigma=2s_{\rm PDE}$, $\nu(dw)=|w|^{-d-\sigma}dw$. On a
fixed common evolution interval $[s_0,T]$ let $\mu_s$ be the ordinary
probability law of an existing conservative kinetic semimartingale,
with either sign of the transport, original increment-even predictable
multiplier $q_s(w)\in[\lambda,\Lambda]$, and the usual zero symmetric
drift. Choose any deterministic measurable even $a(s,w)$ in the
same interval. Let $\rho_s$ be the actual kinetic additive law with
that deterministic row from the **same initial phase distribution**,
using independent increments after $s_0$. Then
$$
 D(\mu_T\Vert\rho_T)\ \le\
 C\int_{s_0}^{T}\!\int
 \min\{1, |w|^2/(T-s)^{2/\sigma}\}\,
             {\mathbb E_{\mu}|q_s(w)-a(s,w)|^2}\,\nu(dw)\,ds .        \tag{1}
$$
Relative entropy is allowed to be infinite. The constant depends only
on the structural tuple and not on $a$, the original start, or $T$.
One can choose $a(s,w)={\mathbb E_\mu}q_s(w)$ to obtain the true
sender variance. The resulting reference is deterministic for the
specified law and start. No reference-path expectation replaces the
one in (1).

To prove this, use TKH29 v2 along the horizon $T$ for both populations
in the same free-phase chart. Denote the true and reference smoothed
densities by $x$ and $y$. At a physical mark $w$, the centered
coefficient of the first is $A={\mathbb E}(q_s(w)-a(s,w)\mid Y)$,
where $Y$ is its observed output. Set
$M={\mathbb E}(|q_s(w)-a(s,w)|\mid Y)$. The centered coefficient of
the reference is exactly zero. The same deterministic mark removed by
the horizon derivative from both rows leaves their ellipticity floor
$\ell>0$ and cancels from their difference.

For $\eta=|w|(T-s)^{-1/\sigma}\le1$, the two-way relative translation
bound gives $|A'-A|\le C\eta M$ and $M'\le e^{2L\eta}M$. In fact in
the signed numerator $xA$ the absolute increment is bounded by
$(e^{L\eta}-1)xM$ and the positive denominator has its usual two-way
bound. For every tilted prior the covariance in PBS29's true paired
square is $W=-PUA$, where $P=x+e^a y$, $U=u(1-u)$ and $u=e^a y/P$
(here the superscript $a$ in $e^a$ denotes only the scalar tilt).
It therefore obeys $|\delta W|\le C\eta PUM$ on these inner marks.
For $\eta>1$ use the sum of the two endpoint bounds $PU^2M^2$ after
weighted Cauchy, as in PBS29; translating the primed term preserves
its integral. The deterministic comparison has the same physical
mark and full unbounded receiving space. The positive tilted Mellin
average consequently gives
$$
 d F_\theta(x,y) \ \ge\
 -C\theta(1-\theta)\!\int
   \min(1,\eta^2)\!\int x^{1-\theta}y^\theta M^2\,dY\,\nu(dw)\,ds ,
 \qquad F_\theta=\int x^{1-\theta}y^\theta .                          \tag{2}
$$
At positive floors this follows either on annuli and then by the
nonnegative bounds, or by the fixed-floor regularization of PBS/TKH.
The populations have no sink. Since $x=y$ initially after smoothing,
their initial affinity is one.

First integrate (2) to a strictly positive terminal floor. The bounded
$M\le\Lambda-\lambda$ and $x^{1-\theta}y^\theta\le x+y$ justify the
$\theta\downarrow0$ limit on that finite history; the integrated mark
weight is $C/(T-s)$ there. The endpoint limit
$(1-F_\theta)/\theta\to D(x\Vert y)$, including $+\infty$, follows
from the right derivative of the likelihood-ratio moment at zero.
For example the increasing positive part of
$[1-(y/x)^\theta]/\theta$ as $\theta\downarrow0$ has limit
$(\log(x/y))_+$, while the absolute negative part for
$0<\theta\le1/2$ is bounded by an integrable multiple of $1+y/x$
under $x$. Jensen gives $\int xM^2\le{\mathbb E_\mu}|q_s(w)-a|^2$.
Finally send the floor to zero. TKH noise tends to zero in probability,
and neither process jumps at a fixed time by the time-continuous
annular compensator. Both laws converge weakly to their raw endpoints.
The variational representation $D(\mu\Vert\rho)=\sup_f\{
\int f\,d\mu-\log\int e^f d\rho\}$ over bounded continuous $f$
gives joint lower semicontinuity. The free chart is an invertible
common affine map at the raw time. This proves (1).

## A time-averaged coefficient class and its classical consequence

Use the exact local equation, tail, increment evenness and classical
convention from the saved problem. For each time interval $I\subset
[0,1]$ of length $H>0$, assume there is a deterministic even measurable
$a_I(t,w)\in[\lambda,\Lambda]$ such that at almost every admissible
time
$$
 {1\over H}\int_I
 \operatorname*{ess\,sup}_{(x,v)\in B_1\times B_1}
 \int_{0<|w|\le H^{1/\sigma}}
        |q(t,x,v,w)-a_I(t,w)|^2\,{|dw|\over |w|^d}\,dt \ \le B .
                                                                         \tag{3}
$$
Here the bound is on the single displayed time integral. It need not
hold with a time-essential supremum or a common increment envelope.
The essential spatial supremum means the supremum over original base
senders up to a null set, with the mark integral inside that supremum.
The reference may depend on $I$ and may vary in time and increment.
Then every such solution satisfies the target interior Euclidean
Hölder estimate, with constants depending on $d,\sigma,\lambda,
\Lambda,B$.

For the analytic implication average (1) over possible $T$ between
$s_0$ and $s_0+H$, keeping one interval's reference and the same
actual pre-$T$ population. For fixed $s,w$ the integrated weight is
at most
$$
 \int_0^H\min(1, |w|^2 h^{-2/\sigma})\,dh
                      \le C_\sigma \min(H,|w|^\sigma).                \tag{4}
$$
The increment tails $|w|\ge H^{1/\sigma}$ then cost at most a
structural constant per unit time using the original row range.
On the smaller marks (3) is precisely the needed averaged square
weight. Hence the law on the product of uniform physical time and
phase has
$$
 D\left(H^{-1}dT\,\mu_T\ \Vert H^{-1}dT\,\rho_T\right)
                                                        \le C(1+B),   \tag{5}
$$
by disintegration, whenever the original sender bracket is sampled
inside the specified class. The same conclusion follows directly
under the weaker interval- and start-specific assumption that the
right side of (4) integrated against the actual sender deviations
is at most $BH$.

The homogeneous reference contains an independent isotropic
$\lambda$-stable kinetic part. Its normalized phase density at elapsed
time $u>0$ is bounded by $C u^{-d(1+2/\sigma)}$ in kinetic units;
the spatial projection alone is bounded by $C u^{-d(1+1/\sigma)}$.
For instance Fourier inversion uses the integrable characteristic
function of $(\int_0^u L_r\,dZ_r)$, whose exponent is
$c\lambda\int_0^u|\eta\pm r\xi|^\sigma\,dr$; unit-time positivity on
the unit sphere and kinetic scaling give the stated bound. The rest
of the deterministic mark process and any initial distribution only
convolve this law. Thus for normalized $H=1$, the reference probability
of a space-time set of measure $\delta\le1$ is at most
$\epsilon+C\epsilon^{-d(1+1/\sigma)}\delta$, uniformly in the start.
Split off the first $\epsilon$ units of time to see this, and use the
phase exponent instead for full-phase sets. Choosing a fixed positive
power of $\delta$ for $\epsilon$ gives $C\delta^\gamma$ for a structural
$\gamma>0$. The Bernoulli projection of (5),
$$
 \mu(E)\log(1/\rho(E))\le D(\mu\Vert\rho)+\log 2 ,
$$
now gives HHC3's required uniform vanishing modulus, including the
full-phase null-set assertion. Intrinsic scaling preserves (3):
$dt/H$ and $|w|^{-d}dw$ are invariant in the normalized variables,
and the cutoff radius rescales to the corresponding $H^{1/\sigma}$.

For clarity, the classical interface can use HHC3--5's literal
original cutoff laws. Replace the same marks $|w|<\delta_0$ in both
$q$ and $a_I$ by $\lambda$, and construct the actual Borel row by an
independent truncated stable baseline and finite exterior proposals.
This recursion admits deterministic and strong Markov restarts. The
original cutoff generator converges on compact classical test regions
with the $O(\delta_0^{2-\sigma})$ small-mark Hessian error, retaining
all true exterior velocities. At each positive duration the full
finite-proposal process has phase density: condition on the finite
exterior proposal times and use the independent truncated stable
kinetic law on the positive final interval, as in TRA29. Thus (3)'s
base-null exceptions have zero cutoff occupation. To estimate an
occupation before exit, after that exit use the chosen deterministic
$a_I$ (with the same small cutoff), from the true receiving phase.
This gives an ordinary continued path for (1) whose post-exit
contrast is zero. It has the original pre-exit law, so no consistency
between different auxiliary interval references is required for
Markov restart of the original cutoff law. The estimate applies
after Galilean shifts, in either time orientation and every required
subcylinder. HHC4's classical Dynkin comparison, HHC5's hitting
and covering argument and NB2's tail iteration therefore give the
claim. No hypothetical Hilbert-factor representation is used.

EAD (28 October) had already obtained the corresponding **averaged**
actual phase entropy under its law-dependent critical mark budget,
including a Hilbert factor. The rank-one occupation mechanism after
(4) is consequently also obtainable there. Inequality (1) instead
specifies the individual raw terminal time, the actual reference
endpoint, and a localized right side at that horizon. The following
example distinguishes the stated class (3) from TRA's all-base-time
envelope and from a uniform EDH decomposition.

## One kernel failing both earlier additional conditions

Take $\lambda<\Lambda$, fix a positive amplitude small enough for the
original bounds, and use the deterministic midpoint as the reference.
On the disjoint intervals $I_n=[3/4+s_n,\,3/4+s_n+s_n^2]$ with
$s_n=2^{-n-4}$, $\tau_n=s_n^2$, insert TRA29's Walsh-Hadamard
sender/radial sign pattern on the radial interval
$[\tau_n^{1/\sigma},1]$. At a time in $I_n$ the inner integral in
(3) is at most $C[\log(H/\tau_n)]_+$. If a test interval has length
$H$, at most one of the intervals with $s_n>8H$ intersects it;
consecutive such starts are separated by $s_n/2$ while the burst
length is $s_n^2$. Its contribution divided by $H$ is bounded by
$C(\tau_n/H)[\log(H/\tau_n)]_+\le C$. For $s_n\le8H$ and
$\tau_n\le H$, use $u\log(1/u)\le C\sqrt u$ to bound the sum by
$C H^{-1/2}\sum_{s_n\le8H}s_n\le C$. Thus the full averaged
interval constant is finite, whereas the Hadamard matrix proof in
TRA29 excludes every uniform EDH Hilbert-plus-square-Dini budget.

On a separate time interval $t^\dagger<t<t^\dagger+\eta$ with
$t^\dagger=5/8$ and $0<\eta<1/32$, put opposite fixed deviations
on two positive-measure sender cells and all directions of
$$
 (t-t^\dagger)^{1/\sigma}<|w|<2(t-t^\dagger)^{1/\sigma},
$$
and the midpoint elsewhere. The radial length on the log scale is
fixed, so this adds at most a constant to (3) for every interval.
But any deterministic reference and common time/mark envelope valid
on both sender cells must have fixed positive amplitude throughout
this annulus. At $t_*=t^\dagger$ the left side of TRA29 (1) has a
lower bound $c\int_{t^\dagger}^{t^\dagger+\eta}
(t-t^\dagger)^{-1}dt=+\infty$. All the rows are measurable,
increment-even, and within the original fixed ellipticity range.
The added condition (3), not the unrestricted target, is proved.

Sources: PBS29 v1 208b71a3c871059dfeadddb36c26dec525af736c;
TKH29 v2 5ed5d24c8d0f77d25510feb963c16cd8cf63296e;
TRA29 v1 6185e42e4c0c946302b8b5258ccd63db2f057d6c;
EAD at research/2026-10-28-window/entropy_approximation_square_dini.md;
EDH and HHC as listed in docs/research/RESULTS.md under REG-DINI
and REG-HF. Exact target source: root launch_message.txt.
