# A future buffer leaves only one paired signed core test

Date: 2026-11-09. Author: /root/paired_trace.
Abbreviation: ARFB. Status: **WRITTEN PAIRED SIGNED NECESSARY DEBIT; independent audit requested.**

This addendum improves ARSC's prefix criterion when the source is available through a fixed future buffer. It pays the useful annular receiving mass using one signed time test. Only the SUM of the two tested original core collisions needs a lower bound; individual prefixes and absolute curvature are not required. That lower bound remains unproved for general native profiles.

ARSC is frozen at `annular_receiver_signed_core_fan_criterion.md`, blob `b9df4e5e82114ded81e061d203e6d049b766df6c`. Its absolutely continuous mollified-fan source measure, full tails and initial-seed order are retained unchanged.

## 1. Fixed source and observation intervals

Take

    0<T_0<T_1<T_2,
    E=(T_0,T_1) x B_J,
    Delta_01=T_1-T_0.

Use ARSC's original nonnegative profiles and source bound through T_2, with the actual fan positions x_i+y+t v retained for the ENTIRE interval [0,T_2]. Keep

    V>(J+M_0+delta_*)/T_0,
    R>V+r,
    m_(r,rho)=|B_r|-2|B_rho|>0,
    beta=Lambda |S^(d-1)|rho^(-sigma)/sigma.

The future margin T_2-T_1 is fixed before the native index. All original source and receiving compacts include that margin. For the same normalized initial spatial mollifiers eta_i, write H_i(t), C_(i,rho) and P_(i,rho,R) as in ARSC.

Define the nonnegative time test

    psi(t)=[exp(beta(T_2-t))-1]/beta,
    -psi'(t)-beta psi(t)=1,
    psi(T_2)=0,
    psi_1:=psi(T_1)>0.                                (ARFB1)

Also put

    Psi=int_0^(T_2)psi(t)dt
         =[exp(beta T_2)-1-beta T_2]/beta^2.

## 2. Exact signed original-core identity

ARSC5 gives, almost everywhere on the absolutely continuous source measure,

    H_i'(t)+(lambda/2)Pbar_i(t)
       <=S|B_V|+beta H_i(t)-Cbar_i(t),                (ARFB2)

where Pbar_i and Cbar_i are the same eta_i(y)dv averages on the actual straight receiving fan.

Define one SIGNED quantity for each color:

    K_i^psi=int_0^(T_2)psi(t) Cbar_i(t)dt.              (ARFB3)

Multiply ARFB2 by psi and integrate. The terminal height face vanishes because psi(T_2)=0; the initial face is kept exactly. Using ARFB1 gives

    int_0^(T_2)H_i(t)dt
       +(lambda/2)int_0^(T_2)psi(t)Pbar_i(t)dt
       <=psi(0)H_i^0+S|B_V|Psi-K_i^psi
       =:A_i.                                        (ARFB4)

For every admitted finite field, A_i is nonnegative because its left side is nonnegative. No positive part of K_i^psi has been taken, and no signed contribution has been discarded.

Since psi>=psi_1 on the observation interval,

    int_(T_0)^(T_1)H_i(t)dt<=A_i,
    int_(T_0)^(T_1)Pbar_i(t)dt
                                   <=2A_i/(lambda psi_1). (ARFB5)

These are the two quantities actually needed for common receiving-cylinder integration. No uniform bound on H_i at every intermediate time or on a core primitive at every prefix is necessary.

## 3. Common receiving geometry and the paired signed debit

At each (t,x) in E and each (y_0,y_1), remove the rho-balls around

    v_i=(x-x_i-y_i)/t

from B_r. As in ARSC, the remaining common receiving set has measure at least m_(r,rho), and its original receiving mass is bounded by

    R^(d+sigma)P_(i,rho,R)(t,x,v_i)
                                  +2|B_r|h_i(t,x,v_i).

If the original complementarity inequality h_0+h_1>=alpha^(-1) holds on E x B_r, the two normalized y averages, the change x=x_i+y_i+t v and ARFB5 give

    Delta_01 |B_J|m_(r,rho)/alpha
       <=C_ARFB(A_0+A_1),

    C_ARFB=T_1^d
              [2R^(d+sigma)/(lambda psi_1)+2|B_r|].   (ARFB6)

Substitute the EXACT signed A_i from ARFB4. The necessary debit is

    -(K_0^psi+K_1^psi)
       >=[Delta_01 |B_J|m_(r,rho)/C_ARFB]alpha^(-1)
          -psi(0)(H_0^0+H_1^0)-2S|B_V|Psi.           (ARFB7)

Consequently a uniform lower bound

    K_0^psi+K_1^psi>=-C                              (ARFB8)

would close this finite-locus communication criterion. This permits cancellation between times, increment directions, and the two colors. It is strictly less demanding than individually controlling every negative prefix or every absolute curvature contribution.

The constants retain both rho and the future margin. In particular psi_1 tends to zero when T_1 tends to T_2, and the receiving constant in ARFB6 then diverges. No zero-buffer conclusion is claimed.

## 4. Essential sources, initial seeds and the native order

The weight eta_i(x-x_i-tv) makes the source measure absolutely continuous in all physical phase variables. ARFB2 is therefore integrated from the original essential source without choosing an exceptional row representative. The time test is deterministic and smooth; no anticipatory selection or stochastic law change occurs.

An actual one-fiber seed supplies a narrow eta_i at each finite classical field by the continuity argument in ARSC Section 5. The width can tend to zero and does not enter ARFB6--7. The missing lower bound ARFB8 must concern these SAME chosen mollified fan measures with a constant independent of their widths and of the native index. A budget from an actual selected law or from another fan is not a substitute.

All radii, source/receiving regions, rho, observation times and the future buffer are fixed before the native limit. Every full tail is retained in the source, with only its nonnegative contributions discarded in deriving ARSC5.

## 5. The cancelling saddle is a required consistency test

SCC and TAS have zero full original collision and bounded global profile height. Their signed core is therefore minus their bounded tail outside rho, so ARFB3 is uniformly bounded even though their absolute core curvature can diverge.

For the exactly complementary TAS pair with the SAME initial anchor and the SAME mollifier, the stronger cancellation is literal:

    C_(0,rho)+C_(1,rho)=L_core(2M)=0,
    K_0^psi+K_1^psi=0.                                (ARFB9)

This example has fixed complementary height, not a native alpha-to-zero family. It verifies that ARFB does not charge the irrelevant signed-cancelling curvature isolated by TAS. Its explicit actual communication in SAO is consistent with ARFB9.

In a native pair the useful initial anchors and their fan measures can differ. The sum identity for h_0+h_1 at a common source does not directly cancel ARFB3 on those different measures. Establishing a legitimate common-source or signed source-to-current representation is the exact remaining task.

References:

- ARSC: `annular_receiver_signed_core_fan_criterion.md`, blob `b9df4e5e82114ded81e061d203e6d049b766df6c`.
- TAS: `transport_aligned_saddle_fan_curvature_obstruction.md`, blob `48975e8b05bb4e0d80439146d27d3e27dba9b5bb`.
- SAO: `transport_aligned_saddle_actual_occupation.md`, blob `449fc05319ae611154f029e2078d4925fbb7b1f9`.

No historical source or shared navigation file was modified.
