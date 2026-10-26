# Spatial translation of actual thin-strip reset records

Date: 2026-10-26. Author: `/root/reset_translation`.
Status: new auxiliary results, self-checked; independent review pending.
The unrestricted target remains unresolved.

Sources inspected: `single_reset_entropy_transfer_20261025c.md` (SRE,
Git blob `f2782d2082174433c74d4e4fdb1929b94e0d34d4`) and
`reset_record_translation_bridge_20261025c.md` (RTB,
Git blob `ab145b3bc17d5cecdd81b5636734ffdacaf443bc`).
The notation below is one-dimensional. None of the negative statements
is a counterexample to the target Hölder estimate.

## RXT1. Uniform translation control excludes uniform spatial atoms in a limit

Let `mu_l` be positive measures of mass at most one on `(s,x,u)`. Write
`m_l` for their spatial marginals. Suppose that for some points `a_l`,
numbers `r_l>0` with `r_l -> 0`, and a fixed `c>0`,

    m_l([a_l-r_l,a_l+r_l]) >= c.

Then there is no common function `omega(h)->0` such that

    ||tau_h mu_l-mu_l||_TV <= omega(|h|)

for every `l,h`. The total-variation convention here is the full variation
norm, with maximum two for differences of probability measures.

Indeed choose a smooth nonnegative probability density `rho` supported
in `[-1,1]`, and set `rho_e(x)=e^(-1)rho(x/e)`. Convolution in x gives

    (rho_e*m_l)([a_l-r_l,a_l+r_l])
         <= 2 r_l ||rho||_infinity / e.

Consequently

    ||mu_l-rho_e*_x mu_l||_TV
       >= ||m_l-rho_e*m_l||_TV
       >= c-2 r_l ||rho||_infinity/e.

On the other hand the left side is at most
`sup_(|h|<=e)||tau_h mu_l-mu_l||_TV`. Choose `e=sqrt(r_l)`.
Thus for all sufficiently small `l` there exists `|h_l|<=sqrt(r_l)`
with variation distance at least `c/3` (the strict constant avoids any
issue about attainment of the supremum). Since `h_l -> 0`, the claimed
uniform translation modulus is impossible. Projecting out s and u only
weakens the contradiction, so this tests the full RTB premise.

## RXT2. The literal ungated SRE family has an initial-layer obstruction

Fix `0<sigma<2`, `a>0`, and an interior phase point with `x*=0`.
Let the original kernel be the constant, fully stable kernel

    K(v,v+w)=a |w|^(-1-sigma).

Start two independent original processes at the same spatial point,
with velocities `v_0=-b`, `v_1=b`, where `0<b<1/4`. Use elapsed time t
and the forward convention `dX_i=V_i dt`; changing its sign gives the
backward convention without changing the proof. Write

    V_i(t)=v_i+L_i(t),   X_i(t)=integral_0^t V_i(r)dr,

where `L_i` are independent symmetric stable Lévy processes with the
displayed Lévy measure. Stop at a fixed positive time or exit from fixed
interior x/v boxes containing the initial states and all receiving marks.

Choose a bounded probability density eta supported in `[-1,1]` and bounded below
by `m>0` on `[-1/2,1/2]`. Let `eta_l(y)=l^(-1)eta(y/l)` and use the
actual SRE first-tag hazard

    h_l(t)=kappa eta_l(X_0(t)-X_1(t)) |V_0(t)-V_1(t)|^p,

where `kappa>0` and `p>=0` are fixed. The tag resets only the first
coordinate to the fresh fixed probability density H. Every original
stable jump is retained. Let `mu_(i,l)` be the finite successful-record
law of `(S,X_i(S),U)` under this actual added-reset law.

There are structural constants `c_*>0`, `C_*<infinity` such that

    mu_(i,l){|x|<=C_* l} >= c_*,  i=0,1,

for all sufficiently small l. Hence these literal, ungated successful
records do not satisfy RTB1.1 uniformly over their admissible starts.

Proof. Put `r=b/4`, and fix a small constant `c_0>0` satisfying
`c_0(2b+2r)<=1/2`. On

    E_l={max_i sup_(0<=t<=c_0 l)|L_i(t)|<=r},

