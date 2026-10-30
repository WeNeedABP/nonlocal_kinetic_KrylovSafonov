# A bounded Gaussian self-source uniformly equivalent to the original prior

Date: 2026-10-30. Author: /root/label_geometry.
Status: complete auxiliary derivation; independent reconstruction requested.
The unrestricted Holder target remains unresolved.

This is a simplification of EBS/OBS/CVR for the source-trace route. Add the
original conservative population to the born population. Its positive
weight is then 2-W, bounded between one and two. The exact Gaussian source
is unchanged, but its coefficient relative to the new population is
bounded from time zero. Nonzero initial data are retained. No source trace,
phase density, common recent-cohort row or spatial communication is inferred.

## USP1. The original marked law and its unchanged paths

Use the exact EBS law on [0,infinity), or on any prescribed finite horizon:
X'=V; the predictable increment-even stable multiplier k_t(w) lies in
[lambda,Lambda]; and an immutable bit I, when present, satisfies

    I=chi(t,X_t) for dt times P-almost every observation.

The fresh independent marking of actual jumps has receiving kernel

    J_v(dv')=q h(v) gamma(v') dv',

where 0<h<=H<infinity everywhere, gamma is a fixed strictly positive
Gaussian probability density, and J is dominated by the actual jump
compensator. Let N count selected jumps and W_t=2^(-N_t). On finite
horizons N is finite almost surely because its rate is at most qH.
The marking does not change X, V or their original controls. Put

    rho_t=E delta_(X_t,V_t),
    beta_t=E[(1-W_t)delta_(X_t,V_t)],
    mu_t=rho_t+beta_t=E[(2-W_t)delta_(X_t,V_t)].       (USP1.1)

The selected jump times are tau_j and their positive birth weights are
c_j=2^(-j). At every t,

    sum_(tau_j<=t)c_j=1-W_t.

All postbirth continuations below are the ORIGINAL actual paths, with
their original retained histories. No new transition semigroup is chosen.

## USP2. Uniform equivalence and one globally bounded self-source

Let r=dt rho_t, mu=dt mu_t and let m_rho,m be their (t,x) projections.
As tagged phase measures, and at each deterministic time,

    rho_t <= mu_t <= 2 rho_t;       r <= mu <= 2r.     (USP2.1)

Consequently every phase or spatial null set, including each tagged null
set, is preserved with fixed constants independent of time and horizon.
The same inequality holds for every nonnegative path functional F if it
is weighted by 2-W_t at a specified observation time t.

Define the source-base measure

    lambda(dt,dx)=(q/2)E[W_t h(V_t)delta_(X_t)(dx)]dt. (USP2.2)

Since W_t h(V_t)>0 almost surely at every finite t and is bounded by H,

    lambda is equivalent to m_rho and to m,
    lambda <= (qH/2)m_rho <= (qH/2)m.                 (USP2.3)

Thus there is a Borel coefficient a with

    lambda=a m,        0<a<=qH/2  m-almost everywhere. (USP2.4)

More explicitly, conditional expectations relative to the original
(t,x) occupation give

    a(t,x)=(q/2) E[W h(V)|(t,x)] / E[2-W|(t,x)].      (USP2.5)

The denominator is in [1,2]. Equation (USP2.4) holds from time zero in
the occupation sense; there is no initial 1/t source coefficient. The
new population has initial measure mu_0=rho_0, not zero initial data.

## USP3. Exact product identity and common colored row

At a selected jump, the increase of 2-W is W_(t-)/2. For a smooth compact
phase-time test phi, the jump product identity can be written as

    d[(2-W_t)phi(t,Z_t)]
       =(2-W_(t-))d phi(t,Z_t)
                         +phi(t,Z_t)d(2-W_t).        (USP3.1)

The value phi in the second term is the POSTjump receiving value. Its
compensator is therefore exactly

    (q/2)E[W_t h(V_t)delta_(X_t)]dt
                                  integral gamma(v')phi(t,X_t,v')dv'.

This accounts for the factor 1/2 and produces lambda gamma. Pre/post
versions of W,V agree in dt occupation; the selected jump itself is
kept at its receiving velocity in the source integral.

The collision measure weighted by 2-W lies between lambda times
mu nu_sigma and Lambda times mu nu_sigma. Disintegrating it gives one
Borel increment-even multiplier k_mu(t,x,v,w) with the same bounds.
The resulting exact weak equation is

    (partial_t+v.grad_x-L_(k_mu)^*)mu
                            =a(t,x)m(dt,dx)gamma(v)dv,
    mu_0=rho_0.                                      (USP3.2)

Smooth-test martingale localization is justified by the stable upper
bound; the additional multiplier is bounded by two and its total birth
variation is at most one. No density or uniqueness theorem is used.

If colors are present, the base-readable label gives

    mu_i=1_(chi=i)mu,        lambda_i=1_(chi=i)lambda.

