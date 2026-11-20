# A relative density-weighted gap at the ordinary current position

Date: 2026-11-19. Author: `/root/adjoint_duality`.

Status: proved conservative actual-law corollary of two independently
audited new estimates. Independent audit requested for this combination.
The moving-focus simplification without a forecast average was pointed
out by `/root`.

Exact inputs:

- `duality_density_weighted_adaptive_deficit.md`, blob
  `57e9e47ff52ad02ae0ad31d81cbf8d525e0978fd`, W8 and W29, with
  independent audit `../audits/challenge_audit_density_weighted_adaptive_deficit.md`,
  blob `effe4c64a1e547537b6a49a33dab396a96b3efe3`;
- `root_moving_forecast_density_power_bound.md`, blob
  `cc6ab22c6c96a8f65c7b07a3d7188a8a9ca15f06`, R5--R7, with
  independent audit `../audits/duality_audit_moving_forecast_density_power.md`,
  blob `b387cf934ca246d1b2858f67c23d501d071045e5`;
- the scalar geometric point-deficit estimate in
  `root_directional_deficit_and_posterior_spread.md`, blob
  `077a7a8085ac5b6ba6514fa86e40f015aefa9e65`.

## 1. Statement

Let an existing conservative actual kinetic law have

    X'=V,
    velocity jump compensator k_t(w)|w|^(-d-sigma)dw dt,
    lambda<=k_t(w)=k_t(-w)<=Lambda, 0<sigma<2,

with no additional velocity drift or continuous martingale. The row
may retain the entire original history, and the initial phase law may
have arbitrary tails. Write mu_t for its finite phase measure of mass
M>0. Fix p>=1 and q=2. The construction below also works for any
fixed q in (1,2], but q=2 suffices for the geometric conclusion.

There are structural constants L>=1 and gamma_p>0, depending only on
d,sigma,lambda,Lambda,p, with the following property. For every t>0
and every h in (0,t], put

    epsilon=h^(1/sigma), delta=L h epsilon,
    rho_t(y)=int G_(delta^2 I_d)(y-X)mu_t(dX,dV),
    R_p(t)=int rho_t(y)^p dy.

Take any scalar Bessel rate m with `m epsilon^2<=1`, and use the
audited scalar W,C0,F_delta at that scale. Let

    pi_y(dX,dV)=G_(delta^2)(y-X)mu_t(dX,dV)/rho_t(y),
    Theta_y(eta)=W int (phi_epsilon*(eta#pi_y))^2
                                     /[k_epsilon*(eta#pi_y)],
    theta_*(y)=sup_(|eta|=1)Theta_y(eta),
    D_p(t)=int rho_t(y)^p[F_delta-theta_*(y)]dy.       (P1)

Then

    D_p(t)>=gamma_p F_delta R_p(t).                  (P2)

The supremum uses arbitrary measurable output-dependent normals,
equivalently the pointwise compact-direction supremum. No moment of
V is assumed. This is a RELATIVE density-power estimate for the
ordinary Gaussian observation of CURRENT X, with no forecast variable
in (P1)--(P2).

The same assertion holds within any finite cohort specified by a
nonnegative integrable weight measurable at time t-h; its own rho,
posterior, and R_p are used. It does not permit conditioning on a
terminal rare event.

## 2. One moving focus suffices

On the actual history interval `[t-h,t]`, keep delta and epsilon fixed
and use just

    c(s)=t-s,       0<=c(s)<=h,
    Y_s=X_s+c(s)V_s.

Free flight cancels exactly: dY_s=c(s)dV_s. In the free frame,
the observation parameter is the one constant terminal value t.
Consequently no forecast average and no derivative of an averaging
weight are needed.

At each s define R_p(s), the adaptive weighted deficit D_p(s), and its
finite-normal approximants from the weighted theorem, with forecast
parameter c(s). All instantaneous bounds there hold uniformly for
this smaller interval of c. The same finite-min endpoint partition
proof works for this single parameter: the selected index is just a
finite minimizer at the endpoint, and no measurable-in-c choice is
needed. Countable approximation gives the adaptive lower chain rule

    D_p'(s)>=[nu_p C0 R_p(s)-B_p D_p(s)]/h.           (P3)

Here nu_p,B_p are constants in W27 for q=2 and the chosen L. The
full original mark law and its exact source test are unchanged.

The independently audited denominator lemma with this individual focus
gives

    |R_p'(s)|<=A_p R_p(s)/h,
    A_p=C_(d,sigma)p Lambda L^(-sigma).              (P4)

The weighted collision constants are uniform as L increases beyond
twice the Gaussian-mark radius. There is no need to optimize L for
the following argument; fix any such structural value.

## 3. The relative ODE and its terminal value

R_p(s) is finite and positive. Both R_p and D_p are absolutely
continuous at this fixed scale. The exact quotient

    z(s)=D_p(s)/(F_delta R_p(s))

therefore obeys

    z'>=[nu_p C0/F_delta-(B_p+A_p)z]/h
        >=[nu_p-(B_p+A_p)z]/h.                      (P5)

Using only z(t-h)>=0 and integrating for the full time h gives

    z(t)>=gamma_p,
    gamma_p=nu_p[1-exp(-(B_p+A_p))]/(B_p+A_p)>0.      (P6)

If desired one may replace this by its minimum with 1/2. The estimate
itself and z<=1 already enforce consistency of the displayed lower
bound. At the terminal time c(t)=0, the observation is precisely the
raw-position Gaussian in (P1), proving (P2).

All constants are independent of the initial law and of m subject
to m epsilon squared<=1. Conditioning or weighting at t-h preserves
the subsequent original predictable characteristics, so the identical
proof gives the declared past-cohort version.

## 4. Density-weighted posterior hyperplane spread

For q=2 define the bounded posterior decision risk

    R_hyp(y)=inf_(|eta|=1,b in R)
                  int min{|eta.V-b|^2/epsilon^2,1}pi_y(dX,dV).

The independently audited point-deficit inequality, applied on each
posterior fiber and multiplied by rho^p, gives

    D_p(t)<=C C0 int rho_t(y)^p R_hyp(y)dy.

Since F_delta/C0>=2^(-1/2), (P2) implies

    [int rho_t^p R_hyp]/[int rho_t^p]
                       >=gamma_p/(sqrt(2)C)=:kappa_p>0.       (P7)

Thus a structural fraction of the normalized density-power measure
`rho_t(y)^p dy/R_p(t)` has risk at least kappa_p/2. On each such
output EVERY unit normal and scalar center has the stated truncated
spread. This is a statement about the original V conditioned on
noisy current X, not about the added scalar observation noise.

If the conditional second moment exists, that same output set has
conditional velocity covariance at least
`(kappa_p/2)epsilon^2 I`. The bounded-risk conclusion has no moment
hypothesis.

## 5. What has changed, and what has not been established

Historical NGB already provides unweighted noisy-position slab bounds
and covariance tails. The new estimate is relative to the actual
density power rho^p, established by a complete original-row collision
inequality and a moving-focus denominator ledger. It has no additive
error proportional to the total ordinary mass that could overwhelm
a small density-power component.

It does not say that every spatial output is good, and it does not
localize for free to every Borel output set. The guaranteed velocity
scale is epsilon, while the spatial blur is delta=L epsilon^(1+sigma).
Removing that scale dependence, or combining (P7) with a paid spatial
Fisher/determinant budget, is still a mathematical obligation before
claiming spatial communication or the target Holder theorem.

True signed sources remain governed by W33--W34 and R14 of the two
inputs. In particular a killed population cannot be substituted for
the conservative law without its original exit term and normalized
reference-mass correction.
