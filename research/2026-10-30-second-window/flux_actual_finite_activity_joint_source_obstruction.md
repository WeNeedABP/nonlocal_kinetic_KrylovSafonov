# Actual finite-activity obstruction to a joint-blur source estimate

Date: 2026-10-30. Author: /root/fractional_flux.
Status: complete counterdiagnostic; independent reconstruction requested.
This is NOT a counterexample to the target: its row has no stable LOWER
bound. It is a genuine kinetic martingale/source system with a stable
upper bound, compact even increments, all moments, constant hyperplane
normal, and EXACT zero recent mass on the retained source carrier.

It shows why HSC/TSE cannot be transferred to a natural joint position/
velocity observation using only their geometry, short-time upper bounds,
or actual marking. The missing lower-noise or ancient-field input must
do substantive work.

## AJO1. One actual constant-rate compound-Poisson kinetic law

Work in d=1 on a finite physical horizon. Choose a smooth even compactly
supported increment probability Gamma, positive on (-3,3). Let

    V_t=sum_(j<=N_t) W_j,        X_t=int_0^t V_s ds,

where N has constant rate q>0, the W_j have density Gamma, and
X_0=V_0=0. This is a genuine cadlag velocity martingale with X'=V.
Its increment kernel is q Gamma(w)dw, which is even and satisfies

    q Gamma(w)dw<=Lambda |w|^(-1-sigma)dw

after decreasing q if necessary. It does NOT satisfy a positive stable
lower bound near zero or outside the compact support. All finite-time
velocity and position moments are finite.

Mark every jump, put Wt=2^(-N_t), and form the usual actual population

    mu_t=E[(2-Wt)delta_(X_t,V_t)].

Thus rho<=mu<=2rho, and its exact positive birth source is
(q/2)E[Wt Gamma(v-V_t)delta_(X_t)(dx)]dt dv. Its base coefficient is
bounded above by q/2. We keep this WHOLE population and source.

Choose a smooth function 0<=eta<=1 supported in (1,2), nonzero
on a smaller open interval, and retain only first-jump births with the
additional acceptance eta(w). The resulting FIXED actual source is

    S0(dt,dx,dv)=(q/2)exp(-qt)dt delta_0(dx)
                                            Gamma(v)eta(v)dv. (AJO1)

A compact physical-time window may be imposed once and for all; all
arguments below take place on a smaller interior strip [t1,t2], with
t1>0 and with every sufficiently small age admitted.

Let E be that source strip times {x=0}. The no-jump population there is

    exp(-qt)dt delta_0(dx)delta_0(dv).                         (AJO2)

Every population with at least one jump has an absolutely continuous
spatial marginal: conditional on its jump times and all other marks,
a mark with a nonzero time coefficient has a continuous density.
Therefore the exact old conditional velocity on E is delta_0.
The hyperplane normal and offset are CONSTANT, n=1,b=0.
The receiving source is uniformly transverse, v in (1,2), and has a
positive full-rank affine velocity moment matrix.

## AJO2. The true recent cohort has zero carrier mass

Let nu_h be the normalized actual recent-age cohort from (AJO1), using
the original future compound-Poisson continuation. It has fixed finite
mass on the retained source window and obeys h nu_h<=mu.

For each positive age, the retained birth velocity has a continuous
density and a nonzero coefficient in the position displacement. It is
independent of the future compound-Poisson increments. Thus its position
law has a density and

    N_h(E)=0                                                    (AJO3)

exactly. This is stronger than TSE's O(h) escape estimate.

The paths with NO further jump after their selected birth give the
following positive part of the true cohort, at an interior current t:

    nu_h^(0)(t,dx,dv)
      =(q/(2h))exp(-qt) Gamma(v)eta(v)
                       1_(0<x<hv) dx dv/v.                    (AJO4)

Indeed a birth of age a contributes exp[-q(t-a)] from the absence of
earlier jumps and exp(-qa) from the absence of later jumps; their product
is exp(-qt). Integrating da with x=av gives (AJO4).
All remaining cohort paths are positive and may be discarded for
the lower estimates below.

At the exact base E, ANY strictly positive velocity observation gives
recent density zero and hence positive birth tests equal to zero.
Thus the raw-base HSC/TSE conclusion is particularly strong here.

## AJO3. A uniform upper bound for the emitted old phase density

At current t, conditional on N_t=n>=1, the unordered jump ages are
independent uniform variables a_j in (0,t), the marks have density
Gamma, and

    X_t=sum a_j w_j,       V_t=sum w_j.

For fixed nonzero v, at least one mark has |w_j|>=|v|/n.
Partition by such an index, and integrate its age first. Its spatial
density is at most n/(t|v|). Summing over at most n indices and
integrating the remaining marks at total velocity v gives

    f_(n,t)(x,v)<=n^2 ||Gamma||_infinity/(t|v|).                (AJO5)

This is an upper bound for a genuine joint density. The remaining mark
convolution density is at most ||Gamma||_infinity. Conditioning on the
jump count and using the weight 2-Wt<=2 therefore bounds the emitted
old density by

    f_t(x,v)<=C/|v|,          t in [t1,t2], v!=0.              (AJO6)

The emitted velocity marginal itself has a bounded density, uniformly
on this time strip, because every Gamma^(star n) has density at most
||Gamma||_infinity and the Poisson probabilities sum to one.
These two bounds control its mild possible singularity near v=0.

## AJO4. Independent position and velocity observations

