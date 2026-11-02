# A positive velocity-density measure for the actual BV rank current

Date: 2026-11-02. Author: `/root/carrier_packing`.
Status: complete candidate consequence of BLT/LPC; independent audit
requested. Its finite-measure trace gap is retained explicitly.

## PRC1. The finite current and its ordinary occupation law

Work on a deterministic buffered strip in BLT's actual scalar-law
scope, or in the wider strict low-order contrast scope of
`lower_activity_strict_contrast_linear_trace.md` (SCL). Its actual
rank R=F_t(X_t) is continuous, uniform at every
time, and has E TV(R)<infinity. Define the finite signed measure

    Xi(B)=E integral 1_B(t,R_t,V_t)dR_t

on (t,m,v). Its total variation is at most E TV(R). Its projection
onto (t,m) is ZERO as a finite signed Borel measure, by BLT6.

The ordinary rank-velocity occupation is the different measure

    Gamma(dt,dm,dv)=dt Law(R_t,V_t)(dm,dv).

Its (t,m) marginal is dt dm. A whole ordinary graph means
Gamma=dt dm delta_(u(t,m))(dv), but it does not by itself identify
the support of Xi.

## PRC2. The signed current is positive on increasing velocity tests

Use a symmetric smooth spatial tube eta_delta and its cumulative
primitive to define R_delta=E'[H_delta(X-X')]. BLT gives
E TV(R_delta)<=C, and PTC gives sup|R_delta-R|<=C delta^beta.
For every smooth bounded test phi(t,m,v) with bounded relevant
derivatives and bounded jump generator,

    E integral phi(t,R_t,V_t)dR_delta(t)
                     -> integral phi dXi.             (PRC1)

Here is a direct proof that avoids assuming uniform integrability of
the variations. The process phi(t,R,V) has the ordinary Ito
decomposition with drift phi_t dt+phi_m dR+L_K phi dt and a true
square-integrable martingale: its bounded velocity derivatives and
the stable upper row bound its jump square integral. Integrate by
parts against the continuous finite-variation difference R_delta-R.
The endpoint errors and expected drift errors are O(delta^beta),
using E TV(R)<infinity. The martingale term has zero mean. This proves
PRC1 even for original sigma<=1 tails; no velocity first moment is used.

By the actual derivative formula for R_delta, the left side is

    E integral eta_delta(X-X')(V-V')phi(t,R,V)dt.

Exchange the independent copies and use symmetry of eta_delta. This
equals one half the same integral with
phi(t,R,V)-phi(t,R',V') in place of phi(t,R,V). On the tube,
|R-R'|<=C delta^beta. Replacing R' by R in the second test costs at
most C delta^beta times the uniformly bounded linear tube. Therefore

    integral psi(t,m)eta(v)dXi>=0                     (PRC2)

for every nonnegative smooth psi and bounded smooth nondecreasing eta.
The remaining pair integrand is
psi(t,R)(V-V')[eta(V)-eta(V')], which is nonnegative pointwise.

## PRC3. Explicit disintegration: the positive measure is AC in velocity

Let nu be the (t,m) projection of |Xi|. Disintegrate the signed
measure as Xi=xi_(t,m)(dv)nu(dt,dm). The conditional signed measures
have total variation at most one and mass zero nu-almost everywhere,
because the projection of Xi is zero.

Approximate indicators of (a,infinity) by bounded increasing smooth
functions in PRC2. Countably many rational a, followed by continuity
of signed-measure tails, give

    c(t,m,v):=xi_(t,m)((v,infinity))>=0

for every v outside one common nu-null exceptional set of (t,m).
The function can be chosen jointly Borel. For each such (t,m), c is
a bounded BV function of v, tends to zero at both infinities, and
has distributional derivative -xi_(t,m).

Consequently the positive locally finite measure

    M(dt,dm,dv)=c(t,m,v)nu(dt,dm)dv                   (PRC3)

satisfies

    Xi=-partial_v M.                                (PRC4)

This is stronger than merely inventing a positive formal pressure:
M is explicitly absolutely continuous in the velocity variable with
a bounded BV density on nu-almost every section. It cannot be
replaced by an arbitrary velocity delta on a graph. Local finiteness
follows from 0<=c<=1 and finiteness of nu.

## PRC4. The exact actual kinetic equation in mass coordinates

Disintegrate the actual predictable jump row against the ordinary
source Gamma. This yields a Borel source row barK(t,m,v,w), with the
same evenness and bounds, defined Gamma-almost everywhere. One may
perform the disintegration on countably many finite annuli and choose
an even version. No law is changed and no future response is frozen.

Ito's formula for a smooth compactly supported test of (t,R,V), using
continuous BV R, gives the weak equation

    partial_t Gamma+partial_m Xi=L_(barK)^* Gamma,

or equivalently

    partial_t Gamma-partial_m partial_v M
                                      =L_(barK)^* Gamma. (PRC5)

In test notation, the interior identity is

    integral phi_t dGamma+integral L_(barK)phi dGamma
                                  +integral phi_(mv)dM=0.

