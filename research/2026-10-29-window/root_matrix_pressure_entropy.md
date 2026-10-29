# Compression-free determinant pressure entropy in every dimension

Date: 2026-10-29. Author: /root.
Status: written auxiliary derivation; separate review requested. All boundary passages and the inverse-pressure production budget remain explicit premises. This is not a proof of the unrestricted Holder target.

## MPE1. Actual moment setting

Fix d>=1 and an actual conservative kinetic law X'=V whose velocity is a square-integrable purely discontinuous martingale. Assume its predictable quadratic production matrix A_t satisfies c I<=A_t<=C I and that the moments used below are finite. A stable-comparable increment-even law with jumps larger than one removed, compact initial phase support, and its original remaining jumps has these properties. Removing those large jumps is a finite-channel operation; this note does not itself perform or identify a target limit.

At Gaussian spatial smoothing variance 2 epsilon, define p,j,P and the third raw moment by convolving the actual spatial moment measures. Put

    u=j/p,   Sigma=P/p-u tensor u,
    C_ijk=p E[(V_i-u_i)(V_j-u_j)(V_k-u_k) | X+G_epsilon],
    a_ij=convolution of E[(A_t)_ij delta_(X_t)],
    A=a/p.

Then cI<=A<=CI. Work where p>0 and Sigma is positive definite, or first localize to that set. Derivatives below may be interpreted on finite spacetime cylinders with positive lower bounds; no global integration is inferred without a justified limit. Repeated indices are summed.

The actual moment equations give

    D_t p=-p div u,
    D_t Sigma_ij
      =A_ij-(1/p)partial_k C_ijk
        -Sigma_ik partial_k u_j-Sigma_jk partial_k u_i.       (MPE1)

Consequently

    D_t log det Sigma
       =tr(Sigma^(-1)A)
         -(1/p)(Sigma^(-1))_ij partial_k C_ijk-2 div u.       (MPE2)

These identities use the full third centered moment; it is not set to zero.

## MPE2. The complete compression-free family

For q>1 set kappa=(q-1)/2 and

    H_q=p^q (det Sigma)^(-kappa).

The mean-compression terms in partial_t H_q+div(u H_q) cancel exactly, giving

    partial_t H_q+div(u H_q)
      =-kappa H_q tr(Sigma^(-1)A)
        +(kappa H_q/p)(Sigma^(-1))_ij partial_k C_ijk.           (MPE3)

This is the matrix extension of the scalar inverse-pressure identities.
For any compact smooth spacetime cutoff eta, integration retains the terms

    integral eta kappa H_q tr(Sigma^(-1)A)
      =integral H_q(partial_t eta+u.grad eta)
        -integral C_ijk partial_k[
                      eta (kappa H_q/p)(Sigma^(-1))_ij],

with the appropriate time endpoint terms when eta is not compact in time.
Thus the sign or magnitude of the third-moment flux remains essential.

## MPE3. Exact Gaussian-scale dissipation

All raw smoothed moments solve partial_epsilon f=Delta_x f. It follows that

    partial_epsilon u=Delta u+2 grad(log p).grad u,
    partial_epsilon Sigma
       =Delta Sigma+2 grad(log p).grad Sigma
                            +2 sum_l (partial_l u) tensor (partial_l u).

For each spatial direction l write

    ell_l=partial_l log p,
    B_l=Sigma^(-1/2)(partial_l Sigma)Sigma^(-1/2),
    b_l=Sigma^(-1/2)partial_l u,
    t=q-1>0.

The exact identity is

    (partial_epsilon-Delta_x)H_q=-H_q sum_l Q_l,             (MPE4)

where

    Q_l=tq ell_l²-t² ell_l tr B_l
          +(t²/4)(tr B_l)²+(t/2)tr(B_l²)+t|b_l|²
       =tq[ell_l-t tr(B_l)/(2q)]²
          +(t²/(4q))(tr B_l)²+(t/2)tr(B_l²)+t|b_l|².        (MPE5)

In particular Q_l>=0. No simultaneous diagonalization of Sigma and its derivatives is assumed: the invariant trace formulas suffice.

To verify MPE4 directly, use

    (partial_epsilon-Delta)log p=|grad log p|²,
    (partial_epsilon-Delta)log det Sigma
       =sum_l[2 ell_l tr B_l+tr(B_l²)+2|b_l|²],

then subtract |grad log H_q|² when passing from log H_q to H_q.
This reconstructs every coefficient in MPE5.

Where spatial boundary passage is justified,

    -d/depsilon integral H_q=integral H_q sum_l Q_l >=0.      (MPE6)

For d=1,q=2, this becomes H=p²/sqrt(theta) and
Q=2 ell²-ell a+3a²/4+u_x²/theta, a=partial_x log theta.
For q=3 it reproduces the earlier IPH formula
Q=2[(a-ell)²+2ell²+u_x²/theta].

## MPE4. Critical determinant production and density

Take q=1+1/d and kappa=1/(2d). Arithmetic-geometric mean for the positive matrix Sigma gives

    kappa H_q tr(Sigma^(-1)A)
       >=(c/2) p^q(det Sigma)^(-3/(2d)).                   (MPE7)

Suppose on a spacetime patch the following TWO budgets are supplied uniformly in epsilon:

    B_plus=integral p^q(det Sigma)^(1/d) <=B,
    B_minus=integral p^q(det Sigma)^(-3/(2d)) <=D.

Then exact Holder interpolation gives

    integral p^q
       <= B_plus^(3/5) B_minus^(2/5).                     (MPE8)

Indeed the powers of det Sigma cancel in the pointwise product with exponents 3/5 and 2/5. The positive determinant budget is the form supplied by PWI's compensated integrability for the unweighted actual moment matrix when its moments/divergence hypotheses hold. The NEGATIVE determinant budget is an additional unresolved source estimate.

For a fixed finite law, bounded L^q norms of its Gaussian spatial convolutions on every smaller patch imply that its spatial-time occupation has an L^q density there: take a weakly convergent L^q subsequence and identify its distributional limit with the unsmoothed occupation. In d=1, q=2, recovering the critical-pressure density bridge developed independently by /root/receiver_trace in this window. In higher dimensions no binary-label exclusion is asserted from this density exponent alone.

## MPE5. Exact remaining obligations

MPE3 and MPE4 concern the same actual moments and are compatible identities, not an automatic estimate at epsilon=0. The source inequality leaves the third-moment flux. Absorbing that flux against Gaussian dissipation introduces inverse-pressure-weighted fourth moments; finite unconditional moments do not control the weights. Even if such absorption were available, information transported toward increasing epsilon does not reach the unsmoothed boundary without an additional argument.

This note identifies an all-dimensional compression-free entropy and its exact positive heat dissipation. It does not infer conditional covariance nondegeneracy, Markov uniqueness, initial inverse-pressure bounds, trace uniform integrability, or the exact Holder conclusion.

Dependencies: projected_weighted_compensated_integrability_20261027a.md (1d762b3b0f152ea96e8d4ef8a0125599f144223c) for the stated positive determinant budget; research/2026-10-28-window/inverse_pressure_rank_trace_criterion.md (1bef2bc4c52807268a3714e3459bfad669186ad8) and entropy_approximation_inverse_pressure_heat_identity.md (3e14dd9b913f47b41692483bf389f43f45d32104) for the scalar predecessors. The new matrix identities are derived above.

