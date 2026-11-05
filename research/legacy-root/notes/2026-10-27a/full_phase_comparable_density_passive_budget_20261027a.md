# Comparable full phase densities: a matrix-scale posterior square function

Date: 2026-10-27. Author: /root/near_local_audit.
Status: complete auxiliary theorem; independent audit requested.

This extends FPH and CDL to a measurable density bounded above and below
on the **full phase torus**. The new ingredient is a matrix-scale
energy telescope. It avoids differentiating the anisotropic copied
covariance in the horizon. All polynomial covariance losses involve
only its smallest eigenvalue; its condition number costs logarithms.

Sources read: FPH, `full_phase_haar_logarithmic_passive_budget_20261027a.md`
(`2d46237821aad28cc5a993d0ef5ed2d9b35f8bcb`); CDL,
`comparable_density_logarithmic_passive_budget_20261027a.md`
(`9b5fc3d3dc738b07d2bb2d4dedd14813823c841c`); UPL
(`0d08e9ffa64c863b78fb876172272f80c0609961`); and the full SCM proof
(`7f24f574abc657cc00cd179d038bf82a651df40f`).

## FPC1. The full absolute budget

Use the exact frozen experiment of FPH1, wrapping both copied observation
coordinates modulo T^(2d). Replace its hidden Haar prior by the density
rho with normalized Haar integral one and

    0<c_rho<=rho(z)<=C_rho<infinity  almost everywhere.

No derivative, continuity, or oscillation-scale bound on rho is assumed.
The attached color F(z) lies in [0,1]. Write

    bar F_rho=integral rho F,
    V_rho=integral rho |F-bar F_rho|^2,
    L_kin(F)=sum_((k,l)!=0)
       log(2+max(|l|,|k|^(1/(1+sigma)))^2)|F_hat(k,l)|^2.

For the same arbitrary measurable, odd, increasing directional current
maps with fixed bi-Lipschitz bounds, the full absolute budget satisfies

    E_copy integral_(h>0) dh integral_(q>0) nu(dq)
       integral_(S^(d-1)) dtheta/2 integral_(a_0)^(a_1) da/a
                                    |T_(q,theta)|
         <=C [V_rho+sqrt(V_rho L_kin(F))].                (FPC1.1)

The constant additionally depends on c_rho,C_rho, but on no regularity
of rho. If F has the equal-time kinetic C^eta modulus H of FPH1,
0<eta<=1, and V_rho>0, then

    budget<=C V_rho [1+
                 sqrt((1+log_+(H/sqrt(V_rho)))/eta)].      (FPC1.2)

Constant colors have zero current. This is a theorem about the specified
frozen, wrapped observation experiment. It does not assert uniform
comparability of actual CSO phase laws.

## FPC2. Weighted Gaussian energy and two elementary comparison facts

For a positive matrix A on R^(2d), let P_A be the torus heat operator
with Fourier multiplier exp(-n^T A n). Define

    p_A=P_A rho,       m_A=P_A(rho F)/p_A,
    E(A)=integral p_A |m_A-bar F_rho|^2.

The bounds c_rho<=p_A<=C_rho hold for every A. If B>A in matrix order,
the Gaussian convolution of covariance 2(B-A) gives

    m_B=P_(B-A)(p_A m_A)/p_B.

The usual conditional variance identity gives

    E(A)-E(B)
       =E[|m_A(Y)-m_B(Y+G)|^2]>=0,                      (FPC2.1)

where Y has density p_A and G is independent Gaussian of covariance
2(B-A), with the observations wrapped.

The first comparison needed below is

    ||m_A-m_B||_2^2<=C_rho,c_rho [E(A)-E(B)].             (FPC2.2)

Here and below the same letter C for a numerical constant is distinct
from the copied covariance matrix. To prove (FPC2.2), put g=m_A and
Delta=B-A. The exact pair-variance formula and p_A,p_B bounds imply

    E(A)-E(B)>=c_rho^2/C_rho
                                 [||g||_2^2-||P_Delta g||_2^2].