the velocities remain in a fixed interior box, their difference has
absolute value at least `2b-2r`, and

    |X_0(t)-X_1(t)| <= (2b+2r)t <= l/2,
    |X_i(t)| <= (b+r)c_0 l.

For all small l there is no domain/time stop before `c_0 l` on this event.
Thus the original-pair integrated Cox hazard before `c_0 l` is at least

    A_l(c_0 l) >= kappa m c_0 (2b-2r)^p =: A_*>0.

Right continuity at zero gives `P(E_l)->1`; it is sufficient here to use
that fact for the two fixed stable processes. The exact SRE first-tag
Cox identity, including its state record, says that conditional on the
entire original pair path, a first tag occurs before this time with
probability `1-exp(-A_l(c_0 l))`. Before this tag the added-law paths equal
the original paths. The fresh U mark does not change either position.
Therefore

    mu_(i,l){|x|<=(b+r)c_0 l}
       >= P(E_l)(1-exp(-A_*))
       >= (1-exp(-A_*))/2

for all small l. Applying RXT1 proves the assertion. This construction
has the full stable lower bound at every scale, infinite jump activity,
fixed ellipticity, and bounded pre-stop/receiving velocities. It is not
a zero-noise or finite-annulus surrogate.

Scope. This refutes a uniform record-regularity claim for the full
ungated SRE family as stated. It does not assert that the specific
near-extremal solution records needed in a contradiction proof realize
these starts. In particular, no sequence of solutions with opposite
near-extremal values is constructed. A positive-age gate, or discarding
this initial record mass, removes the present example; neither operation
automatically proves the remaining modulus or preserves success.

## RXT3. Exact propagation of a common-center modulus for x-independent laws

Here is a separate positive benchmark that specifies why an observation
after a fixed positive age is different. Consider any pair of original
Markov kinetic laws whose transition kernels are invariant under a
common spatial translation `(x_0,x_1)->(x_0+h,x_1+h)`. A sufficient
condition is that both K_i are independent of x; they may depend on
physical time and velocity. Gate the SRE hazard off until elapsed time
`a>0`, and thereafter let the hazard and all stop rules be invariant under
the same common spatial translation. For example one may use a fixed
time stop and velocity exits; a fixed spatial exit is not invariant and
is deliberately excluded from this statement.
The post-age-a hazard and stopping functional must be determined by the
future path and the pair state at age a; if additional pre-age history is
needed, it must be included in the state and the hypotheses imposed on
that enlarged law. The displayed SRE hazard and time/velocity-exit stops
have the required future-path form.

Let `nu_a` be the pair state law at age a. Let `T_h` translate both spatial
coordinates and `tau_h` translate the record's single x coordinate. The
sub-Markov kernel R from the pair state at a to its successful record
obeys the exact equivariance

    (T_h nu_a)R = tau_h(nu_a R).

This follows by translating both entire path coordinates: their future
laws are unchanged, the difference `X_0-X_1` and hazard are unchanged,
the physical clock and U are unchanged, and the record position shifts
by h. Total variation contracts under any sub-Markov kernel, hence

    ||tau_h mu_(i,l)-mu_(i,l)||_TV
       <= ||T_h nu_a-nu_a||_TV.                 (RXT3.1)

This estimate is uniform in l, in the peak hazard, and in all path
dependence of survival before the first tag. It avoids differentiating
the thin-strip hazard or its survival factor.

In particular, if `nu_a` has an L1 density in all pair phase variables,
the right side tends to zero as h tends to zero. If it has an integrable
derivative in the common-center direction, the right side is bounded by
`C_a |h|`. These are hypotheses on the age-a law; their uniformity over a
coefficient class is a separate obligation. For a fixed constant stable
kernel, the ordinary integrated stable transition law is smooth and
has an L1 spatial derivative, giving the expected positive-age benchmark.
RXT4 below proves the stated constant-kernel derivative bound directly.
It is not used to infer any unrestricted coefficient-class result here.

Critical limitation. For a genuinely x-dependent K, translating the
pair paths changes both coefficients to `K(t,x-h,v,v')`. The equivariance
identity therefore compares two different kernels and is false for the
same original law. A common-center smoothing statement at age a is not
by itself propagated through an arbitrary x-dependent future. Uniform
coefficient stability would be an additional premise, not a consequence
of the pathwise positional coupling.

