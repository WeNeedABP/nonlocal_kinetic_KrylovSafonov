# Porous forecast receivers require an unbounded natural stable clock

Date: 22 November 2026. Author: `/root/contact_envelope`.
Identifier: **POR35-contact**.
Status: **proved auxiliary clock theorem; independent audit requested**.

FGC35 excludes its explicit fine forecast grids as endpoints of a
bounded-clock full stable excursion construction. Here the receiver set
may have arbitrary complementary interval lengths. A positive potential
on each gap, with a uniform lower generator bound, yields a logarithmic
clock obstruction whenever the allowed receiver set is porous through
many scales. All failures retain their actual receivers.

The target set for a cycle must be fixed before its physical interval,
or selected measurably from the already available past. It cannot be
chosen from the new physical endpoint. Arbitrary HSC contact sets,
which depend on the newly reached physical position, are not asserted
to satisfy this premise or the porosity hypothesis. This is a geometric
restriction imposed by the natural clock, not a communication theorem.

Exact antecedents: PFS35,
`contact_one_sided_power_barriers_and_forecast_spreading.md`,
`e6e7d7e7ba2016e4ef3cd54a944e960fb71bff12`, audited at
`860360fe919f9a8d5eb7054b6f79d39f67649c6c`; and FGC35,
`communication_forecast_grid_natural_stable_clock_lower_bound.md`,
`cc170f7583048cdc4f324f43def46a08bae7d861`. The gap-potential extension
was discussed with `/root/original_communication`, who also pointed out
the convenient smooth-test limit at each fixed finite law.

## 1. One-dimensional operator and the one-sided power input

Write

    L_a f(v)=(1/2) int delta_w^2 f(v) a(w)|w|^(-1-sigma) dw,
    0<ell<=a(w)=a(-w)<=M,       0<sigma<2.                  (P1)

Choose and then fix p with

    max(0,sigma-1)<p<sigma

so close to sigma that every permitted frozen row obeys

    L_a (v_+^p)(v)>=0,       v!=0.                       (P2)

PFS35 proves this by the positive far-tail pole as p increases to sigma:
the negative core remains uniformly bounded and the positive tail has
size c/(sigma-p). At v<0 all receiving increments are nonnegative.
The restriction p>sigma-1 also makes the possible singularity of the
fractional action at the edge locally integrable. The row is frozen
as a function of w in every use of P2; no source regularity of a is
assumed.

## 2. A bounded potential for an arbitrary closed receiver set

Let E be a nonempty closed subset of R and let R>0. There is a bounded,
uniformly continuous function g=g_(E,R) with structural constants such
that

    0<=g<=C R^sigma,        g=0 on E,
    g(v)>=c min(dist(v,E),R)^sigma,                        (P3)

and, for EVERY row P1,

    L_a g>=-C                                                   (P4)

in distributions. Its ordinary smooth probability convolutions g_delta
satisfy the same pointwise bound, and converge uniformly to g. With
gamma=min(p,1), one may take the uniform modulus

    |g(v)-g(w)|<=C R^(sigma-gamma)|v-w|^gamma.              (P5)

The constants are independent of E, the number of its gaps, and their
lengths. The case E=R is g=0. An empty target admits no successful
return and can simply be treated as an immediate failure below.

### Construction on a finite gap

Fix a nonnegative function b on R, supported on [0,1], equal to s^p
near 0 and to (1-s)^p near 1, and smooth and strictly positive in
between. Arrange

    c min(s,1-s)^p<=b(s)<=C min(s,1-s)^p,
                   0<s<1.                               (P6)

It is smooth except for the stated endpoint powers. At a source near
0, compare b to s_+^p. They agree near the source; every negative
receiving difference between them lies at a fixed positive mark
distance. Its full stable integral is bounded because p<sigma.
P2 therefore gives L_a b>=-C there. Reflect this argument near 1.
On the remaining compact interior use its bounded second derivatives
and full bounded tail. Outside (0,1), b=0 and its generator is
nonnegative. This proves the uniform lower bound on the entire line,
with locally integrable endpoint singularities.

For a component I=(a,a+L) of E's complement with L<=R, put

    g_I(v)=L^sigma b((v-a)/L).                            (P7)

Stable scaling gives L_a g_I>=-C with unchanged structural constants:
the rescaled row a(Lw) has the same bounds. On that gap,

    g_I(v)>=c L^(sigma-p) dist(v,E)^p
             >=c dist(v,E)^sigma.                        (P8)

### Long gaps and half-lines

