# Dyadic response tails and the nearly constant total slot

Date: 23 November 2026 UTC. Author: `/root/proof_frontier`.
Identifier: **QDI37**.
Status: proved exact same-prior response and Gaussian-joint bounds.
These are interfaces for the two-slot reserve, not its proof.

## 1. Exact sources

Use QSE37 `ffc8eb9089f566b50757e9585d72eb0c371b3139`,
QPD37 `940bf9fad8c1fad7d2a9632a85a98dfc6236024e`,
and QGK37 `e56ecee1e646895e9147c9474556c259ebbe94ff`.
The root independently supplied the total-slot power-norm
observation in Section 4; it is credited here.
All quantities use one original prior mu, its Gaussian K=K_Gamma,
and QSE's actual optimized sources. No physical pair process is used.

Let M=mu(1), P=K mu, m=2/p, c=(k+1)/k, k>=1, and
`0<p<=1/4`. Write

    A_i=K(s_i^m mu), R_i=A_i/P, B_i=K(R_i^(p-1)),
    C_i=s_i^mB_i, pi_i=2C_i/s_i,
    chi_i=B_i s_i^(m-2)=k(v_i/s_i-1),

on a positive source slot. Zero slots contribute zero to the
weighted expressions below. Q is the summed QSE value.

## 2. An exact response-weighted mass identity

The actual source stationarity gives

    C_i(1+chi_i/k)=C_i v_i/s_i
                    =k v_i(v_i-s_i)=v_i pi_i/2.

Consequently QPD's attenuation identity yields

    sum_i int C_i(1+chi_i/k)dmu=Q/c<=2M.              (T1)

For every R>=0,

    sum_i int_(chi_i>kR) C_i dmu
                        <=Q/[c(1+R)].              (T2)

This is a tail in the ratio chi/k. The chi comparable to k sector
can retain order-one Euler mass and is not discarded.

For example the exact same calculation also gives

    sum_i int C_i log(1+chi_i/k)dmu<=Q/(ec),          (T3)

because, with r=s_i/v_i, the integrand is
`k v_i(v_i-s_i) r log(1/r)` and `r log(1/r)<=1/e`.
No source-to-posterior substitution is used.

## 3. The corresponding actual own-noise exponential moment

For C_i(z)>0 let

    rho_(i,z)(dy)=K(y-z)R_i(y)^(p-1)dy/B_i(z),
    xi=Gamma^(-1/2)(y-z).

For every fixed 0<lambda<1/4,

    int (pi_i/2) E_rho exp(lambda p|xi|^2)dmu
                   <=M(1-4lambda)^(-np/4),          (T4)

where n is the full Gaussian dimension. To prove this, fix y and
apply Holder under the ACTUAL base posterior K(y-z)mu(dz)/P(y):

    E[s_i^(m-1) exp(lambda p|xi|^2)]
      <=R_i^(1-p/2)
              [E exp(2lambda|xi|^2)]^(p/2).

Multiplication by P R_i^(p-1), the bound R_i<=1, and concavity of
the power p/2 leave

    int P [E_base exp(2lambda|xi|^2)]^(p/2)
      <=M [E_(standard Gaussian)exp(2lambda|xi|^2)]^(p/2).

This is exactly T4. The last Gaussian marginal is genuine because
the original joint is mu(dz)K(y-z)dy. The conditional rho itself
has not been declared Gaussian.

Since v_i<=1, T1 and T4 imply the stronger dyadic estimate

    sum_i int_(chi_i>kR) C_i E_rho exp(lambda p|xi|^2)dmu
       <=[2M/(1+R)](1-4lambda)^(-np/4).               (T5)

In particular

    p sum_i int_(chi_i>kR) C_i E_rho|xi|^2dmu
                              <=C_n M/(1+R).        (T6)

This retains the same actual source/conditional weights. It is not
a bound for a different resampled pair or an unweighted native
action. It controls extreme response and own noise together.

## 4. The total slot and its genuinely small power deficit

By native disjointness s_0 s_1=0. Let

    t=(s_0^2+s_1^2)^(1/2)=s_0+s_1,
    A_tot=A_0+A_1=K(t^m mu),
    R_tot=A_tot/P,
    N_tot=int P R_tot^p.

Then 0<=t<=1, and conditional power means give

    int t^2dmu<=N_tot<=M.

QPD therefore proves

    0<=M-N_tot<=M-int t^2dmu
                     <=2G_native+4M/(k+1).         (T7)

There is no false cancellation of two independent reference masses
here: the total slot uses ONE base P. The exact value decomposition is

    sum_i N_i=N_tot
       +int P^(1-p)[A_0^p+A_1^p-(A_0+A_1)^p],       (T8)

and the last term is nonnegative.

A useful entropy consequence also has one reference mass. Form the
actual total-slot Euler joint Pi_tot with source density
`C_tot=t^m K(R_tot^(p-1))` and compare it to
`Theta_tot=t^2 mu K`, using unnormalized relative entropy. As in
QER,

    p D(Pi_tot||Theta_tot)
      =2(1-p)[int C_tot log t
                   -int P R_tot^p log(R_tot^(p/2))]
         -p[N_tot-int t^2dmu].

The first source term and the last term are nonpositive.
Using `-x log x<=1-x` for 0<=x<=1 gives

    p D(Pi_tot||Theta_tot)<=(1-p)(M-N_tot)
                      <=2G_native+4M/(k+1).         (T9)

The same upper bound controls its conditional entropy by the
finite-measure chain rule. This statement concerns the total-slot
joint, not the sum of the two colored conditional entropies.

## 5. The exact colored force left after total-slot subtraction

Let B_tot=K(R_tot^(p-1)). Because p-1<0, B_tot<=B_i. Define

    F_i=s_i^(m-1)(B_i-B_tot)>=0,  F=sum_i F_i.

At each active source, t=s_i and

    k(v_0+v_1-t)=t^(m-1)B_tot+F.                     (T10)

Multiplication by t and integration gives exactly

    int t F dmu=sum_i N_i-N_tot.                    (T11)

Thus the cross-risk in T8 remains as a genuine positive source
force; replacing the two slots by their total would erase it.
The total source t need not minimize the separate total-slot
Moreau objective, so its independent time derivative does not
cancel automatically.

## 6. Open dyadic payment

T2 and T5 permit honest localization of extreme chi/k and its
own-noise tails. T7-T9 identify a small total-base defect. They do
not pay the moderate high-response sector chi comparable to k,
which can carry order-one colored Euler mass.

The proposed enhanced physical reserve still needs an allocation
of the actual complementary incoming penalty and true receiver
remainder, through all stable marks. In particular T8 is a value
decomposition, not a new actual objective or a current identity
with a canceled source variation. No full strong bridge, copy
payment, or native contradiction follows from this note alone.
