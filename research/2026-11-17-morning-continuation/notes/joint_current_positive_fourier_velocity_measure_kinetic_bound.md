# A positive Fourier velocity coefficient has a kinetic frequency bound

Date: 2026-11-17 UTC. Author: `/root/joint_current`.
Abbreviation: PFM27, version 1.
Status: complete auxiliary candidate, independent audit requested.
This is a finite-frequency test for a specific positivity structure. It
extends SFM27's stationary paired-phase probe to moving phases on an
ordinary physical-time interval. It does not assume or prove that general
colored native laws have positive Fourier velocity coefficients.

## 1. The unchanged full natural forward law

Use the scalar torus position, full real D-dimensional velocity, unit
projection e, `r=e.v`, and full natural generator of SFM27 Section 1:

    A_t=r partial_x+L_q^g,
    g(v)=c <v>^(-D-sigma),      0<sigma<2,
    q(t,x,v,w)=q(t,x,v,-w),     lambda<=q<=Lambda.

Let `mu_t(dx,dv)` be a conservative probability forward solution on
`[t0,t1]`, with its actual row q. No stationarity, spatial density,
Markov uniqueness, or unweighted velocity moment is assumed. The moment
identities below are understood in the usual weak forward sense; bounded
velocity tests are obtained by the cutoffs justified in SFM27.

We use the following full-row bound, proved explicitly in SFM27 Sections
1--2 with ALL receiving tails:

    ||L_q^g F||_infinity <= C ||F||_(Cb2),                 (PFM1)

uniformly for every fixed bounded C2 velocity test F. The original even
q pays the centered small-mark difference and its g-ratio correction;
the full large-mark ratio has a uniform integral bound. No transformed
increment-evenness or artificial drift convention is imposed.

Define the translated bounded tests

    f_c(v)=(r-c)/(1+(r-c)^2),
    h_c(v)=(r-c) f_c(v)=(r-c)^2/(1+(r-c)^2).              (PFM2)

Their Cb2 norms, and the Cb2 Lipschitz constants of h_c as a function of c,
are uniform over `c in R`. In particular

    |L_q^g f_c|<=Cf,      |L_q^g h_c|<=Ch                (PFM3)

with structural constants independent of c and of all phase frequencies.

## 2. A bounded test gives global velocity spread after positive age

There exist structural `A>0` and `B>0` such that, pointwise for every
allowed row, every v, and every real c,

    L_q^g h_c(v) >= A-B h_c(v).                          (PFM4)

This is a statement about the literal full generator, not about a
conditional law at an observed position.

To prove it, first take the center `c0=e.v`. The departure value h_c0(v)
is zero, so every receiving difference is nonnegative. On a fixed mark
region with `1<=|e.w|<=2` and `|w|<=3`, the receiving value is at least
one half. The uniform logarithmic gradient bound for g gives a positive
uniform lower bound for `g(v+w)/g(v)` there. The original lower coefficient
lambda therefore yields

    L_q^g h_c0(v) >= a0>0                               (PFM5)

uniformly in v. There is no cancellation or tail subtraction in this
lower bound, since all other receiving differences are nonnegative.

PFM1 and the bounded third derivative of the one-variable function
`u^2/(1+u^2)` give

    |L_q^g(h_c-h_c0)(v)|<=C |c-c0|.

Choose a fixed `delta>0` small enough that the right side is at most a0/2
when `|r-c|<=delta`. On that neighborhood the generator is at least
`A=a0/2`. On its complement, `h_c>=h_delta=delta^2/(1+delta^2)` and PFM3
bounds the generator below by `-Ch`. Set

    B=(Ch+A)/h_delta.

Then PFM4 holds both inside and outside the neighborhood.

For each FIXED c, the bounded-test forward identity makes
`R_c(t)=integral h_c dmu_t` absolutely continuous and gives

    R_c'(t)>=A-B R_c(t).

Thus, for `t>=t0`,

    R_c(t)>= exp[-B(t-t0)]R_c(t0)
                           +(A/B)(1-exp[-B(t-t0)]).       (PFM6)

In particular, on a positive-age interval `t>=t0+a`,

    integral h_c(v) mu_t^V(dv) >= kappa_a,
    kappa_a=(A/B)(1-exp[-Ba])>0,          for EVERY c.     (PFM7)

