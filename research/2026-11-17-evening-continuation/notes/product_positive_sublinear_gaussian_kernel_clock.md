# A direct positive-kernel clock for sublinear Gaussian risks

Date: 2026-11-17 UTC. Author: `/root/product_current`.
Identifier: **PKC28**, version 2.
Status: exact frozen-label Gaussian current and explicit kinetic clock; deterministic output padding and zero-gray compatibility are included. Live-label commutators, actual overshoot sinks, and the complete Holder target remain open.

## 1. Actual law, fixed weight, and the scope of the assertion

Write `sigma=2s in (0,2)` and `nu(dw)=|w|^(-d-sigma)dw`. In free kinetic coordinates the original even mark w moves the actual phase point z by `L_t w`, and its actual coefficient satisfies `lambda<=q(t,z,w)<=Lambda` and `q(w)=q(-w)`. No source-receiver symmetry or replacement law is used.

Let mu_t be the actual finite phase/label measure, with immutable label f for the FROZEN current in this note. Let

    mu_y(df)=int g_Gamma(y-z) mu(dz,df),

where g_Gamma is the centered Gaussian of covariance Gamma>0. Fix a positive probability density rho(y), independent of the actual population and of Gamma and t in this free chart. Put `W=rho^(1-p)`, `0<p<1`.

The main application is the normalized interval risk

    L_a(f)=[(a-f)_+ +(f-a-(1-delta))_+]/delta,
    B(mu_y)=inf_(0<=a<=delta) mu_y(L_a),
    E_epsilon=int W(y)[B(mu_y)+epsilon rho(y)]^p dy.       (PKC1)

For the bounded-label face statements take 0<=f<=1, so 0<=L_a<=1. The output padding `epsilon rho(y)` is a deterministic term in the functional. It is NOT an actual particle population, is NOT reconvolved when Gamma changes, and is NOT included in a receiving measure. This convention is part of PKC1.

At a differentiable active interval a_y the actual-population first variation is

    ell_y(f)=p W[B+epsilon rho]^(p-1)L_(a_y)(f)>=0,
    int ell_y(f) dmu_y(f)
         =p W[B+epsilon rho]^(p-1)B
         <=p W[B+epsilon rho]^p.                         (PKC2)

For epsilon>0 it is bounded by `p epsilon^(p-1)` on bounded labels. The main clock proof uses only positivity and the Euler UPPER bound in PKC2. It therefore applies to any differentiable monotone functional of the Gaussian-observed positive measure satisfying the same bound, not only to interval risks. Concavity is used in the optional reserve statement below, not in the basic kernel inequality.

All derivatives first have their literal finite-annulus/positive-Gaussian-floor meaning. Fixed epsilon makes the population first variation bounded and gives ordinary full-mark Gaussian pairings. Smooth positive approximations to the envelope can be used before limits. The live-label derivative is not included in this frozen calculation.

## 2. The pointwise kernel inequality

Fix h=L_t w and set

    b=h^T Gamma^(-1)h,
    xi=h^T Gamma^(-1)(y-z),
    J_h g=[g(y-z+h)+g(y-z-h)-2g(y-z)]/2.

Exactly,

    J_h g/g=exp(-b/2) cosh(xi)-1,
    partial_hh g/g=xi^2-b.                               (PKC3)

For b<=1 set `c0=exp(-1/2)/2`. Since `cosh(xi)>=1+xi^2/2`,

    J_h g>=c0 partial_hh g
                 -[1-exp(-b/2)-c0 b]g,
    J_h g>=-[1-exp(-b/2)]g.                              (PKC4)

Split the ORIGINAL coefficient as q=lambda+(q-lambda), and apply the first bound to the lambda part and the second to the nonnegative remainder. This gives the pointwise estimate

    q J_h g>=lambda c0 partial_hh g
                 -[Lambda(1-exp(-b/2))-lambda c0 b]g
             >=lambda c0 partial_hh g-(Lambda/2)b g,
                                                    b<=1. (PKC5)

For b>1, positivity of cosh gives simply

    q J_h g>=-Lambda g.                                  (PKC6)

The sign of partial_hh g is retained throughout. No comparison of separately signed density currents, log-semiconvexity of the optimized risk, or positive Fisher assertion is needed.

## 3. Integrate the actual first variation

Define the exact ellipsoidal quantities

    A=L_t^T Gamma^(-1)L_t,
    M(A)=int_(w^T A w<=1) ww^T nu(dw),
    Psi(A)=int min(w^T A w,1) nu(dw).                    (PKC7)

Let J_phys denote the frozen physical current of E_epsilon. Multiply PKC5--6 by the NONNEGATIVE ell_y(f), integrate against the original sender phase/label measure and output y, and use PKC2. The Gaussian covariance identity is

    partial_Gamma[hh^T]g=(1/2)partial_hh g.

