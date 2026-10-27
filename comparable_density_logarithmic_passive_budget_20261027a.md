# The logarithmic passive budget survives a bounded measurable spatial weight

Date: 2026-10-27. Author: /root/near_local_audit.
Status: complete positive auxiliary candidate, author checked;
independent review requested.

This extends UPL's exactly uniform spatial prior to an arbitrary
measurable density bounded above and below. The new ingredient is
a square function for NORMALIZED heat averages. It uses their
weighted energy dissipation and a telescope over heat times, so no
derivative or Fourier regularity of the prior density is required.
The proof covers every 0<sigma<2.

Inputs read completely:

- uniform_periodic_logarithmic_passive_budget_20261027a.md (UPL),
  0d08e9ffa64c863b78fb876172272f80c0609961;
- stable_kinetic_covariance_inverse_moments_20261026b.md (SCM),
  7f24f574abc657cc00cd179d038bf82a651df40f;
- HCB and PIP, as cited in UPL.

The heat-band telescope below was proposed and derived by this
author. The viscosity worker independently noted a direct
gradient/Hessian-energy route in 1<sigma<2; that restricted route
is not used here.

## CDL1. Precise theorem

Use UPL's d-dimensional torus, full directional copied covariance,
current measure nu(dq), compact positive amplitude interval, and
odd increasing scalar directional maps with fixed bi-Lipschitz
bounds. The hidden velocity is still zero. Replace Haar spatial
law by

    P_Y(dy)=rho(y)dy,
    integral rho dy=1,
    0<c_rho<=rho(y)<=C_rho<infinity a.e.,                  (CDL1.1)

where dy is normalized Haar measure. No regularity of rho is assumed.
Let 0<=F<=1 and put

    F_bar=integral rho F,
    V_rho=integral rho |F-F_bar|^2,
    L_log(F)=sum_(n!=0) log(2+|n|^2)|F_hat(n)|^2.          (CDL1.2)

The first variation uses the TRUE posterior for this weighted prior.
Then

    E_copy integral_(h>0) dh integral_(q>0) nu(dq)
       integral dtheta/2 integral da/a |T_(q,theta)|
       <= C [V_rho+sqrt(V_rho L_log(F))].                 (CDL1.3)

C additionally depends on c_rho,C_rho, but on no derivative or
oscillation scale of rho. An infinite right side is allowed.
Every finite right side proves absolute convergence over the entire
quadrant.

If F has spatial Holder seminorm H and exponent 0<beta<=1, then

    budget <= C V_rho
       [1+sqrt((1+log_+(H/sqrt(V_rho)))/beta)].             (CDL1.4)

When V_rho=0 the current is zero and the quotient involving its
square root is not used. The Fourier norm in CDL1.2 is the ordinary
Haar Fourier norm of the COLOR, not of rho or rho F.

No assertion that an actual evolving kinetic prior satisfies
(CDL1.1) is made. The bounded-comparability assumption is a genuine
remaining premise for such an application.

## CDL2. Normalized heat averages and their exact energy

Fix any positive matrix G. Let P_t be the periodic Gaussian heat
operator with multiplier exp(-t n^T G n), and define

    p_t=P_t rho,       q_t=P_t(rho F),       m_t=q_t/p_t,
    E(t)=integral p_t |m_t-F_bar|^2.                      (CDL2.1)

For every t>0 these functions are smooth and
c_rho<=p_t<=C_rho. Direct heat differentiation and integration by
parts give

    E'(t)=-2 integral p_t |grad_G m_t|^2,
    grad_G g=G^(1/2) grad g.                             (CDL2.2)

Here the mean under p_t remains F_bar. Strong heat approximation
at zero and the lower bound on p_t imply
E(0+)=V_rho. At infinity m_t converges to F_bar.

Write b_0=lambda_min(G)>0. The torus Poincare inequality gives

    E(t)<=C_rho b_0^(-1)||grad_G m_t||_2^2.

