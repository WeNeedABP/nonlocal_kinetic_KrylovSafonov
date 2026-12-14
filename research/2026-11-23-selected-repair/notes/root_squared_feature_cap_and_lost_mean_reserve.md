# A squared-feature price cap: exact convexity and the lost mean reserve

Date: 2026-11-23 UTC. Author: `/root`.
Identifier: SQC37.
Status: exact variational and receiving algebra; parked in favor of QSE37's quadratic source envelope. No full current or actual new law is claimed here.

## Convex source variable

For the original native feature v set r=v^2. With the power objective N_p and m=2/p, define `E_p(a)=N_p(sqrt(a))`. At each output this is the L^(1/p) norm of a under the base posterior; hence E_p is convex, monotone and homogeneous of degree one. The source cap

    F_K(r)=inf_(0<=a<=r)[E_p(a)+K int(r-a)dmu]

is therefore an ordinary convex infimal convolution in r, despite its misleading nonconvex appearance when parametrized directly by sqrt(a). Write s=sqrt(a), B=K_Gamma(R^(p-1)), C=s^m B and `chi=s^(m-2)B`. Source minimization gives

    a=min(r,(K/B)^(p/(1-p))), chi<=K,
    (K-chi)(r-a)=0.

The native-v derivative is 2v chi<=2Kv. Jensen gives F_K>=int r for K>=1. At a balanced two-atom entrance E_p is linear in each own a_i with coefficient at most two, so K>=2 leaves the old coarse value unchanged. These statements are about this exact infimum, not the separate linear-v or Moreau objective.

## The square term cannot be dropped

Its raw Euler test is `(1-p)J+pC+K(r-a)`. Complete at the original r-price chi, using true receiving values. Exact subtraction gives

    Delta Psi-chi Delta r
      =P_power,s-chi(Delta s)^2+(K-chi)Delta(r-a).

The last term is nonnegative by complementarity, but the middle square is NEGATIVE. Equivalently, native-v completion has the extra `chi[(Delta v)^2-(Delta s)^2]`. Native r's actual chain birth can retain the positive v square; it does not automatically pay the negative s square.

Minimizing the power completion after subtracting chi(Delta s)^2 over a free receiving s_h gives the new relaxed receiver

    s_h^*=s(B/B_h)^(1/(m-2))

and the exact relaxed expression

    S_sq=(1-p)[J_h-J+C(1-(B/B_h)^(p/(1-p)))].

After the same constant-row analytic reassignment as RCD, put `X=a_obs(Y+h)/a_obs(Y)` under the actual tilted old Gaussian conditional law, where `a_obs=R^(p-1)` and `q=p/(1-p)`. Its positive source integrand is only

    (1-p)C[E X^(-q)-(E X)^(-q)].

This is a Jensen gap. It has lost BRH's separate mean/AM-GM reserve. A log-affine a_obs makes X constant in Y, and this Jensen gap vanishes even with a nonzero score. This observation diagnoses the algebraic reserve that was spent; a global log-affine posterior is not claimed to satisfy all bounded native hypotheses or to be a target counterexample.

Thus squared-feature capping supplies a proportional price but does not preserve the previously proved full Fisher reserve without another honest payment. QSE37, exact `ffc8eb9089f566b50757e9585d72eb0c371b3139`, is the better current candidate: its quadratic penalty in v-s has a POSITIVE receiving square and retains BRH. This squared-feature calculation is saved to prevent later reusing its price bound while forgetting the negative optimized-source square.
