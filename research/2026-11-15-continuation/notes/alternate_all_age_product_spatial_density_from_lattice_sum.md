# All positive ages: a spatial density bound for the same singular-carrier law

Date: 2026-11-15 UTC. Author: /root/independent_route.
Abbreviation: **LSD**, version 1.
Status: elementary auxiliary candidate; independent audit requested.
This concerns RVP's exact law and does not assert a generic density
theorem for native kinetic source descendants.

The old-source restriction in OPF is needed for its lower matrix bound
and communication argument. It is not needed for a spatial upper density
bound. A full lattice sum in the independent initial velocity variable
gives such a bound at every positive age before the focal terminal time.
For finite birth mixtures this implies a weak L^2 density in physical
spacetime, despite the unchanged outgoing-coordinate singularity.

## 1. One receiver estimate

Let r be a positive probability density on R and suppose log r is
globally Lipschitz with constant L_r. This holds for the Student
receivers in RVP. For every ell>0 and y in R,

    sum_{k in Z} r(y+k ell) <= C_r(1+ell^(-1)),           (LSD1)

where one may take C_r=3 exp(L_r)/2.

Indeed put d_ell=min(1,ell/3). The intervals of radius d_ell around
y+k ell are disjoint. On each such interval, logarithmic Lipschitz
continuity gives r(y+k ell)<=exp(L_r)r(v). Integrating and summing,

    2 d_ell sum_k r(y+k ell)<=exp(L_r) integral_R r(v)dv.

This proves LSD1, including convergence of the entire sum. One could
instead assume directly a uniform lattice-sum bound; no velocity moment
is used here.

## 2. The exact positive-age spatial density

Keep RVP7's same fixed terminal T, h(t)=T-t, birth s<t<T, and entire
inherited path Y independent of V_* with density r. The exact formulas
are

    V_t=V_*+A_t,
    X_t=B_t+P K(V_*)-h(t)V_*,
    K(v)=-floor((U-h_s v)/P),       h_s=T-s.

For each integer branch the initial-velocity-to-position derivative
is -h(t). Thus, for every positive age a=t-s, the actual conditional
spatial law has density

    p_{s,Y}(t,x)=(1/h(t))
        sum_{k admissible} r((B_t+Pk-x)/h(t)).             (LSD2)

This formula does not require a<=h/2. At some x the admissible set may
be empty; the upper bound does not require nonempty or overlapping
branches. Dropping the admissibility restriction in this nonnegative
sum and applying LSD1 with ell=P/h(t) gives

    p_{s,Y}(t,x)<=C_r[h(t)^(-1)+P^(-1)].                 (LSD3)

The bound is independent of age, x, U and the entire inherited path.
It therefore survives ACTUAL path averaging. At exact age zero the
literal product source has spatial density 1/P on [0,P), which is
consistent with the same upper bound. No atom of a birth measure
affects the ordinary-time conclusions below.

In particular the earlier branch-count bound C(1/a+1/h) can be replaced
by LSD3 whenever this receiver hypothesis is available. This removes
the artificial young-age singularity from that upper bound.

## 3. Whole-range spacetime integrability

Let a finite positive birth measure of total mass M be supported in
[0,T). Observe the existing cohorts at ordinary times 0<t<T, using
their SAME RVP continuations. On every buffered subinterval the
construction and identities are exactly RVP7; consistency on those
subintervals suffices for the statement on their increasing union.

The projected time-space occupation has a density f(t,x). Its time
slice mass is at most M, and LSD3 yields

    f(t,x)<=M C_T/(T-t),
    C_T=C_r(1+T/P).                                      (LSD4)

No conclusion about the law at the focal endpoint t=T is required.

For every level z>0, the set {f>z} lies in the time layer

    T-t < min(T,M C_T/z).

Chebyshev within that layer and the time slice mass bound give

    |{(t,x):f(t,x)>z}|
       <= z^(-1) M min(T,M C_T/z)
       <= M^2 C_T z^(-2).                               (LSD5)

Hence f belongs to weak L^2((0,T) x R), with a bound depending only
on M,T,P and the receiver's logarithmic Lipschitz bound. For each
1<p<2 one also has the direct strong estimate

    integral_0^T integral_R f(t,x)^p dx dt
       <= M^p C_T^(p-1) T^(2-p)/(2-p).                  (LSD6)

It follows either from LSD4 and integral f(t,x)dx<=M, or from the
weak bound together with the finite total occupation mass. No strong
L^2 endpoint is claimed.

An endpoint ground or path weight bounded above by G merely multiplies
the right sides of the density and mass bounds by G, and therefore
replaces M by GM in LSD4--6. Positivity of a lower weight is unnecessary
for these upper estimates. Arbitrary unbounded weights are not covered.

## 4. Consequence and exact limitation

The RVP outgoing carrier x+h(t)v in B and the resulting lack of any
positive conditionally velocity-absolutely-continuous subpopulation
remain unchanged. They coexist with an ACTUAL physical-space density
at every t<T and weak L^2 physical spacetime integrability on the full
positive-time range. The positive-age bound even holds conditional on
the complete inherited path.

The derivation relies on the precise piecewise affine map of the
independent initial velocity. A generic state-dependent kinetic law
does not supply that map, and a generic product birth does not preserve
its independence after conditioning on a future noise path. LSD does
not establish the native FPI dispersion premise, a generic projected
Krylov estimate, or the original Holder theorem.

Exact dependencies read in full:

- RVP: `../../2026-11-14-continuation/notes/real_line_singular_carrier_persists_from_full_product_sources.md`,
  blob `84fecb4a1221fbe7e15d40527bbe12e2fd4581a1`.
- RFD: `../../2026-11-14-continuation/notes/the_existing_singular_carrier_can_have_exact_velocity_fiber_dispersion.md`,
  blob `01247222d44e74581368a4be0da26e4e6631f58d`.
- OPF: `spatial_old_product_fibers_force_moment_ellipticity_and_label_rigidity.md`,
  blob `c4d9f88a7c9c197923d7311e15b0b13fe8a15364`.

The lattice bound and its whole-range consequence are proved here.
No external regularity theorem is used.
