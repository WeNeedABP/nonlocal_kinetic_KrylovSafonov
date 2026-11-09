# A velocity oscillation partition gives spatial occupation integrability

Date: 2026-11-09 UTC. Author: `/root/paired_trace`.
Abbreviation: OST.
Status: **proved auxiliary actual-law estimate, with inherited concentration
input; independent audit requested.** Observation time is erased. The
physical-time-retaining spatial occupation question is not resolved.

## 1. Scope and the precise inherited results

TPD already proves a time-erased weak-Lp density for every fixed scalar
projection and bounded slope, with a bounded pre-stop velocity hypothesis.
Its proof uses velocity upcrossings and coarea. MFC already proves
pathwise absolute continuity after erasing time in every past-known
absolutely continuous frame, and identifies the missing conditional
hitting-time law when physical time is retained. UTM already proves a
uniform conditional LOWER bound for scalar time-erased occupation.

The contribution below is narrower: a partition at stable-sized velocity
oscillations gives an UPPER bound without a velocity stop, velocity
moment, or initial spatial/velocity restriction. It uses the later PTC
power concentration theorem at every stable order. For sigma<1 its
high-speed density exponent improves TPD's epsilon^(-2) bound. For
sigma>=1 it removes the velocity-bound premise but does not improve
TPD's stopped high-speed exponent.

All four inherited sources were read completely before this note:

- TPD, research/legacy-root/notes/2026-10-27a/time_erased_projection_density_20261027a.md,
  2f18035b5d5d50bea2a50e4a7326f9326bd9c693.
- PTC, research/2026-10-28-continuation/source_power_terminal_projection_concentration.md,
  b2e48bd3e2adf15c23fc469d1f9b6860b004ccca.
- MFC, research/2026-10-28-continuation/source_moving_frame_coarea.md,
  676e0d3f6f971f02a76327051459da65298e5784.
- UTM, research/2026-10-30-window/scalar_uniform_time_erased_minorization.md,
  0e5f43bceb9c9a246216dde257a026596339b993.

The paths in this list are relative to the repository root, not new
copies of those frozen historical files.

## 2. Existing actual-law hypotheses

Let (X,V) be an existing conservative kinetic law on [0,T], with

    X_t=X_0+int_0^t V_s ds,

cadlag finite V, no continuous velocity martingale part, and zero
drift under symmetric truncation. The full predictable velocity
compensator is even and lies between

    lambda |w|^(-d-sigma)dw dt
          and Lambda |w|^(-d-sigma)dw dt,  0<sigma<2.   (OST1)

It may depend on the entire past and on an initially known tag.
There is no Markov or continuity hypothesis. The initial phase can
be arbitrary and has no moment requirement.

Fix a unit e, a scalar c, and any stopping time zeta<=T. Set

    Y_t=e.X_t-ct,       W_t=e.V_t-c,
    mu(E)=E int_0^zeta 1_E(Y_t)dt.                     (OST2)

The law is assumed available on the whole interval; the stop simply
restricts the observable. Thus no continuation after a true exit or
reset of its overshoot is implicit. The same proof holds after an
initial stopping time whenever the stated future law is available.

Projection of OST1 gives scalar even stable bounds for e.V, with
constants depending only on d,sigma,lambda,Lambda. They are uniform
in e. Shifting by c does not change its characteristics.

## 3. The exact high-speed estimate

For any delta>0 and Borel E of finite Lebesgue measure,

    E int_0^zeta 1_E(Y_t)1_(|W_t|>=delta)dt
       <=C |E| delta^(-1)[1+T delta^(-sigma)].         (OST3)

The constant is independent of c, X_0, V_0 and zeta. Here is a
proof avoiding a prescribed-level crossing trace.

Put a=delta/4. Split the scalar projected velocity into its
compensated jumps of size <=a, denoted M, and its actual jumps of
size >a, denoted J. Symmetry makes the truncation correction zero:

    W_t=W_0+M_t+J_t,
    E[M]_T<=C T a^(2-sigma),
    E N_(>a)(T)<=C T a^(-sigma).                       (OST4)

The large jumps need not have a first moment. M is square integrable
and J has finitely many jumps almost surely. Start at time zero and
reset at every large jump, or when M first moves distance a from
its value at the preceding reset, whichever happens first. End the
partition at T. Let N_small count resets caused by the latter exit.
For a finite truncation of the partition, optional orthogonality gives

    a^2 E N_small
       <=E sum_blocks (M_end-M_start)^2
       <=E[M]_T.                                      (OST5)

One can first stop after n resets, then let n increase. The intervals
are disjoint stopping intervals, and the equality of each increment's
second moment with its bracket increment follows from the L2 martingale
identity. Thus the inequality also proves finiteness of the count; it
does not presume it. Large-jump resets are charged separately by
OST4. Consequently the expected number of blocks is at most

    C[1+T delta^(-sigma)].                             (OST6)

On the interior of every block, there is no large jump and

    |W_t-W_start|<a.