For a gap longer than R use scale R at each endpoint: the profile
agrees with `R^(sigma-p) distance^p` within distance R/16 of the
endpoint, is smooth and bounded below by a positive multiple of
R^sigma by distance R/4, and is constant on the remaining middle
portion. The two transition layers do not meet. For an unbounded
component use its single endpoint and the same constant plateau.

The preceding one-sided-power comparison applies at an endpoint.
Away from the endpoints the local second derivative is bounded by
C R^(sigma-2), and negative receiving changes occur either on that
scale or in the full tail. Both have total action at most C. Thus
again L_a g_I>=-C, and the lower bound in P3 holds on the gap.

### Gluing and the smooth-test justification

Set g=g_I on each complementary component and g=0 on E. At a source
inside one component, all the other component potentials only add
nonnegative receivers; hence they can only improve the lower generator
bound of that component. More formally, a finite sum of component
potentials has L_a bounded below by -C everywhere, because their
supports are disjoint. The endpoint singularities are locally
integrable since p+1>sigma, so this is also a distributional inequality.

Finite component sums converge boundedly to g. For a compactly supported
smooth test, L_a of the test is integrable on the full line. Dominated
convergence therefore passes the lower distributional bound to g.
This avoids any assumption of a locally finite number of gaps.

The component estimates give P5 within each gap. If two points lie in
different gaps, an E point between them gives the same bound by the
vanishing boundary values. For p>=1 use the global Lipschitz estimate
C R^(sigma-1); then necessarily sigma>1. Thus g is uniformly continuous.
Convolving with a nonnegative smooth probability kernel commutes with
each frozen translation-invariant L_a and preserves its distributional
lower bound. It follows that

    L_a g_delta>=-C pointwise,    ||g_delta-g||_infinity->0.  (P9)

Since P9 holds for every frozen row, it also holds when the actual
even row is adapted and source-dependent. No row derivative is taken.

## 3. A multiscale hole condition and one physical interval

Fix 0<kappa<1/64 and 0<r_min<=R. Assume the following explicit hole
condition: for every b in R and every r in [r_min,R], the interval
(b-r,b+r) contains an open interval of radius 2 kappa r disjoint
from E. The middle half of that hole has distance at least kappa r
from E. A subinterval of length kappa r/4 can moreover be chosen at
distance at least kappa r/2 from b, by choosing its side farther from b.

This condition is imposed only on the indicated scales. It permits
thin bands with interiors when r_min is larger than their thickness.
It is a convenient quantitative porosity hypothesis that applies at
every possible initial forecast phase, including phases outside E.

Let S_Delta be a one-dimensional symmetric stable increment whose Levy
measure is `c_* Delta |w|^(-1-sigma)dw`, with c_* between fixed positive
bounds. Put

    ell_Delta=max(r_min,A Delta^(1/sigma)),
    theta=kappa/4,
    n_Delta=max(0,1+floor(log(R/ell_Delta)/log(1/theta))).    (P10)

The structural constant A is chosen sufficiently large depending also
on kappa. Then uniformly in b,

    E g_(E,R)(b+S_Delta)>=c Delta n_Delta.                 (P11)

To prove this, use the scales r_j=R theta^j that are at least
ell_Delta. The hole condition supplies intervals K_j such that

    |K_j|>=kappa r_j/4,
    kappa r_j/2<=|u-b|<=r_j on K_j,
    dist(K_j,E)>=kappa r_j.                              (P12)

Their distance annuli are disjoint because theta=kappa/4. The gap
potential lower bound gives `g>=c r_j^sigma` on K_j. The elementary
stable one-jump estimate gives

    P(b+S_Delta in K_j)>=c Delta r_j^(-sigma).             (P13)

For clarity, choose one jump in a slightly smaller interval inside
K_j-b, no other mark larger than a small multiple of kappa r_j,
and a small compensated remainder. The first event has probability
at least c Delta r_j^(-sigma). The other large-mark exponential and
the small-mark quadratic-variation estimate are uniformly favorable
when r_j>=A Delta^(1/sigma). The even small-mark remainder has zero
compensated drift at every stable order. This proves P13 without a
density assertion for any variable-coefficient process.

Finally sum the nonnegative contributions of the disjoint K_j. Each
contributes c Delta, proving P11. In particular, up to constants
depending on kappa,

    E g(b+S_Delta)>=c Delta log_+(R/ell_Delta).             (P14)

## 4. Full finite hybrid law and its actual failures

Consider N physical intervals of length Delta, with T=N Delta.
Between them allow arbitrary velocity-only auxiliary excursions.
During physical motion the law is the exact constant symmetric stable
reference with `dX=V dt`. During each auxiliary excursion calendar time
and X are frozen; its full velocity row satisfies P1 and has ZERO
additional velocity drift. It may stop immediately.

