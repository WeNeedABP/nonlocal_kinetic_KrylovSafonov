# Nonstrict logarithmic Brownian costs are also obstructed

Date: 2026-10-26. Author: `/root/clock_hessian`.
Inputs: BCP `brownian_high_contrast_cost_polarity_20261026b.md`, c84aa4689a90b9a46fbc0cd85a5e345d3dc3c80d; NBC `brownian_nonstrict_coercive_cost_obstruction_20261026b.md`, 4e1936078de8914c01d767953258bc588e52492d, both read completely.
Status: proved Brownian analog extension; independent audit requested. No stable-jump or target no-go conclusion is asserted.

## BLC1. Statement

Retain BCP's rho(Y,W)=|Y|^(1/3)+|W| and its fixed interval radius eps_*>0. Let I be any nonempty closed interval in [1-eps_*,1+eps_*]. There is no function H, C1 in Y and C2 in W with continuous derivatives off the joint origin, such that for constants k>0 and C_H<infinity,

    |H(Y,W)-k log rho(Y,W)|<=C_H,                 (BLC1)
    inf_(q in I)[W H_Y+q H_WW]<=0                 (BLC2)

at every off-origin point. No homogeneity or positivity of H is assumed. This treats logarithmic profiles directly and does not require a nonzero limiting power exponent.

## BLC2. The polarity potential gives all negative logarithmic moments

For any predictable coefficient q taking values in I, BCP's nonnegative potential P satisfies E P(Z_tau)<=P(z0) up to inner/outer/time stops. Its uniform origin polarity and bounded-variance nonexplosion allow the inner radius to decrease and the outer radius to increase. For EACH fixed controlled law, paths on a fixed compact time interval stay a positive distance from the origin almost surely: continuity plus absence of an origin hit gives that property. Fatou therefore gives for every T>0

    E P(Z_T)<=P(z0),
    E rho(Z_T)^(-p)<=P(z0)/c_P.                  (BLC3)

The constants are independent of q and T. No convergence of different controlled laws is used.

For each fixed integer j>=1, sup_(0<r<=1) r^p|log r|^j is finite. Hence

    E[log_- rho(Z_T)]^j<=C_(j,p)P(z0)/c_P        (BLC4)

uniformly in q,T. Positive logarithmic moments at fixed T are uniformly bounded by the Brownian moment estimates in NBC3. Combining with (BLC1),

    E|H(Z_T)|^2<=C_T^2                           (BLC5)

uniformly over all q in I, for each fixed T.

There is a uniform lower growth bound. NBC's second/fourth-moment argument supplies c0>0 with

    P(|W_T|>=sqrt(q_min T))>=c0,

for all sufficiently large T, independently of q. Since rho>=|W|, (BLC4) with j=1 implies

    E log rho(Z_T)>= (c0/2)log T-C0,
    E H(Z_T)>= (k c0/2)log T-C1.                 (BLC6)

C0,C1 depend on the fixed starting point and the fixed structural/cost constants, but NOT on T or on the selected coefficient. Thus the expected H-value grows without bound for every admissible control family.

## BLC3. Smooth annular near-minimizers and the signed inner boundary term

Assume (BLC2). Fix a nonzero start, a time T, an inner radius 0<r_in<min(rho0,1), an outer radius R>rho0, and a generator error epsilon_gen>0. The tanh-switch and positive mollification construction of NBC2 gives a smooth globally Lipschitz q with values in I such that

    W H_Y+q H_WW<=epsilon_gen,
                                      r_in<=rho<=R.

The construction uses the finite Hessian bound only on this fixed annulus. Stop its ordinary SDE at tau, the minimum of T and the first inner or outer hit. The stopped H is bounded, so Ito gives

    E H(Z_tau)<=H(z0)+epsilon_gen T.              (BLC7)

Unlike NBC's positive cost, H can be negative on the inner boundary, so that term must be paid explicitly. Choose R>=exp(C_H/k), so (BLC1) makes H nonnegative on the outer boundary. On the inner boundary,

    -H<=C_H+k|log r_in|.

Write B={tau<T}. BCP and NBC's maximal bound give

    P(B)<=C(r_in/rho0)^p+D_T/R,                  (BLC8)
    P(inner hit before outer/time)<=C(r_in/rho0)^p.

The terminal and stopped H agree outside B. On an outer failure the negative of the stopped H is nonpositive and may be discarded. On an inner failure use the preceding logarithmic bound. Cauchy--Schwarz and (BLC5) pay the terminal H on B. Consequently

    E H(Z_T)<=H(z0)+epsilon_gen T
       +C_T[C(r_in/rho0)^p+D_T/R]^(1/2)
       +(C_H+k|log r_in|)C(r_in/rho0)^p.          (BLC9)

Boundary hits exactly at T do not contribute to B because the final and stopped values agree. Inner and outer hits cannot coincide.

Choose T first so large that the lower bound in (BLC6) exceeds H(z0) by a fixed positive amount. Then choose R large, r_in small, and epsilon_gen small enough to make all three error terms in (BLC9) smaller than that amount. The elementary limit r^p|log r|->0 removes the explicit signed inner-boundary term. This contradicts (BLC6). All constants used in the comparison are uniform over the resulting different smooth controls, and no limiting rough process is invoked.

## BLC4. Exact scope

This is an obstruction to nonstrict logarithmic supermartingale costs in the near-unit Brownian relative-variance interval, corresponding to sufficiently unequal constant marginal Brownian diffusivities after normalization. It strengthens the power-cost diagnostic when a proposed family might have power exponents tending to zero.

It is not by itself a sigma-to-two result. Passing a family of normalized stable-jump logarithmic generators to this Brownian inequality requires separately verified cost compactness, uniform tail bounds, and the generator limit for arbitrary signed couplings. Singular jump landings prevent importing the BCP potential directly into the original stable class. No fixed nonlocal sigma, unrestricted coupling mechanism, or target regularity statement is ruled out here.

Provenance: after the child's NBC power-cost strengthening, the author noticed that BCP's inverse moment controls the missing negative-log boundary terms and derived (BLC9). The child was asked to independently reconstruct this logarithmic extension; the proof does not count that requested audit as a separate discovery.
