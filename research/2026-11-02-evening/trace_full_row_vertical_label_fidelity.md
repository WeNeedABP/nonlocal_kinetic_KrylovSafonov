# Actual immutable labels on the entire original-row vertical flux

Date: 3 November 2026. Author: `/root/trace_geometry`, with the
un-killed ordinary-time improvement supplied by `/root`.
Status: auxiliary full-row trace theorem; independent audit requested.

This concerns the positive RHF flux on a fixed physical base and
original-threshold compact. It retains the original continuous U,
the immutable path label, every receiving jump and the actual row.
It does not identify intermediate receivers on a horizontal
pressure current.

## VLF1. Actual quantities and a fixed compact

Use one position and one velocity, `0<sigma<2`, with the full even
stable-comparable original row K. Let mu(dt,dx,du,di,dK) be the
actual joint departure occupation and immutable label i in {0,1}.
History-dependent rows are retained as marks. Fix a finite time
interval J of length T, a bounded physical spatial set A, and an
original-threshold strip `|r|<L`, L>=1. Define

    E_U=int mu int |U(t,x,u+w)-U(t,x,u)|^2 K(w)dw,
    D_1=int_(J x A) |U(t,x,u)-i| dmu,
    M_A=int_(J x A) (1+|u|)dmu.                         (VLF1)

The energy may be taken over the entire actual law, which only
enlarges its value. The local first occupation M_A is paid by the
bounded spatial-primitive/readout argument of RHF/BMC and FVW.
It is uniform for the fixed original and one-forced-source families
under discussion; no global first velocity moment is needed.

For the genuine original-row RHF gauge write

    W_L(r;u)=(1/2)int[(|w|-|r-u|)_+
                              -(|w|-|u|-L)_+]K(w)dw>=0.

Retain label and physical departure marks in the positive measure

    dZ(t,x,r,i,u,K)=1_(J x A x (-L,L)) W_L(r;u)dmu dr.    (VLF2)

This is the full ORIGINAL-row vertical flux on that compact, not a
selected ball component. The original positive extra-source flux
is a separate measure, already handled by BVT/BVW.

## VLF2. Un-killed L1 receiver-label fidelity

RHF and FVW supply respectively

    int_(-L)^L W_L(r;u)dr<=C_L,
    int_(-L)^L W_L(r;u)^2/K(r-u)dr
                        <=C_L[1+|u|^max(1-sigma,0)].    (VLF3)

All constants use the full original upper and lower bounds. At
the null diagonal r=u the quotient can be assigned zero. The
second bound is the flux part of FVW6, with its complete proof
across sigma=1 and at distant departures.

Split the ORIGINAL receiver error exactly as

    |U(t,x,r)-i|
      <=|U(t,x,r)-U(t,x,u)|+|U(t,x,u)-i|.

The first part is paid by Cauchy--Schwarz with the ACTUAL receiving
kernel K(r-u); the second by the first bound in VLF3. Therefore

    int |U(t,x,r)-i|dZ
                       <=C_L[sqrt(E_U M_A)+D_1].       (VLF4)

This estimate needs NO fidelity stopping. Ordinary-time untruncated
L1 fidelity is sufficient. In the same GSC law, if the original
compensated profile is `M=U-int f`, its paid stopping-time bounds
give

    E_U<=C Delta_2,
    D_1<=C T Delta_1+T T_0||f||_infinity,              (VLF5)

where T_0 is the actual length over which the source compensator
was accumulated. The corresponding original-law martingale bounds
give the same input. In the homogeneous sharp family f=0 and
Delta_1,Delta_2=O(alpha), so VLF4 is O(sqrt(alpha)) uniformly on
the fixed physical compact. This assertion uses the ORIGINAL
continuous profile, not an ordinary-time Borel posterior.

A genuine predictable pre-alive restriction is also allowed. It
only reduces the energy and positive local occupation. Every
possible receiving mark, including one causing the actual death,
remains in the row integral. There is no post-alive receiver filter.
Alternatively, pointwise pre-alive fidelity `|U(u)-i|<=e_stop`
replaces D_1 by e_stop times the retained ordinary occupation mass.

## VLF3. Positive vertical labeling as a measure identity