For each cycle j, choose a closed E_j with P3--P14 and the same
R,kappa,r_min. The set is fixed, or chosen measurably using the past
BEFORE that cycle's physical interval begins. On a successful auxiliary
return after that physical interval require, in one fixed projection,

    (X+Delta V)/Delta in E_j.                            (P15)

If this condition is not met at its stop, the entire law terminates.
Any additional actual source, velocity, height or calendar exit also
terminates the entire law and retains its true receiver. Let C_N be
completion of all cycles, F_N its complement, and U_aux the sum of
actual auxiliary durations. An initial excursion is allowed; ignoring
its nonnegative duration only weakens the lower bound.

The result is

    E U_aux>=c T n_Delta P(C_N)-C R^sigma P(F_N).           (P16)

The constants depend on the two stable bounds, sigma, the reference,
and kappa, but not on N, Delta, R, r_min or the sets E_j.

### Auxiliary debit

At a completed physical endpoint, freeze its actual X and use the test
`v -> g_(E_j,R)(v+X/Delta)`. For its smooth approximations P9, stopped
Dynkin gives

    E G_start<=E G_end+C E(auxiliary duration).           (P17)

At this fixed finite N, let the smoothing parameter tend to zero.
Uniform convergence and boundedness justify all endpoint terms.
The lower generator bound is uniform. A successful return has G_end=0
by P15; a failure has G_end<=C R^sigma. There is at most one failure.
Consequently

    sum_j E G_start,j<=C E U_aux
                         +C R^sigma P(auxiliary failure). (P18)

If the expected auxiliary duration is infinite, P16 is automatic.
Otherwise the stopped Dynkin limits use bounded smooth tests and the
finite expected actual clock. In particular no zero value is assigned
to a failed exit. The smooth-test limit is at each finite law; it is
not an unproved passage of the dynamics as Delta tends to zero.

### Physical credit

Conditional on the beginning of a physical interval, its uninterrupted
reference endpoint satisfies exactly

    (X_Delta+Delta V_Delta)/Delta
       =X_0/Delta+2V_0+int_0^Delta(2-s/Delta)dJ_s.         (P19)

The last term is a symmetric stable S_Delta with the structural bounds
used above. The target set E_j was already selected, so P11 applies
conditionally, uniformly in the arbitrary initial phase.

If the actual interval terminates early, attach an independent
continuation of that same reference increment only for this conditional
calculation. Its payoff is bounded by C R^sigma. On a completed
interval the virtual and actual endpoints agree. Summing the first
physical failure probabilities costs only C R^sigma, with no factor N.
Survival to each cycle start has probability at least P(C_N), so

    sum_j E G_start,j>=c N Delta n_Delta P(C_N)
                          -C R^sigma P(physical failure). (P20)

P18 and P20 give P16. The virtual continuation does not replace any
actual receiver or alter the law.

## 5. Dimension, consequences and exact limitation

For a d-dimensional source-even stable-comparable velocity row, a
fixed one-dimensional projection has an even density between positive
structural multiples of |w|^(-1-sigma), by integrating the perpendicular
marks. Thus the same theorem applies if P15 is required in one
projection and the physical reference is d-dimensional isotropic
stable. No independence of the auxiliary projections is required.

If T is bounded below, R is bounded above, and

    R/max(r_min,A Delta^(1/sigma))->infinity,               (P21)

then n_Delta tends to infinity. A uniformly bounded expected natural
clock consequently forces P(C_N)->0. This applies to nonperiodic
porous receivers, including multiscale closed sets with arbitrarily
many complementary gaps. For thin periodic forecast bands, FGC35's
power lower bound is stronger; the content here is removal of the
common gap length and periodicity requirements.

A target chosen AFTER seeing the new physical endpoint can contain
that endpoint by design. Its apparent porosity does not authorize P11
conditionally on the previous past. Similarly, an arbitrary HSC
contact set may depend on the newly reached X in a way that cannot
be represented by a predictable forecast receiver set. Those are
substantive missing premises, not measurability conveniences.

No auxiliary continuous drift is included. A drift acting on the
possibly sharp gap potential can have a different scale, especially
when sigma<1. The theorem therefore concerns the unforced natural
stable clock and does not automatically extend to DAH35.

The next geometric question is whether a hypothetical segregating
native HSC family must supply a predictable porous receiver constraint,
or another positive capacity cost with the same physical credit. P16
does not assert this implication or a resolution of the exact target.