If that block contains a time with |W_t|>=delta, then
|W_start|>=3delta/4. All velocities on its interior have the SAME
sign and magnitude at least delta/2. Thus Y is monotone on the whole
block. Otherwise its high-speed contribution is zero. For a monotone
block, the one-dimensional change of variables gives

    int_block 1_E(Y_t)1_(|W_t|>=delta)dt
       <=delta^(-1)int_block 1_E(Y_t)|W_t|dt
       <=|E|/delta.                                   (OST7)

Block endpoints have zero time measure. Truncating a block at zeta
preserves this bound. Sum OST7 and use OST6 to prove OST3.

In particular, the argument does not need to claim that the expected
number of crossings is finite at every prescribed exceptional level.
It bounds the occupation of every Borel set directly. All actual
large jumps remain in the law and are only used to partition the
proof; they are not suppressed or conditioned away.

## 4. PTC supplies the slow-speed bound at every stable order

PTC gives structural 0<beta<sigma and C such that, for deterministic
t>0 and every center c,

    P(|e.V_t-c|<delta)
       <=min{1,C delta^beta t^(-beta/sigma)}.          (OST8)

This has no initial-state or moment premise and holds conditionally
after a stopping base time. Since beta<sigma, integration yields

    E int_0^zeta 1_(|W_t|<delta)dt
       <=C delta^beta T^(1-beta/sigma).               (OST9)

Combining OST3 and OST9, for any delta>0,

    mu(E)<=C[delta^beta T^(1-beta/sigma)
                  +|E|delta^(-1)(1+Tdelta^(-sigma))]. (OST10)

Fixing T and optimizing for |E|<=1 gives

    mu(E)<=C_T |E|^theta,
    theta=beta/(beta+1+sigma)>0.                       (OST11)

Use delta=|E|^(1/(beta+1+sigma)), and enlarge C_T for larger E.
The total mass is at most T. In particular mu has an ordinary
Lebesgue density f with

    ||f||_(L^(q,infinity))<=C_T,
    q=1+beta/(1+sigma)>1.                             (OST12)

This follows by applying OST11 to {f>u}, after absolute continuity
is obtained by letting delta tend to zero for a null E. Layer cake
and the L1 mass bound give a uniform strong Lp bound for every
1<p<q. Constants may depend on the selected p and fixed T, but not
on an initial phase, a velocity cutoff, or the slope c.

In d=1 and c=0 this is an actual SPATIAL occupation density after
time has been erased. In d>1 it concerns each scalar projection.
It is not a full d-dimensional spatial density assertion.

## 5. A deterministic bounded-variation front

Let Y_t=e.X_t-g(t), where g is absolutely continuous and its chosen
cadlag derivative b(t) has finite total variation B on [0,T]. In
the preceding partition, reset additionally whenever the accumulated
variation of b since the last reset reaches delta/4. There are at
most 1+4B/delta such added resets. The small-martingale variation
and the front variation together remain below delta/2 per block.
Every block containing speed |e.V-b|>=delta again has a fixed sign.
This proves

    E int_0^zeta 1_E(Y_t)1_(|e.V_t-b(t)|>=delta)dt
       <=C |E|[delta^(-1)+Tdelta^(-1-sigma)+Bdelta^(-2)].
                                                               (OST13)

PTC is uniform in the deterministic center b(t), so OST9 remains
valid. For fixed T,B one obtains a power bound with

    theta_B=beta/[beta+max{1+sigma,2}].                (OST14)

When B=0 use the sharper OST11. A whole front known at the base
time is also permissible conditionally if its variation has the
stated deterministic bound. An adapted front selected from the
same future path is not covered by this conditional argument.

This quantitative extension does not replace MFC's stronger
pathwise AC statement for arbitrary past-known AC fronts. It pays
a specific variation norm in order to obtain uniform integrability.

## 6. A limited test interface retaining physical time

For clarity about the remaining trace, one can test a genuinely
time-dependent nonnegative function phi(t,y), but must pay its
temporal variation. Assume 0<=phi<=M, its time sections are of
bounded variation for almost every y, and

    A=||phi(0,.)||_1+int_R Var_[0,T] phi(.,y)dy<infinity.

For instance a smooth compactly supported test has
A<=||phi(0,.)||_1+int_0^T||partial_t phi(t,.)||_1 dt.
Let s(y)=sup_t phi(t,y), using the specified BV representatives.
Then int s<=A. OST11 and layer cake show

    E int_0^zeta phi(t,e.X_t-ct)dt
       <=C_T M^(1-theta) A^theta/(1-theta).             (OST15)

Indeed the left side is at most int s dmu, and
mu{s>a}<=C_T(A/a)^theta for 0<a<=M. This is an actual
physical-time-dependent test bound with its variation cost explicit.
It gives no estimate from only ||phi||_(L1(dt dy)). The required
time variation of the native spatial decoder has not been bounded.

The corresponding conditional hitting-time kernel remains exactly
MFC4--5's unpaid object. Even strong time-erased densities, and the
inherited UTM lower minorization, do not align the physical times
at which two colors visit the same position. No same-time overlap,
ordinary full-phase occupation estimate, or target Holder theorem
is claimed here.