Indeed the p_t-weighted mean is optimal, so one may compare with
the unweighted mean of m_t and then use the nonconstant Fourier
spectral gap n^T G n>=b_0. Combining with CDL2.2 yields

    E(t)<=V_rho exp[-(2c_rho/C_rho)b_0 t],
    integral_0^infinity ||grad_G m_t||_2^2 dt<=C V_rho,
    integral_0^infinity t||grad_G m_t||_2^2 dt
                                         <=C V_rho/b_0. (CDL2.3)

For the last bound integrate -t E'(t), or first do so on a finite
interval and use the displayed exponential decay. None of these
calculations differentiates rho at time zero.

## CDL3. Smoothing estimates that only use the bounds on the weight

For 0<s<t set r=t-s and g=m_s. The semigroup identity gives

              m_t=P_r(p_s g)/P_r p_s.                   (CDL3.1)

There is a constant depending only on d,c_rho,C_rho such that

    ||grad_G m_t||_2<=C||grad_G g||_2,
    ||Hess_G m_t||_2<=C r^(-1/2)||grad_G g||_2,
    ||partial_t m_t||_2<=C r^(-1/2)||grad_G g||_2,         (CDL3.2)

where Hess_G g=G^(1/2)D^2g G^(1/2). These constants do not
depend on G's condition number.

Here is a direct proof, including the quotient derivatives. Use
the Euclidean Gaussian K_r^G with covariance 2rG against periodic
extensions. Translation invariance of Haar L2 gives

    ||g(.-z)-g||_2
              <=|G^(-1/2)z| ||grad_G g||_2.              (CDL3.3)

Also

    m_t(x)-g(x)
      =[P_r p_s(x)]^(-1)
         integral K_r^G(z)p_s(x-z)[g(x-z)-g(x)]dz.

Thus its L2 norm is at most C sqrt(r)||grad_G g||_2.
Gaussian derivative moments give, for k=1,2,

    ||D_G^k P_r p_s||_infinity<=C r^(-k/2),
    integral |D_G^k K_r^G(z)| |G^(-1/2)z| dz
                                        <=C r^((1-k)/2).

All matrix derivative norms here can be taken componentwise and
summed, with a dimension-dependent constant.

The numerator of the first quotient derivative is
grad_G P_r(p_s g)-m_t grad_G P_r p_s. Subtract g(x) inside
the convolution. The difference term is bounded using CDL3.3;
the remaining term is (g-m_t)grad_G P_r p_s.
The preceding estimates prove the first part of CDL3.2.

For the Hessian, the quotient identity is

    p_t Hess_G m_t
      =D_G^2 P_r(p_s g)-m_t D_G^2 p_t
                       -2 sym(grad_G p_t tensor grad_G m_t).

Subtract g(x) in the second-derivative convolution and use the
same estimates. Every term is bounded by
C r^(-1/2)||grad_G g||_2. Division by p_t>=c_rho proves
the Hessian bound.

Finally the normalized heat equation is exactly

    partial_t m_t=tr(Hess_G m_t)
                    +2 grad_G log p_t dot grad_G m_t.

The Gaussian first-derivative bound for p_t and the first two
parts of CDL3.2 prove its last part. This uses no derivatives
of p_s inside the convolution.

## CDL4. Local energy bands and a coarse heat-time telescope

Define the nonnegative band energy

    d(t)=integral_(t/8)^(t/2)||grad_G m_s||_2^2 ds,
    g_t=m_t-m_(2t).                                      (CDL4.1)

Average CDL3.2 over s in [t/8,t/4]. For the estimates at 2t,
average over s in [t/4,t/2]. The results give

    ||grad_G m_t||_2<=C t^(-1/2)sqrt(d(t)),
    ||Hess_G m_t||_2<=C t^(-1)sqrt(d(t)),                  (CDL4.2)

