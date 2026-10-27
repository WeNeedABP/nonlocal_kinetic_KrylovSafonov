# A future-focus majority decoder has a compulsory original velocity-energy cost

Date: 2026-10-26. Author: `/root/clock_hessian/general_prior_passive`.
Status: proved specified-decoder estimate, retaining the original path and same-position receiver measure. It is not a general correlated-memory obstruction.
Input: actual spatial majority occupation MCO, `spatial_majority_code_occupation_bound_20261026b.md`, frozen `b5a5796fbb593969bec8b6c846eb99c8d9e76035`. The fixed-receiver coercivity is the same original-kernel mechanism used in SRE; it is re-derived below.

## FBE1. A bank of arbitrary future foci reduces to one common chirp at fixed receiving velocity

Let an actual scalar kinetic law with the original even stable bounds be stopped at zeta<=T<=1 inside a fixed bounded phase rectangle. Retain all original microscopic jumps. Let positive real spatial frequencies satisfy `lambda_(j+1)>2lambda_j` and `lambda_1>=Omega>0`. Choose arbitrary focal ages T_j and phases theta_j, and define

    S_N(r,x,v)=sum_(j=1)^N
          -cos(lambda_j[x-(T_j-r)v]+theta_j).        (FBE1.1)

The foci may be different for every digit; no common two-torus or independence assumption is imposed. Let `g_N in [0,1]` be any measurable decoder supported where `S_N>bN`, with a fixed b>0. A smooth threshold of S_N/N is permitted.

Fix a bounded receiving velocity u. Then

    S_N(r,x,u)=sum_j -cos(lambda_j[x+r u]
                                     +theta_j-lambda_j T_j u).

Every digit uses the SAME regular pure-position chirp `psi_u(r,x)=x+r u`. The remaining phases are constant in r, although they may be arbitrarily large. The chirp constants are uniform for u in a fixed bounded interval and do not depend on the focal ages T_j. MCO therefore gives

    E integral_0^zeta g_N(r,X_r,u)^2 dr
       <=C_b (E zeta)/N+C_b Omega^(-eta)/N^2.      (FBE1.2)

Integrate against any fixed probability density H(u) supported in that bounded interval. The same estimate holds for the ORIGINAL source occupation followed by this virtual receiver mark:

    B_N:=E integral_0^zeta integral H(u)
                         g_N(r,X_r,u)^2 du dr
       <=C_b (E zeta)/N+C_b Omega^(-eta)/N^2.      (FBE1.3)

No new kinetic path is launched, no position or time measure is changed, and no receiving-law domination is assumed. This is a test on the same occupied `(r,X_r)` bases.

## FBE2. The original stable lower bound pays receiver discrepancies

Suppose alive source velocities satisfy `|V_r|<=R_s`, H is supported in `|u|<=R_h`, and H has finite supremum norm. For any bounded field F,

    integral H(u)|F(r,x,u)-F(r,x,v)|^2 du
       <=C integral K(r,x,v,v+w)
                     |F(r,x,v+w)-F(r,x,v)|^2 dw
       =C Gamma_K F(r,x,v),                       (FBE2.1)

for `|v|<=R_s`. Indeed `|u-v|<=R_s+R_h`, so the stable lower bound dominates a positive constant times Lebesgue measure on the receiving support. The constant depends only on lambda,sigma,R_s,R_h and ||H||_infinity. Both velocity ranges can be fixed strictly inside the target cylinder.

For the decoder itself, write

    M_N=E integral_0^zeta g_N(r,X_r,V_r)^2 dr,
    E_N=E integral_0^zeta Gamma_K g_N(r,X_r,V_r) dr.

The square triangle inequality, (FBE2.1), and (FBE1.3) give

    M_N<=2C E_N+2B_N.                              (FBE2.2)

Hence any such future-focus bank decoder which is high on a fixed positive amount of actual occupation has an original jump-energy cost bounded below by a fixed positive amount, uniformly as N grows. This permits arbitrary departure and recovery; it is not a path-residence estimate.

For smooth finite N the energy is the ordinary full original integral. For an indicator decoder it may be infinite, in which case the same nonnegative inequality remains valid.

## FBE3. Exact interface to an actual low-energy color

Let `0<=F<=1` be another field, such as an actual solution color. Define

    M_F=E integral_0^zeta F(r,X_r,V_r)^2 dr,
    E_F=E integral_0^zeta Gamma_K F(r,X_r,V_r) dr,
    A_H=E integral_0^zeta integral H(u)
                    |F(r,X_r,u)-g_N(r,X_r,u)|^2 du dr.

Applying (FBE2.1) to F and then comparing its RECEIVING values with the decoder gives

    M_F<=2C E_F+4A_H+4B_N.                         (FBE3.1)

Thus small original energy and a small receiving-state approximation error cannot coexist with a positive high-color occupation and this bank architecture. This states the needed approximation under the correct same-position receiver measure; it does not substitute accuracy only at occupied phase points.

There is also a useful diagnostic from current-state accuracy alone. Put

    A_src=E integral_0^zeta |F(r,X_r,V_r)-g_N(r,X_r,V_r)|^2 dr.

Then `M_N>=M_F/2-A_src`, and (FBE2.2) yields

    E_N>=c M_F-C A_src-C B_N.                      (FBE3.2)

Since `Gamma g_N<=2Gamma F+2Gamma(g_N-F)`, an accurate current-state bank decoder for a low-energy F must have a LARGE energy discrepancy from F:

    E integral Gamma_K(g_N-F)
             >=c M_F-C A_src-E_F-C B_N.           (FBE3.3)

Small current-state L2 error therefore does not make this decoder an energetically valid replacement for the true color. Fast departures and recovery can occur on receiving states carrying little instantaneous occupation mass.

For a population near color one, if `d=E integral(1-F)^2`, the elementary inequality `1<=2F^2+2(1-F)^2` gives `M_F>=E zeta/2-d`. Consequently any independently proved small near-extremal source/energy budget can be inserted into (FBE3.1); what remains necessary is a bound on A_H. Such a bound is not established by current-state classification alone.

## FBE4. Exact limitation

The focus bank may be incommensurate and need not descend to one fixed phase torus, so this estimate addresses a different architecture from JRC/RFJ. It controls an explicit high-confidence majority decoder and its ORIGINAL velocity energy. A true posterior or solution color can differ from that decoder on sparsely occupied receiving states and use those states to preserve or recover the label. This possibility is explicitly retained through A_H and the energy discrepancy in FBE3.

The estimate neither proves a general receiving-state approximation nor rules out all correlated future-focus banks. It identifies a concrete energy obligation that a proposed small-source, small-energy realization of this decoder must satisfy. The complete target remains open.