Indeed the integral in the observation of the product of its two
Gaussian kernels is the heat kernel at 2Delta. On the other hand,
conditional Jensen and the lower bound on p_B give

    ||m_B-g||_2^2
       <=c_rho^(-1) E|g(Y)-g(Y+G)|^2
       <=2 C_rho/c_rho
                              [||g||_2^2-<g,P_Delta g>].

The scalar Fourier inequality 1-e^(-r)<=1-e^(-2r) completes the proof.
No gradient bound on p_A was used.

The second comparison is the reverse Gaussian variance jet estimate,
for k=1,2,

    ||D_v^k m_A||_2
       <=C ||A^(-1/2) E_v||^k
                                   sqrt(E(A/2)-E(A)),  (FPC2.3)

where E_v embeds the velocity coordinates. For clarity, apply the
conditional convolution formula from A/2 to A. Its Gaussian has
covariance A. Relative to that Gaussian, the conditional density is
between c_rho/C_rho and C_rho/c_rho. Differentiating its convolution
kernel, the posterior gradient is the conditional covariance of
m_(A/2) with the Gaussian score. Conditional Cauchy--Schwarz bounds it
by the conditional color standard deviation times C||A^(-1/2)E_v||.
The integrated conditional variance is E(A/2)-E(A), by (FPC2.1).

For the Hessian, differentiate the quotient once more. The terms are
the conditional covariance with the Gaussian second kernel derivative,
plus the product of the posterior gradient and the logarithmic gradient
of p_A. The conditional second score moment and fourth Gaussian moment
are bounded by the same density comparison; the logarithmic gradient
is at most C||A^(-1/2)E_v||. This proves the k=2 bound. Wrapped kernels
can be handled by retaining the unwrapped Gaussian increment as an
auxiliary variable in the same conditional calculation. The constants
are dimensional and depend only on the two density bounds.

## FPC3. Selecting matrix-comparable horizon scales

By SCM marginal scaling it suffices to fix a unit-horizon copied matrix
C and a positive amplitude a. Put

    Sigma_h=a h^(2/sigma) D_h C D_h,
    D_h=diag(h I_d,I_d),
    b_0=a lambda_min(C),   b_1=a||C||,   K=b_1/b_0,
    H_0=max(2,(4K)^(sigma/2)).

For every h>0,

    Sigma_(H_0 h)>=4 Sigma_h,
    Sigma_(h/H_0)<=Sigma_h/4.                            (FPC3.1)

To check this directly, take out the common congruence h^(2/sigma)D_h.
The inner matrix at horizon H_0 h is
H_0^(2/sigma) D_(H_0) (aC) D_(H_0), bounded below by
H_0^(2/sigma)b_0 I. The inner matrix at h is bounded above by b_1 I.
The chosen H_0 makes their ratio at least four. The second inequality
is the first applied with h/H_0. In particular,

    log H_0<=C_sigma(1+log K).

Although Sigma_h need not be increasing between these separated scales,
the nonnegative debit

    e(h)=E(Sigma_(h/H_0))-E(Sigma_(H_0 h))

has the EXACT total

    integral_0^infinity e(h) dh/h
                                     =2 log(H_0) V_rho. (FPC3.2)

For proof set t=log h and integrate on [-R,R]. The two shifted integrals
cancel in the interior. Their endpoint intervals have length
2log(H_0). As h tends to zero the Gaussian operators approximate the
identity, so E(Sigma_h) tends to V_rho; as h tends to infinity the torus
Gaussian converges uniformly to Haar, so E(Sigma_h) tends to zero.
Boundedness by V_rho and nonnegativity of e justify the limit. No
unproved continuous-h monotonicity was invoked.

## FPC4. A full-range normalized posterior square function

Write m_h=m_(Sigma_h) and g_h=m_h-m_(H_0 h). From (FPC2.2),
(FPC2.3), and (FPC3.1),

    ||g_h||_2<=C sqrt(e(h)),
    ||grad_v g_h||_2<=C b_0^(-1/2) h^(-1/sigma) sqrt(e(h)),
    ||Hess_v g_h||_2<=C b_0^(-1) h^(-2/sigma) sqrt(e(h)). (FPC4.1)

