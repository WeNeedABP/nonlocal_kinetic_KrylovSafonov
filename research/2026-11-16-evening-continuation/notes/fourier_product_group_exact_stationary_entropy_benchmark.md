# An exact product-group stationary entropy benchmark

Date: 2026-11-16 UTC. Author: /root/fourier_contrast.
Abbreviation: PGE26, version 1.
Status: complete finite-state corollary; independent review requested.

This calibrates FSE26/LMS26 with an ACTUAL unique finite-state Markov
law. The reference geometry is a product finite group, not a Euclidean
stable kernel. No kinetic or continuum counterexample is asserted.

## 1. One fixed contrast and arbitrarily many coordinates

Fix 0<lambda<Lambda and any m>=1. Let G_m=(Z/2Z)^m, N=2^m,
with Haar probability H_m. Choose any positive reference rates c_j,
1<=j<=m. They may vary with j. The symmetric translation-invariant
irreducible reference generator is

    L_0 f(x)=sum_{j=1}^m c_j[f(x+e_j)-f(x)].

Each e_j equals its own inverse. Hence every row below is increment
even. Define the actual row on this reference support by

    q_j(x)=lambda if x_j=0,   Lambda if x_j=1,

and the actual generator

    L_q f(x)=sum_j c_j q_j(x)[f(x+e_j)-f(x)].

It is a full row relative to the stated reference: every reference
jump remains active with multiplier in [lambda,Lambda]. The reference
does not contain every nonzero group increment and is not identified
with a Euclidean fractional Laplacian.

Put S=lambda+Lambda,

    p_0=Lambda/S,   p_1=lambda/S,
    pi_m(x)=prod_{j=1}^m p_{x_j}.

For each edge with x_j=0,

    pi_m(x)c_j lambda = pi_m(x+e_j)c_j Lambda.

Thus detailed balance holds, and pi_m is invariant. The finite chain
is irreducible, so this is its unique invariant law. Starting in pi_m
gives one ordinary stationary Markov process; no weak-limit closure,
gluing, rough-row selection, or numerical solver is used.

## 2. Exact entropy and comparison with the sector ceiling

Let rho_m=dpi_m/dH_m=N pi_m, and define

    r=(Lambda-lambda)/S in (0,1),
    theta=r^2,
    delta=1-theta=4lambda Lambda/S^2.

Independence gives the exact entropy

    Ent_Hm(rho_m)
      =m[p_0 log(2p_0)+p_1 log(2p_1)]
      =eta(r) log N,                                  (PGE1)

    eta(r)=[(1+r)log(1+r)+(1-r)log(1-r)]/[2 log 2]
          =1-H_binary(p_1)/log 2.

FSE26's universal finite-group estimate is Ent_H rho<=theta log N.
The present ACTUAL stationary examples obey the quantitative lower
comparison

    theta/(2 log 2) <= eta(r) <= theta.                (PGE2)

Indeed

    eta(r)/r^2
      =(1/log 2) sum_{k>=1}
              r^{2k-2}/[(2k)(2k-1)].

Every coefficient is positive. The ratio increases from
1/(2 log 2) at r=0 to 1 at r=1, where the series sums to log 2.
This proves (PGE2), including its limiting interpretation.

Therefore, within the general symmetric finite-reference scope,
actual stationary entropy can attain at least 1/(2 log 2), about
0.7213, of the sharp sector ceiling at EVERY fixed contrast.
It approaches that fraction as the contrast tends to one and
approaches the entire ceiling as the contrast tends to infinity.
The Euclidean cycle experiment can be far below this benchmark
because its reference geometry is different.

This is not a proof that theta is the sharp entropy coefficient for
actual Euclidean stable or kinetic laws. LMS's exact pair sharpness
and PGE's stationary lower family answer different questions.

## 3. Shannon slope is not a matching maximum-cell exponent

The largest cell is the all-zero point, with exact mass

    max_x pi_m(x)=p_0^m=N^{-alpha_infinity},

    alpha_infinity=-log(p_0)/log 2
                  =1-log(1+r)/log 2.                       (PGE3)

For every fixed nontrivial contrast,

    alpha_infinity < delta.                               (PGE4)

To see this, define f(r)=log(1+r)-r^2 log 2. It vanishes at
r=0 and r=1 and is strictly concave, because
f''(r)=-(1+r)^{-2}-2 log 2<0. Hence f(r)>0 in (0,1),
which is precisely (PGE4).

Consequently there is NO constant C depending only on the fixed
contrast such that all of these ACTUAL stationary laws satisfy

    max_x pi_m(x)<=C N^{-delta}.

Their Shannon entropy is at least delta log N by FSE26, but their
largest cell has the strictly smaller exponent alpha_infinity.
Thus replacing an information/packing slope by the same uniform
small-ball exponent is invalid even for a unique, completely
explicit stationary Markov family.

This diagnoses an inference, not the target. There is no spatial
transport, no Euclidean ball comparison, and no native two-color
harmonic field in this product-group construction. A proof exploiting
the literal kinetic chronology remains a separate possibility.

## Exact dependencies

- FSE26 v1:
  fourier_finite_group_stationary_entropy_ceiling_and_lp_diagnostic.md,
  b749b9e78b25ec58b216c32f9add67385df60d89.
- LMS26 v1:
  root_logarithmic_mean_sector_bound_and_sharp_entropy_deficit.md,
  ff8d8aeeb3a213ad867723ceca5bd76efe4135ec.

The invariant measure and all displayed formulas in this note are
proved directly above; no floating-point result is a premise.
