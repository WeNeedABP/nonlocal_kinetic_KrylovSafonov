# Adaptive one-jump polynomial spatial reachability for the original full law

Date: 16 November 2026. Author: `/root/challenge_geometry`.
Abbreviation: **AJS**, version 1.
Status: written auxiliary theorem; author checked; independent audit requested.

This improves the quantitative generic support input in COR. It does not
assume a Fourier representation, regular coefficients, an initial density,
or finite physical activity. It is a statement about an **existing actual
law**; it does not construct one for an arbitrary measurable row. It does
not establish spatial density or common-output overlap.

## AJS1. Statement

Fix `d>=1`, `0<sigma<2`, `0<lambda<=Lambda`, compact bounds `R0,Ry`, and
`0<a<=b<infinity`. Consider a conservative kinetic semimartingale on
`[0,b]` with

    X_t=X_0+integral_0^t V_u du,

cadlag velocity, no continuous velocity martingale, zero drift under
symmetric truncation, and predictable physical jump compensator

    q_t(w)|w|^(-d-sigma) dw dt,
    lambda<=q_t(w)<=Lambda,     q_t(w)=q_t(-w).

The row may depend on the entire retained past. An arbitrary initial
sigma field is permitted. On `|X_0|+|V_0|<=R0`, there are structural
constants `c,C,r0>0` such that, for every deterministic `t in [a,b]`,
`|y|<=Ry` and `0<r<=r0`,

    P(|X_t-y|<r | F_0) >= c r^(d+sigma).              (AJS1)

More precisely, a favorable original-law event `E(t,y,r)` has this
probability, its path stays in a fixed spatial compact depending only
on the displayed parameters, and

    sup_(0<=u<=t)|V_u| <= C/h,
    h=c_* r^(sigma/(1+sigma)),                       (AJS2)

on that event. No selected original path is modified and no original
tail is omitted. The large velocity excursion is essential to this
proof and is not a confinement theorem in a fixed velocity cylinder.

If `g>=0` is Borel and `g_*(L)=inf_(|v|<=L)g(v)>0` for finite `L`,
then the same event proves

    E[g(V_t) 1_(|X_t-y|<r) | F_0]
        >= c r^(d+sigma) g_*(C r^(-sigma/(1+sigma))).  (AJS3)

In particular, if `g(v)>=c_g <v>^(-m)`, `m>=0`, then

    E[g(V_t) 1_(|X_t-y|<r) | F_0]
        >= c' r^(d+sigma+sigma*m/(1+sigma)).           (AJS4)

The constant in AJS4 may additionally depend on `m,c_g`.

## AJS2. Full-tail conditional maximal estimate

For any stopping time `S`, any deterministic future duration `u>0`,
and any `L>0` for which the law is available,

    P(sup_(S<=z<=S+u)|V_z-V_S|>L | F_S)
        <= min(1,C Lambda u L^(-sigma)).              (AJS5)

For completeness, split physical marks at `L/4`. The conditional
expected number of larger marks is at most `C Lambda u L^(-sigma)`.
The remaining compensated martingale has conditional quadratic
variation at most `C Lambda u L^(2-sigma)`. Doob's inequality at a
fixed fraction of `L` gives AJS5. Changing the truncation radius does
not introduce a drift: the integral of `w q_z(w)` over every bounded
symmetric annulus is zero. This argument never uses a full-tail first
moment, and works for history-dependent predictable rows.

The same proof works with a stopped horizon bounded by `u`, or by
extending the increment martingale after the desired terminal time
with a zero stopped increment. Constants do not depend on `V_S`.

## AJS3. A compact original prefix

Choose `L0>=1` so large that AJS5 at duration `b` bounds the probability
of `sup_(u<=b)|V_u-V_0|>L0` by `1/4`. Then for every `t in [a,b]`,
every `0<h<=a/2`, and `s0=t-h`, the event

    G={sup_(0<=u<=s0)|V_u-V_0|<=L0}

has conditional probability at least `3/4`. On G both the complete
prefix and its final phase lie in fixed compact sets. Write the
retained phase at `s0` as `(x0,v0)` and use relative time `u in [0,h]`.

Enlarge the compact phase bounds by one. Let `eta` be first exit from
this enlarged departure box after `s0`. If `h` is smaller than a fixed
structural constant, the event `sup_(u<=h/2)|V_(s0+u)-v0|<=1/2` keeps
the path in that box through `h/2`: the spatial displacement is at
most `h (|v0|+1/2)`. Thus AJS5 gives

    P(eta<=h/2 | F_(s0)) <= C h <= 1/4             on G. (AJS6)

No survival conditioning is applied to the future. This estimate is
only a lower bound on the mass from which a genuine marked jump can
be selected.

## AJS4. A state-adaptive marked jump inside the original kernel

For `0<u<h/2` and a departure phase `(x,v)` in the enlarged box, put

    w_*(u,x,v)=(y-x)/(h-u)-v,
    zeta=r/(16h).

For `r<=1` and `h<=1`, every mark in `B_zeta(w_*)` has norm at most
`A/h`, where `A` is structural. Therefore its original intensity
density is at least `lambda (A/h)^(-d-sigma)`. Choose a fixed small
`c0>0` such that `c0<=lambda A^(-d-sigma)` and mark the finite
subchannel

    J_u(dw)=c0 h^(d+sigma)
        1_(0<u<h/2) 1_(u<=eta)
        1_(|w-w_*(u,X_(s0+u-),V_(s0+u-))|<zeta) dw.    (AJS7)

