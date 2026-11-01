# Two exact refinements for the rational-observation current

Date: 2026-11-01. Author: `/root/stable_diagnostic`.
Status: direct auxiliary calculations. The signed spatial current
remains unbounded by the available estimates.

## RCC1. The regularized collision debt has no ratio-cap logarithm

Use FCO's actual upper-q-cutoff law and common rational velocity
observation. Additional common positive spatial/future Gaussian
observation is allowed. For the observed positive pair m,n write
r=n/m and psi(r)=(1+r)log(1+r)-r. The collision contribution is

    C_psi=int log(1+r)c_n+[log(1+r)-r]c_m.

It obeys the sharper cap-independent bound

    |C_psi|<=C_R mass(n).                            (RCC1)

Indeed the rational kernel gives |D_v r|+|D_v^2 r|<=C_R r,
and hence

    |D_v^2 log(1+r)|<=C_R r/(1+r),
    |D_v^2 r|<=C_R r.                               (RCC2)

For shifts along the Taylor segment, rational moderation gives
r(v+tw)<=Omega_R(w)^2 r(v), t in [0,1]. Consequently
min(r(v+tw),1)<=max(1,Omega_R(w)^2)min(r(v),1).
Symmetrize each ACTUAL even endpoint row and use its uniform
integrability of |w|^2 Omega_R(w)^2. This yields, with O the common
observation and L_history the genuine backward row,

    |L_history O^*log(1+r)|<=C_R O^*min(r,1),
    |L_history O^*r|<=C_R O^*r.                      (RCC3)

The first test against the recent population costs at most C_R
mass(n). The same test against the old population costs at most
C_R int m min(r,1)<=C_R mass(n), and the old r test costs exactly
C_R int mr. Thus RCC1 follows. At zero recent mass use n+delta m
first and pass by the same positive regularization as FCO; errors
are at most C_R delta mass(m).

This improves REG/PWT's earlier O(mass(n)log(1+1/h)) collision
payment. It does not provide a sign for the transport term and does
not change the critical coefficient-one death/heat identity.

## RCC2. A fixed resolvent commutator represents the rational flux

Let P_R be the d-dimensional Poisson density with Fourier transform
exp(-R|xi|). RDG's rational velocity density is exactly

    p_R=P_R-R partial_R P_R,
    p_hat_R(xi)=(1+R|xi|)exp(-R|xi|).                  (RCC4)

The first identity follows by direct differentiation of
P_R(v)=c_d R(R^2+|v|^2)^(-(d+1)/2), giving RDG's
(d+1)c_d R^3(R^2+|v|^2)^(-(d+3)/2).

For any finite physical measure after any common independent extra
observation, let m=p_R*mu and Z_m=(u p_R(u))*mu. Then in distributions

    Z_m=T_R m,
    T_R=-R^2 grad_v (I+R|D_v|)^(-1).                 (RCC5)

Indeed the Fourier transform of u p_R is i grad p_hat_R
=-i R^2 xi exp(-R|xi|). This verifies RCC5 componentwise without
assigning a finite velocity moment to the physical measure.

Since n=rm, the exact relative noise flux is

    Z_n-r Z_m=T_R(rm)-r T_R m=[T_R,r]m.              (RCC6)

Thus the rational-noise component of the regularized entropy current is

    P_R,psi=-int [T_R,r]m . grad_x log(1+r).          (RCC7)

It is the entire observation current in RDG, whose additional blur is
spatial only, and the entire residual current in PWT, where the moving
Gaussian covariance cancels its own transport commutator. A generic
fixed extra Gaussian with velocity covariance has its own additional
transport current; RCC7 does not silently discard that contribution.

The formula is the resolvent form of RDG10's distinct Cauchy/rational
observations, not an identification of those two observations.

For v!=0 the convolution kernel of T_R is the odd vector

    K_R(v)=(d+1)c_d R^3 v
              int_0^infinity exp(-a)a
                      (R^2 a^2+|v|^2)^(-(d+3)/2) da. (RCC8)

It follows from (I+R|D|)^(-1)=int_0^infinity exp(-a)P_(Ra) da.
Its magnitude is comparable, with dimension constants, to
R|v|^(-d) when 0<|v|<=R and to R^3|v|^(-d-2) when |v|>=R.
The near-zero kernel is understood as a principal value. In the
commutator it multiplies r(v-w)-r(v), whose rational regularity
cancels that singularity locally.

The formula does not make the spatial pairing harmless. In
particular the far kernel is one power heavier than p_R, so a
pointwise moderation of K_R*m by m is unavailable. Nor does a
velocity Dirichlet form alone control grad_x log(1+r). An estimate
using RCC7 must retain this spatial derivative and the actual
evolution that links position to velocity.
