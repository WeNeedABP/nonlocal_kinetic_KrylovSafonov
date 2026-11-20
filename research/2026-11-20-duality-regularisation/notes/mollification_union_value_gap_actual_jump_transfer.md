# Same-test union value gaps pay actual costate jump energy

Date: 20 November 2026. Author: `/root/kinetic_mollification`.
Identifier: **UJT34**.
Status: exact transfer from UCO's genuine finite actual law to
its SAME-test union value. It retains the full value deficit and
uses finite backward verification before passing values. No
infinite-rate process, new actual law, or union martingale
regularity is assumed.

Complete inputs: UCO34
**c4f8463fba3cdaf25e23a1486ad0afadf7c4086a** and audit
**67861dbc2ab043243cf3670ebed2a846a44b3d55**; GOC34
**b6a1c46483001788ec0759b01f75c2ca90599b78**; CAT34
**e5f2ec304ea9b05755a28c0a556ba523a565c88a**; CJE34
**32f9b1f0469358be3f714a0881cdf0391a7cb2a1** and its audit
**f762b1386ff9686d0da8f0dda1bae6d8ff05dfd6**; CTR34
**4342c8cd243cf1c2dd6b3fac1056c0e0a9a1689c**.

## 1. Fix the actual law, then enlarge only its comparison class

Fix one finite native box and classical source stage. Take the
actual finite-upper pair selected by UCO, with its first variations
f_i, multiplier tau, full source C_actual, and observed objective J.
Let Delta be its proved SAME-test unconstrained Lagrangian value
deficit. Thus

    0<=sup_(finite controls) sum_i E int_live
              [f_i-tau chi(L_q-L_k)F_i]
                       -(J-tau C_actual)<=Delta.          (U1)

All fields and tests in U1 remain frozen at this actual pair.
The supremum is over the product of separate-cohort finite
control classes; it does not reoptimize the posterior tests.

Choose nested finite annuli and finite upper bounds indexed by N,
eventually containing the actual row and every fixed finite
comparison. Let v_i,N be their bounded finite GOC value for these
same data, and psi_i,N=v_i,N-tau chi F_i. Then

    v_i,N increases pointwise to v_i,infinity,
    psi_i,N increases pointwise to psi_i,infinity.        (U2)

The true exit extension -tau chi F_i is identical for every N.
No physical process is sent to an infinite rate in U2.

## 2. Finite Bellman slack has exactly the available global price

For every N containing the actual row, finite GOC verification
along THAT actual law gives a nonnegative Bellman slack S_i,N:

    (Y+L_(q_i,actual))psi_i,N+g_i=-S_i,N,
    g_i=f_i+tau chi A_i-tau F_i,
    S_i,N>=0.                                           (U3)

The differential notation means the finite backward mild/Doob
identity. Integrate it on the actual history with its literal
exit. Since the finite value is no larger than the union value,
U1 gives the exact total price

    sum_i E int_live S_i,N dt
      =sum_i p_i v_i,N(0,z_i)-(J-tau C_actual)
                                                    <=Delta. (U4)

It is also nonnegative, since this finite comparison class
contains the actual policy. This is the missing payment one
must retain when using a comparison value on a merely
epsilon-optimal actual population.

The stopped finite value process now has drift -g_i-S_i,N.
All of CJE's semimartingale/jump arguments therefore apply with
the additional absolute variation price U4. They do not require
the actual policy to attain v_i,N.

## 3. Full actual-source energy passes to the union by Fatou

Let C_H be the actual complete stopped own-height occupation
budget, including frozen true exit heights. Define

    E_union=J+tau(C_H+1)+Delta+o_stage(1).                (U5)

The f_i pairing equals J by Euler's identity; |A_i| is bounded;
the full true exit is paid by C_H. With eta(r)=sqrt(1+r^2)-1,
the finite convex formula and U4 give uniformly in N

    sum_i int dt mu_i(t,dz) int q_i,actual(t,z,w)
       D_eta(psi_i,N(t,z+(0,w)),psi_i,N(t,z))nu(dw)
                                               <=C E_union. (U6)

Only the COMPARISON values vary with N. The physical source law,
its row, its full mark carrier, and its exit receivers are fixed.
Pointwise convergence U2 and continuity/nonnegativity of D_eta
therefore allow Fatou directly on this same carrier:

    sum_i int dt mu_i(t,dz) int q_i,actual(t,z,w)
       D_eta(psi_i,infinity(t,z+(0,w)),
                              psi_i,infinity(t,z))nu(dw)
                                               <=C E_union. (U7)

There is no need to identify a cadlag semimartingale version of
the union value to prove U7. The finite values have already
supplied the entire physical jump estimate.

For completeness, CAT's actual L1 collapse transfers as well.
Finite-annulus original-row references, contained for N large,
give v_i,N>=-C tau eta_N, eta_N->0 uniformly on this fixed box.
Thus the time-integrated negative part of psi_i,N is at most
C tau C_H+o_N. Summed verification U3--4 bounds the summed
signed live means above by C E_union; its initial summed value
is J-tau C_actual plus at most Delta and the vanishing own birth.
Stopped full-height Dynkin gives C_actual>=-C_struct-o_stage.
Adding twice the negative part, and then using Fatou in N,
proves

    sum_i int dt int |psi_i,infinity(t,z)|mu_i(t,dz)
                                               <=C E_union. (U8)

Finally CJE's numerical truncated-square inequality and the
same actual lower row give, for every fixed R,

    sum_i int dt int_(|v|<=R)mu_i(t,dx,dv)
       int_(|u|<=R) min(|psi_i,infinity(t,x,u)|^2,1)du
                                               <=C_R E_union. (U9)

All displayed union conclusions are on the original finite
actual policy selected before U1, with its value deficit visible.

## 4. What this closes and what remains

CTR's compact-source trace can now be combined with U8--9 on
the SAME UCO actual law, rather than being compared to CAT's
different attained GOC optimizer. This removes that finite-value
versus union-value interface. No generic posterior or carrier
transfer is involved.

For a fixed allowance, the available error is O(alpha)+Delta.
For the growing allowance d_alpha it is O(alpha d_alpha)+Delta.
Neither is automatically smaller than THP's common level
alpha^2 d_alpha^2. In particular U7 does not justify discarding
that level. A separate original-source argument must still
exclude or pay it, and an initial-time point trace must retain
its own boundary layer. No target closure is claimed.
