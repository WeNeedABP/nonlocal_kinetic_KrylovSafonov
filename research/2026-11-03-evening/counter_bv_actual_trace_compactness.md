# Uniform BV traces under the actual supercritical occupation bound

Date: 2026-11-04. Author: /root/counterexample.
Status: complete auxiliary candidate; independent audit requested.
Abbreviation: BTR. This repairs a representative/compactness interface
under an explicit uniform BV hypothesis. It proves no such BV bound.

## BTR1. Exact inherited concentration input and scope

Work in one spatial dimension, so time-space has Euclidean dimension
two. Fix a positive-time strip [tau,T], tau>0. The actual stable
kinetic laws of PTC/SPC satisfy, for some structural 0<kappa<1,

    mu_n(B(z,r)) <= A_tau r^(1+kappa),       0<r<=1,       (BTR1)
    mu_n(dt,dx)=1_[tau,T](t)dt Law(X_t^n)(dx).

The same bound holds for each tagged submeasure
mu_(n,i)=dt Law(I_n=i,X_t^n in dx), by domination. All constants are
uniform when the stable parameters and tau,T are fixed. The exact
source, read in full, is

    ../2026-10-28-continuation/source_spacetime_and_crossing_capacity.md
    Git blob 1cff9d0396746aaf247d60ac28aa324ca99ccecb,

SPC1.1--1.2. Its input is the separately audited PTC source
source_power_terminal_projection_concentration.md,
b2e48bd3e2adf15c23fc469d1f9b6860b004ccca. In dimension d>1 SPC
only gives exponent 1+kappa for the full time-space measure, not
d+kappa. The BV trace argument below therefore concerns d=1;
no higher-dimensional BV embedding is inferred.

Let Q_0 compactly inside Q_1 be bounded open time-space rectangles
in (tau,T) x R. Suppose 0<=u_n<=1 are smooth on Q_1 and

    sup_n integral_(Q_1) |D_(t,x)u_n| < infinity.         (BTR2)

Suppose the tagged actual path/control laws converge in the original
MRP/OLU topology to a conservative actual law retaining the stable
bounds and both positive initial tag masses. If

    sum_i integral_(Q_1) |u_n(t,x)-i| dmu_(n,i) ->0,      (BTR3)

then the hypotheses are contradictory.

More precisely, before using full support, (BTR1)--(BTR3) force a
subsequential Lebesgue-L1 limit u in BV_loc(Q_1), and force its
JOINT spacetime precise representative to satisfy

    I=u^pr(t,X_t)     dt x P-a.e. on Q_0.                 (BTR4)

For this limit u, PBT's representative argument, with the elementary
range variant in BTR6, contradicts full tagged support.

The smoothness assumption can be replaced by individually continuous
W^(1,1)_loc proxies with the same uniform local BV bound. One may
mollify each such proxy sufficiently finely on a slightly larger
compact rectangle: individual uniform convergence pays its actual
fidelity error, while the variation does not increase, apart from
the fixed localization cost. There is no uniform derivative
assumption hidden in this smoothing.

## BTR2. An elementary integrated local potential estimate

Let eta>=0 be a smooth mollifier supported in the unit disk of R^2,
with integral one, and eta_r(z)=r^(-2)eta(z/r). For a compactly
supported smooth g, the fundamental theorem of calculus gives

    |g(z)-g*eta_r(z)|
       <= integral eta_r(h)|h| integral_0^1
                              |Dg(z-theta h)|dtheta dh
       <= C_eta integral_(|y-z|<r) |Dg(y)|/|z-y| dy.     (BTR5)

For the second inequality set y=z-theta h. The resulting kernel at
k=z-y is bounded by

    C r^(-2)|k| integral_(|k|/r)^1 theta^(-3)dtheta
                       <= C/|k|,       0<|k|<r.

For any measure mu satisfying (BTR1), the layer-cake formula yields

    integral_(|z-y|<r) |z-y|^(-1) dmu(z)
       <= r^(-1)mu(B(y,r))
                    + integral_0^r rho^(-2)mu(B(y,rho))drho
       <= A_tau (1+1/kappa) r^kappa.                    (BTR6)

The growth bound excludes atoms, so the singular kernel at z=y
causes no additional term. Integrating (BTR5) and using Tonelli gives

    integral |g-g*eta_r|dmu
       <= C_eta A_tau (1+1/kappa) r^kappa |Dg|(R^2).     (BTR7)

This is uniform in the actual law. No occupation density is used.

There is also the direct smoothing estimate

    integral |g*eta_r|dmu
       <= C_eta A_tau r^(kappa-1)||g||_(L1(R^2)),        (BTR8)