Write Z_i for the physical receiving measure obtained from VLF2
with label i, and Z=Z_0+Z_1. Because both branches use the SAME
original continuous function U at the receiving physical base,

    ||U Z-Z_1||_TV
      <=int |U|dZ_0+int |U-1|dZ_1
      <=C_L[sqrt(E_U M_A)+D_1].                       (VLF6)

Thus the entire positive compact-threshold vertical component has
an actual immutable-label approximation, at the stated rate. This
is stronger than assigning a sign to a formal vertical derivative:
it is a total-variation estimate for the weighted positive flux.
It does not make the vertical component a mass-additive subcurrent
of the full horizontal-plus-vertical current.

Any specified common-observation BASE push preserves VLF4--6 if
the original physical base is kept as a mark. Its threshold
coordinate is unchanged. For each FIXED original profile, a
subsequent replacement by its observed-base value is legitimate on
a slightly enlarged compact: U is uniformly continuous there and
the positive vertical flux has bounded mass. This is unlike the
singular PV derivative in FVW, where bare continuity was not enough.
If the MC inverse identification is available, the limiting marked
value is U(G(y),r). Remove observation for each fixed profile
before taking a sharp-family limit; no uniform modulus across that
family is assumed. A source-time completed chart does not change
the actual physical-base mark in this statement.

## VLF4. A square-error refinement and a genuine stopped corollary

Suppose additionally that the receiver error is bounded on the
fixed compact,

    |U(t,x,r)-i|<=H_*,       (t,x,r) in J x A x [-L,L],

and put `D_2=int_(J x A)|U(t,x,u)-i|^2 dmu`. The sharp two-anchor
range supplies a uniform H_* on each such compact. This bound is
on the receiver only; no global velocity bound for U is assumed.

The explicit RHF kernel bounds also give

    W_L(r;u)/K(r-u)<=C_L(1+|u|),
    int_(-L)^L W_L(r;u)dr<=C_L|u|^(-sigma) for |u|>2L.  (VLF7)

For bounded u the first claim follows from the three small-distance
cases in FVW2; for |u|>2L it follows from
`W_L<=C_L|u|^(-sigma)` and the original receiving lower row.
The second follows from the same distant-departure estimate.

Split at any R>=max(2L,1). On |u|<=R, square the receiver/departure
triangle and use the first inequality in VLF7 for the jump term,
then VLF3 for the departure term. On |u|>R use the bounded actual
receiver error directly, avoiding an unproved departure tail.
With `M_0=int_(J x A)dmu`, the result is

    int |U(t,x,r)-i|^2 dZ
       <=C_L[(1+R)E_U+D_2+H_*^2 M_0 R^(-sigma)].      (VLF8)

For uniformly bounded H_* and M_0, and small E_U, choose
`R=max(2L,1,E_U^(-1/(1+sigma)))` to obtain

    int |U(t,x,r)-i|^2 dZ
                   <=C_L[E_U^(sigma/(1+sigma))+D_2].   (VLF9)

The zero-energy case follows by R tending to infinity. A genuine
pre-alive fidelity stop gives `D_2<=e_stop^2 M_0`, including its
explicit original source-compensator restoration. GSC's separate
ordinary-time square budget can instead pay D_2 without stopping.
The direct L1 theorem VLF4 is stronger than merely taking a square
root of VLF9 and is the principal positive-label result.

## VLF5. Exact remaining horizontal obligation

All statements concern the actual receiving physical base and the
positive vertical measure. They retain the chosen RHF gauge and
all true phase/current faces; no current boundary has been removed.
Multiplication by a threshold cutoff only restricts this positive
measure. Its derivative face in a current work identity remains a
separate term, paid by the appropriate FVW/BVW theorem, not by
claiming VLF controls arbitrary boundary variation.

An asymmetric horizontal pair term can sample a threshold between
two opposite-label velocities. BCI pays its mass and the original-U
trace at its two ENDPOINT velocities; VLF supplies linear
vertical-receiver measures. Neither estimate controls the product
of an unbounded second posterior density with that receiving error.
Thus this theorem does not label that intermediate horizontal
receiver, fix its signed work, or prove actual spatial overlap.

Dependencies: RHF's positive compact-threshold primitive and local
first-velocity occupation; FVW's weighted flux kernel calculation;
GSC's actual original-row energy and true original-profile stopping
budgets; and MRP/STE's original sharp-profile range. No phase density,
whole graph, changing row or different future law is assumed.
