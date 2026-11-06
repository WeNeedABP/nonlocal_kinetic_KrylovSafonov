# Near-extremal solution values force small projected occupation overlap

Date: 2026-10-25. Author: `/root/direct_regularization`. Status: complete auxiliary identity and estimate, author checked; separate review requested. This is a solution-specific consequence of actual-law martingale energy, valid in every dimension. It does not establish the overlap lower bound needed for oscillation reduction.

The previously checked `compactness_rigidity_20261025.md`, frozen at Git blob `628bba883f666f40e5646874a589cdd99139be3c`, assumes uniform oscillation on every entire velocity fiber. The estimate below supplies only an occupation-weighted conclusion and must not be substituted for that assumption.

## ESO1. Exact actual-law and stopping interface

Write sigma=2s. Let 0<=f<=1 be a bounded classical solution in a comparison region, including its bounded exterior velocity values. Fix a later physical time t_0. An actual backward comparison path has physical time t=t_0-r and transport

    dX_r/dr=-V_r,

with the prescribed increment-even velocity jump kernel evaluated at (t_0-r,X_r,V_r). Its spacetime generator is

    G=-partial_t-v dot partial_x+L.

Stop at a bounded stopping time tau<=T before leaving a compact classical source region with |V_r|<=R before tau. The exit jump itself may have arbitrary receiving velocity. Assume the bounded-test Dynkin formulas for f and f^2 hold up to this stopping time. The essential source/exterior representatives must be treated by actual-law absolute continuity, as in the repository's approximation bridges; they are not evaluated on an arbitrary exceptional representative.

More generally, allow an actual approximating generator L_a and define the residual e_a=(L_a-L)f. Then

    G_a f=-h+e_a=:b_f,       |b_f|<=eta,
    eta=||h||_infinity+||e_a||_infinity.             (ESO1.1)

Only this drift bound, the Dynkin formulas, and a uniform lower stable bound for L_a are used below. The actual scalar LTB approximants provide this interface on compact comparison source sets, with e_a->0 and structurally changed ellipticity constants. Reversing the sign of physical free transport changes neither their construction nor their fixed-a source absolute continuity. No raw measurable infinite-activity process is assumed to exist here.

For any such generator, evenness is not needed for the algebraic identity

    G_a(f^2)=2f b_f+Gamma_a f,
    Gamma_a f(t,x,v)
       =integral |f(t,x,v+w)-f(t,x,v)|^2 K_a(t,x,v,w)dw. (ESO1.2)

Its integrability at small increments follows from local C1 velocity regularity and sigma<2. The squared-difference identity also follows first with symmetric truncation and then by monotone convergence.

## ESO2. The near-extremum energy is small

Start one path at a value f_+>=1-epsilon and another at f_-<=epsilon, with 0<=epsilon<=1. The initial points may have different positions and velocities, but use the same physical t_0 so that their occupation measures lie on a common physical-time slab. Their stopping rules may differ. Expectations below need not use a coupling.

Dynkin for f, applied at r wedge tau, gives

    E[1-f(Z_(r wedge tau)^+)]<=epsilon+eta r,
    E[f(Z_(r wedge tau)^-)]<=epsilon+eta r.        (ESO2.1)

Here and below f at the stopping state means the actual bounded receiving value. Since 0<=f<=1, Dynkin for f^2 gives

    E integral_0^(tau_+) Gamma_a f(Z_r^+)dr
       <=1-f_+^2+2eta T<=2epsilon+2eta T,          (ESO2.2)

and

    E integral_0^(tau_-) Gamma_a f(Z_r^-)dr
       <=E f(Z_(tau_-)^-) +2eta T
       <=epsilon+3eta T.                          (ESO2.3)

The same conclusions hold if the two actual comparison kernels differ, provided their residual drift bounds and lower ellipticity constants have common bounds. This flexibility does not assert that an arbitrary modified law is an admissible comparison law for the target PDE; its residual still has to be paid.

## ESO3. Lower ellipticity compares each occupied fiber with Lebesgue velocity

Fix a receiving velocity ball B_r contained in the classical velocity region and set

    a(t,x)=|B_r|^(-1) integral_(B_r) f(t,x,u)du,
    W(t,x)=|B_r|^(-1) integral_(B_r)|f(t,x,u)-a(t,x)|^2du.

For every occupied source velocity |v|<=R, the lower bound K_a>=lambda_a |w|^(-d-sigma) gives

    Gamma_a f(t,x,v)
       >=c_0 integral_(B_r)|f(t,x,u)-f(t,x,v)|^2du
       =c_0 |B_r|[W(t,x)+|a(t,x)-f(t,x,v)|^2],    (ESO3.1)