For bounded smooth velocity entropies eta whose derivative has compact
support, this gives

    partial_t E[eta(V_t)|R_t=m]
       +partial_m integral eta'(v)M(dt,dm,dv)
                    =E[L_K eta(V_t)|R_t=m]dt dm.       (PRC6)

The flux in PRC6 is a genuine finite measure on compact velocity
intervals. Under a whole ordinary graph its left occupation moment
is eta(u(t,m)); the measure M remains independently defined.

## PRC5. The total velocity mass is the MAP pressure in finite-moment scope

On the bounded-jump finite-moment auxiliary law of RLV/MAP,

    integral_R M(dt,dm,dv)=Pi(dt,dm),                 (PRC7)

where Pi=-partial_t A and A(t,m)=integral_0^m u(t,r)dr.
To justify the velocity exhaustion, choose smooth increasing clipped
identities eta_N with eta_N'(v)=chi(v/N), where chi is even,
nonincreasing in |v|, equals one near zero, and vanishes outside a
fixed bounded interval. Then eta_N' increases to one and
||eta_N''||<=C/N. The bounded-jump even row gives
|L_K eta_N|<=C/N uniformly.

The actual Ito product for eta_N(V)phi(t,R) identifies
Xi(phi_m eta_N)=integral phi_m eta_N' dM. Let N increase. Endpoint
first moments converge to those of V, the generator term tends to
zero, and the RLV/MAP product identity identifies the limit with
Pi(phi_m). Monotone convergence on the positive M, using nonnegative
tests, proves PRC7. This also proves global velocity finiteness of
M on the buffered strip in this scope; it is not assumed in PRC3.

## PRC6. What would close a whole graph, and what is still missing

If Xi were carried by the SAME ordinary Borel graph v=u(t,m), its
zero (t,m) projection would force Xi=0: projection is injective on
that graph for finite signed measures. PRC4 and the vanishing tails
would then force M=0. In finite-moment scope the momentum equation
would make u independent of time, whereas the positive quadratic
velocity source would contradict whole monokineticity. This is a
valid sufficient closure, not a proved support statement.

Ordinary equality V=u(t,R) holds only dt dP-almost everywhere. The
finite rank-variation measure can charge exceptional times, and PRC1
does not identify it with ordinary occupation. The free smooth/Cantor
example already exhibits that distinction. Positivity and velocity
BV density of M are new restrictions, but its mass derivative in
PRC5 may still be arbitrarily rough. No entropy chain rule or support
transfer across that derivative has been assumed. The arbitrary
carrier and unrestricted Holder questions remain open.

## PRC7. An exact actual-meeting representation, without a tube-limit defect

There is a more concrete version of PRC3. Apply LPC at spatial level
zero to two independent actual paths on the buffered strip. Almost
surely their meeting times are finite, every meeting is transverse,
and neither velocity jumps there. BLT also gives a finite EXPECTED
number of these meetings. Write this finite set as C(omega,omega').
Deterministic strip endpoints are not meetings almost surely by PTC.

For a fixed pair, the distributional derivative of
1_{X_t-X'_t>0} is

    sum_(tau in C) sgn(V_tau-V'_tau) delta_tau.

The indicator's value at a crossing is immaterial; one can choose
the right-continuous value there. Its total variation is the number
of meetings. Since that number is integrable, conditional BV Fubini
is legitimate. For almost every first path, taking expectation over
the second path gives

    dR_t=E'[sum_(tau in C) sgn(V_tau-V'_tau)delta_tau]. (PRC8)

For precision, conditional expectation of the indicator agrees with
R at every deterministic rational time, because the spatial law is
nonatomic. The continuous version of R and the distributional BV
identity then identify its derivative on the entire strip. The
conditional expected variation is finite almost surely.

Test PRC8 by any bounded Borel function of (t,R_t,V_t), then exchange
the two copies. At a meeting their ranks coincide. This proves the
exact signed identity

    Xi(phi)= (1/2) E sum_(tau in C) sgn(V_tau-V'_tau)
       [phi(tau,R_tau,V_tau)-phi(tau,R_tau,V'_tau)]. (PRC9)

All sums here are absolutely integrable for bounded phi. In
particular the positive measure M has the explicit representation

    M(dt,dm,dv)=(1/2) E sum_(tau in C) delta_(tau,R_tau)(dt,dm)
                  1_(min(V_tau,V'_tau),max(V_tau,V'_tau))(v)dv.
                                                        (PRC10)

It is locally finite because each velocity interval contributes at
most the length of the test's compact velocity range, times the
integrable meeting count. Its velocity derivative is -Xi by PRC9.
Its velocity-section tails vanish by dominated convergence against
the finite meeting-count measure. The uniqueness of that vanishing
primitive identifies PRC10 with PRC3. Thus no unrecorded excess from
a weak tube limit is used to define the positive collision measure.
In finite-moment scope, PRC7 becomes the actual weighted crossing
formula Pi=(1/2)E sum |V_tau-V'_tau|delta_(tau,R_tau).

The formula places both endpoint velocities at an actual common
spacetime point and retains their chronological paths. It does not
assert that an ordinary dt dP graph identity holds at these meeting
times. That remains the precise representative/occupation gap.