Let phi_ell be a centered Gaussian position density of radius ell.
Observe velocity with a probability kernel Q_R that is an approximate
identity as its indicated parameters tend to zero. On the fixed
transverse velocity interval used below, assume

    sup_(|z|>=c0) Q_R(z)<=C b_R.                               (AJO7)

For IMO, b_R=R^3. For the GHO kernel,
b_R=eta_h R^3+exp(-c/R^2), with constants adjusted to the fixed c0.

Write m_(h),n_(h),S_(h) for the old, recent and fixed source measures
after this SAME product observation. Let I be a compact subinterval
inside the region where Gamma eta is positive. For y in I, the
no-jump old term is at most C b_R/ell.

For the emitted old term, split latent |v|>=c0 and |v|<c0.
On the first region (AJO6) bounds the phase density uniformly, so its
convolution is bounded. On ell<=|v|<c0, use (AJO6) and (AJO7), giving
C b_R log(1/ell). On |v|<ell, use the bounded emitted velocity marginal
and ||phi_ell||_infinity<=C/ell, giving C b_R. Thus

    m_(h)(t,x,y)
       <=C[1+b_R/ell+b_R log(1/ell)]              (y in I).    (AJO8)

Choose ell= h R and R=h^(1/sigma), 0<sigma<2, for IMO. Then
b_R/ell=R^2/h=h^(2/sigma-1)->0. The right side of (AJO8) is uniformly
bounded. The same holds for GHO's
eta_h=h^A, R=h^alpha log(e/h)^b with alpha>1/2 and A>=1:
eta_h R^3/ell=eta_h R^2/h tends to zero, as does the Gaussian tail term.

On a region x in [c1 ell,c2 ell], with fixed 0<c1<c2, and y in a
slightly smaller interval I, (AJO4) gives

    n_(h)(t,x,y)>=c/h,                             h small.   (AJO9)

To verify it, use latent velocities in a fixed compact interval on
which Gamma eta is bounded below, and latent positions in (0,hv).
Because ell/h=R->0, the position observation places a fixed positive
fraction of its mass inside this interval uniformly at the indicated
observed x. The velocity observation places a fixed positive mass in
the admitted latent velocity interval, uniformly at the indicated y.
The factors 1/v and exp(-qt) are uniformly bounded below.

The observed source assigns a FIXED positive mass to this same region:
its position observation is phi_ell, its velocity density is
Q_R*(Gamma eta), and the latter is bounded below on I. Combining
(AJO8)--(AJO9), the observed ratio r_h=n_(h)/m_(h) obeys

    r_h>=c/h

on a set having observed-source mass at least c>0.

Consequently, for every fixed a>0 and every fixed truncated logarithmic
threshold A0,

    int S_(h) r_h^a >=c_a h^(-a),
    int S_(h) log_+ r_h >=c log(1/h)-C,
    int S_(h) Phi_(A0)'(r_h)>=c log(1/h)-C.                    (AJO10)

Their division by age is respectively of power-divergent or
superlogarithmic integrated size. This occurs despite the exact
zero raw-base recent mass (AJO3), the fixed transverse receiver,
and a constant continuous hyperplane normal.

## AJO5. The correlated KOU observation has the same obstruction

The KOU correlation does not repair this example. In d=1 its kernel
at scale R has position radius ell=R^(1+sigma), and KOU6 gives

    P_R(x,y)<=C/(ell R)
        [1+x^2/ell^2+y^2/R^2]^(-(2+tau)/2),        tau>max(4,sigma).

Its velocity marginal is bounded by
C R^(-1)[1+y^2/R^2]^(-(1+tau)/2).
For observed y in the fixed transverse interval, the old atom is
therefore at most C R^(tau+1)/ell=C R^(tau-sigma), which tends to zero.

For the emitted old measure, the region |v|>=c0 is again bounded by
(AJO6) and convolution with a probability. On |v|<c0 use its phase
bound C/|v| together with the off-velocity marginal bound C R^tau,
except on |v|<ell/R=R^sigma. On that last region use the bounded
velocity marginal and the off-velocity kernel supremum
C R^(tau+1)/ell. This gives, uniformly near the observed-source region,

    emitted old convolution<=C+C R^tau[1+log(1/R)].

Thus the entire old observed density is bounded uniformly.

The KOU density is bounded below on every fixed compact set in its
scaled coordinates. Since ell/h is a fixed multiple of R at
R^sigma=sigma h, (AJO4) convolved with its fixed positive core again
gives n_(h)>=c/h for x in a positive fixed multiple of ell and y in I.
Convolving the source over receiving velocities within O(R) of y gives
an observed-source density at least c/ell there, hence a fixed positive
source mass. Therefore (AJO10) holds for KOU as well.

## AJO6. Exact conclusion and limitation

This is a single actual constant-row kinetic process, a single actual
marked 2-W population, one fixed retained first-jump source, and its
true recent continuations. There is no arbitrary substitution of
cohorts or denominators. It satisfies the stable upper bound,
increment evenness, martingale velocity, all global moments, fixed
normal continuity, transverse bounded receiving velocities, and exact
carrier escape. The joint-source failure holds for the observation
families proposed in GHO and KOU.

The process lacks the UNIFORM STABLE LOWER BOUND. Therefore it does
not refute the desired kinetic theorem or a joint-source estimate that
uses that lower bound through an additional argument. It refutes the
inference of such a joint estimate from HSC/TSE geometry, qualitative
posterior convergence, velocity maximal upper bounds and actual marking
alone. Adding full lower noise destroys this example's waiting atom;
proving the corresponding general destruction/communication is precisely
a substantive part of the remaining target, not an available lemma.
