# A self-similar light-tailed kinetic horizon with a bounded logarithmic gradient

**TKH29 v2.** 18 November 2026. The constructed stochastic observation
is a deterministic subkernel of the original velocity marks along
each decreasing-width horizon. It has an exponential moment in the
kinetic scales and a uniform small-shift log-density bound. Thus the
same original-bit experiment has arbitrary fine separation exponent
and the positive-square homogeneous comparison of PBS29. The full
true-receipt history comparison remains an obligation.

## Exact horizon differentiation

In free coordinates $Z_s=(X_s-sV_s,V_s)$ the deterministic physical
mark map is $L_s w=(-s w,w)$. Fix $T>0$, $0\le t<T$, and $h=T-t\le1$.
Let the observer have the independent compensated symmetric Poisson
integral on $s\in[t,T]$, with directions $L_sw$ and deterministic
intensity
$$
  c\,e^{-|w|/(T-s)^{1/\sigma}}\, |w|^{-d-\sigma}dw\,ds ,
      \qquad 0<c<\lambda.                                        \tag{1}
$$
Use symmetric compensation on the small marks and the actual
uncompensated exterior marks. Annular drifts vanish. Its probability
convolution is $K_{t,T}$. At fixed terminal horizon its backward
derivative is exactly minus the translation generator at $L_t$
with coefficient $m_t(w)=c e^{-|w|/h^{1/\sigma}}$. This follows from
the independent increments over disjoint timestamp intervals and
the Fourier exponent, or by testing the additive evolution against
smooth bounded functions. Thus after convolving each actual
free-phase color law, the entire physical derivative is its own
observed, block-axis, full-row adjoint with coefficients
$$
 A_i^w={K_{t,T}*(q(\cdot,w)\mu_i)\over K_{t,T}*\mu_i}-m_t(w).
\tag{2}
$$
The floor is $\ell=\lambda-c>0$, the conditional contrast between
colors still has the physical sender bound $R=\Lambda-\lambda$,
and evenness holds at each actual source. The same identity follows
for a fixed true killed population with its additional true receiving
measure convolved by $K_{t,T}$. No previous-time proxy takes the
place of that measure here. In the SBR law use its chosen auxiliary
fixed physical lower and upper rates instead.

In physical-at-$t$ increments $(x_{\rm free}+t v,v)$, scale positions
by $h^{1+1/\sigma}$ and velocities by $h^{1/\sigma}$. The resulting
density $K$ is independent of $t,T$: with $u=(s-t)/h$, its directions
are $(-u w,w)$ and its Lévy intensity is
$c e^{-|w|/(1-u)^{1/\sigma}}|w|^{-d-\sigma}dw\,du$ on $0<u<1$.
Its standardized distribution has a finite exponential moment.
For sufficiently small $a>0$ the Lévy integral of
$\cosh(a\,e\cdot(-uw,w))-1$ is finite uniformly over unit $e$,
by the quadratic behavior at zero and the exponential cutoff at
infinity. To pass from directional to norm moments, use the finitely
many coordinate signs and reduce $a$ by a dimension-dependent factor.

## A global small-shift comparison without a heat-kernel estimate

Choose two positive-length, disjoint timestamp intervals $I_1,I_2$
inside $(0,3/4)$ separated by a fixed positive gap. Put $\rho(w)$
proportional to $\exp[-B\sqrt{1+|w|^2}]$, with $B$ a sufficiently
large fixed constant. This probability density is strictly positive,
has a bounded logarithmic gradient, and has an exponential moment.
For $r_j=2^{-j}$, $j=0,1,\ldots$, split independently in each $I_l$
the packet Lévy measures
$$
 {\bf1}_{I_l}(u)\,\varepsilon r_j^{-\sigma}\,
     r_j^{-d}\rho(w/r_j)\,dw\,du.                                  \tag{3}
