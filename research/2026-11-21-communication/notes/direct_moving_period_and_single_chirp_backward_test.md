# MBE36 — Moving periods and a quantitative single-chirp exclusion

21 November 2026 UTC. Author: `/root/direct_proof`.
**New classical counterexample test; independent audit requested.**

PBE36 rules out literal fixed-period invariant-profile encodings. This
note examines two ways to escape that hypothesis. A spatially varying
velocity period has an exact second-difference transport cost. A fully
time-dependent kinetic chirp with one harmonic still has a uniform
positive Holder exponent, even when the admissible row is chosen to
fit the chirp. These are scoped exclusions, not a theorem for arbitrary
nonperiodic backward solutions or an unrestricted target resolution.

Throughout this note d=1, 0<sigma<2, and the equation and full original
even stable row are exactly those of the target, with fixed lambda,Lambda.

## 1. The moving-period identity retains both commutators

Suppose P(t,x) is positive and C1, with P<=1/64. Suppose the classical
solution and full source row share the instantaneous velocity period P:

    f(t,x,v+P(t,x))=f(t,x,v),
    k(t,x,v+P(t,x),w)=k(t,x,v,w).                         (M1)

The first identity is global in velocity; the second is needed whenever
both sending points are legal. Fix (t,x), an integer m, and a=mP at
that point. Differentiation of the ORIGINAL periodic identity gives

    f_t(v+a)=f_t(v)-a_t f_v(v),
    f_x(v+a)=f_x(v)-a_x f_v(v),
    f_v(v+a)=f_v(v).

The full collision operators at v+a and v still agree at that fixed
time/position. Subtracting the two actual equations therefore gives

    a f_x-[a_t+(v+a)a_x]f_v=h(v+a)-h(v),              (M2)

or

    f_x-[P_t/P+(v+a)P_x/P]f_v
                          =[h(v+a)-h(v)]/a.          (M3)

The derivatives of the period cannot be dropped. No derivative of k
is taken in this calculation.

Choose integers with `a_1 in [1/8,9/64]` and
`a_2 in [3/8,25/64]`. They exist because P<=1/64. For |v|<1/2
both shifts are legal and their separation is bounded below. Subtract
M3 for these two shifts and then use either equation. With a numerical
constant C, this proves

    |(P_x/P)f_v|<=C ||h||_infinity,
    |f_x-(P_t/P+v P_x/P)f_v|<=C ||h||_infinity.        (M4)

The same almost-everywhere/continuous-derivative convention as PBE
handles an essential source bound. At each fixed (t,x), let osc_v f
denote the oscillation on one period. Since that period fits inside
the displayed velocity region, `sup|f_v|>=2 osc_v f/P`. Thus

    |partial_x(1/P)| osc_v f<=C ||h||_infinity.        (M5)

