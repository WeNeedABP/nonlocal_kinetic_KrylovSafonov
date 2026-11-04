# Exact diffusion representation of a heavy-tail observation of bounded jumps

Date: 2026-11-04. Author: `/root`. Abbreviation: BOD.
Status: auxiliary theorem and a paid change-of-law reduction; independent audit
requested. This does not resolve the target.

## BOD1. Bounded-jump input

Work first on `0<=t<=1`. Let V be a square-integrable purely discontinuous
martingale, let `X_t=X_0+integral_0^t V_s ds`, and let `n_t(dw)dt` be the
predictable compensator of the velocity jump measure. Assume

    n_t({|w|>epsilon})=0,
    lambda_0 I <= A_t := (1/2) integral ww^T n_t(dw) <= Lambda_0 I. (BOD1)

The compensator and A may depend on the entire past. The initial law may be
random with finite second moment. There is no Markov assumption. All assertions
are for an actual law satisfying these hypotheses. A fixed initial point is
sufficient for the application, and mixtures follow by conditioning.

Put `Y_t=X_t-t V_t`, `Z_t=(Y_t,V_t)`, and
`L_t w=(-tw,w)`. Then `dZ_t=L_t dV_t`. For `m>d+2`, choose the probability
density on `R^(2d)`

    p_delta(z)=c_m delta^(-2d)(1+|z/delta|^2)^(-m).

It has finite second moment, is strictly positive, and satisfies, for every
integer j>=1,

    |D^j p_delta| <= C_j delta^(-j) p_delta,
    p_delta(z-h)/p_delta(z) between exp(-C|h|/delta) and exp(C|h|/delta).
                                                               (BOD2)

The second estimate follows by integrating the bounded logarithmic gradient.
Set `rho_t(z)=E p_delta(z-Z_t)`, where `delta>=epsilon`.

## BOD2. Exact segment matrix

Define the symmetric matrix

    G_t(z)=E integral ww^T integral_0^1 (1-theta)
                  p_delta(z-Z_(t-)-theta L_t w) dtheta n_t(dw). (BOD3)

Predictable left limits are used in this formula. At deterministic times they
agree almost everywhere in dt with the current state. The expectation is
finite, since `integral |w|^2 n_t(dw)<=2d Lambda_0` and p_delta is bounded.

For any smooth bounded phi with bounded second derivatives, the exact identity

    phi(z+Lw)-phi(z)-Dphi(z).Lw
      = integral_0^1 (1-theta) (Lw)^T D^2phi(z+theta Lw)(Lw) dtheta

and the compensated jump formula imply, distributionally,

    partial_t rho_t = sum_(a,b,i,j) (L_t)_(ai)(L_t)_(bj)
                                      partial_(z_a z_b) G_t^(ij).
                                                               (BOD4)

One can justify all interchanges directly against compact test functions:
the Taylor integrand is bounded by a constant times |w|^2 and the second
moment of the compensator is uniformly bounded. There is no Taylor remainder.

Since `||L_t||<=sqrt(2)` on this strip, (BOD2), (BOD1), and
`integral_0^1(1-theta)dtheta=1/2` give the matrix inequalities

    exp(-C epsilon/delta) lambda_0 rho_t I
       <= G_t <= exp(C epsilon/delta) Lambda_0 rho_t I.          (BOD5)

The comparison with A_t takes place inside the expectation, before replacing
the random covariance by its deterministic bounds. It does not assume
independence of A_t and Z_t.

## BOD3. A uniformly elliptic local kinetic equation

Define `a_delta(t,z)=G_t(z)/rho_t(z)`. Strict positivity of rho makes this
well-defined. Choose jointly Borel versions in t,z. Equation (BOD5) proves
uniform ellipticity with constants depending only on d,m,lambda_0,Lambda_0
when delta>=epsilon. Furthermore,

    |D^j rho_t| <= C_j delta^(-j) rho_t,
    |D^j G_t| <= C_j Lambda_0 delta^(-j) rho_t,
    ||D^j a_delta(t,.)||_infinity <= C_j delta^(-j).              (BOD6)