This is dominated by the full original physical jump compensator.
It can be marked by auxiliary independent uniform random variables
on the original jumps. Its total rate before departure exit is the
constant

    qbar=c0 |B_1| 16^(-d) h^sigma r^d.               (AJS8)

Including marks close to zero is legitimate: AJS7 is a finite measure
dominated by the original infinite measure, and the singleton `w=0`
has zero Lebesgue mass. No lower cutoff is inserted. The selected
channel need not be even; it merely labels original jumps. The entire
unselected part, including the reflected marks, remains in the law.

The indicator `1_(u<=eta)` is predictable (left-continuous and
adapted), so a jump that exits the enlarged box can still be selected
using its admissible departure state. Let `tau` be its first marked
jump. Stopped compensation and AJS6 imply, for `qbar h/2<=1/4`,

    P(tau<=h/2 | F_(s0))
      =qbar E[integral_0^(h/2)
                 1_(tau>=u)1_(u<=eta) du | F_(s0)]
      >=qbar h/4                                      on G. (AJS9)

Indeed `P(tau<u | F_(s0))<=qbar h/2` and
`P(eta<u | F_(s0))<=1/4`; their union leaves probability at least
`1/2` for the integrand. Predictable endpoint conventions do not
affect this ordinary-time integral.

## AJS5. The unchanged original future reaches the spatial ball

At the selected jump, position is continuous and the actual new
velocity is

    V_(s0+tau)=(y-X_(s0+tau))/(h-tau)+e,
    |e|<zeta.

Its subsequent ballistic endpoint is therefore within `h zeta=r/16`
of y. Conditional on the full marked receiving state at this stopping
time, AJS5 bounds the probability of

    sup_(s0+tau<=z<=t)|V_z-V_(s0+tau)|>r/(4h)

by `C h^(1+sigma) r^(-sigma)`. Choose a fixed `c_*>0` sufficiently
small, and set

    h=c_* r^(sigma/(1+sigma)).                      (AJS10)

Then this failure probability is at most `1/4`. Decrease `r0` so that
all preceding structural restrictions on h and `qbar h` hold.
No independence from the selected mark is needed: AJS5 is conditional
on the complete receiving history, and includes every future tail.

On the successful future, the difference from the ballistic endpoint
is at most `h*r/(4h)=r/4`. Hence `|X_t-y|<5r/16<r`. The conditional
success probability on G is at least `3 qbar h/16`. Since

    qbar h = c0 |B_1|16^(-d)c_*^(1+sigma) r^(d+sigma),

integrating G proves AJS1. The predeparture state is in the fixed
box; the selected velocity is bounded by `C/h`; and all subsequent
velocity increments are at most `r/(4h)`. Thus the successful full
path satisfies AJS2 and remains in a fixed spatial compact. AJS3 and
AJS4 follow by retaining only this favorable event.

## AJS6. What the improvement supplies, and what it does not

COR6 was proved using two prescribed large jumps while suppressing
all other marks above a small cutoff on an entire fixed-age interval.
Its positive reachability constant was adequate for the existing
column-to-overlap argument, but its displayed small-radius dependence
was much worse than a power. AJS uses an adaptive genuine receiving
channel in a short final interval. It is a quantitative improvement
of that support input, not a replacement for COR's spatial regularity.

The older PBO theorem already proves polynomial full-phase open-box
support for arbitrary actual stable rows, with three impulses and a
larger exponent. AJS does not claim the short-flight/large-excursion
principle as new. Its distinction is the one-jump adaptive proof,
the explicit spatial exponent `d+sigma`, and its endpoint-ground cost.

Neither lower ball masses nor a power upper ball bound implies
absolute continuity or common mass for two spatial measures. In
particular AJS cannot be inserted into KMC in place of COR3/COR4:
KMC requires an overlap of the two **same-time weighted spatial
occupation measures**, not merely positive mass in every ball.
Deterministic-time singularity examples such as TFO are compatible
with AJS1. The target's classical-solution and local-exit interfaces
remain unchanged.

## Exact inherited sources consulted

- COR v1: `research/2026-11-15-continuation/notes/alternate_spatial_columns_and_actual_reachability_force_colored_overlap.md`,
  Git blob `3d17ea88e389a9af4124d16c2ca9294b9ff7e42a`; its full proof and
  support construction were read. The corresponding audit is
  `research/2026-11-15-continuation/audits/spatial_audit_spatial_columns_actual_reachability_and_colored_overlap.md`,
  blob `823abfd7646a8e077cb5c11af0da9d6ff96b3cc2`.
- KMC v1: `research/2026-11-15-continuation/notes/alternate_first_product_reset_coupling_and_kinetic_class_closure.md`,
  read in full; its first-reset coupling is not reproved or enlarged here.
- PBO: `research/2026-10-30-window/cutoff_polynomial_terminal_open_box_support.md`,
  read in full; its precise broader phase-box and existing-law scope is
  retained above.
- UTM: `research/2026-10-30-window/scalar_uniform_time_erased_minorization.md`,
  read in full. Its predictable first-receiver compensation is the
  appropriate interface for AJS7--AJS9; its time-erased minorization
  does not supply same-time spatial overlap.
- TFO v1.1: `research/2026-11-15-continuation/notes/spatial_fixed_time_refresh_minorization_obstruction.md`,
  read in full. It is a law-level deterministic-time obstruction, not
  a classical counterexample.

Next action: test whether the quantitative power and a **native-paid**
spatial regularity estimate can give common-output overlap. A generic
ball nonconcentration or an arbitrary initial-product premise alone
is insufficient.
