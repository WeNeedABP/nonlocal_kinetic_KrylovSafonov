# Randomized crossing levels give genuine same-time source domination

Date: 2026-11-19 UTC. Author: /root/receiving.
Identifier: **RCL32**, version 1.
Status: written conditional receipt lemma and cost calculation; audit requested.
Dimension one. No fixed-level trace transfer, positive subcurrent lift,
or target contradiction is claimed.

## 1. Why this is a specific new use of crossing geometry

The following complete archived sources were read before this calculation:

- PFR, ../../2026-10-28-window/pair_crossing_fractional_position_rank_regularity.md,
  blob 6c6efaf9a8b7022cec2d03bcff9355f9c39283e7.
- PRC, ../../2026-11-01-window/carrier_packing_positive_rank_collision_measure.md,
  blob 8b8ea6ec5a7cbdeab56b3f9c06f34dad8506afb2, including its exact
  actual-meeting representation PRC7.
- KRC, ../../2026-11-02-evening/entropy_fixed_stop_colored_cdf_chart.md,
  blob adaf278289aef39f6246b198691d3dfbe3ca9c47.
- ASH, ../../2026-10-29-window/trace_all_orders_singular_line_hitting.md,
  blob 4c695d135f9940f65d825d140fac0874a66daa90.
- Current APPROACHES A07.

These sources prohibit identifying a fixed crossing/rank-motion trace
with ordinary time occupation. ASH even constructs an actual singular
line-hit component with every order and strict contrast fixed.

The new ingredient here is an INDEPENDENTLY RANDOMIZED relative-position
level, chosen before the crossing experiment. Its law is proved directly
to be absolutely dominated by the original joint time occupation.
Both paths are sampled at the SAME physical time. The price of making
their positions close is retained explicitly and is not favorable enough,
by itself, for the native small-exponent contradiction.

## 2. Exact same-law hypotheses

Let (X_i,V_i), i=0,1, be two actual kinetic paths on one filtered space,
with X_i absolutely continuous and X_i'=V_i. Each marginal keeps its
full original increment-even stable row. The independent product of two
actual laws is one permitted joint law; a coadapted coupling is permitted
only if both original marginal martingale problems are actually preserved.

Let S be a bounded stopping time and zeta>=S another bounded stopping
time. On S<=t<zeta assume

    R_t=X_1(t)-X_0(t),
    W_t=V_1(t)-V_0(t),
    0<gamma<=W_t<=Gamma<infinity,
    |V_i(t)|<=M.                                      (RCL1)

Thus R is strictly increasing and absolutely continuous until zeta.
Any original domain exit and the true velocity-cone exit may be included
in zeta. The actual exit value is retained in the source budget below.
Fix 0<e<1 and suppose R_S<=-e.

Let A be independent of the entire original path experiment, with a
probability density omega supported in [-e,e]. Include A in the initial
sigma field at S. Put

    tau_a=inf{t>=S:R_t>=a},
    E_a={tau_a<zeta}.                                 (RCL2)

The retained packet has mass q=P(E_A). If the original stopped pair
completes the sweep from -e to +e before zeta with probability p_sweep,
then q>=p_sweep. No positive p_sweep is assumed without a separate
construction.

Let h_i(t,x,v)>=0 be original receiver fields. Assume their actual
stopped height and full-curvature budgets have already been proved:

    E[h_i(tau_A wedge zeta,X_i,V_i)]<=B_i,
    E int_S^zeta A_(h_i)(t,X_i,V_i)dt<=C_i,
    A_h=int_R |delta_w^2 h| |w|^(-1-sigma)dw.           (RCL3)

The first evaluation uses the true stopped state. One can replace its
left side by any stronger all-stopping-times source estimate. In an
independent product filtration, a marginal supermartingale/source
estimate remains applicable at tau_A wedge zeta. A joint coupling must
supply the corresponding coadapted statement; it is not automatic from
a statement only about deterministic marginal times.

