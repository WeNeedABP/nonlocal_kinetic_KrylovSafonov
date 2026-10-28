# The exact variance flux that obstructs singular-carrier localization

Date: 2026-10-28. Author: `/root/mixed_current`.
Status: auxiliary nonlinear-flux calculation, author reconstructed.
This applies the new WVP variance functional to the existing actual RSF
process. It does not add a counterexample to the stable lower-bound class.

Input read completely: `reset_source_singular_flux_obstruction_20261027a.md`,
blob `62e701983a58718ca3a50f68ba0b96979c54b995` (RSF), including its exact
one-reset spatial densities and linear flux traces. The new calculation
below concerns the NONLINEAR conditional-variance flux from
`weighted_velocity_variance_production.md`; it explains why that functional
cannot simply be restricted to PSH's singular projected carrier.

## VSF1. One actual law, including every reset population

In d=1 start at X_0=V_0=0, let X'=V, and reset V at constant rate q>0 to
independent samples of one centered nondegenerate Gaussian density gamma.
There is no original stable velocity component. This is precisely RSF's
conservative actual process. Its no-reset sublaw at time t is

    exp(-qt) delta_0(dx)delta_0(dv).

The remaining spatial law is absolutely continuous. Thus its projected
singular occupation is exactly `exp(-qt)dt delta_0(dx)`, conditionally
monokinetic at velocity zero. Resetting leaves this carrier and creates
an absolutely continuous receiving population. The carrier is not an
invariant path class, so a theorem excluding WHOLE graph-valued laws
cannot be applied to it by decomposition.

Choose the even compact smooth positive-on-B_R velocity weight w from
WVP, and take the spatial weight theta=1. Let m_j(t,x), j=0,1,2,3, denote
the ABSOLUTELY CONTINUOUS spatial densities of the weighted v^j moments
of the full law. For x!=0 define

    b=m_1/m_0,
    C_v=m_2/m_0-b^2,
    U=m_2-m_1^2/m_0,
    F=m_3-2b m_2+b^2m_1.                                (VSF1.1)

These are the zero-spatial-noise weighted posterior mean, covariance,
variance density, and variance flux. On the singular component the mean
and all centered velocity moments are zero. Hence U and F have no
singular measure part of their own.

## VSF2. Higher reset populations are continuous at the carrier

The exactly-one-reset contribution is RSF2.1 with f(v)=w(v)v^j:

    m_j^(1)(t,x)=q exp(-qt)
       integral_(sign(v)=sign(x), |v|>|x|/t)
                         w(v)v^j gamma(v)/|v| dv.        (VSF2.1)

For completeness, all populations with at least two resets have bounded
continuous moment densities near x=0 at every fixed t>0, uniformly when
t stays in a compact positive-time interval. Condition on exactly m>=2
reset times s_1<...<s_m<t. Write h=t-s_1 and let a_1,...,a_m be the positive
flight lengths after the first reset, with sum h. Conditional on the clock,

    X_t=sum_j a_j G_j,       V_t=G_m,

for independent fixed Gaussians. The variance of X_t is bounded below by
`c sum_j a_j^2>=c h^2/m`. Its density is therefore at most C sqrt(m)/h.
The absolute density of a bounded velocity test f is bounded by this
quantity times ||f||_infinity.

After fixing s_1, the remaining ordered clock simplex has volume
`h^(m-1)/(m-1)!`. Thus the density bound is integrable in s_1 for m>=2,
and summable in m after multiplication by `exp(-qt)q^m`. For each clock
with m>=2, the pair (X_t,V_t) is a nondegenerate Gaussian pair because an
earlier positive flight has a nonzero coefficient. Its bounded weighted
moment density is continuous in x. Dominated convergence proves the
assertion for the sum of all m>=2 contributions.

By the simultaneous sign symmetry of the Gaussians, the odd weighted
moment densities from these populations have value zero at x=0. Write
h_2(t)>=0 for their continuous second-moment density there.

## VSF3. The exact nonlinear traces

For j=1,2,3 set

    A_j=integral_0^infinity w(v)v^(j-1)gamma(v)dv,
    a_j(t)=q exp(-qt)A_j,
    c_0(t)=q exp(-qt)w(0)gamma(0)>0.

The one-reset formula and VSF2 give, as x approaches zero from either side,

    m_0(t,x)=c_0(t)log(1/|x|)+O_t(1),
    m_1(t,x)=sign(x)a_1(t)+o_t(1),
    m_2(t,x)=a_2(t)+h_2(t)+o_t(1),
    m_3(t,x)=sign(x)a_3(t)+o_t(1).                       (VSF3.1)

For the first formula, subtract w(0)gamma(0) inside the one-sided integral
near zero; its difference divided by |v| is integrable. The finite factor
log t and all higher-reset contributions enter O_t(1). The other formulas
follow directly by integrability of their velocity powers.

Consequently

    b(t,x)->0,
    C_v(t,x) ~ [a_2(t)+h_2(t)]/[c_0(t)log(1/|x|)],
    U(t,x)->a_2(t)+h_2(t),
    F(t,0+)=a_3(t),       F(t,0-)=-a_3(t).              (VSF3.2)

In particular the conditional covariance tends to zero on approach to the
carrier, and the variance density remains bounded there, yet the variance
flux has the strictly positive jump

    F(t,0+)-F(t,0-)
       =q exp(-qt)integral_R w(v)v^2 gamma(v)dv.         (VSF3.3)

Thus div_x F has precisely this delta_0 normal-trace term. This is a flux
of an absolutely continuous variance population; F itself has no singular
mass.

## VSF4. Match the singular variance source, without discarding it

Let s_j be the weighted moment source for the reset generator. On the
no-reset singular population it is

    (s_j)_s=q exp(-qt)
         [integral w(v)v^j gamma(v)dv-w(0)0^j]delta_0,

where 0^0 is interpreted as 1. The singular posterior center is b=0.
Therefore the variance source combination has singular component

    (s_2-2b s_1+b^2s_0)_s
       =q exp(-qt)[integral w(v)v^2gamma(v)dv]delta_0.    (VSF4.1)

It is exactly the positive trace coefficient (VSF3.3). No receiving source
has disappeared: its variance is transported into the absolutely continuous
population through the nonzero normal trace. These formulas exhibit the
specific term that would be lost by restricting WVP's moment identity to
the monokinetic singular carrier before differentiating.

The moment-determinant control is also consistent with this behavior. In
d=1 its density near the carrier is

    m_0 m_2-m_1^2 ~ c_0(t)[a_2(t)+h_2(t)]log(1/|x|),

which is locally integrable. Thus the PWI determinant bound, covariance
collapse near the carrier, and the strictly positive singular variance
source can coexist in this exact finite-reset model.

## VSF5. Consequence for the new actual-stable route

WVP adds genuine stable production and a quantitative cubic regression
remainder, but its unweighted occupation variance need not vanish when only
the singular projected component is monokinetic. VSF3–VSF4 show explicitly
why whole-graph exclusion plus a positive source does not yield a component
decomposition theorem: the complementary population can carry a singular
variance-flux trace.

This model omits the stable lower bound and does not refute the desired
stable-law conclusion. A successful localization must control this normal
trace using the original infinite-activity stable dynamics, or show that
the solution-selected carrier cannot exchange variance in this manner.
An arbitrary Borel carrier cutoff does not have that control merely from
PWI or the positive source. This remains the exact obligation; no target
resolution is claimed.