At a nonconstant, zero-source profile, M4 forces P_x=0 and
`f_x=(P_t/P)f_v`. On any connected open active region this has the
local representation

    f(t,x,v)=G(t,eta(t)v-eta'(t)x),
    eta=1/P,                 G(t,.) periodic.         (M6)

This is a geometry statement only. It does not assert that an arbitrary
periodic waveform G in M6 is stationary under the original operator.
M5 also shows exactly why an arbitrarily rapidly spatially varying
microscopic period at fixed oscillation cannot be declared free.

## 2. A completely explicit moving-frequency prototype

Consider the actual classical ansatz

    f(t,x,v)=A(t) cos[eta(t)v-eta'(t)x],
    0<=A in C1([0,1]),       eta in C2([0,1]).         (M7)

There is no assumed periodicity of the row in this section. It may
depend arbitrarily on t,x,v and the mark, subject only to the original
increment-even lambda,Lambda bounds. Define h by the exact target
equation, and assume its norm on Q is finite.

### Proposition M1

For every

    0<gamma<sigma/(1+sigma),                          (M8)

there is C depending only on gamma,sigma,lambda,Lambda such that

    ||f||_(C^gamma((1/2,1)xB_(1/2)xB_(1/2)))
         <=C[||f||_(L-infinity(D))+||h||_(L-infinity(Q))]. (M9)

Thus allowing the velocity period to vary arbitrarily fast in time
does not produce a counterexample through this single-harmonic kinetic
chirp, even with an adversarial admissible row. The forcing is not
ignored at the turning times of eta.

## 3. Exact equation and the two scalar controls

Write theta=eta v-eta' x. Increment evenness cancels the sine mark
integral, so the FULL receiving operator has the exact form

    L_k f=-a(t,x,v)|eta|^sigma A cos theta,
    c_0<=a(t,x,v)<=C_0,                               (M10)

where c_0=lambda c_sigma and C_0=Lambda c_sigma, with
`c_sigma=int(1-cos w)|w|^(-1-sigma)dw`. At eta=0 both sides are
zero, with any a in that interval. Consequently

    h=[A'+a |eta|^sigma A] cos theta
                                  +A eta'' x sin theta. (M11)

Normalize `||f||_infinity+||h||_infinity<=1`; then A<=1, since
f(t,0,0)=A(t). Evaluation at x=v=0, or a limiting neighborhood if
the source bound is essential, yields

    A'<=1-c_0 |eta|^sigma A,
    |A'|<=1+C_0 |eta|^sigma A.                        (M12)

If N=|eta'|>=8*pi, the phase `-eta' x` covers a full circle for
x in [1/4,1/2] with v=0. At a phase with cos theta=0, M11 gives

    |A eta''|<=4.                                    (M13)

This is an actual source test, not a formal derivative estimate on
the phase. For a measurable row the collision term is bounded by
C_0 |eta|^sigma A |cos theta|, so the limiting phase argument still
uses only the essential source norm.

## 4. A positive bound for the spatial chirp frequency

Fix t>=1/4 with A(t)=a>0 and let delta=a/16. By the first M12,

    A(s)>=a-(t-s)>=15a/16,       t-delta<=s<=t.        (M14)

Suppose N=|eta'(t)| is above a fixed numerical threshold. Until a
backward first drop to N/2, M13 and M14 give `|eta''|<=C/a`.
Across this whole interval the possible change in eta' is at most a
fixed constant. Thus, once N is large enough, the first drop cannot
occur. The derivative eta' keeps its sign and magnitude at least N/2
throughout the interval.

A monotone function with derivative magnitude at least N/2 spends
at most half an interval of length delta in
`|eta|<N delta/8`. Hence

    integral_(t-delta)^t |eta(s)|^sigma ds
                              >=c N^sigma delta^(1+sigma). (M15)

Integrating the scalar inequality M12 and using A<=1 gives

    a<=exp[-c N^sigma a^(1+sigma)]+a/16,
    N^sigma a^(1+sigma)<=C log(C/a).                  (M16)

The bounded-N case is harmless. For large N, if
`a<=N^(-sigma/(1+sigma))` there is nothing to prove; otherwise
`log(C/a)<=C log(2+N)`. Therefore

    A(t)<=C N^(-sigma/(1+sigma))
                         [log(2+N)]^(1/(1+sigma)),
    A(t)|eta'(t)|^gamma<=C_gamma
                for every gamma in M8, t>=1/4.       (M17)

This argument retains the positive time buffer. It would not rule
out rough initial data at time zero.

## 5. Velocity frequency and the amplitude's time modulus

For every fixed 0<beta<sigma choose a number
`beta/(1+beta)<gamma_1<sigma/(1+sigma)`. On the same backward
interval of length delta=a/16, now with t>=3/8, M17 and M14 imply

    |eta'(s)|<=C a^(-1/gamma_1),
    |eta(s)-eta(t)|<=C a^(1-1/gamma_1).                (M18)

Put R=|eta(t)|. If R is below twice this last bound, then
`a R^beta<=C`, since `gamma_1/(1-gamma_1)>beta`.
Otherwise |eta(s)|>=R/2 on the entire interval, and M12 gives

    a<=exp[-c R^sigma a]+a/16.

As in M16, this implies `a R^beta<=C_beta` for every beta<sigma.
Together with the bounded-frequency cases,

    A(t)|eta(t)|^beta<=C_beta,
                  0<beta<sigma,       t>=3/8.        (M19)

The second M12 now yields
`|A'|<=C_beta A^(1-sigma/beta)` where A>0. Thus
`A^(sigma/beta)` has a uniformly bounded derivative, extended through
its zeros by continuity. It follows that

    A is uniformly C^(beta/sigma) on [3/8,1].          (M20)

No bound on eta'' was assumed at low-frequency times. It was used
only on the high-spatial-frequency stopping interval where M13 is
available.

## 6. Complete Euclidean Holder estimate for the prototype

Fix gamma as in M8 and choose
`max(gamma,sigma gamma)<beta<sigma`. At fixed t, the elementary
bounded-sine increment estimate, M17 and M19 give

    |f(t,x,v)-f(t,y,u)|
                  <=C[|x-y|^gamma+|v-u|^gamma].      (M21)

For the time variable, use the original equation and M10 directly:

    |f_t|<=1+C A|eta|^sigma+(1/2)A|eta'|
            <=C A^(-r),
    r=1/gamma-1>0,                                  (M22)

on the target phase region where A>0. The choice beta>sigma gamma
makes the velocity term no worse than the last displayed power.

For two times at distance eps<=1, if the minimum amplitude on their
interval is at most eps^gamma, M20 and beta/sigma>gamma bound both
endpoint amplitudes by C eps^gamma. The desired increment follows
from |f|<=A. Otherwise A>=eps^gamma throughout that interval, and
integrating M22 gives

    |f(t,x,v)-f(s,x,v)|
       <=C eps * eps^(-gamma r)=C eps^gamma.          (M23)

This also handles amplitude zeros without dividing by zero. Combining
M21 and M23, and undoing normalization, proves M9. The only substantive
ingredients are the full even-row plane-wave identity and the actual
bounded-source equation; no external regularity theorem is used in
this proposition.

## 7. Scope for the CSI/GFO counterexample challenge

M4--M6 record the cost of the variable-period escape from PBE. M9
then rules out one concrete, fully time-dependent kinetic chirp
architecture, at every fixed stable tuple. This is stronger than
observing that its forward spatial Fourier occupation is small: it
is a bound for the original bounded CLASSICAL backward solution,
with its genuine source norm.

A nonperiodic envelope, a correlated collection of independent phases,
or a nonlinear common-phase decoder is not covered by Proposition M1.
Such a construction would need its own complete original-row equation;
the GFO invariant probability still solves the adjoint stationary
identity rather than that equation. No all-order correlated Fourier
network exclusion or actual target counterexample is claimed here.

Fixed authorized research window: 2026-11-21 07:31:32--17:31:32 UTC.