For example Sigma_(h/H_0)<=Sigma_h/2, so
E(Sigma_h/2)-E(Sigma_h)<=e(h). The same debit bounds the jet
estimate at H_0 h. Matrix inversion gives
||Sigma_h^(-1/2)E_v||<=b_0^(-1/2)h^(-1/sigma).

For the stable difference quantities D_v,Phi_v defined in FPH2,
elementary radial splitting gives, for any smooth g,

    D_v(g)^(1/2)<=C ||g||_2^(1-sigma/2)
                                      ||grad_v g||_2^(sigma/2),
    Phi_v(g)<=C ||g||_2^(1-sigma/2)
                                    ||Hess_v g||_2^(sigma/2).           (FPC4.2)

Both inequalities follow by splitting |w| at the ratio of the two
norms and using either the norm bound or the first/second Taylor bound.

Consequently

    D_v(g_h)^(1/2)<=C b_0^(-sigma/4) h^(-1/2) sqrt(e(h)),
    Phi_v(g_h)<=C b_0^(-sigma/2) h^(-1) sqrt(e(h)).

The exact telescope m_h-bar F_rho=sum_(j>=0) g_(H_0^j h)
converges in L^2, since m_(H_0^j h) tends to bar F_rho. Apply the
triangle inequality for the stable square seminorm and for Phi_v,
multiply by h^(1/2) and h respectively, and take the L^2(dh/h) norm.
The resulting convolution weights are H_0^(-j/2) and H_0^(-j), with
uniformly bounded sums since H_0>=2. Equation (FPC3.2) then yields

    integral_0^infinity D_v(m_h)dh
                      <=C b_0^(-sigma/2) log(H_0) V_rho,
    integral_0^infinity h Phi_v(m_h)^2 dh
                      <=C b_0^(-sigma) log(H_0) V_rho.   (FPC4.3)

Finite telescopes, followed by Fatou for the difference functionals,
justify the estimate without assuming its integrability beforehand.
This proves the all-order square function despite the absence of a
scalar heat parameter.

## FPC5. Current identity, fine horizons, and coarse horizons

For a fixed current channel, let r_z(j)<=g_q(j) be the even scalar
Gaussian envelope from FPH2. With the now nonuniform prior put

    a_j=P_(Sigma_h)(rho r_.(j)),
    c_j=P_(Sigma_h)(rho F r_.(j))-m_h a_j.

The exact identity (FPH2.1) still holds with these a_j,c_j, because they
already include the observation density. They satisfy

    a_j<=C_rho g_q(j),
    ||c_j||_2<=sqrt(C_rho) g_q(j) sqrt(E_pre(h)),
    E_pre(h)=V_rho-E(Sigma_h).

The last inequality follows from conditional Cauchy--Schwarz and
p_(Sigma_h)^2<=C_rho p_(Sigma_h). Hence the full current envelope is

    integral nu(dq)dtheta/2 |T_(q,theta)|
          <=C [D_v(m_h)+sqrt(E_pre(h)) Phi_v(m_h)].        (FPC5.1)

Set L_0=max(b_0^(-sigma/2),b_0^(-sigma/(2(1+sigma)))) as in FPH.
For the fine horizon range 0<h<L_0, Cauchy--Schwarz and (FPC4.3) give

    integral_0^(L_0) sqrt(E_pre(h)) Phi_v(m_h)dh
       <=C b_0^(-sigma/2)
                  sqrt(V_rho log(H_0) J),
    J=integral_0^(L_0) E_pre(h) dh/h.                    (FPC5.2)

One must not extend the second integral to infinity without a weight:
E_pre tends to V_rho. We instead estimate coarse horizons directly.
Put q_h=P_(Sigma_h)(rho(F-bar F_rho)), whose input has zero Haar mean.
The torus spectral gap and Gaussian derivative bounds imply, k=0,1,2,

    ||D_v^k(m_h-bar F_rho)||_2
        <=C b_0^(-k/2) h^(-k/sigma)
                  exp(-c lambda_min(Sigma_h)) sqrt(V_rho).             (FPC5.3)