Consequently

    J_phys>=lambda exp(-1/2)
              [L_t M(A)L_t^T]:partial_Gamma E_epsilon
              -p Lambda Psi(A) E_epsilon.               (PKC8)

One may replace Psi by the slightly smaller exact error integral with b/2 on b<=1; PKC8 uses the simpler bound. The positive-floor covariance derivative in PKC8 is the ACTUAL derivative of the functional, including its active-envelope first variation. It is not a frozen-optimizer approximation. Indeed the entire proof can first combine the physical and covariance operators at the pointwise kernel level, and only then multiply by any actual active nonnegative first variation.

If the covariance path solves

    Gamma'(t)=-lambda exp(-1/2)L_t M(A_t)L_t^T,           (PKC9)

the covariance terms cancel exactly and

    dE_epsilon/dt>=-p Lambda Psi(A_t) E_epsilon          (PKC10)

for the frozen actual law, before separately retained sources and true sinks. A time-dependent weight or output padding would add its own derivative. The rho and epsilon in PKC1 are fixed, so there is no such term here.

## 4. An explicit kinetic covariance and its exact clock

Choose a prospective horizon T_* and work before it. Set

    tau=T_*-t,
    z=(x+(T_*-t)v,v),
    L_t=(tau I,I)^T,
    q0=2/sigma,
    chi=2(q0+1)=2+4/sigma,
    m_(d,sigma)=|S^(d-1)|/[d(2-sigma)].

The symbol q0 here is a deterministic exponent, not the original mark row q. Define

    Gamma(t)=a0 int_0^tau u^(q0-1) L_u L_u^T du
       =a0 [[tau^(q0+2)/(q0+2), tau^(q0+1)/(q0+1)],
             [tau^(q0+1)/(q0+1), tau^q0/q0]] tensor I_d. (PKC11)

This is positive definite for every tau>0. A direct 2 by 2 inverse gives

    A_t=(chi/a0) tau^(-2/sigma) I_d,
    M(A_t)=m_(d,sigma)(chi/a0)^((sigma-2)/2)
                         tau^(2/sigma-1) I_d.           (PKC12)

Thus PKC9 holds EXACTLY when

    a0^(sigma/2)=lambda exp(-1/2)m_(d,sigma)
                                  chi^((sigma-2)/2).    (PKC13)

For completeness, polar integration gives for general positive A

    M(A)=(2-sigma)^(-1) int_S theta theta^T
                    (theta^T A theta)^((sigma-2)/2)dtheta,
    Psi(A)=2/[sigma(2-sigma)] int_S
                    (theta^T A theta)^(sigma/2)dtheta.   (PKC14)

Substitution of PKC12--13 yields

    Psi(A_t)=exp(1/2) [2d chi/(sigma lambda)]/tau,
    gamma=p (Lambda/lambda) exp(1/2) 2d chi/sigma,
    dE_epsilon/dt>=-(gamma/tau) E_epsilon.               (PKC15)

Every constant is independent of the positive fine floor, the number of active losses, delta, and epsilon. Choosing one sufficiently small STRUCTURAL p makes gamma<1. To keep an actual positive floor, stop at tau=tau_f>0. The prospective horizon is fixed before the current is integrated; no terminal singular covariance is evaluated. Standard horizon averaging has an integrable factor tau^(-gamma) when gamma<1, provided all separately retained sources and sinks are paid.

## 5. Full marks, output padding, and smooth envelope approximation

For fixed epsilon>0, bounded labels and fixed positive Gamma, PKC2 bounds the first variation uniformly. Both the full even stable Gaussian generator and every Gaussian covariance derivative have finite L1 norm. Hence the pairings in PKC8 are ordinary absolutely convergent observation-integrated pairings. The original latent measure may be singular; only its finite mass is used. The actual row q remains inside its original bounds pointwise.

A finite collection of positive linear losses can be regularized by the negative power mean

    B_r=(sum_j c_j Q_j^(-r))^(-1/r),
    c_j>0, sum c_j=1, r>0.

It is smooth, increasing, concave and homogeneous of degree one. Its Hessian quadratic form is

    (r+1)B_r^(r+1)
      [B_r^r(sum c_j Q_j^(-r-1)dQ_j)^2
                       -sum c_j Q_j^(-r-2)(dQ_j)^2]<=0

by Cauchy--Schwarz. An actual Q_j can vanish identically, so before this formula use the POSITIVE COORDINATES `Q_j+zeta rho(y)` with zeta>0. This additional coordinate padding is also deterministic at the output and fixed in time and Gamma. Positivity and full Euler homogeneity of the power mean imply that its derivative in the ACTUAL coordinates satisfies `sum_j Q_j partial_j B_r<=B_r`; therefore the same Euler upper bound and kernel clock still hold. Let zeta tend to zero after the finite-floor proof. Letting r increase and then refining a finite grid of interval endpoints recovers the infimum. For a uniform bound on the smooth first variation, choose r sufficiently large relative to the finite grid size; the sum of power-mean derivatives is then bounded by a fixed constant. Alternatively use the differentiable-envelope chain rule, retaining the common active derivative for the physical and covariance pieces. The final epsilon output padding in PKC1 is kept outside B throughout. If additional strictly convex penalties in a are used, they must be included in the declared regularized losses, as in the BIR audit.

