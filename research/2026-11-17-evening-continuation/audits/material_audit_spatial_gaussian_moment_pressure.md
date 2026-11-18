# Independent audit of SMC28 spatial Gaussian moments

Date: 2026-11-18 UTC. Auditor: /root/material_time.
Status: **NO_GAP_FOUND in the displayed finite-moment scope.**

Audited source: `../notes/product_spatial_gaussian_moment_pressure_calibration.md`,
SMC28 v1, blob `90469e9d038d3a9a929cdb78d4ef7178e23cb903`.
Read completely and every displayed identity reconstructed.

## Exact moment and entropy identities

For a square-integrable martingale V and X'=V, the position test has
finite variation. Thus the product formula has no quadratic cross term
with V. Expectations give P_t=-div m and m_t=-div S. The second-velocity
moment equation has source A=E[a_t g_h] and the actual third-moment flux;
it is not closed. A stopped bracket has its genuine stopped indicator,
so a full-population ellipticity lower bound is not retained after stopping.

With Gaussian covariance h I, the auxiliary generator is one half of
the spatial Laplacian. The heat chain rules consequently give
H_h=-(1/2) int P|grad log P|^2 and
K_h=-int P||grad u||_F^2, with the factors in SMC5.
Differentiating H_t=int m.grad log P using the two exact moment equations
gives SMC6. The Gaussian posterior identity yields
D^2 log P>=-I/h, so SMC7 follows with the full actual second moment.

To check SMC8, integrate by parts the identity

    int (div(Pu))^2/P + int P (u tensor u):D^2 log P
       =int P tr((grad u)^2).

The remaining part of S is PC. In dimensions above one this trace is
not the Frobenius square. Also direct differentiation of K gives
K_t=2 int PC:grad u: the two convective mean-velocity terms cancel.
Since E|V_t|^2 has derivative E tr a_t, SMC10 is exact.
Finally tr(B^2)+||B||_F^2=2||sym B||_F^2 proves SMC11, including its sign.

If the actual velocity is bounded by R, then the conditional covariance
is PSD with operator norm at most R^2. Hence tr C^2<=R^2 tr C, and
Cauchy--Schwarz proves SMC12. The identity Cbar_h=-K_h uses only that
the unsmoothed actual velocity moment is independent of h.

## Same-observation covariance cone

Gaussian conditioning gives

    I+h D^2 log P=Cov(X|Y)/h,
    sqrt(h) grad u=Cov(V,X|Y)/sqrt(h).

SMC13 is the corresponding congruence of the full conditional covariance
matrix of (X,V). It is positive semidefinite but does not bound C below.
No hidden inverse or positive conditional-pressure assumption occurs.

## Finite-activity obstruction and its scope

For the symmetric annular compound Poisson law, integrating ww^T gives
a constant covariance c_(d,sigma)(1-epsilon^(2-sigma))I. This has fixed
positive upper and lower bounds over epsilon in (0,1/2). Bounded jumps
and the uniform second-moment integral give finite moments of every
integer order on a fixed strip, with uniform bounds; lower orders also
follow by moment interpolation.

The no-jump event has probability exp(-r_epsilon t), and retains X=V=0.
Consequently P(t,y)>=exp(-r_epsilon t)g_h(y). Integrating its (1+eta)
power gives exactly h^(-d eta/2) times the positive resting-atom weight.
For every fixed epsilon, the same divergence holds after any fixed
positive physical-time interval is integrated. This defeats an estimate
based only on the stated covariance and moment equations.

The atom weight can vanish as epsilon tends to zero. The source correctly
does not exchange that limit with h tending to zero or claim that the
annular law has the target's full lower stable activity. The full stable
law also has infinite unrestricted second moment, so it cannot be
silently inserted into these identities. Actual cutoffs/receivers and
bounded-observable drifts remain required.

Conclusion: the moment/entropy formulas and the covariance cone are exact;
the activity obstruction is valid. Neither spatial AC nor a binary
communication theorem follows from them alone.

Fixed project deadline: 2026-11-18 04:39:15 UTC.
