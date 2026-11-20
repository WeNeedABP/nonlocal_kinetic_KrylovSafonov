# Actual mark activity from killed velocity and the full height exit budget

Date: 20 November 2026. Author: `/root/duality_bridge`.
Identifier: **KAB34**.
Status: exact actual-row, actual-source estimate on a fixed live
velocity compact. No new control constraint or phase-density
conclusion is introduced.

Complete input KVC34
**0d6ed1f763eed074e3edb7b51440e6dca69327f8**, independently
audited at **6d803c605fd4214322f42dfec3825732b43edadd**;
corrected FHC34 **4e89321a2d1c99c9826a5cf43dd8fa05b2bf1a82**;
OHC34 **e38bb658a7c8500fd45cbc5ada16245785c23a00**; DCC34
**813ea29d621ab081a8ae44ffb27cabaed1ffaf48**. The estimate also
applies to the newly constructed GOC law when its full source
constraint supplies the same true exit budget. No NCB resource is
assumed.

## 1. Exact small-mark activity, including exiting receivers

Let one actual even-row kinetic law be stopped at tau, with
every live velocity satisfying |V_(t-)|<=V_*. Take V_*>=1.
Its row q may be history dependent and may have an arbitrarily
large finite upper bound. All rates below are the original actual
rates, not a selected subset of marks. Write E(t,w) for the
predictable event that w causes the true exit.

The martingale part M of the killed velocity in KVC has jumps

    a(t,w)=w 1_(E^c)-V_(t-)1_E,
    E[M]_T<=9V_*^2.

Consequently its predictable bracket gives

    E int_0^(T wedge tau) int_(E^c) |w|^2 q nu dt
                                            <=9V_*^2.     (KAB1)

Every surviving mark has |w|<=2V_*. For the exiting marks in
that ball, retain the real exit event and use its compensator:

    E int_0^(T wedge tau) int_(E, |w|<=2V_*) |w|^2 q nu dt
           <=4V_*^2 P(jump exit by T)<=4V_*^2.             (KAB2)

Adding them proves the actual full small-mark bound

    E int_0^(T wedge tau) int_(|w|<=2V_*) |w|^2 q nu dt
                                            <=13V_*^2.    (KAB3)

This is a bound on the physical mark measure itself. Its proof
does not infer it from an upper bound on q, nor replace a true
large receiving velocity by a bounded one in a source identity.
The cemetery replacement is used only to obtain the separate
bounded martingale bracket in KVC.

For an initial subprobability of mass m, the right sides acquire
the factor m. Summing over two separate cohort laws therefore
keeps the displayed constants when their initial masses sum to one.

## 2. Large marks and a literal coercive exit height

Suppose a nonnegative literal own field F obeys, on all possible
receivers before T,

    F(t,x,v)>=c_P |v|^beta-C_P,
    0<beta<min(1,sigma),                              (KAB4)

and the TRUE stopped exit value has the numerical bound

    E[F(tau,Z_tau) 1_(tau<=T)]<=B_exit.                (KAB5)

The flight-frame P used in FHC/OHC supplies KAB4: its norm
includes v, and the bounded time interval does not weaken that
lower bound. The native H_i are nonnegative, so F_i=H_i+P
inherits it globally, including original far receivers.

Every |w|>2V_* mark exits. At its true receiver,

    |w|^beta<=|V_tau|^beta+|V_(tau-)|^beta
                <=c_P^(-1)(F(tau,Z_tau)+C_P)+V_*^beta.

Compensation of that actual first exit, including its entire
receiving value, gives

    E int_0^(T wedge tau) int_(|w|>2V_*) |w|^beta q nu dt
       <=c_P^(-1)(B_exit+C_P)+V_*^beta.                (KAB6)

No hypothetical moment of the un-stopped process is used. A
continuous exit does not enter the left side; retaining it in
KAB5 only increases the available right side.

For the weighted full-height source in FHC/OHC/GOC, let the
resource horizon be T_* and let T<=T_*-Delta, Delta>0. The
proved stopped occupation bound is

    E int_0^T_* F(s wedge tau,Z_(s wedge tau)) ds<=B_H.

An exit by T contributes its frozen true height for at least
Delta physical time. Thus KAB5 holds with B_exit=B_H/Delta.
The source allowance, the original source bound, and all native
stage errors remain exactly those of that law. In particular
this argument does not import a W-square or inverse-power birth
budget from a different auxiliary law.

## 3. A uniformly finite receiving flux at each fixed core or box

Combining KAB3 and KAB6 yields

    E int_live int [|w|^2 1_(|w|<=2V_*)
                    +|w|^beta 1_(|w|>2V_*)] q nu dt
       <=13V_*^2+c_P^(-1)(B_H/Delta+C_P)+V_*^beta.    (KAB7)

The bound is uniform in the enlarged finite upper row U. For
any fixed annulus rho<=|w|<=R, it implies a uniform total
accepted-rate bound on that annulus. More explicitly,

    E int_live int_(rho<=|w|<=2V_*) q nu dt
                                      <=13V_*^2 rho^(-2),
    E int_live int_(|w|>R) q nu dt
                <=C R^(-beta) for R>=2V_*.           (KAB8)

These are actual-source estimates; the receiving velocity may
still have an arbitrarily large single exit. The weighting in
KAB7 is needed and cannot be replaced by an unweighted total
small-jump rate.

The estimate can be used to extract finite weighted jump-flux
subsequences at a fixed live compact. It does not, by itself,
identify a limiting controlled path or rule out a concentration
of small-jump quadratic activity into a local diffusion term.
The constants grow with the native box or with the chosen hard
core. Therefore this note does not assert a uniform bound after
the box expands, Aldous/J1 tightness, or a generic adjoint
phase-space Lq estimate. Its concrete content is the previously
unassumed, original-rate activity estimate KAB7.