At epsilon=0, a separate positive/negative full-mark current need not be finite. PKC8 remains a legal finite-annulus statement and gives the corresponding lower extended inequality whenever the covariance term has its declared limit. No subtraction of unrelated infinite currents is asserted. The epsilon>0 theorem is the ordinary full-mark version used for current testing.

## 6. A reserved constant-row current

If a nonnegative finite-edge concavity reserve is useful for a LIVE source, first split off lambda/2 from q and apply PKC5--15 to the residual row, whose lower bound is lambda/2 and upper bound at most Lambda. This doubles the displayed gamma bound and leaves `(lambda/2) J_const` untouched. For the UNPADDED concave homogeneous functional `F(mu_y)=B(mu_y)^p`, define

    D(t,s)=DF(mu_s)[mu_t]-F(mu_t)+(1-p)F(mu_s)>=0.

For one paired shift the exact constant-row identity is

    J_const,h=(1/2)int W_s[D(s+h,s)+D(s-h,s)]ds
                                  +int F(mu_s) J_h W_s ds. (PKC16)

The last term is the literal fixed-weight current. If rho is a Student density with fixed exponent, the bounded lower logarithmic Hessian of W and positivity give

    J_h W>=-C min(|h|^2,1) W.

On a bounded physical-time interval, integrating this against the full stable marks with h=L_t w costs only `C int min(|L_t w|^2,1)nu(dw)`, a bounded structural PHYSICAL-TIME clock. It does not involve the Gaussian floor. This reserve is separate from the covariance cancellation in PKC8. Its detailed use with deterministic output padding requires keeping that padding's explicit affine contribution in the concavity identity; no unpadded homogeneous formula is silently imported into a padded source ledger.

## 7. Exact zero-gray compatibility and faces

For every a, `L_a(f)=0` when `delta<=f<=1-delta`. Deleting an actual receiver supported there changes no Q_a and no B. It therefore leaves PKC1 exactly unchanged EVEN WITH deterministic output padding, at time atoms and where the unpadded B is zero. No derivative is multiplied by zero. True opposite-endpoint overshoots and true box exits remain separate.

For bounded labels, Holder and `(x+y)^p<=x^p+y^p` give

    E_epsilon<=mu(1)^p+epsilon^p,
    0<=E_epsilon-E_0<=epsilon^p.                         (PKC17)

The coarse original-bit cores and actual-field fidelity from ZGR28 give a positive coarse face. At a fine face where all good labels fit one admissible interval, `B<=P_bad`, so

    E_epsilon^fine<=e_bad^p+epsilon^p.                  (PKC18)

The padding baseline is retained exactly. Taking epsilon to be a fixed negative power of `L=log(1/alpha)` is consistent with the floor-independent clock, but its effect on the ACTUAL live source must still be paid.

## 8. Exact remaining source obligation

At fixed epsilon the derivative is the ell in PKC2. For an actual live field jump D, the additional current is

    beta_t[L_(a_t)(f+D)-L_(a_t)(f)-D L'_(a_t)(f)]
       +D[beta_t L'_(a_t)(f)-beta_s L'_(a_s)(f)],
    beta_y=p W[B+epsilon rho]^(p-1),                    (PKC19)

plus the sender drift `beta_s L'_(a_s)(f)b_F`. The first term is a nonnegative receiving convex remainder; the second remains signed. PKC8 does not absorb it. The exact CPB fold relation may supply additional positive drift at endpoint senders, but that is a separate native derivation. No solution of the Holder target is claimed here.

## Provenance

All kernel estimates PKC3--15 are derived explicitly here. The interval-risk faces and source orientation are BIR28 v2 `8b97810a7ae47aa189bde262b54da20a8afab857` and ZGR28 v1 `1ac090b95d678a648471b4ceec9014a8aed818aa`. The original Gaussian full-mark ledger is consistent with GFC28 v1 `2e8c26a824096a5be95171fd9fd5ecef1d4dd8dd`; this note uses sublinear Euler homogeneity and a fixed external weight, so it is a different normalization from the degree-one GFC functional. Native coarse/fine and true-stop hypotheses remain those of CPB/GEC, not conclusions of PKC.

Version 2 makes the positive-coordinate regularization explicit when an actual candidate loss vanishes. Version 1 is preserved exactly at `../versions/product_positive_sublinear_gaussian_kernel_clock_v1.md`, blob `27a38abc1f9594c70b6a1950e00adc8fae608483`. No kernel constant or main current changes.

Fixed authorized window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