$$
Their sum is dominated by the standardized intensity of (1) for
sufficiently small fixed $\varepsilon>0$. Indeed at $|w|\le1$,
sum up to $2^j|w|\le1$ geometrically and beyond it using exponential
decay; the result is at most $C\varepsilon |w|^{-d-\sigma}$. On the
selected intervals the cutoff in (1) is bounded below at these
radii. For $|w|>1$ the packet sum is at most
$C\varepsilon e^{-B'|w|}$ for any fixed $B'<B$ less than $B$ with
sufficient slack. Take $B'>(1-\sup_l\sup I_l)^{-1/\sigma}$ and
absorb the polynomial factor into that exponential gap. The
remaining Lévy intensity is nonnegative and is an independent
additional convolution.

Write $N_{j,l}$ for the independent packet counts, of means
$\lambda_{j,l}=\varepsilon |I_l|2^{j\sigma}$. Let $J$ be the
first $j$ such that both counts are positive. It is finite almost
surely since the no-mark probabilities decay supergeometrically.
Conditional on all counts, the marks within each bin are independent
with values of density $r_j^{-d}\rho(\cdot/r_j)$ and independent
uniform timestamps in $I_l$. The centered infinite inner packet
sum converges conditionally: its sum of conditional second moments
is finite almost surely since its unconditioned bound is
$C\sum_j2^{-j(2-\sigma)}$. The unconditional symmetry centering is zero.

Given counts with $J=j$, select the first of a random enumeration
of the bin's independent samples in each of the two nonempty bins
at $j$. For their two timestamps $u_1,u_2$, the map from the two
marks to their phase sum is
$(w_1,w_2)\mapsto(-u_1 w_1-u_2w_2,w_1+w_2)$, with uniformly bounded
inverse on these separated intervals. The image density of those
two marks has a global translation ratio between
$\exp(-C2^j|\delta|)$ and $\exp(C2^j|\delta|)$. Conditioning on
the timestamps, then convolving all remaining marks and integrating
the timestamps, gives exactly the same comparison to the full
conditional density $f_{\mathbf n}$ for each such count array.
One can simply use the first sample of the given i.i.d. enumeration;
no exceptional distinguished mark is required.

Let $f_j$ denote the unnormalized contribution to the full density
from $J=j$. For every $j\ge1$ an array with $J=j$ can be promoted
to an array with $J=j-1$ by inserting one mark in each of the empty
bins at level $j-1$; at least one, at most two, were empty. Keeping all
other counts fixed, the probability ratio of the promoted counts
to the old counts is the product of the corresponding Poisson means,
since each promoted count goes from zero to one. For all sufficiently
large $j$ this ratio is at least $c_1 2^{j\sigma}$. For fixed counts,
the new conditional density is the old one convolved with the added
independent marked increments. Those increments have magnitude
$O(2^{-j})$ with probability uniformly bounded below, since their
natural scale is $2^{-(j-1)}$ and $u$ is bounded. The conditional
translation bound at level $j$ then implies $f_{\mathbf n'}\ge
c_2 f_{\mathbf n}$ pointwise. At most three choices of emptied bins
in a promoted array give an old array; all factors at unaltered
levels and the remaining independent noise have the same laws.
Conditioning on the counts outside level $j-1$ justifies comparison
without assigning positive probability to an infinite exact array.
Consequently
$$
            f_j(z)\le C 2^{-j\sigma}f_{j-1}(z)
              \quad\text{for all sufficiently large }j.             \tag{4}
$$
By iteration at each point,
$\sum_j2^j f_j\le C\sum_j f_j=C K$. The conditional densities have
weak gradients of magnitude at most $C2^j$ times themselves. Since
$\sum_j\int 2^j f_j<\infty$ by (4), the mixture has a weak gradient
with $|\nabla K|\le C K$ almost everywhere. For an explicit continuous
representative, individually smooth by a positive mollifier. Its log
gradient has the same bound, giving both-sided translation comparison;
as the mollifier shrinks, local averaged convergence and the resulting
uniform log-Lipschitz bounds on compacts give the positive continuous
representative of the normalized density. Positivity and finiteness at
one Lebesgue point extend to all points. Thus
$$
   e^{-C|\delta|}\le K(z+\delta)/K(z)\le e^{C|\delta|}.                \tag{5}
$$
The same proof gives every fixed higher derivative required on a
positive floor. Each derivative of the packet profile $\rho$ is
bounded by a constant (depending on its fixed order) times $\rho$,
since all positive-order derivatives of $\sqrt{1+|w|^2}$ are bounded.
Conditional on two separated timestamps the full-dimensional joint
packet density consequently has $|D^\alpha f_{\mathbf n}|\le
C_\alpha 2^{j|\alpha|}f_{\mathbf n}$, preserved by convolution and
timestamp mixing. Iteration of (4) gives
$\sum_j2^{j|\alpha|} f_j\le C_\alpha K$. Differentiating the mixture
in distributions yields $|D^\alpha K|\le C_\alpha K$ and $K\in
W^{n,1}$ for each fixed $n$. In particular its small-mark centered
second differences are integrable against the full stable row at
each positive floor, including $\sigma\ge1$.

In physical units a mark at $L_t$ is a pure velocity increment at time
$t$, so $\eta=h^{-1/\sigma}|w|$ gives exactly PBS29's bound (1).
A common deterministic physical-row subtraction cannot affect it.

## First variation and native fine face

Along every fixed horizon the PBS29 square now applies directly.
For $\mathcal B=\int P_0 P_1/(P_0+P_1)$ with priors $(1,e^a)$ it gives
$$
 d_t\mathcal B\ge {\ell\over2}\sum_j D_{L_t^j,T}\,dt
       -{C kR^2\over\ell h}\!
          \int(P_0+P_1)[u(1-u)]^2\,dt ,
 \qquad h=T-t.                                                      \tag{6}
$$
Here $D_{L_t^j,T}$ denotes the constant-row Brier production, and $T$
in that subscript means the harmonic entropy rather than the terminal
time. For conservative color laws the corresponding untruncated
affinity has the small factor $\theta(1-\theta)$ from PBS29. For
killed laws its physical gradient debit must be subtracted. The
fixed-floor weak differentiation can be obtained on smooth test
functions from (2). For integrated Brier, insert symmetric finite
mark annuli and full-phase cutoffs as in BRC28 using (5) on the
inner range, the finite outer intensity and bounded entropy gradients.
The positive-time source term is a finite measure tested at its true
receiving density; finite secants apply at atoms.

For any true support decoder in NST29/OTR29 whose blockwise failure
requires physical noise of kinetic size greater than $e^{-\gamma z}$
with $h=e^{-\sigma z}$ and $\gamma<1$, the standardized bad-noise
probability is at most $C\exp[-c\exp(c' z)]$. Indeed either the
velocity threshold or the corresponding position threshold divided by
its standard scale is an increasing positive exponential in $z$.
This applies at each fixed physical time and to a fixed or nested
cap within its certified positive support separation range. For a
supermajority needing at least $l$ mistakes this gives
$\binom{k}{l}[C\exp(-c\exp(c'z))]^l$ up to its declared combinatorial
constant. In particular any prescribed exponential in $kz$ is
available at fixed $k,l$ for sufficiently large starting scale. A
starting scale uniform in $k$ follows when $l\ge c_0 k$ for fixed
$c_0>0$, as for the declared three-quarter supermajority. The original
real stochastic paths and their receivers have not been changed by
the deterministic future-reference observation.

At a positive floor, any optional independent broad displacement
fixed in free coordinates can further convolve this kernel. It
preserves (5) and the frozen-weight current. A time- or width-varying
weight has its separate physical derivative. The coarse envelope
of GTR29 can be used with this kernel: (5) and its exponential
moment give a uniform exponential density upper bound by integrating
on a standardized unit ball, and the physical determinant factor is
$h^{-d(1+2/\sigma)}$. An independent broad component of weight
$\epsilon$ gives the same positive compact-mass lower majorant
$c\epsilon R_{\rm ref}$ and the same upper
$C h^{-d(1+2/\sigma)} R_{\rm ref}$ as for its Gaussian core, using
the polynomial translation comparison of $R_{\rm ref}$ and the
uniform standardized moments. Any additional cost from varying
$\epsilon$ or deleting true trajectories remains in a complete
comparison.

With shrinking arbitrary exponents in the geometric fine face and
the full finite-logarithmic clock (6) on the same kinetic horizon,
one remaining issue is comparing all genuine marked physical debits
on intermediate ages with the positive initial information. A
fractional affinity has coefficient $C k\theta/h$ but a singular
small-color Euler gradient. A bounded-slope cutoff retains its
explicit prior transport. No estimate that pays both on the full
native history is claimed here.

Inputs: PBS29 v1 208b71a3c871059dfeadddb36c26dec525af736c for the
paired entropy square; BRC28 v1 ea7e5c9007b96aa5216c747a94e20e286222abe1
for original-law localization; OTR29 v1
28004b5d430372115f827be856dee0fe159d54aa and NST29 v2
a0fbac212c45452d907074e56c23cd70ff49eb03 for the stopped support
experiment; GTR29
v1 ea80aaf701aa8819c1ae91c52b792d6c55d5f1bc for the optional broad
free-phase reference.
The inhomogeneous Poisson observer and its dense-scale log-gradient
argument above are elementary and use no original-row heat kernel.
