# ISE35 — Three-well geometry survives an instantaneous source test

20 November 2026. Author: `/root/original_law`.
**Exact classical calibration and full-tail calculation; independent audit requested.**
This is not a uniformly source-bounded native counterexample. It identifies
which part of the FLM35 geometry is invisible at one time and computes its
subsequent kinetic exposure explicitly.

Exact interfaces: FLM35,
`original_fixed_target_logarithmic_height_mixing_diagnostic.md`,
`b51af45e9852a278198da386e6b73ecc7540491a`; HNU35,
`envelope_harmonic_native_union_and_uniform_label_contacts.md`,
`c14aa3b066bac8e77338f3b9a506d5b4d9cef99c`.
Use HNU's reflected convention `D=partial_t+v partial_x` and
`G=D+L_k`. The calculations take place in dimension one for every
`0<sigma<2`. All velocity receiving values are retained.

## I1. A smooth spatial calibration at the initial time

Choose an even smooth bounded function psi with

    0<=psi<=1,   psi(0)=0,   psi(y)=1 for |y|>=1,
    Lip(psi)<=L,    L>=1.                              (I1)

For example, on `|y|<1` take
`psi(y)=1-exp[-y^2/(1-y^2)]` and extend it by one outside.
Fix `delta in (0,1)`, a small positive alpha, and put

    beta=alpha/(1+sigma),
    A_alpha=(delta/L)^beta,
    W(t,x,v)=A_alpha psi((x-tv)/delta).                (I2)

This is a globally bounded classical transported function. At time zero,

    |W(0,x,v)-W(0,y,u)|<=|x-y|^beta.                  (I3)

Indeed `|Delta psi|<=min(L|x-y|/delta,1)` and
`min(s,1)<=s^beta` when `0<beta<=1`. Thus its same-time spatial
modulus has exactly the unit normalization used by the finite-point
calibration in FLM. No claim about the full native space-time normalization
on a fixed interval is needed or made.

Define the simple complementary heights and their harmonic union by

    h_0=W/alpha,       h_1=(1-W)/alpha,
    S=h_0+h_1=1/alpha,
    F=h_0 h_1/S=W(1-W)/alpha,
    r=W,              ell=g_0(W),                    (I4)

where `g_0` is HNU's smooth endpoint plateau label. These are literal
nonnegative fields; no exterior values have been discarded. At the three
phase points `(x,v)=(0,0),(+delta,0),(-delta,0)` and time zero,

    W_0=0,        W_+=W_-=A_alpha,
    h_0(0,0,0)=F(0,0,0)=0,
    h_1(0,+/-delta,0)=H_alpha=(1-A_alpha)/alpha,
    F(0,+/-delta,0)=A_alpha H_alpha.                 (I5)

For fixed delta,

    H_alpha -> log(L/delta)/(1+sigma)
                                      as alpha ->0. (I6)

The center label is exactly zero and the two outer labels are exactly one
for sufficiently small alpha. With `delta` of order `a^(-1/2)`, the
outer harmonic height is logarithmic in a, precisely the scale which
permits FLM's wrong-colour mixing. The harmless fixed `log L` changes
only the additive constant in that calculation.

## I2. Every original instantaneous source and birth is zero

Direct differentiation gives

    D W=0                                              (I7)

at every time and phase point. At time zero the function is independent
of velocity, so for EVERY admissible increment-even row,

    Delta_w W(0,x,v)=0   for every w,
    L_k W(0,x,v)=0,
    G h_0(0,x,v)=G h_1(0,x,v)=0,
    B_F(0,x,v)=0.                                     (I8)

Here the exact HNU birth reduces to

    B_F=(1/alpha) integral |Delta_w W|^2 k(w)nu(dw).    (I9)

Thus the FLM three-well configuration cannot be excluded by a pointwise
original source bound or the full original harmonic birth evaluated at
ONE time. This conclusion does not rely on cancellation between a
positive and negative kernel contribution: every velocity increment
itself is zero in I8.

The simple fields I4 do not incorporate the specific opposite-anchor
barriers of HNU. The claim is only that even the exact complementary
height/harmonic-chain identities, together with zero instantaneous raw
source, allow the geometric configuration. It is not an assertion that
all native normalization and anchor hypotheses hold on a positive time
interval.

## I3. Exact positive-time exposure under a constant original row

Now fix any admissible constant row `k_0>0`. Let

    L_(k_0)psi(y)=(k_0/2) integral delta_u^2 psi(y)
                                           |u|^(-1-sigma)du,
    Gamma_(k_0)psi(y)=k_0 integral
                         |psi(y+u)-psi(y)|^2 |u|^(-1-sigma)du.

For `t>0`, put `y=(x-tv)/delta`. Changing variables
`u=-tw/delta` in the COMPLETE integrals gives

    G W(t,x,v)=A_alpha (t/delta)^sigma L_(k_0)psi(y),
    G h_0=(A_alpha/alpha)(t/delta)^sigma L_(k_0)psi(y),
    G h_1=-G h_0,
    B_F(t,x,v)=(A_alpha^2/alpha)(t/delta)^sigma
                                          Gamma_(k_0)psi(y). (I10)

Both constants `L_(k_0)psi(0)` and `Gamma_(k_0)psi(0)` are strictly
positive and finite. Positivity follows from `psi>=0`, `psi(0)=0`,
and nontriviality; finiteness uses smoothness near zero and boundedness
in the full tail.

Along the deterministic phase line `(x,v)=(0,0)`, I10 yields

    integral_0^T B_F(t,0,0)dt
      = A_alpha^2 Gamma_(k_0)psi(0)
                           T^(1+sigma)/[alpha(1+sigma)delta^sigma]. (I11)

It also gives the pointwise normalized height source

    G h_0(t,0,0)
       = A_alpha L_(k_0)psi(0) t^sigma/(alpha delta^sigma)>0. (I12)

At this particular source, choosing a rough admissible row cannot cancel
I12. Every receiving increment has the same sign, so the lower stable
floor gives the lower bound obtained by replacing `k_0` by lambda.
Therefore an absolute original height-source bound
`|G h_0|<=A_0`, with `A_0` fixed, on the whole interval `[0,T]` would
require

    T<=delta [alpha A_0/(A_alpha L_lambda psi(0))]^(1/sigma). (I13)

The transported calibration becomes incompatible with a fixed positive
time interval as alpha tends to zero. This is a concrete expression of
the kinetic mechanism: a spatial difference invisible to velocity jumps
at time zero becomes a velocity difference after transport.

## I4. The remaining dynamical obligation

I11 is a deterministic evaluation along one phase line, not a lower
bound integrated against a genuine original occupation law. In particular,
it cannot be inserted into an optional-sampling ledger without proving
that the actual carrier samples comparable configurations for comparable
times. Neither the original law nor a canonical contact law has been
silently replaced by that line.

The unresolved task is to obtain a comparable integrated exposure for
the actual high but logarithmic opposite-colour contacts in FLM when
their locations, profiles, and selected representations can change with
time. A successful argument must use the original source equation over
positive time, its actual source/receiving carrier, and the full birth.
Instantaneous source cancellation alone cannot supply that argument;
the present calculation quantifies exactly where it begins to fail in
one explicit classical configuration.
