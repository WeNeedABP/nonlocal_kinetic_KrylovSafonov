# The spatially separated filtered-copy channel has a full-mark fine bound

Date: 23 November 2026 UTC. Author: `/root/repository_history`.
Identifier: **SFC37**.
Status: proved actual-copy component estimate; independent audit requested.
The nearby-source copy and the joint physical receiving comparison remain
unpaid. No complete current or propagation inequality is claimed.

## 1. Fixed source data and the literal copy

Read FBO37, `166b2fe9a732d3364fcf53deaa3ccc0375588b5e`, with audit
`ee5e61683cc9106571fe60f153240ece1652e315`; USP37,
`066544f4eded3babe505acc900ebde741d4d5edb`; and the actual CFC/RTO
covariance sources recorded there. All original fields, the actual
prior and the observer rule are fixed before the copy calculation.

At a current calendar time t use the PHYSICAL same-time chart and
write z=(x,v), h=T-t. A current physical variance addition is in
the velocity directions L=(0,I_d)^T. In the common free chart this
is L_t=(-tI_d,I_d)^T; the same-time shear R_t gives R_t L_t=L.
This is why the position covariance is unchanged by the current copy.

Let nonnegative features g_0,g_1 satisfy G=g_0+g_1<=1, and set

    nu_i(dz)=g_i(z)mu(dz),
    b_i(y)=int k(y-z)nu_i(dz), p=b_0+b_1,
    F(k)=int b_0 b_1/p dy.

For any fixed rho>0 define its spatially separated pair part

    F_far,rho(k)
      =int dy [int nu_0(dz_0)nu_1(dz_1)
          k(y-z_0)k(y-z_1) 1_(|x_0-x_1|>=rho)]/p(y).   (C1)

The complement defines F_near,rho and F=F_far,rho+F_near,rho EXACTLY.
The cutoff is a fixed function of the true source positions, unchanged
at every receiving covariance. It is not a posterior-dependent
reassignment made after taking a finite difference.

Take k_N=w_N K_(Sigma_N), where 0<w_N<=1 and w_N is unchanged by
adding a current boundary variance mark. Both w=1 and USP's potential
weight satisfy this premise. The ACTUAL receiving kernel is

    k_(N,b)^+=w_N K_(Sigma_N+bLL^T),                     (C2)

including its actual mass and actual posterior denominator. This is
not replaced by k_N*G_b.

## 2. The restricted pair functional is globally L1-Lipschitz

For any two positive convolution kernels k,tilde k of finite mass,

    |F_far,rho(tilde k)-F_far,rho(k)|
                  <=(5/4) [int Gdmu] ||tilde k-k||_1
                  <=(5/4)||tilde k-k||_1.               (C3)

Here is the denominator check. Along the positive affine interpolation,
write A(y) for the numerator in C1 and p(y) for its denominator.
Then 0<=A<=b_0 b_1<=p^2/4. Let

    e_i(y)=int nu_i(dz)|tilde k-k|(y-z).

The absolute numerator variation is at most b_1 e_0+b_0 e_1, so

    |partial_s(A/p)|
       <=(b_1 e_0+b_0 e_1)/p+(A/p^2)|partial_s p|
       <=(5/4)(e_0+e_1).

Integrating y and s proves C3. Thus both changing posterior
denominators are retained. Zero masses can be handled by positive
regularization and continuity; FBO's actual feature masses are positive.
No concavity of the restricted functional is needed or asserted.

For the actual receiving kernels C2, the fixed multiplier w_N<=1
and the Gaussian covariance derivative give

    ||k_(N,b)^+-k_N||_1<=C min(b kappa_N^2,1),
    L^T Sigma_N^(-1)L=kappa_N^2 I_d.                    (C4)

All constants depend only on dimension. This follows by integrating
the Gaussian second derivative for small b and using the probability
mass bound for larger b; multiplying by w_N only reduces the norm.

## 3. Spatial tail bound uniform in the receiving variance

Let r_x(N)^2=||pi_x Sigma_N pi_x^T||. For every b>=0,

    0<=F_far,rho(k_(N,b)^+)
              <=epsilon_N:=min{1,C exp(-c rho^2/r_x(N)^2)}. (C5)

