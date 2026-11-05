# Exact periodic baseline budget and transfer to real probability priors

Date: 2026-10-26. Author: `/root/clock_hessian`.
Status: auxiliary lemmas with complete proofs; independent audit requested.
The root and this author independently identified the Fourier baseline
cancellation and discussed its use for the many-scale signed question.
This note records the constants, scope and real-line transfer explicitly.

Inputs: UCE `unconditional_clock_entropy_balance_20261026b.md`
(a356f8f9c32197264d407f4c106c30b1e9e71d20), FHP
`many_scale_full_horizon_passive_obstruction_20261026b.md`
(653720384456ed3692ba3bc63b8c25e5154eb595), and FPV
`stable_clock_fixed_prior_variance_20261026.md`
(4b7e49783f393cd424866991dc65bc04b9e83907).

## PBR1. Periodic frozen experiment

Fix a period L>0. Let Y be uniform on the circle R/(LZ), let its initial
velocity be zero, and let 0<=f(Y)<=1 be measurable. The independent copied
Gaussian has covariance 2a C_h, where

    C_h=[[M_2,-M_1],[-M_1,M_0]],
    B_h=M_2-M_1^2/M_0,   mu_h=M_1/M_0.

Observe position modulo L and velocity in R. Conditional Gaussian
factorization shows that the sufficient position observation is
w=x+mu_h v modulo L. Its pre-law is Y+N_(2a B_h) modulo L, and hence
its pre-posterior is

    m(w)=P_(aB_h)f(w),                                   (PBR1.1)

where P_t=exp(t partial_ww) is the circle heat semigroup.
The full observation mass has the independent velocity Gaussian factor;
that factor does not affect this posterior.

For a current map J=T_(q,Y)(B_q), the unconditional first variation is

    T_q=E[2f(Y)(m(w+mu_h J)-m(w))
                      -(m(w+mu_h J)^2-m(w)^2)],          (PBR1.2)

with w=Y+N_(2aB_h). This is the same first variation as UCE, formulated
on the circle for this auxiliary calculation.

## PBR2. The COMPLETE constant-map budget equals a fixed variance multiple

Take a state-independent map J=c B_q with c>0 fixed. Use normalized
circle Fourier coefficients f_hat(j), frequencies xi_j=2pi j/L.
Uniformity of Y makes the mean square-posterior difference in (PBR1.2)
zero after the Y average. The remaining heat correlations give

    T_q=2 sum_j |f_hat(j)|^2 exp(-2a B_h xi_j^2)
                          [exp(-c^2 mu_h^2 q xi_j^2/2)-1].             (PBR2.1)

Every term is nonpositive. Tonelli applied to -T_q and the stable Laplace
identity integral nu(dq)(1-e^(-zq))=k_alpha z^alpha yields

    integral nu(dq) T_q
       =-2 k_alpha (c^2/2)^alpha mu_h^(2alpha)
             sum_(j!=0) |xi_j|^(2alpha)
                    exp(-2a B_h xi_j^2)|f_hat(j)|^2.     (PBR2.2)

The marginal stable kinetic scaling is

    (B_h,mu_h) law=(h^(2+1/alpha) B_1,h mu_1).

Put b=2+1/alpha. Since (2alpha+1)/b=alpha, for each nonzero xi,

    integral_0^infinity h^(2alpha) |xi|^(2alpha)
                           exp(-2a B_1 h^b xi^2)dh
       =Gamma(alpha)/[b (2aB_1)^alpha].                  (PBR2.3)

Thus the frequency and period disappear completely. Combining the
identities gives the EXACT full-quadrant formula

    E_copy integral_0^infinity dh integral nu(dq) T_q
       =-C_(alpha,c,a) Var_unif(f),                       (PBR2.4)

where

    C_(alpha,c,a)
      =[2 k_alpha (c^2/2)^alpha Gamma(alpha)/b]
                        (2a)^(-alpha) E[mu_1^(2alpha) B_1^(-alpha)].

This constant is finite: 0<mu_1<=1 and B_1>=lambda_min(C_1), whose
negative moments are finite by FPV5. It is positive. Integrating da/a on
any fixed positive compact interval gives another fixed finite constant.
Since T_q<=0, the absolute full-quadrant budget is the same constant
times Var(f)<=1/4. This is a special UNIFORM PERIODIC PRIOR identity;
it is not asserted for arbitrary priors.

