# Exponential random-bracket control sharpens the full diagonal response

Date: 2026-10-29. Author: `/root/coupling`.
Status: proved below; independent review pending. The exponential-bracket
step was independently reconstructed by `/root` and `/root/binary_current`
in messages before this note was frozen.

## EBD1. Exact input and conclusion

Use the complete setup of DJC,
`binary_full_diagonal_posterior_cross.md`, Git blob
`bde5624368089bbfe6ccb7cc8af8fc031482a42b`.
Its proof and SAP,
`binary_signed_transform_response.md`,
`cf9cc2863eadc05919a00c5d3bc6c1eb14897f81`, were independently audited in
`coupling_audit_signed_diagonal_response.md`,
`18f85d4d7eee205470f9f16be9573a9fff3bf408`.
Those frozen notes retain their stated valid bounds and priority.

Thus M_t=U_alpha(t,Z_t) is the exact original square-integrable sharp
martingale, I is its initially measurable binary tag, F=clip(M), and
m_h is the posterior of the live globally defined clipped field under
the standard unrevealed stable copy q_h. All original row hypotheses,
moments used to realize M, exact modulus, and continuous BV clipping
source are precisely DJC's. No new source or regularity premise is added.

The improvement is

    E integral_0^T integral k_t(w)|Delta_w F(t,Z_(t-))|
        integral q_(T-t)(g)|Delta_w m_(T-t)(Z_(t-)+g)| dg nu(dw) dt
                  <= C sqrt(alpha) log(e/alpha).                    (EBD1.1)

This covers all marks and the full terminal diagonal for every
0<sigma<2 in DJC's scope. Consequently the O(alpha^(1/4)) errors in
DJC6.1--6.2 may be replaced by O(sqrt(alpha) log(e/alpha)). It does
not make their remaining coefficient-current term vanish.

## EBD2. All moments of the random bracket

DJC2--3 prove, with h=T-t and kappa=sigma/[2(d+sigma)]>0,

    0<=B_t<=C_0/h,
    E B_t<=C_1 h^(-1+epsilon_alpha),
    epsilon_alpha=2 alpha kappa/sigma.                              (EBD2.1)

Here B_t is the actual conditional readout energy and
A_T=integral_0^T B_tdt is the predictable bracket of DJC's independently
marked signed compensated martingale N. The constants are uniform in
the admitted small-alpha range. Any fixed upper horizon T is absorbed
in their constants.

For every real p>=1, positivity and the first bound imply

    ||B_t||_p
       <=(C_0/h)^(1-1/p)(E B_t)^(1/p)
       <=C h^(-1+epsilon_alpha/p).

Minkowski followed by the exact elementary integral gives

    ||A_T||_p
       <=C (p/epsilon_alpha) T^(epsilon_alpha/p)
       <=C_T p/alpha.                                              (EBD2.2)

The constant C_T is independent of p and alpha: the extra power of T
is bounded uniformly for p>=1 and alpha in its fixed range. This
explicit independence is essential for the next step.

For positive integer n, (EBD2.2) and n!>=(n/e)^n imply

    E exp(c_0 alpha A_T)
       <=1+sum_(n>=1) (c_0 C_T n)^n/n! <=2                         (EBD2.3)

after choosing c_0>0 sufficiently small. The series is legitimate by
monotone convergence. In particular the random bracket has a uniform
exponential moment on the alpha scale, even though its crude pointwise
time integral diverges at T.

## EBD3. A terminal exponential moment for the jump transform

DJC constructs N by marking each actual jump with an independent copy
sample and using

    G_t(w,g)=sign(Delta_w U_alpha)
                        |Delta_w m_(T-t)(Z_(t-)+g)|.

Thus |G|<=1, N has no continuous martingale part, and
<N>_T=A_T. Put psi(theta)=exp(|theta|)-1-|theta|. For |u|<=1,

    exp(theta u)-1-theta u <= psi(theta) u^2.

The compensated jump exponential therefore gives, after localization,

    E exp(2theta N_T-psi(2theta) A_T)<=1.                           (EBD3.1)

More precisely the exponential with the exact compensator is a
positive local martingale; replacing its compensator by the larger
psi(2theta) A yields a positive supermartingale. Fatou removes the
localization. There is no independence assumption between N and A_T.

Cauchy--Schwarz now yields

    E exp(theta N_T)
       <=[E exp(2theta N_T-psi(2theta)A_T)]^(1/2)
          [E exp(psi(2theta)A_T)]^(1/2).

Choose theta=c_1 sqrt(alpha), where c_1 is structural and sufficiently
small. Since psi(2theta)<=C theta^2 in the entire chosen range, arrange
psi(2theta)<=c_0 alpha. Equations (EBD2.3)--(EBD3.1), also with -theta,
give

    E exp(c_1 sqrt(alpha)|N_T|)<=2 sqrt(2).                         (EBD3.2)

The same estimates can first be applied to the stopped integrals;
their bracket never exceeds A_T. Their L2 limit is DJC's full N, so
Fatou gives the displayed terminal bound directly if desired.

## EBD4. Pair with the rare terminal color error

Let chi=|F(T,Z_T)-I|, so 0<=chi<=1 and d=E chi<=C alpha. When d>0,
the density chi/d has entropy at most log(1/d). The elementary entropy
variational inequality applied to (EBD3.2) gives

    E chi |N_T|
       <=(d/(c_1 sqrt(alpha))) log(2 sqrt(2)/d)
       <=C sqrt(alpha) log(e/alpha).                              (EBD4.1)

When d=0 the term is zero. The last inequality uses monotonicity of
d log(C/d) in the admitted small range, not a lower bound on d or on
either tag probability.

The overshoot satisfies ||M_T-F(T,Z_T)||_2<=C alpha. Meanwhile
E N_T^2=E A_T<=C/alpha by (EBD2.2) with p=1. Therefore

    E[|M_T-F(T,Z_T)| |N_T|]<=C sqrt(alpha).                        (EBD4.2)

The exact original martingale product from DJC5 is nonnegative and
equals

    E[(M_T-I)N_T]
      =E integral_0^T integral k_t(w)|Delta_w U_alpha|
          integral q_(T-t)(g)|Delta_w m_(T-t)(Z_(t-)+g)|dg nu(dw)dt.

It is already absolutely integrable by the L2 brackets. Combining
(EBD4.1)--(EBD4.2), then using |Delta F|<=|Delta U_alpha|, proves
(EBD1.1). No new-law compensator, posterior coefficient substitution,
or uncovered terminal layer occurs.

## EBD5. Consequence and remaining exact obstruction

SFC's directed identity with MRP's continuous BV source gives

    integral_0^T T_res^F(t,T-t)dt
       =E F(T,Z_T)^2-E_F(0,T)
                    +O(sqrt(alpha) log(e/alpha)).                 (EBD5.1)

For the compact two-anchor initialization in DJC6 this is at least
c_T-C sqrt(alpha) log(e/alpha), with c_T>0. The source costs O(alpha)
and hence is absorbed. DJC's separate absolute-integrability argument
for the residual current and its terminal corner remain unchanged.

The estimated response contains Delta U_alpha under the original law.
The order-one residual revelation current instead contains
Cov(F,k_t(w)|O_h). The present exponential-bracket improvement does not
identify those quantities. Its role is to sharpen a paid term in the
exact unresolved identity, not to close the unrestricted target.
