# Exact cohort Duhamel representation and the reset right-germ obstruction

Date: 2026-10-30. Author: /root/fixed_cutoff.
Status: complete fixed-law representation; independent audit requested.

OBS supplies a bounded positive self-source on any interval [s,T] with
s>0. This note constructs its Duhamel formula from the actual births,
without a uniqueness theorem for a Borel phase generator. The resulting
kernel is a birth-continuation kernel, not a phase transition semigroup.
A bounded-rate branching/spine representation is valid. Its fresh
velocity reset gives a position-only kernel BEFORE revealing the mark,
which is strictly weaker than PSM's position strong Markov hypothesis.

## CVR1. The fixed actual population

Fix s>0 and n<infinity in OBS. Write mu_t=mu^n_t, H_t=H^s_t and
a=a_n, so

    H_t=E[(1-W_s)delta_(Z_t)],
    H_s=beta_s,
    0<a<=n       relative to m(dt,dx)=dt pi_x mu_t,
    source S(dt,dx,dv)=a(t,x)m(dt,dx)gamma(v)dv.

The population mu is the sum of H and the actual retained post-s birth
cohorts. Every birth has weight c_j f_n(tau_j,X_tau_j), with c_j=2^(-j).
Its subsequent trajectory is the original actual trajectory. These
weights are known at birth; they do not reveal future noise.

The actual unmarked process has the full predictable even stable
characteristics. Its finite-source population equation has the common
conditional row k_n, as in OBS4. If colors are present, their immutable
label is chi(t,X_t) for dt times law almost every observation, and the
two colored populations satisfy the same equation with the same a and
k_n.

## CVR2. Disintegrating actual births into continuation kernels

Form the finite measure that sums all retained weighted births together
with their entire subsequent original path and the retained original
past/control. Its marginal on birth time and postjump phase is exactly
S, by the receiving-channel compensator identity.

Path spaces with the usual continuous-position and cadlag-velocity
coordinates are standard Borel. Disintegration therefore gives a
probability kernel

    K_(r,x,v)

on future paths started at (x,v) at time r, for S-almost every (r,x,v).
One may extend a future path constantly before r to use a common path
space on [s,T]. Retaining the old history as an additional initial
variable makes its predictable control explicit. The endpoint kernel
at t>=r is denoted K_(r,x,v;t), and has mass one.

For almost every birth input these are actual continuation laws with
the original even stable bounds. To justify this assertion, first
condition each original stopped martingale identity at the selected
stopping time tau_j, multiply by its nonnegative birth weight known at
tau_j, sum in j, and then disintegrate. Localization followed by the
stable characteristic bounds handles all finite future intervals. No
strong Markov property of the original phase process is used.

The same kernel can be selected before and after OBS's f_n thinning:
the thinning factor depends only on the birth base (r,x), so it changes
the birth marginal and leaves its conditional future law unchanged.
In particular the continuation kernel need not change when n changes,
although the conditional phase row of the total population does change.

Exact color readability at the birth source gives

    I=chi(r,x)       for S-almost every birth input.

The corresponding continuation law keeps this immutable color and
satisfies I=chi(t,X_t) at almost every later time. Thus one common K
describes both colors on their respective, disjoint base inputs.

## CVR3. A genuine Volterra equation with factorial bounds

For a time-indexed finite phase measure eta_r, define

    (T_a eta)_t
      = integral_s^t integral a(r,x) eta_r(dx,du)
                     integral gamma(v) K_(r,x,v;t) dv dr.       (CVR3.1)

The old velocity u is integrated out at a birth; the new velocity v
is sampled from gamma. The exact actual-cohort decomposition says

    mu = H + T_a mu.                                 (CVR3.2)

All kernels in this identity are defined on the necessary inputs. More
generally, when 0<=eta<=mu in occupation measure, its birth input
a eta_x gamma is dominated by S. Thus the positive iterations starting
from H need no extension of K to an arbitrary unsupported Borel state.

The bounded rate gives, for nonnegative eta,

    ||(T_a eta)_t|| <= n integral_s^t ||eta_r|| dr.

Consequently, for sup_r ||eta_r||<=M,

    ||(T_a^j eta)_t||
        <= M [n(t-s)]^j/j!.                         (CVR3.3)

Iterating CVR3.2 yields

    mu = sum_(j=0)^N T_a^j H + T_a^(N+1)mu.

Since mu_t<=beta_t has mass at most one, the remainder tends uniformly
in total mass to zero by CVR3.3. Hence

    mu = sum_(j=0)^infinity T_a^j H.                 (CVR3.4)

This is the unique bounded finite-mass solution of CVR3.2 for THIS
fixed continuation kernel. A signed difference obeys the same factorial
estimate applied to its total variation. The theorem is not uniqueness
for the forward equation with coefficient k_n: different continuation
kernels may solve the same Borel phase-generator problem.

The colored populations satisfy the same Volterra equation with H_i
as initial old cohort. Positive Picard iteration keeps each color
inside its original population. In particular all generated births
have the correct inherited color chi(r,x).

## CVR4. Branching realization and its bounded Feynman--Kac spine

There is an explicit realization of CVR3.4. Start particles with total
initial mass h_s=H_s(all)>0 and with the actual old-cohort future law
H/h_s. A particle continues its assigned actual path. At predictable
rate a(t,X_t)<=n, it creates one additional child at the same position,
samples the child's velocity from gamma, and supplies its future law
K_(t,x,v). The parent continues unchanged.