The collision-weighted measures have the same restriction property.
Hence BOTH colors obey (USP3.2) with exactly the SAME k_mu and a, and
their actual respective initial measures rho_i(0).

This does not identify k_mu with the conditional row of rho, beta, a
recent cohort, or an age-conditioned subpopulation. Those populations
can retain different conditional distributions of old histories. If a
prelimit actual row is one deterministic function of (t,x,v,w), weighting
does preserve that row before passage to a relaxed limit; no stronger
postlimit identification is claimed.

## USP4. Exact birth representation without old-cohort truncation

Disintegrate the finite weighted birth measure, retaining each original
future path and past/control, against its birth input. Its input is
lambda(dt,dx)gamma(v)dv. As in CVR, it yields a birth-continuation kernel
K_(r,x,v;t), defined on the required source-almost-every inputs, with
mass one. Conditional stopped martingale identities ensure that each
required continuation has the original actual stable characteristics.

Define the positive Volterra operator

    (T_a eta)_t
      =integral_0^t integral a(r,x)eta_r(dx,du)
                     integral gamma(v)K_(r,x,v;t)dv dr.

The original law is a conservative old population H_t=rho_t. The exact
weighted-birth identity is

    mu=H+T_a mu.                                     (USP4.1)

Indeed T_a mu is precisely the original weighted sum of all selected
birth descendants, namely beta. No recursive thinning and no n limit
are involved. Positive iterations on 0<=eta<=mu only use birth inputs
dominated by lambda gamma, so unsupported extensions of K are immaterial.

With A=qH/2, the same factorial estimate as CVR gives, on [0,T],

    ||T_a^j eta_t|| <= M(At)^j/j!

when sup_t||eta_t||<=M. Thus

    mu=sum_(j=0)^infinity T_a^j H

is the unique bounded finite-mass solution of this FIXED-kernel Volterra
equation. This is not Borel forward-equation uniqueness and does not
assert Chapman--Kolmogorov consistency of K at arbitrary intermediate
states. The CVR bounded-rate branching/spine representation applies with
initial mass one and without the old-cohort n parameter.

At a positive restart s the old conservative population is instead
E[(2-W_s)delta_(Z_t)], t>=s; post-s births have total pathwise weight
W_s-W_t. The exact nonzero initial edge at s is retained.

## USP5. Uniform total source and transfer of sharp-prior information

Taking the constant test one in the product identity, or compensating
the birth weights directly, gives

    lambda([0,T] times R^d)=E(1-W_T)<=1,
    mu_T(all)=1+lambda([0,T] times R^d)<=2.             (USP5.1)

The source mass remains bounded by one even as T increases. No global
velocity moment is used in this identity. Every nonnegative occupation
budget under rho is increased by at most a factor two under mu. The
total birth-descendant weight at any future observation is at most one,
so the existing no-count-loss future-budget estimates remain valid.

In particular suppose the original tagged prior has a Gaussian-observed
Bayes risk R(epsilon), on one fixed physical-time window. Define risk as
the infimum of the unnormalized squared classification error over Borel
estimators of the same observation. Domination (USP2.1) gives

    Risk_rho(epsilon) <= Risk_mu(epsilon)
                               <= 2 Risk_rho(epsilon).        (USP5.2)

After probability normalization, the risks are comparable within the
same factor two because the total masses are comparable. This applies
to joint physical-time/position observations and to exact-time spatial
observations with the same underlying prior convention.

Likewise, if every opposite-color partial coupling with marginals
dominated by rho_0,rho_1 has a nonnegative cost at most K, then every
partial coupling dominated by mu_0,mu_1 has cost at most 2K: divide the
coupling by two and use (USP2.1). Thus the inherited all-partial-coupling
logarithmic classifier budget is preserved with a fixed factor.

These comparisons do not replace a source-conditioned or recent-cohort
prior by the original prior. A normalized age-in-(0,delta) cohort still
has only delta C_delta<=beta<=mu; its density relative to m is at most
1/delta. The inverse-age normalization remains exactly the RSE/RAD debt.

## USP6. Consequence and remaining gate

RTE/RAD can now be applied to one actual population uniformly equivalent
to the original tagged occupation, with bounded positive self-source
from the initial time, finite total birth mass, and no n-dependent
coefficient truncation. The prior used by classifier information is
fixed up to constants independent of horizons and approximation indices.

This removes an unnecessary population-approximation interface. It does
not pay the recent-cohort transport commutator, the postbirth hyperplane
trace, a common spatial semigroup, or the tagged scalar forward defect.
The exact unrestricted estimate is not proved or refuted here.

Sources read in full: EBS, cutoff_gaussian_equivalent_born_source_system.md;
OBS, cutoff_old_birth_bounded_self_source.md; CVR,
cutoff_cohort_volterra_and_reset_germ.md, all under research/2026-10-30-window/.
Their marking and actual-birth interfaces are retained; the new step is
the positive 2-W denominator and its uniform prior/source comparisons.