and the analogous endpoint estimates at 2t with the same d(t).
To bound g_t itself, integrate partial_r m_r for t<=r<=2t.
The earlier averaging interval [r/8,r/4] lies in [t/8,t/2],
so CDL3.2 gives ||partial_r m_r||_2<=C r^(-1)sqrt(d(t)).
Therefore

    ||g_t||_2<=C sqrt(d(t)),
    ||grad_G g_t||_2<=C t^(-1/2)sqrt(d(t)),
    ||Hess_G g_t||_2<=C t^(-1)sqrt(d(t)).                 (CDL4.3)

Tonelli and CDL2.3 yield the global band budget

    integral_0^infinity (1+b_0 t)d(t) dt/t<=C V_rho.      (CDL4.4)

Explicitly, for a fixed s the t interval is [2s,8s].
Its dt/t integral is log 4, and its b_0 dt integral is
6b_0 s, giving exactly the two terms paid in CDL2.3.

Since m_t tends to F_bar at infinity, the exact coarse telescope is

    m_u-F_bar=sum_(k=0)^infinity g_(2^k u).                (CDL4.5)

It holds in L2 for every u>0. When applying a seminorm to it,
use finite sums first and then Fatou; the bounds below supply
the required integrability.

## CDL5. Stable square functions for every order between zero and two

Let M be any real d by d matrix and
kappa=||G^(-1/2)M||. As in UPL, define

    D_M(g)=integral ||g(.+Mw)-g||_2^2 |w|^(-d-sigma)dw,
    Phi_M(g)=integral ||g(.+Mw)+g(.-Mw)-2g||_2
                                             |w|^(-d-sigma)dw.

For any smooth g, splitting the radial integral between its L2
and derivative bounds gives

    D_M(g)^(1/2)
       <=C kappa^(sigma/2)
                  ||g||_2^(1-sigma/2)||grad_G g||_2^(sigma/2),
    Phi_M(g)
       <=C kappa^sigma
                  ||g||_2^(1-sigma/2)||Hess_G g||_2^(sigma/2).
                                                               (CDL5.1)

The first uses min(2||g||_2,kappa|w|||grad_G g||_2);
the second uses min(4||g||_2,kappa^2|w|^2||Hess_G g||_2).
Both radial integrals converge precisely in the stated 0<sigma<2
range. If one of the relevant seminorms vanishes, the inequality
follows by a limit or by the corresponding constant-function fact.

Apply CDL5.1 to g_t and use CDL4.3:

    D_M(g_t)^(1/2)
               <=C kappa^(sigma/2)t^(-sigma/4)sqrt(d(t)),
    Phi_M(g_t)<=C kappa^sigma t^(-sigma/2)sqrt(d(t)).
                                                               (CDL5.2)

The first seminorm is a Hilbert norm of differences and satisfies
the triangle inequality; the second does so directly. Hence
CDL4.5 bounds the corresponding quantities of m_u by the sums
of CDL5.2 over t=2^k u.

For any a>0, Minkowski in L2(du/u) shows

    integral (sum_(k>=0)2^(-ka)sqrt(d(2^k u)))^2 du/u
        <=(sum_(k>=0)2^(-ka))^2 integral d(s) ds/s.

The same estimate holds with weight 1+b_0u, since after s=2^k u,
1+b_0u=1+2^(-k)b_0s<=1+b_0s. Taking a=sigma/4 or sigma/2
and using CDL4.4 proves

    integral_0^infinity u^(sigma/2-1)D_M(m_u)du
                                   <=C kappa^sigma V_rho,
    integral_0^infinity (1+b_0u)u^(sigma-1)Phi_M(m_u)^2du
                                   <=C kappa^(2sigma)V_rho.
                                                               (CDL5.3)

This is the weighted-prior replacement for UPL's Fourier-orthogonal
heat square function. It does not use Fourier regularity of rho.

## CDL6. Exact passive current with the true weighted posterior

Fix copied C and amplitude a. Use UPL's blocks

    B=C_xx-C_xv C_vv^(-1)C_vx,
    M=-C_xv C_vv^(-1),       G=aB.