## 3. The exact occupation identity

For every nonnegative jointly measurable G(t) adapted to the ORIGINAL
pair filtration before adjoining A, with versions fixed on those paths,

    E[1_(E_A)G(tau_A)]
      =E int_S^zeta 1_(|R_t|<e)
                            omega(R_t)W_t G(t)dt.     (RCL4)

Endpoint conventions have no effect for a density omega.

Proof: for almost every fixed path, R restricted to [S,zeta) is a
strictly increasing absolutely continuous map whose derivative is
bounded below by gamma. Its inverse is Lipschitz. The ordinary
one-dimensional change of variables a=R_t therefore gives

    int_-e^e omega(a)1_(E_a)G(tau_a)da
        =int_S^zeta 1_(|R_t|<e)omega(R_t)W_tG(t)dt.

Tonelli and independence of A prove (RCL4).

In particular the randomized receipt measure is absolutely dominated
by the ORIGINAL joint occupation measure dt dP, with density at most

    Gamma ||omega||_infinity.                         (RCL5)

This proves the desired trace domination; it does not assume it.
It retains the physical clock. Projecting away the clock, asserting
a deterministic-level derivative, or selecting A after seeing the
whole path would be different statements.

The path formula also shows why a measurable occupation identity can
be used here: the randomized receipt gives zero mass to every actual
time-occupation null set. This fact is unavailable for a single fixed
level, including level zero.

## 4. Common receiving velocity, still the original receiver profiles

Choose one probability density rho on a bounded velocity interval
[-L,L], and use the SAME independent U with density rho for both fields.
At each retained packet define the original-field receivers

    (tau_A,X_0(tau_A),U),       (tau_A,X_1(tau_A),U).     (RCL6)

They have exactly the same physical time and velocity, while

    |X_1(tau_A)-X_0(tau_A)|=|A|<=e.                   (RCL7)

These are receiver values of the original fields at original source
times. They are not asserted to be two simultaneous actual jumps of
an independently run pair. Their marginal receiver measures are
dominated by the corresponding original outgoing compensator when
the original lower row is included, with the explicit factor below.

At a source velocity |v|<=M, global nonnegativity of h gives

    h(t,x,v+w)<=|delta_w^2 h(t,x,v)|+2h(t,x,v).

Consequently

    int rho(u)h(t,x,u)du
       <=2h(t,x,v)+K_(rho,M,L) A_h(t,x,v),
    K_(rho,M,L)=||rho||_infinity(M+L)^(1+sigma).        (RCL8)

Every small and large mark is included in A_h. No bounded-jump
operator has replaced the original one. Applying (RCL4), (RCL3),
and nonnegativity at failed packets yields

    E[1_(E_A)int rho(u)h_i(tau_A,X_i(tau_A),u)du]
       <=2B_i+K_(rho,M,L) Gamma||omega||_infinity C_i.  (RCL9)

A sharper and preferable form retains the localized actual curvature:

    right side =
      2B_i+K_(rho,M,L) E int_S^zeta 1_(|R_t|<e)
                    omega(R_t)W_t A_(h_i)(t,X_i,V_i)dt.
                                                               (RCL10)

At the measure level, for the i-th original row at least lambda,
the receiver density relative to its outgoing measure
k_i(t,Z_i,u-V_i)|u-V_i|^(-1-sigma)du dt dP
is at most

    Gamma||omega||_infinity
             ||rho||_infinity(M+L)^(1+sigma)/lambda.  (RCL11)

Thus this is a lawful source/receiver domination with an explicit
cost. The coupling of the two receiver measures through a common U
does not change the original field or its marginal compensator.

## 5. The exact native first-order criterion

Suppose, additionally, that h_0,h_1 are the original complementary
native deficits and the same-time sharp comparison at (RCL6) gives

    1<=|A|^(alpha/(1+sigma))
                          +alpha(h_0+h_1)+classical_error.       (RCL12)