For nonsmooth bounded f, prove (PBR2.1) first for finite Fourier sums,
or directly use the L2 heat-semigroup spectral theorem. At every positive
B_h its correlations are well defined, and all subsequent interchanges
involve nonnegative terms of -T_q. Parseval gives
sum_(j!=0)|f_hat(j)|^2=Var(f), so no regularity assumption is hidden.

## PBR3. Finite current bands can be replaced without an omitted baseline cost

Suppose the current map equals c B_q outside a finite union Q of compact
intervals in (0,infinity), and is any odd uniformly Lipschitz state-dependent
map on Q. FHP1 applies to the periodic experiment too: the translated
Gaussian L1 proof may be periodized (periodization contracts L1), or be
applied to its unwrapped expectation form. Thus

    E_copy |T_q|<=C min(1,q h^(-1/alpha)),
    integral_0^infinity E_copy |T_q|dh<=C q^alpha.          (PBR3.1)

The full contribution on Q is absolutely integrable because
integral_Q q^alpha nu(dq)<infinity. Together with PBR2 this proves full
absolute integrability for every such finite-band modification. Write
T_base for the common-map current and T_code for the actual current.
Its entire signed budget satisfies

    integral_all T_code
      =integral_all T_base+integral_Q(T_code-T_base)
      >=-C Var(f)+integral_Q T_code,                      (PBR3.2)

where all copy, h and a averages are included. The inequality uses
T_base<=0. Therefore an unbounded positive signed full-h contribution on
selected q bands WOULD imply an unbounded full signed quadrant for this
periodic-prior class. No unproved arbitrary-prior baseline estimate is
being used. PBR3 is an implication; this note alone has not constructed
the required multiscale periodic colors/coefficient maps.

## PBR4. Transfer any finite signed rectangle to an actual real-line prior

Fix a periodic color f and periodic state-dependent maps T_(q,y), with
uniform odd Lipschitz bounds. For an integer M, take an ACTUAL probability
prior on R^2:

    Y_M uniform on I_M=[-ML/2,ML/2],   V=0,

and use the same L-periodic f and maps on R. Denote its real-line passive
first variation by T_M and the periodic one by T_per. For every fixed
q,h,a>0 and every positive definite copied covariance,

    T_M(q,h,a;C_h)->T_per(q,h,a;C_h) as M->infinity.        (PBR4.1)

Indeed the real posterior at w=x+mu_h v is

    m_M(w)=[integral_(I_M) f(y) phi_(2aB_h)(w-y)dy]
                  /[integral_(I_M) phi_(2aB_h)(w-y)dy].   (PBR4.2)

Its whole-line periodic counterpart is m_per=P_(aB_h)f. If w lies at
distance at least R from the two endpoints of I_M, both the missing
Gaussian mass and the missing colored mass are at most the Gaussian
R-tail. Hence m_M-m_per tends uniformly to zero in that interior as
R tends to infinity. For the pre/post observations,

    w_pre=Y_M+N_(2aB_h),
    w_post=Y_M+N_(2aB_h)+mu_h T_(q,Y_M)(B_q).

For fixed q,C_h,a the added displacements are uniformly tight in Y_M,
by the common Lipschitz bound. The fraction of Y_M within any fixed
boundary distance is O(1/M). First taking M->infinity and then the
boundary distance to infinity proves convergence of both bounded
expectation terms defining T_M. Averaging the periodic comparison
expression over Y_M is exactly its uniform-circle average because I_M
contains an integer number of periods.

All first-variation expectation integrands are bounded by an absolute
constant. Dominated convergence therefore passes (PBR4.1) through the
copied covariance and any finite rectangle

    0<q_-<=q<=q_+<infinity,
    0<h_-<=h<=h_+<infinity,
    a_0<=a<=a_1.

The q/h/a measure of this rectangle is finite. Consequently EVERY strict
signed lower bound on such a periodic rectangle transfers, with arbitrary
small loss, to a sufficiently long real-line uniform probability prior.
This produces an actual frozen prior for the repository framework; it
does not produce a physical solution or source bound.

If a periodic full-quadrant budget is absolutely integrable as in PBR3,
choose a finite rectangle first to approximate its signed total, and only
then choose M large. This order avoids any unsupported exchange of the
infinite-domain limit with an infinite parameter integral.