This is a bounded-rate binary branching construction. It is dominated
in population size by a Yule process of rate n and is nonexplosive on
finite intervals; its expected population is at most exp(n(T-s)).
Kernels can be sampled progressively with only the retained past
revealed, so no future path information is added to the particle
filtration. The expected first-generation, second-generation, and
later-generation populations are exactly T_a H, T_a^2 H, and so on.
Thus the expected phase population is mu/h_s.

Equivalently, form one spine. Between resets it follows its assigned
actual continuation. At rate a(t,X_t), replace it by a fresh child:
the new velocity is gamma, and the new retained past/future law is
sampled from K_(t,x,v). The original continuation of that spine is
discarded. For every nonnegative terminal phase test phi,

    mu_t(phi)
       = h_s E_spine[ exp(integral_s^t a(r,X_r)dr)
                                              phi(X_t,V_t)]. (CVR4.1)

This can be checked directly by expanding in the finite number of
resets. Each reset contributes its hazard a and the kernel K; the
survival factor exp(-integral a) cancels the displayed positive
potential. The resulting ordered-time series is exactly CVR3.4.
Boundedness of a justifies the expansion and Tonelli for nonnegative
tests; bounded signed tests follow by subtraction.

In particular the spine's one-time laws and occupation are equivalent
to mu, with the explicit bounds

    h_s Law_spine(Z_t) <= mu_t
       <= h_s exp(n(T-s)) Law_spine(Z_t).           (CVR4.2)

Both colors remain immutable along the spine. At a reset, its parent's
color equals chi(t,x) outside a zero compensator-measure set, and the
new K continuation has exactly that color. The right side of CVR4.1
is a representation of one-time and occupation measures, not a claim
that the full spine path law equals the original weighted path law.

The spine has the original full even stable characteristics within
each segment, plus the added finite Gaussian reset channel. Its hidden
retained history can change at a reset. This statement does not identify
its unweighted conditional row with k_n. The population after the
Feynman--Kac weighting has the previously specified forward equation.

## CVR5. Why this is not an ordinary phase semigroup

K_(r,x,v) is the continuation law of an actual BIRTH with its retained
history distribution. The conditional continuation of a particle that
has already lived to a later phase (t,y,u) may retain a different past.
It is not asserted to equal K_(t,y,u). In general no relation

    K_(r,z;t) K_(t,.;u) = K_(r,z;u)

has been established. A common phase row in a forward equation does
not provide that relation in the absence of a justified uniqueness or
Markovization theorem.

The factorial Volterra argument is valid without this relation because
it uses the same prescribed kernel only at actual newly sampled births.
It cannot license a phase transition positivity theorem whose proof
requires Chapman--Kolmogorov consistency or a unique backward operator.

## CVR6. A fresh position-only reset before the mark is insufficient for PSM

At a spine reset time tau, before sampling the new velocity, the
continuation kernel averaged over that mark is

    Pbar_(tau,x) = integral gamma(v) K_(tau,x,v) dv. (CVR6.1)

This kernel depends on the reset time and position only. Conditional
on the premark information, the new right derivative of X has law
gamma. This is a legitimate fresh restart BEFORE the mark is revealed.
It is not position strong Markovity in a right-continuous filtration.

Indeed define the Borel right-germ map on continuous future positions

    D(omega)=lim_(m to infinity) m[omega(1/m)-omega(0)]

when the limit exists finitely. Since X'=V and V is right-continuous,
the actual shifted path has D=V_tau. For every bounded nonconstant
continuous scalar test g,

    Var(g(D) | premark information)=Var_gamma(g)>0. (CVR6.2)

After revealing the reset mark, V_tau is known. More intrinsically,
in any right-continuous filtration to which X is adapted, the right
derivative makes V adapted; evaluating its cadlag version at the
stopping time tau makes V_tau measurable at tau. This applies to the
full spine filtration in which its reset clock is a stopping time.
No assertion that a hidden reset tag is a stopping time for the smaller
natural position filtration is needed. Therefore the conditional law
at the OBSERVED stopping time tau, given the full right-continuous
filtration, cannot still be Pbar_(tau,X_tau):
its germ is the realized velocity, not a fresh nondegenerate gamma
draw. The postmark continuation is K_(tau,X_tau,V_tau), with that
velocity retained.

PSM requires its position-only path kernel conditional on the full
F_tau for every stopping time. Replacing F_tau by a premark sigma
field discards exactly the information used in PSM's contradiction.
Choosing a non-right-continuous observation filtration to hide the mark
does not meet that hypothesis either.

If the occupation is monokinetic, V=b(t,X) dt times law almost
everywhere, predictable compensation still identifies b(tau,X_tau)
with the PREjump velocity on actual jump records. Neither OBS, CVR6.1,
nor the spine construction identifies it with the fresh POSTjump
velocity. This is precisely the unpaid birth trace, not an application
of PSM.

## Sources and remaining obligation

- OBS: cutoff_old_birth_bounded_self_source.md,
  614086de7f93d2a2f40e26cf58cf18394aa45214; independent audit
  scalar_audit_old_cohort_self_source.md,
  86df83374e181e240c16af869126aedabd42261d.
- EBS: cutoff_gaussian_equivalent_born_source_system.md,
  d48a276fb26ea453e4fd06cc84f6fb9f0cc9977e.
- PSM: research/2026-10-28-window/label_rigidity_position_strong_markov.md,
  69e2e49837465a2469a5ad628948c07c44959cc3; read completely.

The bounded-positive-age source now has an exact reviewable
Volterra/branching/spine representation. Spatial communication,
phase-semigroup consistency, and the postbirth graph trace do not
follow from it. The nonzero initial edge at s>0 is retained throughout;
no bounded-rate zero-initial representation of the original entrance
population is claimed.
