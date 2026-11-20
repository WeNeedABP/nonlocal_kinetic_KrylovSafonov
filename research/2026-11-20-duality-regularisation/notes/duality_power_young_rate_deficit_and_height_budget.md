# The power-Young row has a finite deficit rate and an explicit height cost

Date: 20 November 2026. Author: `/root/duality_bridge`.
Identifier: **PYG34**.
Status: exact addendum to PYR34. The finite height budget is established; its dependence does not close the shrinking-age/source problem.

The reviewed PYR34 source remains unchanged at **5992b3413edfc683ba03bc8eb31ed1b5f5eef694**, with independent audit **15bb395063c877537cd15fb635b3e05d838c7f10**. This note records a further calculation discussed independently with `/root/native_challenge`, including the same sender loss obtained by adding a negative linear own-height penalty.

## 1. Deficit of the selected rate

Retain PYR's notation and p<=exp(-1). Its selected row is

    q_Y=k min(1,s^((p+1)/p)),  q_p=max(lambda p,q_Y).

Since k>=lambda, both q_Y and q_p are at most k. PYR7 and the inequality 1-s^m<=m(1-s) for 0<=s<=1 imply

    0<=k-q_p<=k-q_Y
       <=C min(1,|w|^2/[p h^(2/sigma)]).          (G1)

Integrating the ORIGINAL stable mark measure gives the finite deficit rate

    R_def(t,z):=int [k-q_p](t,z,w)nu(dw)
                            <=C p^(-sigma/2)/h.  (G2)

For the valid one-row age-band selector of PYR14, the same bound holds with h0 in place of h. It is not a bound uniform as h0 tends to zero.

## 2. A genuine own-height Gronwall estimate

Let H>=0 globally and suppose the original classical field satisfies

    (T+L_k)H<=A.

At every source,

    delta_w^2H>=-2H(source),
    L_(q_p-k)H<=R_def H(source).

Consequently

    (T+L_qp)H<=A+R_def H.                         (G3)

On any actual realization with R_def<=R0, stopped Dynkin and global nonnegativity give

    E H(t wedge tau,Z_(t wedge tau))
       <=e^(R0 t)E H(0,Z0)+A(e^(R0 t)-1)/R0,     (G4)

with the continuous value At when R0=0. The crossing value is retained. In particular, for a height exit at M0,

    P(height exit by T before other stop)
       <=[e^(R0 T)E H(0,Z0)+A(e^(R0 T)-1)/R0]/M0. (G5)

This is an actual finite height estimate for the changed row, rather than an invocation of GST's constraint on another law.

For the finite-band classical construction used in the repository, one may apply the selector only on the controlled annulus and keep the constant baseline outside it. The exterior difference from k then need not have finite jump RATE. It is handled by the original classical absolute-curvature source debt, not by G2. With that retained debt epsilon_j, G3 has A+epsilon_j in place of A. At every fixed p,h0,alpha this error is removed first as prescribed. No all-mark martingale-problem existence or uniqueness is inferred merely from the measurable row formula.

## 3. The linear penalty has the same cost

Subtracting a positive multiple gamma of the extra own-height drift from the source-subtracted current gives the additional term

    -gamma L_(q_p-k)H
       =gamma/2 int (k-q_p)delta_w^2H nu
       >=-gamma H(source)R_def.                  (G6)

The complete receiver contribution is nonnegative; the surviving debit is the source value. On a height core H<M0 its uniform price is

    C gamma M0 p^(-sigma/2)/h,

or C gamma M0 p^(-sigma/2)/h0 after fixed-band aggregation. Thus adding a linear height term does not automatically retain PYR's small p^(1-sigma/2) error. To pay a hard removal of order-one mass through that term, gamma M0 cannot at the same time be silently sent to zero.

## 4. The remaining parameter obstruction

For a fixed positive band, G4 is finite and independent of alpha after the classical passage. However the available upper bound has the displayed exponential dependence on p^(-sigma/2)/h0. Choosing M0 from that bound to make G5 small then feeds into the native core separation exp(-C M0). The fixed band needed to localize all negative current in FHK is correspondingly much smaller. This is a limitation of these sufficient estimates, not a lower bound on the actual height cost.

This does not prove that every improved parameter argument fails. It shows precisely why the presently available UNIFORM deficit-rate bound cannot simply be inserted into FHK while retaining the same h0. A source-weighted rate deficit, an additional signed cancellation, or a different native source mechanism is needed. No complete source-compatible PYR law/rectangle is claimed.