A common almost-everywhere version in t and all c follows first for
rational c and then by the uniform continuity of h_c in its center. This
permits evaluating PFM7 at an arbitrary measurable center c(t). We are
not differentiating that moving center in PFM6. The statement controls
only the unconditional velocity marginal; it supplies no raw-position
conditional covariance floor.

## 3. The exact positive Fourier-measure hypothesis

Fix a positive integer k and a real C1 phase phi(t). Suppose the k-th
spatial Fourier coefficient of the FULL velocity measure has the form

    integral_T exp(-ikx) mu_t(dx,dv)
                         = exp[-i phi(t)] alpha_t(dv),    (PFM8)

where alpha_t is a finite POSITIVE measure for almost every t. Equality
means equality of finite complex measures in v, so it holds against every
bounded Borel velocity test. In particular, for `theta=kx-phi(t)` and real F,

    integral sin(theta)F(v) dmu_t =0,
    integral cos(theta)F(v) dmu_t =integral F dalpha_t.     (PFM9)

Positivity gives `alpha_t<=mu_t^V`: the total variation of a Fourier
velocity measure is bounded by its velocity marginal. This upper domination
is not the lower comparison needed in Section 4.

For an arbitrary FIXED real center c0, use the real weak test

    psi(t,x,v)=zeta(t) sin[kx-phi(t)] f_c0(v),
    zeta in C_c^1((t0,t1)).