since the inner integral of eta_r(z-y) against mu is bounded by
C r^(-2)mu(B(y,r)). Thus, with
V(g)=|Dg|(R^2)+||g||_1 and 0<r<=1,

    integral |g|dmu
       <= C A_tau [r^kappa |Dg|+r^(kappa-1)||g||_1].

Choosing r=||g||_1/V(g), with the zero-function case separate, gives

    integral |g|dmu
       <= C_(eta,kappa) A_tau
                       V(g)^(1-kappa)||g||_1^kappa.     (BTR9)

The gain comes from the strict positive excess kappa in the
occupation dimension. It is not the critical codimension-one
trace inequality.

## BTR3. BV representatives and extension of the estimate

A bounded BV function on R^2 has a joint approximate limit outside
a Borel set S_g which is sigma-finite H^1. In particular its jump set
is countably H^1-rectifiable and H^1(S_g minus J_g)=0.
The growth bound (BTR1) makes mu(S_g)=0. To see the nullity directly,
cover any finite-H^1 piece by disks of radii at most delta with
bounded total radii; then its mu-mass is at most
C A_tau delta^kappa times that total. Send delta to zero and exhaust.

Consequently the usual mollifications g_epsilon converge to the
joint precise representative g^pr at mu-a.e. point. If g is bounded,
they are uniformly bounded. Apply (BTR7) to g_epsilon, whose total
variation is at most |Dg|, and then send epsilon to zero. Dominated
convergence on the fixed compact region, and convergence of
g_epsilon*eta_r to g*eta_r, give

    integral |g^pr-g*eta_r|dmu <= C A_tau r^kappa |Dg|.   (BTR10)

The integrals can be restricted to any fixed compact set; outside
the support of g and its r-neighborhood both functions vanish.
The same passage gives (BTR9) for g^pr.

The only BV fine-property input here is the stated approximate-
continuity exceptional-set theorem. Its precise form was checked
in Section 2, item (m), of Davide Donati, *A new space of generalised
vector-valued functions of bounded variation*, NoDEA 32, 59 (2025),
https://doi.org/10.1007/s00030-025-01063-5 .
The spatial-section theorem used later is Proposition 2.1(a) there.
No chain rule along a kinetic trajectory is being invoked.

## BTR4. Local cutoff, compactness, and weakly varying occupations

Choose a smooth cutoff zeta with 0<=zeta<=1, compact support in Q_1,
and zeta=1 on a neighborhood of Q_0. Extend

    g_n=zeta u_n

by zero to R^2. These functions have one common compact support,
0<=g_n<=1, and

    |Dg_n|(R^2) <= integral_(Q_1)|Du_n|+||Dzeta||_1.      (BTR11)

The localization cost is fixed. No trajectory is killed or stopped,
and no spatial escape probability is used. We only test the original
occupation against functions supported in this rectangle.

Bounded variation and common compact support imply Lebesgue-L1
precompactness: the translation estimate

    ||g_n(.+h)-g_n||_1 <= |h| |Dg_n|

makes their mollification error uniformly small, while at each fixed
mollification radius the common-support smooth family is precompact.
A subsequence therefore converges strongly in L1 to a bounded BV
function g, with its variation bounded by the liminf. On Q_0 set u=g.

The tagged occupations converge weakly on compact sets. This follows
directly from the MRP/OLU path convergence: X_n converges uniformly on
compact time intervals in a Skorokhod realization, the discrete tags
converge, and compact continuous time-space tests are bounded.
Their weak limits mu_i satisfy the same ball-growth bound (BTR1),
by continuous approximations of ball indicators.

For fixed r>0, the L1 convergence gives

    g_n*eta_r -> g*eta_r uniformly,                       (BTR12)

since the sup norm of the difference is at most
||eta_r||_infinity ||g_n-g||_1. All derivative orders would converge
as well, although that is not needed.

There is a useful full trace-convergence statement. If F is bounded
and Lipschitz and phi is continuous compactly supported in Q_0, then

    integral phi F(g_n^pr)dmu_(n,i)
                -> integral phi F(g^pr)dmu_i.            (BTR13)

Indeed (BTR9), applied to g_n-g under each varying mu_(n,i), pays the
replacement g_n^pr by g^pr uniformly. For the fixed g, (BTR10)
replaces g^pr by g*eta_r at cost C r^kappa, uniformly in n and for
the limit measure. At fixed r the integrand is continuous, so weak
convergence applies. Then send r to zero. This separates every
function limit from every measure limit; no weak-times-weak product
is used.

## BTR5. Transfer of actual tag fidelity

Take F_i(a)=|a-i| on [0,1], extended boundedly and Lipschitzly outside
that interval, and nonnegative phi compactly supported in Q_0.
Because zeta=1 there, (BTR3) and (BTR13) imply

    integral phi |u^pr-i| dmu_i=0,       i=0,1.

