# A fixed-rational-scale current bound with an explicit off-diagonal debt

Date: 2026-11-01. Author: `/root/stable_diagnostic/audit_entropy`.
Status: direct same-pair inequalities; independent audit requested.
The rational scale R stays fixed. The signed current is bounded at positive
future-observation lag. Its zero-lag limit is not controlled by this note.

## RFE1. Common observation and exact relative-noise flux

Let mu,nu be finite positive phase measures, of masses M,N>0. Observe both
through the same independent rational velocity noise U with density

    p_R(u)=c_d R^3 (R^2+|u|^2)^(-(d+3)/2),

and any further common independent observation. Call their observed densities
m,n, and suppose n<=K m for finite K. A positive common Gaussian observation
will be assumed only when the spatial-score estimate is invoked below.
The extra observation may have correlated spatial/velocity coordinates.
All observation noises are independent of the latent weights defining mu,nu.

Write r=n/m and

    F=integral m[(1+r)log(1+r)-r],
    D=KL(n/N || m/M), B=KM/N>=1.

Let Z_m,Z_n be the noise first-moment densities for the SAME rational U. Then

    j=Z_n-r Z_m
      =n(E_new[U|Y]-E_old[U|Y]).

The rational component of the regularized entropy current is

    P_R=-integral j.grad_x log(1+r).                   (RFE1)

It is the full current for spatial-only extra smoothing, or the residual
current after PWT's exact moving-Gaussian transport cancellation. A generic
fixed velocity Gaussian has its own transport current, not included in RFE1.

## RFE2. The ratio-cap exponent is 2/3 for the squared flux

The rational noise has

    P(|U|>t)<=C_d min(1,(R/t)^3),
    E|U|^2=d R^2.

Under the old normalized latent/noise joint probability P, construct Q with
output marginal n/N and with the old conditional latent/noise law given Y.
Its density with respect to P is (M/N)r(Y), bounded by B. Consequently

    Q(|U|>t)<=min(1,C_d B(R/t)^3).

Integrating the tail of |U|^2, split at t=R(C_d B)^(1/3). Both pieces are
bounded by C_d R^2 B^(2/3), so

    E_Q|U|^2<=C_d R^2 B^(2/3).                        (RFE2)

Under the genuine new normalized joint law, U still has density p_R.
Conditional Jensen and |a-b|^2<=2|a|^2+2|b|^2 now give

    integral |j|^2/n <= C_d R^2 N B^(2/3).             (RFE3)

No latent moment, Gaussian prior, entropy bound, or physical-noise
independence has been substituted. U is only the independent OBSERVATION.
The cap n<=Km is enough for the posterior-lift step. At N=0 the flux vanishes.

## RFE3. Gaussian spatial score and normalized entropy

Suppose the common further observation contains a Gaussian covariance
Sigma for which the spatial score directions have finite inverse quadratic
forms; positive definite Sigma is sufficient. Set

    A=sum_(i=1)^d e_(x_i)^T Sigma^(-1)e_(x_i).

A singular covariance is permitted by the same fixed-fiber interpretation
as GRF, provided these spatial directions lie in its range. Absorb the
rational observation into the latent measures for this Gaussian calculation.
The old-posterior Gaussian-score lift in
`root_gaussian_relative_fisher.md`, GRF1--3, gives

    integral n |grad_x log r|^2 <= 8 N A(1+D).

Since grad log(1+r)=[r/(1+r)]grad log r, the same bound holds with the
regularized gradient. Cauchy--Schwarz with RFE3 yields the signed bound

    |P_R| <= C_d R N B^(1/3) sqrt(A(1+D)).             (RFE4)

This uses the SAME observed pair and its normalized relative entropy D.
It does not replace the old posterior by the new latent law.

## RFE4. An exact mass normalization removes a spurious small-N logarithm

Let H=integral n log r. By REG1, H<=F+N. Since

    ND=H-N log(N/M)

and -z log z<=1/e for z>=0,

    N(1+D)<=F+2N+M/e.                                (RFE5)

Thus RFE4 can be written as

    |P_R|<=C_d R (KM)^(1/3) N^(1/6)
                       sqrt[A(F+2N+M/e)].            (RFE6)

For every epsilon>0 and every discount h>0, Young's inequality gives

    |P_R| <= epsilon F/h + epsilon(2N+M/e)/h
             +C_(d,epsilon) R^2 h K^(2/3)
                                M^(2/3)N^(1/3) A.    (RFE7)

There is no omitted N log(1/N) term. In the physical cap K=1/h this becomes

    |P_R| <= epsilon F/h + epsilon(2N+M/e)/h
             +C_(d,epsilon) R^2 h^(1/3)
                                M^(2/3)N^(1/3) A.    (RFE8)

The entropy coefficient is genuinely arbitrary epsilon for this POSITIVE
observation-width inequality; the explicitly remaining inverse-covariance
debt is the reason this is not the desired zero-width gate.

## RFE5. Actual moving-future observation and the exact lag threshold

Use PWT's physical old/recent weights at current s and the independent
auxiliary future directional Gaussian clock on (s,s+ell]. The prior pair
and its masses M,N are independent of that future clock. DGI gives, with
sigma=2alpha and fixed observation temperature tau,

    E_clock A <= C tau^(-1) ell^(-p),
    p=2+2/sigma.                                    (RFE9)

Adding the positive base spatial blur only lowers A. This conclusion is
for the full future clock whose covariance is positive definite almost
surely by DGI; finite clock cutoffs need their explicit base covariance
and do not silently enjoy the full-clock inverse estimate.

Let Fbar and Pbar denote the clock averages at fixed physical current s.
Averaging RFE8, using mass independence of the future clock, gives

    |Pbar| <= epsilon Fbar/h + epsilon(2N+M/e)/h
       +C_(d,epsilon) R^2 tau^(-1) h^(1/3)
                         M^(2/3)N^(1/3) ell^(-p).    (RFE10)

The same bound applies to the average of |P_R|. Retaining an additional
past label is allowed fiberwise; after integrating that label use
M^(2/3)N^(1/3)<=(2M+N)/3. Future-clock independence must be retained if
one wants to factor RFE9 out of that label average.

For bounded total old/recent masses, fixed R,tau, and

    ell >= c h^(4/(3p)),

RFE10 is of the desired algebraic form epsilon Fbar/h+C_epsilon/h.
This lag still tends to zero, but it is much larger than the discount age h.
The inequality controls PWT's positively future-observed pair. It does not
identify Fbar or Pbar with the exact-base pair after removing the spatial
blur at fixed h, nor does it control PWT's tilted-minus-vertical heat-loss
difference on the intervening lag interval. No diagonal passage follows
from merely choosing ell as a function of h.

## RFE6. Precisely what has been paid

The fixed rational observation permits a sharper squared-flux cap exponent
2/3; the actual normalized observed entropy pays the Gaussian spatial
score; REG's mass correction makes Young's inequality uniform at small
recent mass. This proves a strict-coefficient current estimate at positive
future lag with a quantified, blur-independent remainder.

The remaining term is exactly h^(1/3) ell^(-2-2/sigma), multiplied by the
displayed masses and fixed observation constants. It is nonintegrable at
ell=0. To reach RAC/RDG one still needs an actual signed temporal transfer
from this off-diagonal estimate to the physical current, or a cancellation
that pays this inverse-spatial-covariance debt. The current note supplies
neither by assumption.