The middle bound uses the shifted-density comparison once; the quotient
derivatives then follow inductively. The constants may depend on the elliptic
constants and m. These are bounds for each positive delta; they need not remain
bounded as delta tends to zero.

In characteristic coordinates, (BOD4) is the forward equation of

    dZtilde_t=L_t sqrt(2a_delta(t,Ztilde_t)) dB_t.

The coefficient is measurable in time and globally Lipschitz in phase, because
the matrix square root is smooth on a fixed compact elliptic matrix interval
and (BOD6) bounds its derivatives. Standard Picard iteration gives a unique
strong solution. Its law equals rho_t(z)dz when its initial law is rho_0 dz.
Here is the needed forward-law identification, to specify this interface.
The relative derivative bounds in (BOD6) also give
`||partial_t rho_t||_L1<=C delta^(-2)` from (BOD4), so rho is an
L1-absolutely-continuous curve. It can be paired directly with the following
backward tests:
for a smooth compact terminal test, the stochastic flow with the indicated
bounded spatial derivatives yields a bounded C^2 backward test, absolutely
continuous in time, solving its backward equation. Inserting that test into
two distributional forward equations cancels the generator. Spatial cutoffs
are removed using bounded coefficients and finite second moments. Thus the
terminal pairings agree. Time mollification of the backward test, followed by
its integral equation, justifies the insertion for merely measurable time
coefficients. This proves uniqueness among the finite-moment probability
solutions used here; no uniqueness theorem for a rough stable generator is
being invoked.

Return to physical variables with `x=y+tv`. The resulting process solves

    dXtilde_t=Vtilde_t dt,
    dVtilde_t=sqrt(2 a_delta(t,Xtilde_t-t Vtilde_t,Vtilde_t)) dB_t. (BOD7)

For each deterministic time, its phase law is exactly the law of

    (X_t+delta(H_y+t H_v), V_t+delta H_v),                        (BOD8)

where H has density p_1 and is independent of the original state. This is a
statement about the one-time laws. It does not identify the entire observed
path `(Z_t+delta H)_t` with the diffusion path. In particular it gives no
unproved stopped-law or decoder identity.

## BOD4. A primary-source occupation consequence