Exhaustion by such phi proves (BTR4). The representative is fixed by
joint Lebesgue approximate limits; it has not been redefined on an
actual-occupation carrier.

This is the promised repair of the representative issue. Ordinary
L1 convergence alone would not suffice. The uniform BV bound and
the uniform supercritical occupation estimate are both used
quantitatively in (BTR9)--(BTR13).

## BTR6. A nonbinary BV field cannot be an immutable actual tag

The BV limit u in BTR5 need not be binary Lebesgue-a.e. That does not
prevent the contradiction. Here is an elementary extension of PBT's
representative lemma which avoids that unnecessary assumption.

For rational a<b and a rational spatial interval C, consider

    T_(a,b,C)={t: u(t,x) in [a,b] for Lebesgue-a.e. x in C}.

Outside one time-null set, t is a density point of every such set to
which it belongs. The cylinder argument of PBT3 then shows: for EVERY
x in C, whenever the joint approximate limit u^pr(t,x) exists, that
limit belongs to [a,b]. This follows by bounding the space-time
fraction where u lies outside any slightly enlarged interval
[a-epsilon,b+epsilon], then letting epsilon decrease to zero.

The joint approximate limit exists mu-a.e. by BTR3. After Fubini,
for a.e. common deterministic time, this existence and the identity
u^pr(t,X_t)=I both hold almost surely. At such a time the spatial BV
section has a regulated representative and a continuity point in
every nonempty spatial interval. Choose one interior continuity
point. On some open interval around it the essential range of the
section fits in a rational interval [a,b] of length less than 1/2.

At least one tag j in {0,1} lies outside [a,b]. The preceding
representative conclusion forces

    P(I=j, X_t in C)=0

on a smaller nonempty rational interval C. TFS1.2 says that this
probability is strictly positive. All assertions use the SAME
deterministic time. This contradiction proves BTR1.

Thus binary classifiers are not needed for the compactness
application: bounded faithful spatial proxies with a uniform
spacetime BV bound are already impossible.

## BTR7. Exact consequence for the OLU spatial averages

In a hypothetical sharp failure sequence alpha_n->0 in d=1, OLU2
uses the continuous spatial proxy

    m_n(t,x)=|B_1|^(-1) integral_(B_1) b_(alpha_n)(t,x,v)dv,
    0<=m_n<=1,

where b_alpha is the clipped common sharp profile. On every fixed
time horizon its actual tag deficit tends to zero. Explicitly OLU2.1
and the original moment/count tails give, for fixed R,n_count,

    E integral |m_n(t,X_t^n)-I_n|dt
       <= C(1+R)^(1+sigma)(n_count+1)alpha_n
                  + C R^(-beta)+T P(N_T>=n_count).

First send alpha_n to zero, then R and n_count to infinity. The
common actual laws have precisely the stable constants required by
SPC and retain the two compact initial tagged anchor populations.
The OLU3 compactness limit is actual and TFS applies to it.

Therefore, on EVERY nonempty bounded interior time-space rectangle Q
at positive times, these proxies must satisfy

    lim_(n->infinity) |D_(t,x)m_n|(Q)=+infinity,           (BTR14)

whenever the individual proxies are interpreted with their continuous
locally W^(1,1) versions supplied by the classical common profiles.
If a bounded-variation subsequence existed, take a smaller rectangle
and apply BTR1. Individual smooth approximation is allowed as
explained there. No uniform temporal or spatial derivative bound
has been obtained.

A direct companion gives an even stronger spatial-only variation
debt for these continuous proxies; it does not use BTR compactness.
The point of BTR is the independent representative repair and its
uniform trace estimate under weakly varying actual occupations.

## BTR8. Provenance and unresolved obligations

Exact inherited sources:

- SPC, source_spacetime_and_crossing_capacity.md,
  1cff9d0396746aaf247d60ac28aa324ca99ccecb, read completely.
- OLU, ../2026-10-29-window/binary_original_law_spatial_tag_upgrade.md,
  dff516979027fa63cb85d0d789f7e5fd17514f06, especially OLU2--4,
  recovered and reread completely through the relevant source sections.
- TFS, ../2026-10-28-window/tagged_full_support_dense_covariance_degeneracy.md,
  4485189182ba4780faeb435e6d169f94bf32ab90, read completely.
- PBT, counter_precise_bv_spatial_tag_exclusion.md,
  0ea5423cc7dd6dcf241397952f0f2a08c48f20bd, independently audited
  by the root in root_audit_precise_spatial_tag_exclusion.md.

BTR does not prove a uniform BV bound for m_n, a density of the
actual occupation, or unrestricted spatial communication. The actual
Frostman exponent is sufficient to control traces of an already
uniformly BV family, not to manufacture that variation bound from
the kinetic equation. The complete exact target remains open.