The `zeta' sin(theta) f_c0` term is exactly zero by PFM9. The remaining
forward identity is

    integral zeta(t) {k integral [r-phi'(t)/k] f_c0(v)
                                                     alpha_t(dv)
          + integral sin(theta) L_q^g f_c0(v) dmu_t} dt=0. (PFM10)

The transport test is legitimate without a velocity moment, since
`r f_c0=h_c0+c0 f_c0` is bounded for each fixed c0. The cutoff proof retains
both terms before cancellation. All generators in PFM10 are the actual
ones at the actual source `(t,x,v)`.

Since zeta is arbitrary, PFM10 holds pointwise for almost every t. First
intersect the full-measure sets for rational c0. Both sides are continuous
in c0: for the generator this follows from PFM1, and for the transport
moment use `r f_c0=h_c0+c0 f_c0`. Thus at each such time it is legitimate
to select

    c0=c(t):=phi'(t)/k.

We obtain the exact same-time identity

    k integral h_c(t)(v) alpha_t(dv)
        = -integral sin[kx-phi(t)] L_q^g f_c(t)(v) dmu_t, (PFM11)

and hence the coercive bound

    k integral h_c(t) dalpha_t <= Cf.                    (PFM12)

The right side in PFM11 is a complete signed physical current. It is not
replaced by a separate positive receiving loss. The positivity on the
left is exactly where PFM8 is used.

No `c'(t)` appears. One can also start with a differentiable moving f_c(t):
its extra term is a sine average of a REAL velocity test and vanishes by
PFM9. The fixed-center countable argument above is preferable because it
requires no second derivative of phi. A generic moving test would indeed
have an acceleration cost; this special phase-measure identity removes it
exactly, without an inequality or a discarded debit.

## 4. A frequency bound from a lower velocity comparison

If, in addition to PFM8,

    alpha_t >= delta_t mu_t^V,       delta_t>=0,           (PFM13)

then PFM7 and PFM12 yield, at almost every `t>=t0+a`,

    k delta_t kappa_a <= Cf.                             (PFM14)

For a fixed positive comparison delta this gives the structural frequency
ceiling `k<=Cf/(delta kappa_a)`. The phase phi may move arbitrarily quickly,
and its speed may vary arbitrarily subject to the stated differentiability.
The only age cost is the explicit positive kappa_a from PFM7.

PFM13 is a substantial extra hypothesis. General Fourier coefficients are
complex signed measures with velocity-dependent phases. They need not be
positive after one scalar phase rotation, and they need not dominate the
whole velocity marginal. Nothing here asserts either property for CWG's
segregated colors or the actual native harmonic decoder.

## 5. Exact application to every finite opposite-phase product

Let the spatial integers be strongly dissociated:

    k_j>2 sum_(i<j)k_i,     k_1>=1.

Choose arbitrary C1 real phases phi_j(t), arbitrary measurable velocity
frequencies ell_j(t), and amplitudes `0<=a_j<=1`. Put `b_j=a_j^2/2<=1/2`.
For each finite N define the positive probability density

    dmu_N,t=[eta(v)/Z_N(t)] dv dx/(2pi)
      product_(j<=N)[1+a_j cos(k_jx-phi_j(t)+ell_j(t)r)]
                     [1+a_j cos(k_jx-phi_j(t)-ell_j(t)r)], (PFM15)

where eta is the fixed full receiver `g^2/integral g^2`. Positivity is
allowed to be non-strict at a_j=1; the normalization below is strictly
positive. There is no premise that these measures solve a forward equation.
We test whether some admissible original even q_N can make them do so on
one fixed positive physical-time interval.

The exact dissociated Fourier calculation in SFM27 gives

    A_j(t,r)=1+b_j cos[2ell_j(t)r],       1/2<=A_j<=3/2,

    mu_N,t^V(dv)=[eta(v)/Z_N(t)] product_(j<=N)A_j(t,r)dv,

    integral exp(-2ik_Nx) mu_N,t(dx,dv)
                        =exp[-2i phi_N(t)] alpha_N,t(dv),

    alpha_N,t(dv)=[b_N eta(v)/(2Z_N(t))]
                                  product_(j<N)A_j(t,r)dv. (PFM16)

In particular alpha_N,t is positive and, EXACTLY,

    alpha_N,t >= [b_N/(2(1+b_N))] mu_N,t^V.               (PFM17)

Every lower-index frequency, phase, amplitude, and velocity oscillation is
retained in the same positive factor on both sides. There is no asymptotic
averaging in this comparison. Strong spatial dissociation, rather than
any assumption about the velocity frequencies, isolates the coefficient.

If mu_N,t were a forward solution in Section 1, apply PFM14 with
`k=2k_N`, `phi=2phi_N`, and the comparison in PFM17. For every positive age a,

    k_N [b_N/(1+b_N)] <= Cf/kappa_a.                     (PFM18)

Since b_N<=1/2, equivalently

    a_N^2 k_N <= 3 Cf/kappa_a.                           (PFM19)

This is uniform over ALL lower phases and their time dependence, over the
frequencies ell_j(t), and over all admissible q_N. It is independent of N.
It excludes a fixed nonzero amplitude at arbitrarily large spatial frequency
on a common positive-age interval. No constant-speed, stationarity, or
bounded-acceleration premise is needed.

If every prefix is an actual forward solution with the same fixed structural
bounds and interval, PFM19 and `k_N>=3^(N-1)` force `sum_N a_N<infinity`.
Thus the phase products are uniformly bounded above, and the original base
`eta(v) dv dx/(2pi)` uniformly dominates all their normalized probabilities
up to one finite constant. The constants may depend on the finitely many
initial amplitudes, but not on N, t, or the frequencies. Indeed
`product (1+a_j)^2` is finite; the normalization has the positive lower
bound `product_j(1-b_j)>0`, since `sum b_j<infinity` and b_j<=1/2.
Consequently no singular weak limit can be produced by this family on any
fixed time interval, even if an early factor has zeros. If the phase data
are fixed across prefixes, the bounded products also converge uniformly.

Only the last coefficient of each prefix is used here. The stated spatial
dissociation does not automatically isolate a lower-index coefficient in
a longer product; no such extra Fourier identity is assumed.

## 6. What the test does and does not exclude

The protected pure-position mode in the opposite-phase product is the
sum of its two phases. Its complete velocity Fourier measure is positive
with a fixed fraction of the velocity marginal. Kinetic transport therefore
produces a signed quadrature which the uniformly bounded full natural
collision test cannot balance at high spatial frequency.

A freely transported pair generally ceases to have opposite velocity
frequencies: both acquire the same `-k_j t` shift, so their sum retains a
velocity phase. Such a law does not satisfy PFM16 and is not contradicted
by this theorem. More general sums of phase modes can likewise have
cancellations or velocity-dependent complex Fourier phases. Those remain
separate possibilities; they must be analyzed with their true coefficient
measure rather than assigned the positivity in PFM8.

This candidate builds on SFM27 v1,
`joint_current_stationary_natural_flux_and_paired_phase_obstruction.md`,
blob `a1c899ff447bc315c504a12085d91cd1f0544b0b`. Its new content is PFM4--7,
the exact sine-test identity PFM10--12, and the time-dependent paired-product
bound PFM18--19. It makes no claim to a general Fourier decay estimate,
a spatial occupation density, a native decoder contraction, or a resolution
of the original Holder target.