Primary source checked on 2026-11-04:
[Hao--Zhang, Harnack estimates for nondivergence kinetic equations,
arXiv:2609.15534v1](https://arxiv.org/html/2609.15534v1), assumptions (2.1),
Theorem 2.7 and equation (2.19), and Theorem 2.8. Their drift-free theorem
applies to progressively measurable velocity covariance between fixed
positive matrices. It supplies an exponent `gamma>1` and a bound on the
time integral of the density's L^gamma norm to that power. The constants do
not involve spatial regularity of the covariance.

Apply that theorem to (BOD7), condition on its initial point, and then use
convexity for the initial mixture. The characteristic shear has determinant
one. Consequently, for some structural `1<gamma<1+1/(2d)`,

    integral_0^1 integral rho_t(z)^gamma dz dt <= C.             (BOD9)

The bound is independent of epsilon and delta provided delta>=epsilon. It is
a bound on the explicitly smoothed density. It is not a bound on the
unsmoothed bounded-jump law, nor is it uniform for arbitrary observation radii
smaller than the jump cutoff. No Harnack statement for the original jump
process has been used.

## BOD5. Deleting large jumps with an explicit price

Now let P be an actual increment-even stable-law process, with finite-second-moment
initial phase, no continuous velocity martingale part, and zero drift in the
symmetric truncation convention,
whose predictable row is between `lambda_1 nu(dw)` and `Lambda_1 nu(dw)`, where
`nu(dw)=|w|^(-d-sigma)dw` and `0<sigma<2`. Fix `R>0,T>0` and put

    q_t^R=integral_(|w|>R) k_t(w)nu(dw) <= C Lambda_1 R^(-sigma),
    N_t^R=number of velocity jumps larger than R by time t,
    M_t=1_{N_t^R=0} exp(integral_0^t q_s^R ds),  0<=t<=T.

The process M solves `dM=-M_-(dN^R-q^R dt)`. It is a bounded local
martingale on this finite horizon and hence a true martingale of mean one.
Define `dQ/dP=M_T`. This is an actual probability law, with

    dQ/dP <= exp(C Lambda_1 T R^(-sigma)).                       (BOD10)

Under Q there are no jumps larger than R. Every compensated martingale with
marks |w|<=R keeps its compensator, because its jump covariation with M is
zero. Equivalently, Bayes' formula applied to such compensated integrals
gives that assertion. The increment-even original row makes the deleted
large-jump drift zero under the symmetric truncation convention, so the
remaining velocity is a square-integrable martingale. Thus, for every
nonnegative path functional F,

    E_Q F <= exp(C Lambda_1 T R^(-sigma)) E_P F.                 (BOD11)

Only this direction of domination is claimed. Q and P are not equivalent:
Q assigns zero probability to paths with a deleted jump.

Scale `t=T tau`, velocity by `b=sqrt(T R^(2-sigma))`, and position by Tb.
The normalized covariance is between structural positive constants since

    integral_(|w|<=R) ww^T nu(dw)
          = |S^(d-1)|/[d(2-sigma)] R^(2-sigma) I.

The normalized jump bound is

    epsilon=R/b=(T/R^sigma)^(-1/2).                             (BOD12)

For N=T/R^sigma>=1, BOD1--4 therefore apply at observation radius
delta>=N^(-1/2). Their density constants depend on d,sigma,lambda_1,Lambda_1
but not on N,R or the original feedback.

## BOD6. What this buys for sharp profiles, and the unpaid interface

The inherited AHB/TSC law has nonnegative curvature, color-energy and
fidelity budgets bounded by

    C alpha(1+log(2+T))(2+T)^(alpha/sigma).

Take R=1, T=N, and N=c log(1/alpha), with c sufficiently small compared with
the fixed constant in (BOD10). Their Q expectations tend to zero by (BOD11),
while the normalized jump cutoff tends to zero. This is a legitimate
change-of-law payment; it is not a free transfer of old occupation budgets.

For example choose c with C Lambda_1 c<1/2. Then the product is bounded by
`C alpha^(1/2)(1+log(2+c log(1/alpha)))`
times `(2+c log(1/alpha))^(alpha/sigma)`, which tends to zero.

The smoothed phase occupation in BOD9 has a uniform L^gamma bound. A closing
argument would still have to show that the same observation preserves the
profile's tag information, or use an independently justified compactness
principle to replace that requirement. The native exponent alone does not
do this: `delta^alpha` tends to one for delta of order
`(log(1/alpha))^(-1/2)`. In physical coordinates the observation in BOD8
also includes a spatial displacement of order T R, which is not a velocity
receiver difference. Small curvature at a source controls velocity receivers
there; a spatial observation requires its own proof.

The exact target is therefore still unresolved. BOD isolates a paid,
uniformly elliptic observed-law interface and a precise remaining decoder
transfer problem. Any subsequent use must keep the observation, the
one-time-law restriction, and the likelihood factor visible.

## BOD7. Reconciliation with the existing Gaussian result

After deriving BOD, I recovered and read the entire prior
`../2026-11-03-evening/comm_bounded_jump_mesoscopic_krylov.md`, frozen
`d9479933fac674a83de5cc395096947959744770` (BMK), and its audit. BMK1--4
in turn reconstruct the earlier CGL/EGR theorem. They already give a uniform
L^p estimate for Gaussian observations above the bounded-jump floor, using
a fourth-order Taylor remainder and a finite-matrix entropy absorption.
Their kinetic observation has velocity scale epsilon and spatial scale
epsilon cubed when the normalized jump maximum is epsilon; the BOD8
observation is different and can have a larger spatial width.

Thus BOD9 is not the repository's first mesoscopic observed-density estimate
and is not asserted to improve that Gaussian observation scale. The added
statement here is the exact positive segment-matrix diffusion representation
for the specified heavy-tail convolution, without a Taylor error and without
increment-evenness in BOD1. Bounded jumps and the second-moment upper bound
already imply the usual fourth-moment bound. The paid deletion in BOD5--6
retains the same decoder obstruction that BMK/CGL and their audits identify.