where c_0=lambda_a(R+r)^(-d-sigma). The value at u=v is immaterial. No regularity of the conditional source velocity law is needed.

Define the nonnegative occupation measures

    mu_+(A)=E integral_0^(tau_+) 1_A(t_0-r,X_r^+,V_r^+)dr,
    mu_-(A)=E integral_0^(tau_-) 1_A(t_0-r,X_r^-,V_r^-)dr,

and their projected (t,x) measures nu_+,nu_-. They may be singular and their masses are at most T. Equations ESO2--3 imply

    integral W d(nu_++nu_-)
       +integral |a-f|^2 d(mu_++mu_-)
                         <=C(epsilon+eta T),       (ESO3.2)

with C depending on d,sigma,lambda_a,R,r. Moreover ESO2.1 and nonnegativity imply

    integral (1-f)^2 dmu_+<=T(epsilon+eta T),
    integral f^2 dmu_-<=T(epsilon+eta T).

The inequality |u+v|^2<=2|u|^2+2|v|^2 therefore yields

    integral (1-a)^2 dnu_+ +integral a^2 dnu_-
                       <=C(1+T)(epsilon+eta T).    (ESO3.3)

This is occupation-weighted Lebesgue-fiber flatness toward opposite extrema. It is neither uniform fiber oscillation nor control at a selected path-crossing time.

## ESO4. Exact measure-overlap consequence

For finite nonnegative measures nu_+,nu_- define their common part by taking rho=nu_++nu_-, p=dnu_+/drho, q=dnu_-/drho, and

    (nu_+ wedge nu_-)(A)=integral_A min(p,q)drho.

For every real a, completion of the square gives

    p(1-a)^2+q a^2
       >=pq/(p+q)>=min(p,q)/2,                    (ESO4.1)

with the zero denominator interpreted as zero. Integrating ESO4.1 and using ESO3.3 proves

    ||nu_+ wedge nu_-||
                       <=C(1+T)(epsilon+eta T).    (ESO4.2)

The proof works for singular measures and does not replace them by densities. In the homogeneous exact case eta=0, exact maximum and minimum starts force these two projected occupation measures to be mutually singular.

Consequently a uniform positive lower overlap bound c_* for suitable backward comparison starts and stops, together with eta T sufficiently small, would forbid simultaneous values within epsilon<c_*/[2C(1+T)] of the two extrema. This is an exact conditional oscillation-reduction interface. Its quantitative lower-overlap premise remains unproved for the full kernel class.

## What this excludes as a shortcut

Small martingale energy cannot by itself be fed into CR1. The available bound is integrated against the two specific projected occupations. It does not control a calibrated curve, a codimension-one meeting time, or a supremum over the receiving base. Also weak proximity of the two projected measures does not give their common mass: alternating disjoint fine grids give mutually singular probabilities with arbitrarily small weak distance. Thus neither path continuity nor weak convergence alone completes ESO4's missing lower-overlap step.

## Existing-source provenance and interface qualifications

This note is a solution-specific synthesis, not a claim that its component energy or fiber-Poincare mechanisms are new. The author read RV3 in `relative_variance.md` (frozen blob `854be8fe588980b148089e34f8250469fbaabb62`), which already proves source-measure velocity-fiber Poincare without a density bound; `causal_dynamic_gap_energy_20261025.md` (blob `25d80ad08c1ce3ecc6f274ff9daf0414e95f1933`), which proves actual-path maximal defect, square-jump energy and receiving-hazard estimates; and `fiber_contact_upgrade_20261025.md` (blob `4082553df2d24a8f364a9d041cf0308f36b2fc66`), whose audited contact-fiber estimate retains a bounded transport derivative and the additive velocity-penalty error. None supplies ESO4's projected overlap lower bound. ESO makes the near-extremal original-solution reduction and its singular-measure overlap algebra explicit.

The Gamma integrability sentence in ESO1 uses the usual Levy second-moment and separated-tail integrability, supplied in particular by the target/LTB upper stable bound. A lower stable bound alone does not imply that analytic fact. Once the displayed Dynkin interface is available, the numerical energy-to-overlap estimate only uses that interface, the bounded drift and the lower bound.

Also occupation absolute continuity is not by itself terminal absolute continuity at every stopping time. The bounded receiving representative and stopped Dynkin formulas are hypotheses of ESO1; in an actual comparison construction the exit-jump values require its usual Levy-system/null-receiver check. No arbitrary-stopping terminal absolute-continuity theorem is inferred here.