At copied horizon scaling u=h^(2gamma), gamma=1+1/sigma,
the spatial observation density is p_u=P_(uG)rho and the posterior
is exactly m_u=P_(uG)(rho F)/p_u. Independence of the Schur
Gaussian and velocity observation proves this without changing
the prior.

Let r_y(j) be a scalar current density. It is even and obeys the
same Gaussian envelope g_q(j) as UPL2. Define

    a_j(s)=P_(uG)(rho r_.(j))(s),
    c_j(s)=P_(uG)(rho F r_.(j))(s)-m_u(s)a_j(s).

The exact centered-current identity is

    T=-integral a_j(s)|Delta_(hM theta j)m_u(s)|^2 dsdj
         +integral c_j(s)delta_(hM theta j)^2m_u(s) dsdj.
                                                               (CDL6.1)

Here a_j<=C_rho g_q and

    ||c_j||_2
       <=sqrt(C_rho)g_q(j)sqrt(E_pre(u)),
    E_pre(u)=V_rho-E(u).                                  (CDL6.2)

For the latter, conditional Cauchy--Schwarz gives
|c_j(s)|<=p_u(s)g_q(j)sqrt(Var(F|S=s)); integrate its square
and use p_u<=C_rho. This retains the actual shifted-law weight.

The full q and direction integration therefore gives

    integral nu(dq)dtheta/2 |T|
       <=C h^sigma [D_M(m_u)
                              +sqrt(E_pre(u))Phi_M(m_u)]. (CDL6.3)

Using h^sigma dh=(2gamma)^(-1)u^(sigma/2-1)du,
CDL5.3 and Cauchy--Schwarz bound the fixed-copy total by

    C kappa^sigma[V_rho+sqrt(V_rho J_G)],
    J_G=integral_0^infinity
                  E_pre(u)/[u(1+b_0u)]du.                (CDL6.4)

## CDL7. The color alone pays J_G and the covariance average

Conditional mean optimality permits the comparison estimator F(S):

    E_pre(u)<=E|F(Y)-F(Y+N_(2uG))|^2
       <=C_rho integral dy E|F(y)-F(y+N_(2uG))|^2.

Thus Parseval gives

    E_pre(u)<=2C_rho sum_(n!=0)
                       (1-exp(-u n^T G n))|F_hat(n)|^2. (CDL7.1)

Also E_pre(u)<=V_rho. Since the unweighted color variance V_Haar
satisfies c_rho V_Haar<=V_rho, the elementary scalar logarithmic
integral used in UPL5 proves

    J_G<=C [L_log(F)+V_rho log(b_1/b_0)],
    b_1=||G||.                                           (CDL7.2)

For a Holder color, the same comparison estimator instead gives
E_pre(u)<=min(V_rho,C H^2(u b_1)^beta). Integrating the minimum
exactly as in UPL5 gives

    J_G<=C V_rho[
          (1+log_+(H/sqrt(V_rho)))/beta
                                   +log(b_1/b_0)].       (CDL7.3)

Finally UPL6/SCM gives

    kappa^sigma<=a^(-sigma/2)||C^(-1)||^(sigma/2),
    log(b_1/b_0)
       <=log(1+||C||)+log(1+||C^(-1)||).

All required mixed expectations are finite by the full inverse
moments and logarithmic trace moments, with no independence
assumption. Averaging CDL6.4 and using CDL7.2 or CDL7.3 proves
CDL1.3--4.

## CDL8. Exact remaining interface

The positive extension is substantial at the level of the frozen
estimate: the spatial weight may be arbitrarily rough and need not
be constant, and its derivatives never enter the bound. The
bounded lower/upper ratio lets normalized heat posterior energy
replace Fourier orthogonality.

It does not establish comparable spatial densities for actual
coefficient-dependent kinetic priors, nor a bound after disclosing
velocity when the conditional spatial weights lack such a ratio.
General singular priors and arbitrary correlated receiver records
remain outside this theorem. In particular PIP's rare-prior
amplification and the full-class CSO overlap obligation remain
unaffected.