For the usual nonnegative barriers their contributions have favorable
sign in this upper bound. This comparison is an additional native input,
not a consequence of the coarea formula.

Let alpha go to zero only after the declared fixed classical limits,
with e and omega fixed. To use the next criterion for a changing native
family, the displayed B_i,C_i must be uniform upper bounds and q a uniform
positive lower bound for its retained masses. If omega is uniform on [-e,e],
(RCL9) gives the sufficient contradiction condition

    [q/(1+sigma)] log(1/e)
       >2(B_0+B_1)
           +[K_(rho,M,L)Gamma/(2e)](C_0+C_1).           (RCL13)

It is deliberately conservative, using |A|<=e. Exact averaging keeps
the retained logarithmic moment
(1/(1+sigma))E[1_(E_A)log(1/|A|)]
in place of the left side.

The generic budgets alone do not make (RCL13) true. The curvature
payment grows like e^(-1), whereas geometric gain grows logarithmically.
A genuine improvement must use the localized current in (RCL10),
a stronger native source relation, or another paid construction.

## 6. Optimizing the level density cannot erase its cost

For any retained subdensity f(a)=omega(a)P(E_a), write its mass as q
and assume ||omega||_infinity<=L_omega. On [-1,1],

    int f(a)log(1/|a|)da
       <=q[1+log(2L_omega/q)].                        (RCL14)

Proof: layer cake gives
int_0^infinity int_(|a|<exp(-s))f(a)da ds.
The inner mass is at most min(q,2L_omega exp(-s)).
Since q<=2L_omega, integrating the latter minimum proves (RCL14).
The extremal shape is a saturated centered interval.

Therefore arbitrary deterministic concentration of the randomized
level yields at most logarithmic gain in its occupation-domination
constant, whereas (RCL9) pays that constant linearly. This is a
limitation of this generic source certificate, not a lower bound
on the actual native localized curvature.

## 7. Literal common-jump realization also retains a small mass

If a separately justified coadapted coupling uses a simultaneous
common-receiver jump channel with total intensity at most kappa
while |R|<e and gamma<=R'<=Gamma, its first such record has mass at most

    kappa E int_S^zeta 1_(|R_t|<e)dt
                         <=2kappa e/gamma.            (RCL15)

This follows directly from the original marked compensator and
the monotone sweep duration. It does not require independence of
the survival event from the channel. For source velocities separated
by at least gamma, any common landing channel has total rate at most

    Lambda int min(|u-V_0|^(-1-sigma),|u-V_1|^(-1-sigma))du
       =[Lambda 2^(sigma+1)/sigma]|V_1-V_0|^(-sigma)
       <=[Lambda 2^(sigma+1)/sigma]gamma^(-sigma).      (RCL16)

The equality follows by scaling and splitting at the midpoint of the
two velocities. Consequently its receipt mass is at most
C_sigma Lambda e gamma^(-1-sigma). A fixed transverse gap therefore
does not produce an order-one receipt probability as e decreases.
Taking gamma of order e^(1/(1+sigma)) changes this rate comparison,
but then a sweep with that much smaller relative velocity and its
original source budget must actually be constructed; no such sweep
is supplied by (RCL16).

Thus one may use the dominated receiver measure (RCL6), or construct
a literal shared original jump channel with its real mass. One may
not combine the normalized coarea packet mass with a free literal
jump receipt. This keeps the same distinction as PRD31's carrier
warning, now at a common physical time.

## 8. Next actual obligation

To exploit RCL32 beyond a corrected receiver packet, construct an
original coadapted monotone sweep with retained native heights and
prove that the LOCALIZED full-curvature term in (RCL10) is smaller
than its generic bound by Gamma||omega||_infinity C_i, sufficiently
to meet the native logarithmic criterion.

A fixed-level crossing trace, a spatial marginal after time is
erased, or a graph equality only dt dP-almost everywhere supplies
none of that improvement. RCL32 isolates a truly dominated
same-time packet and its exact remaining cost.