Indeed if |x_0-x_1|>=rho, at least one sender's observed position
noise has size at least rho/2. Drop the opposite-slot conditional
probability and use the EXACT one-slot filtered posterior marginal.
Since k_(N,b)^+<=K_(Sigma_N+bLL^T), its position tail is bounded by
that of the Gaussian. Adding bLL^T does not change the position
marginal at all. The sum of the two filtered source masses is at
most one. The ordinary Gaussian tail proves C5 uniformly in b.
It applies to b=0 as well.

This is an output-marginal calculation. It does not require a physical
history for the posterior pair or a lower density for the actual law.

## 4. Integrate ALL variance marks without a small-mark divergence

Let beta_s=sigma/2 in (0,1). The literal capped variance copy integrates
the increment in C2 with b=min(s,b_cap) against a fixed structural
multiple of `s^(-1-beta_s)ds` on (0,infinity). From nonnegativity,
C3--C5,

    [F_far,rho(k_(N,min(s,b_cap))^+)-F_far,rho(k_N)]_+
                   <=min(epsilon_N,C s kappa_N^2).      (C6)

It would be wrong to integrate only the first constant bound over
small s. Keeping both bounds gives the exact finite scalar integral

    int_0^infinity min(epsilon_N,C s kappa_N^2)
                                             s^(-1-beta_s)ds
                <=C kappa_N^sigma epsilon_N^(1-beta_s). (C7)

Thus the positive part of the separated-channel copy increase,
including every small and large variance mark, is bounded by C7.
Equivalently its removed-copy contribution is bounded below by the
negative of C7. The actual cap can only decrease the norm bound used
in C6; no physical stable tail is removed.

## 5. The actual RTO average and its fine scale

CFC's exact same-time covariance geometry gives

    r_x(N)^2<=h^(2+2/sigma) Q_N,
    kappa_N^sigma=h^(-1)g_N^beta_s,

where Q_N has every fixed positive exponential moment and g_N has
every fixed positive moment, uniformly in h for the fixed observer.
Set A=rho h^(-1-1/sigma). Equations C5--C7 and Holder imply

    E_N[kappa_N^sigma epsilon_N^(1-beta_s)]
                         <=C h^(-1) exp(-c A).          (C8)

For clarity, when A>=1 split the expectation of
epsilon_N^(2(1-beta_s)) at Q_N=A. On Q_N<=A the exponential in C5
is at most C exp(-c A); on its complement use the exponential tail
of Q_N. Cauchy--Schwarz with E g_N^(2beta_s)<infinity proves C8.
For A<1 enlarge C using E g_N^beta_s. No independence of Q_N and
g_N is used.

Combining the formulas, the ACTUAL averaged separated copy obeys

    -E Copy(F_far,rho)
           >=-C h^(-1) exp[-c rho h^(-1-1/sigma)].       (C9)

For rho_L=exp(-C_L L) and L=ell log H, this is super-small on a
declared fine band h<=H^(-a_0) whenever
`a_0(1+1/sigma)>C_L ell`. Its time integral on that fine band has
the same super-small character, by the substitution
u=rho_L h^(-1-1/sigma). At earlier macroscopic ages C9 need not
be small. No small error for the whole coarse-to-fine history is
inferred from its fine-band specialization.

## 6. Why the complementary channel contains real receiving structure

For the native filtered features, choose rho_L so small that the
common-velocity barrier of NSC satisfies B_H(rho_L)>=4L; this is
legal when 4L<=H. If two opposite filtered sources have
|x_0-x_1|<=rho_L, then f_0(z_0)<L and f_1(z_1)<L. At the TRUE
receiver (x_0,v_1), the common-velocity barrier forces

    f_0(t,x_0,v_1)>=4L-f_1(t,x_1,v_1)>3L.

With w=v_1-v_0, nonnegativity at the opposite receiver then gives

    delta_w^2 f_0(t,z_0)>L,                              (C10)

and the symmetric statement holds for the other source. The exact
choice rho_L can be exp(-(4L+C_x)/c_x), using NSC's constants.

C10 is a pointwise true-receiver constraint, not yet an integrated
copy payment. A posterior second source need not have a Lebesgue
velocity density, and the actual source coefficient contains its
old decision loss. Those weights and the full physical incoming
terms still have to be kept in a comparison with the near copy.

The new proved resource is C9 for the separated channel, with the
correct pair denominators and every variance mark. It isolates the
nearby-source channel where the strong native receiving constraint
can potentially be used; it does not complete that use or the full
filtered-overlap current.