## RXT4. A complete constant-stable positive-age translation bound

For the one-dimensional constant stable kinetic process with Fourier
velocity exponent `c|eta|^sigma`, let `P_a` be its phase law at elapsed
time `a>0`, from any deterministic `(x,v)`. Then

    ||tau_h^x P_a-P_a||_TV <= C_sigma,c a^(-1-1/sigma)|h|.  (RXT4.1)

This estimate includes the receiving velocity: the norm is on `(x,v)`.
Consequently the independent pair law at age a satisfies

    ||T_h nu_a-nu_a||_TV <= 2 C_sigma,c a^(-1-1/sigma)|h|.  (RXT4.2)

Combining RXT3--4, the positive-age-gated successful records have this
same translation bound, uniformly in the strip width l. Here the process
is not killed before age a; the future stops must retain RXT3's common
translation invariance. The assertion therefore gives a rigorous
benchmark, not a local-domain theorem for arbitrary stops.

Proof. Put `beta=sigma/2`. Construct an independent increasing pure-jump
process S with Poisson jump intensity proportional to
`ds z^(-1-beta)dz`, normalized to have

    E exp(-q S_t)=exp(-c t q^beta).

This construction is finite on bounded time intervals because
`integral min(1,z) z^(-1-beta)dz<infinity`; its Laplace formula follows
from the Poisson exponential formula. Let B be Brownian motion with
variance `2t`, independent of S. Then `L_t=B_(S_t)` has stationary
independent increments and characteristic function
`exp(-c t |eta|^sigma)`, as required. Up to deterministic translations,
the kinetic state at age a is

    (X_a,V_a)=(integral_0^a (a-r)dB_(S_r), B_(S_a)).

Conditional on S it is a centered Gaussian vector with covariance

    C=2 integral_0^a [(a-r),1]^T[(a-r),1] dS_r.

The stochastic-integral representation follows first for a finite jump
subordinator and then by Brownian L2 convergence conditional on its
finite total S_a. Equivalently it is the integration-by-parts identity
`integral_0^a B_(S_t)dt=integral_0^a(a-r)dB_(S_r)`.

Let `A=S_(a/4)` and `B*=S_a-S_(3a/4)`, two independent positive random
variables. The conditional variance of X_a given V_a is the Schur
complement

    D=C_xx-C_xv^2/C_vv
       =2 inf_b integral_0^a (a-r-b)^2 dS_r.

For every real b, either every `a-r` on the first quarter lies at
distance at least a/4 from b, or every `a-r` on the last quarter does.
Indeed the two ranges are `[3a/4,a]` and `[0,a/4]`, separated by a/2.
It follows that

    D >= (a^2/8) min(A,B*) >0.                       (RXT4.3)

For a nondegenerate centered Gaussian density g_C, direct differentiation
and its first absolute normal moment give

    ||partial_x g_C||_L1
       =sqrt(2/pi) sqrt((C^(-1))_xx)
       =sqrt(2/pi) D^(-1/2)
       <=C a^(-1)(A^(-1/2)+(B*)^(-1/2)).             (RXT4.4)

The required negative moment is finite and explicit. For every p>0,
Tonelli and the elementary Gamma integral yield

    E S_t^(-p)
      =1/Gamma(p) integral_0^infinity q^(p-1)e^(-ctq^beta)dq
      =Gamma(p/beta)/(beta Gamma(p)) (ct)^(-p/beta).

In particular the expected right side of RXT4.4 is bounded by
`C_sigma,c a^(-1-1/sigma)`. Averaging the Gaussian densities and their
integrable x derivatives proves that the unconditional phase law has an
L1 density with that derivative bound. Its L1 translation estimate gives
RXT4.1. The product telescoping inequality for two probability measures
gives RXT4.2. All constants are independent of the deterministic starts.

## Next action

Any renewed RTB investigation should first specify a positive-age gate
and a successful subrecord whose mass is bounded below. Then it must
control the actual x-dependent future record, or bound its signed action
on the particular solution directly. RXT2 shows why proving RTB1.1 for
all literal ungated starts is too strong. RXT3 isolates a precise
propagation step that becomes unavailable when x-dependence is restored.