For k=0 this follows from q_h/p_h and p_h>=c_rho. For k=1,2,
Fourier multipliers bound derivatives of q_h by
||Sigma_h^(-1/2)E_v||^k exp(-c lambda_min(Sigma_h)) times its
input L^2 norm. Derivatives of p_h have L-infinity bounds
C||Sigma_h^(-1/2)E_v||^k by the Gaussian kernel L^1 derivative
bounds. Quotient differentiation then gives (FPC5.3).

Interpolating the k=0,2 bounds as in (FPC4.2) gives

    Phi_v(m_h)<=C b_0^(-sigma/2) h^(-1)
                  exp(-c lambda_min(Sigma_h)) sqrt(V_rho).

Also lambda_min(Sigma_h)>=b_0
min(h^(2/sigma),h^(2+2/sigma))>=f(h/L_0), with f from FPH4.
Thus, using E_pre<=V_rho,

    integral_(L_0)^infinity sqrt(E_pre(h)) Phi_v(m_h)dh
                                      <=C b_0^(-sigma/2) V_rho.       (FPC5.4)

This separate coarse estimate is essential: placing a growing horizon
weight in (FPC3.2) would introduce a polynomial H_0 loss, which need
not have an integrable copied-covariance moment.

## FPC6. Logarithmic color control and copied averaging

Conditional expectation minimizes quadratic prediction error. Using
F(O) as a comparison estimator and then rho<=C_rho gives

    E_pre(h)<=E|F(Z)-F(Z+G)|^2
       <=2 C_rho sum_(n!=0)
                (1-exp(-n^T Sigma_h n))|F_hat(n)|^2.     (FPC6.1)

It also gives E_pre<=V_rho. The same scalar integration as FPH5,
now only over 0<h<L_0, yields

    J<=C [L_kin(F)+V_rho
                            (1+log_+b_1+|log b_0|)].    (FPC6.2)

The replacement of Haar variance by V_rho uses
c_rho Var_Haar(F)<=V_rho<=C_rho Var_Haar(F), which follows by
minimizing squared distance to constants. Alternatively the kinetic
Holder comparison gives

    E_pre(h)<=min(V_rho,C H^2
                   [b_1^eta+b_1^(eta/(1+sigma))]h^(2eta/sigma)),

and hence

    J<=C V_rho[(1+log_+(H/sqrt(V_rho)))/eta
                              +1+log_+b_1+|log b_0|].   (FPC6.3)

Combining (FPC4.3), (FPC5.2), and (FPC5.4), the fixed-C cost is at most

    C b_0^(-sigma/2) [V_rho(1+log H_0)
                           +sqrt(V_rho log(H_0) J)].    (FPC6.4)

Since log H_0<=C_sigma(1+log(b_1/b_0)), every positive upper-eigenvalue
cost in this expression is logarithmic. SCM supplies all inverse
moments of lambda_min(C) and all logarithmic moments of ||C||.
Cauchy--Schwarz pays their products; integrating a over its fixed
compact positive logarithmic interval is harmless. Equations (FPC6.2)
and (FPC6.3) therefore prove (FPC1.1) and (FPC1.2).

## FPC7. What remains outside this theorem

The theorem permits arbitrarily rough, rapidly oscillating comparable
phase densities. It does not need a covariance family with a positive
continuous derivative, a derivative bound on the density, or an
independent-convolution interpretation of an adaptive physical process.
Its matrix-scale argument is valid at every 0<sigma<2.

It still requires fixed upper and lower density bounds on the frozen
prior. Such bounds have not been proved uniformly for the original
increment-even class, and saved forward-concentration mechanisms warn
against silently imposing them. The current maps retain their true
state dependence, but the prior is frozen; no physical-time derivative
of that prior is estimated here. Consequently this auxiliary positive
result does not close the all-order target or the actual CSO overlap
criterion.
