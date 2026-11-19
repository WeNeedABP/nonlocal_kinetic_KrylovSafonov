# A weighted forecast overlap margin and irreversible stopped source loss

Date: 19 November 2026 UTC. Author: `/root/alternative`.
Identifier: **WFM32**, version 1.
Status: proved refinement of the SHF/SFS actual-history ledger. It
does not estimate the original conditional curvature defect from
above and does not resolve the unrestricted target.

This note answers two precise questions about the new scalar gate.
First, the receiving comparison can avoid a velocity-tail cutoff by
using a fixed smooth positive velocity weight. Second, small-time
continuity or optional time selection does not by itself make the
net defect small enough: the honest first-height stop preserves
every height-exit loss at all later horizons.

Sources read completely: SHF32,
`native_single_hinge_first_exit_forecast_source.md`,
`e2c12a59e6c07b3407c1b06bbd38066a7c866f74`; SFS32,
`alternative_separate_forecast_first_exit_source.md`,
`504fa52392d61ce52a0a3d96ffe4b67ec7a01015`, and its independent
audit `2a883058844c9d7561bd2337c7f9b908a676627d`; FCF32,
`84cefccbfd835d4aa7301ec3c83b4af1eb631d1d`; and the full NDF
source at `0f184cb691962419934f90accfa723bed27e1a36`, specifically
its complex Fourier measure bound retaining terminal velocity.

## 1. A fixed weighted original-position measure

Use either one actual common forecast row or the two separately
constructed actual forecast rows. The same physical coordinate is
`Y=X+(T_*-t)V`, with `0<=t<=T<T_*`, and every row has the fixed
full stable bounds ell,U. Keep each conservative law after its
honest height/source stop exactly as in SHF/SFS. Let p_i be the
positive initial weights, and choose

    psi(v)=(1+|v|^2)^(-(d+sigma)/2).                  (WFM1)

For any fixed positive observation time, the ORIGINAL-position
measure

    p_i E_i[psi(V_t) 1_{X_t in dx}]

has a continuous density with a structural first-derivative bound.
Here is why the stronger terminal-velocity version of NDF pays the
weight, rather than an unproved phase-density assumption.

In the exact forecast chart put `A=X/tau`, `tau=T_*-t`. NDF's
Fourier transform in A is a complex measure in terminal Y whose
TOTAL VARIATION is bounded by an integrable exponential in the
Fourier frequency, uniformly after a fixed positive elapsed time.
The same is true after multiplication by any fixed polynomial in
frequency. Banach-valued Fourier inversion therefore gives the
joint law in the form

    Law(A_t,Y_t)(da,dy)=da F_t(a,dy),                 (WFM2)

where F_t and its first A derivatives are bounded continuous maps
into the Banach space of finite signed measures with its TV norm.
F_t(a,.) is nonnegative for every a: it is nonnegative almost
everywhere by the measure identity, and the positive cone is closed
under TV-continuous limits. This is an A-density with a MEASURE
in Y, and does not assert a Lebesgue density in Y or full phase.

Since original `V=Y/tau-A`, the weighted original-position density
is exactly

    p_i tau^(-d) int psi((y-x)/tau) F_t(x/tau,dy).      (WFM3)

The bounded first derivatives of psi and the TV bounds in WFM2
justify differentiating this expression. Thus its C1 constants
are uniform over the actual allowed forecast families on every
fixed positive-time observation interval.

Each weighted law also has uniformly positive mass in every fixed
open spatial ball, over the fixed compact initial-anchor set. One
may use NDF's bounded velocity tube directly. Alternatively combine
its uniform spatial-ball probability with the uniform upper-row
velocity moment bound, choose a large terminal velocity radius for
that ball, and use the strictly positive minimum of psi there.
This is only a support argument; no velocity cutoff enters the
receiver comparison below.

The FCF compactness argument now applies to these subprobability
densities. On, for example, `J_T=[T/2,T]`, their conservative
time-retaining weighted original-position measures have common
mass at least

    m_psi(T)>0.                                      (WFM4)

Its dependencies are the structural row data, fixed forecast/chart,
initial compact and positive tag weights, and T. It is uniform
over the two rows, even when they differ. This proof asserts
positivity for each FIXED T; it does not supply a favorable power
law lower bound as T tends to zero.

## 2. A single receiving ball pays all source velocities

Fix any bounded receiving velocity ball B of positive volume.
For every u in B and every v,

    q_i(t,Y,u-v)|u-v|^(-d-sigma)>=c_B psi(v)           (WFM5)

