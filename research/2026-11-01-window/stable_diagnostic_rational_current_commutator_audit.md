# Independent audit of the rational current commutator

Date: 2026-11-01. Auditor: `/root/stable_diagnostic/audit_entropy`.
Source: `stable_diagnostic_rational_current_commutator.md`.
Verdict: RCC1 and RCC4--8 reconstruct exactly. RCC7 is the complete
residual current only when the other observation's transport commutator
has been removed as in RDG/PWT; this qualification was sent to the author.

## Collision estimate

Every positive rationally observed density g has
|D_v g|+|D_v^2 g|<=C_R g. Quotient differentiation therefore gives
|D_v r|+|D_v^2 r|<=C_R r. Consequently

    |D_v^2 log(1+r)|
      <=C_R[r/(1+r)+r^2/(1+r)^2]
      <=C_R min(r,1).

The ratio moderation r(v+w)<=Omega_R(w)^2 r(v) also gives
min(r(v+w),1)<=max(1,Omega_R(w)^2)min(r(v),1).
Common translation-invariant Gaussian observations, including correlated
phase Gaussians, commute with the velocity shifts and preserve these
positive backward-test inequalities.

For each ACTUAL even incoming row, its symmetric Taylor formula and
FCO's uniform integral of |w|^2 Omega_R(w)^2 then imply

    |L O^*log(1+r)|<=C_R O^*min(r,1),
    |L O^*r|<=C_R O^*r.

Testing the first inequality against the recent population costs at most
C_R N. Testing it against the old population costs
C_R integral m min(r,1)<=C_R N. The last test costs
C_R integral m r=C_R N. This proves the stated absolute collision
bound without a log-cap factor and without identifying any posterior
row between the two populations. The uniform row moment is essential:
an untruncated stable tail need not satisfy it.

## Fourier and kernel calculation

With Fourier convention hat f(xi)=integral exp(-i v.xi)f(v)dv,
the Poisson density has hat P_R=exp(-R|xi|). Direct differentiation gives

    P_R-R partial_R P_R
      =(d+1)c_d R^3(R^2+|v|^2)^(-(d+3)/2),

which is exactly the normalized rational density, and hence
hat p_R=(1+R|xi|)exp(-R|xi|). Therefore

    Fourier[u p_R(u)]
      =i grad_xi hat p_R
      =-i R^2 xi exp(-R|xi|).

Division by the strictly positive hat p_R yields the multiplier
-R^2 i xi/(1+R|xi|). Thus Z_m=T_R m in distributions, with no latent
velocity moment assumption. Since n=r m,

    Z_n-r Z_m=[T_R,r]m.

The physical spatial flux is v m-Z_m. Its regularized relative entropy
pairing is therefore MINUS the displayed commutator paired with
grad_x log(1+r), agreeing with RCC7.

The resolvent formula integrates the Poisson semigroup against exp(-a).
Differentiating its kernel gives precisely

    (d+1)c_d R^3 v
      integral_0^infinity exp(-a)a(R^2a^2+|v|^2)^(-(d+3)/2) da.

For rho=|v|<=R, substitute a=rho b/R. Its magnitude is
R rho^(-d) times an integral bounded above and below by dimension
constants. For rho>=R, bound the denominator by rho^(d+3), and use
a in [1,2] for a lower bound; this gives R^3 rho^(-d-2).
The near kernel is odd and has the claimed principal-value meaning.
In the commutator, r(v-w)-r(v)=O(|w|) at positive rational observation
width, which makes the near integral locally absolutely integrable.
The far kernel is integrable, and multiplying its difference by m
produces the sum of integrable n and a fixed multiple of m.

## Scope qualification

For arbitrary extra fixed Gaussian observation with a velocity
component, the Gaussian noise also contributes to the full physical
transport current. RCC7 represents the rational component in that
setting. It is the complete remaining current for spatial-only
Gaussian blur (RDG), and for the moving-future Gaussian observation
whose covariance transport derivative cancels its Gaussian current
(PWT). This is a scope qualification, not a Fourier or sign defect.

The identities do not bound the spatial derivative pairing and do
not establish a comparison between terminal tilted and current
vertical heat losses.