for a fixed `c_B>0`, apart from the irrelevant point u=v where the
stable density is singular. Indeed
`|u-v|<=C_B(1+|v|^2)^(1/2)` and `q_i>=ell`.
Before the height stop, the bad receiver set is separated from the
sender by continuity at each classical state, so no infinite
zero-mark count is introduced by using B.

Let

    b_i(t,x)=Leb{u in B:H_i(t,x,u)<=1-eta_h},

and let sigma_i^psi be the WEIGHTED actual original-position
occupation on J_T while alive, with no velocity restriction. SHF's
full first-bad-receiver compensator and WFM5 give

    sum_i int b_i sigma_i^psi <=c_B^(-1) p_h(T),
    p_h(T)=sum_i p_i P_i(tau_(h,i)<=T,
                         tau_(h,i)<=tau_(B,i)).       (WFM6)

Because `H_0 H_1=0` and `1-eta_h>0`, `b_0+b_1>=|B|` pointwise.
Hence

    |sigma_0^psi wedge sigma_1^psi|<=C_B' p_h(T),
    C_B'=1/(c_B |B|).                                (WFM7)

Every expectation and compensator is under the same actual law
used for that hinge's source. This does not transfer a budget from
an old original-row occupation.

Since psi<=1, passing from the conservative weighted occupations
to the alive ones removes at most

    T[p_h(T)+p_B(T)],
    p_B(T)=sum_i p_i P_i(tau_(B,i)<=T).

The common part of two submeasures loses at most the total removed
mass. Combining with WFM4 and WFM7 yields the quantitative margin

    p_h(T) >= [m_psi(T)-T p_B(T)]_+/(C_B'+T).         (WFM8)

There is no hidden source velocity radius whose tail probability
or receiver constant must be chosen after a tiny overlap. The
positive function m_psi(T) is the remaining communication scale.

## 3. The exact source debt necessary at that horizon

For either actual scalar selector, write D(T) for its frozen-history
net debt on the restriction of THAT law to `[0,T]`: SHF's D_one or
SFS's D_sep. Let e_reg(T) be its paid smoothed-sign error. The exact
stopped Dynkin identity and the true exit value give

    D(T)+e_reg(T)
       >=eta_h p_h(T)-beta_j-s_j T.                  (WFM9)

Consequently the same actual history obeys

    D(T)+e_reg(T)
       >=eta_h [m_psi(T)-T p_B(T)]_+/(C_B'+T)
                                        -beta_j-s_jT. (WFM10)

Equivalently, to obtain a contradiction from an UPPER source estimate
at T, the sum `beta_j+s_jT+D(T)+e_reg(T)` must be smaller than the
positive right-hand communication margin before those source terms
were subtracted. For any fixed T, an upper estimate tending to zero
in the native order is sufficient, however small m_psi(T) is.

A mere small-time estimate `D(T)=o(T)` is not enough without a
quantitative comparison with m_psi(T). Positivity of m_psi(T) at
every T does not imply that it decays more slowly than a proposed
power of T. The NDF compactness/full-support argument alone cannot
be read as such a lower rate. This is the precise place where a
short-time source improvement must be compared with communication,
rather than being declared sufficient from continuity at birth.

## 4. Honest stopping prevents later cancellation of an exit loss

Work on ONE constructed law on a fixed maximal horizon H. Its
causal scalar selector depends on the current marginal, not on a
terminal B term; restriction to an earlier time uses the same row
and the same honest stops. For `0<t<=T<=H`, every height exit
counted by p_h(t) has its stopped own hinge deficit at least eta_h
at ALL later observation horizons. Thus the exact same calculation
strengthens WFM9 to

    D(T)+e_reg(T)>=eta_h p_h(t)-beta_j-s_jT.           (WFM11)

The native source rate tends to zero, so a fixed positive earlier
height-exit mass forces a persistent positive net source debt at
every later fixed horizon. One cannot remove that debt merely by
choosing a favorable later optional or deterministic observation
time and invoking boundedness of the hinge. The first-height stop
is precisely what retains the lost mass.

This does not preclude a NEW argument showing that p_h(t) stays
small on the actual history by using the original positive reserves.
It does show that optional sampling or averaging times supplies no
such estimate automatically. WFM10 is a necessary lower margin
under the hypothetical native counterfamily, while the missing
mathematics is still an incompatible original-source upper bound.

The original sharp target remains open. The refinement removes a
velocity-tail bookkeeping parameter and identifies the exact
short-time/optional-stopping comparison without solving the live
conditional curvature problem.
