# Amplitude averaging controls the fixed-prior vertical clock-injection cost

Date: 2026-10-26. Author: `/root/reset_translation`.
Status: complete auxiliary candidate, self-checked; independent audit pending.

The small-current-size divergence in a direct use of FPV is removed by
averaging the Gaussian smoother over ONE FIXED finite interval of log
amplitudes. This uses monotonicity and an exact amplitude telescope,
not a false pointwise Gaussian Fisher contraction. The resulting bound
pays the first-order solution-color disclosure correction for an
independent copied future clock, with its actual Gamma budget.

Complete inputs read: FPV `stable_clock_fixed_prior_variance_20261026.md`,
frozen `4b7e49783f393cd424866991dc65bc04b9e83907`; GSC
`global_solution_color_clock_20261026.md`, frozen
`c899cd0764ae0305ac26064ef22319db8f578479`; and TCG frozen
`861db9db54b33cb30c83610f8904eae8525c6709`.

## AVI1. Statement for a fixed prior

Fix any joint prior (Z,L), Z in R^2 and L square integrable, and put

    B=Var(L),
    V(C)=Var(E[L|Z+N_(2C)]).

The Gaussian is independent and has covariance 2C. The SAME prior is
used throughout. Let C_h and its vertical Schur complement A_h be the
independent stable-clock covariance of FPV, with alpha in (0,1), and
let E_v=e_v e_v^T. Fix 0<a_0<a_1<infinity. Then

    E integral_0^infinity dh integral_0^infinity q^(-1-alpha)dq
       integral_(a_0)^(a_1) da/a
          [V(a C_h)-V(a(C_h+q E_v))]
                         <=C_(alpha,a_0,a_1,clock) B. (AVI1.1)

Any restriction of the h or q ranges preserves the bound. Multiplying
the clock measure by its normalization changes only C. This keeps the
correlation of the future covariance and its Schur complement intact.

## AVI2. The elementary amplitude telescope

If g is any nonincreasing function and u_0<u_1, then, for d>=0,

    integral_(u_0)^(u_1) [g(u)-g(u+d)]du
      <=min(d,u_1-u_0)[g(u_0)-g(u_1+d)].           (AVI2.1)

For d<=u_1-u_0, cancel the overlapping integration intervals: only
[u_0,u_0+d] and [u_1,u_1+d] remain. Bound their values by their outer
endpoints. For larger d, bound the integrand by the displayed endpoint
difference and multiply by u_1-u_0. No differentiability is required.

For every positive C, its vertical Schur complement is
A=(e_v^T C^(-1)e_v)^(-1), so

    q E_v <= (q/A) C.

Let y=q/A and W=log(a_1/a_0). Covariance monotonicity, followed by
AVI2.1 with g(u)=V(e^u C), gives

    integral_(a_0)^(a_1) da/a
         [V(aC)-V(a(C+qE_v))]
      <=w(y)[V(a_0 C)-V(a_1(1+y)C)],
    w(y)=min(log(1+y),W).                          (AVI2.2)

In particular w(y)=O(y) at zero. This factor is the essential gain.
It is obtained AFTER amplitude averaging; no corresponding pointwise
power estimate in y is assumed.

## AVI3. The correlated h integral is now an FPV telescope

After q=A_h y, the clock measure is
A_h^(-alpha)y^(-1-alpha)dy. Use FPV3's joint marginal scaling

    (C_h,A_h) =_law
       (h^(1/alpha)D_h C_1 D_h, h^(1/alpha)A_1),
    D_h=diag(h,1).

It converts dh A_h^(-alpha) to (dh/h) A_1^(-alpha). As in FPV, only
single-h marginals are being used under Tonelli; no false joint law of
the actual h-indexed covariance process is asserted.

Fix C_1 and let m,M be its smallest and largest eigenvalues. FPV4's
matrix bracketing and anisotropic logarithmic telescope give

    integral_0^infinity dh/h
      [V(a_0 h^(1/alpha)D_h C_1D_h)
       -V(a_1(1+y) h^(1/alpha)D_h C_1D_h)]
      <=alpha B log[(a_1/a_0)(1+y)M/m].            (AVI3.1)

Therefore the left side of AVI1.1 is at most

    alpha B E[A_1^(-alpha) integral_0^infinity
       y^(-1-alpha) w(y)
       log[(a_1/a_0)(1+y)M/m]dy].                 (AVI3.2)

At zero, w(y)<=y, so the integrand is bounded by a constant times
y^(-alpha)[1+log(M/m)]. At infinity w(y)<=W and the bound is a constant
times y^(-1-alpha)[1+log y+log(M/m)]. Both are integrable for 0<alpha<1.
FPV5 proves

    E[A_1^(-alpha)(1+log(M/m))]<infinity.

This proves AVI1.1 for every alpha in (0,1).

## AVI4. A posterior-predictor operator inequality

On L2 of the fixed latent prior, let A_C map a label to its conditional
expectation given Z+N_(2C), and let

    K_C=A_C^* A_C.

Thus K_C L, evaluated at a latent sample, is the posterior predictor
averaged over its independent Gaussian observation noise. If D>=C,
the D observation is a further Gaussian garbling of the C observation.
It follows that

    0<=K_C-K_D<=I

as self-adjoint operators. The spectral inequality T^2<=T for a positive
contraction consequently gives

    E |(K_C-K_D)L|^2
        <=<L,(K_C-K_D)L>=V(C)-V(D).               (AVI4.1)

Constants are annihilated by the difference, so centered or uncentered
labels give the same right side. This argument also allows a latent
label not determined by Z; the observation operator is defined on the
whole joint prior. No phase-space density is required.

## AVI5. The original disclosure correction is energy-paid

Fix an actual physical pre-jump population P and its solution label
f_-=f(H). Let J_q=E_q[f_post]-f_- be GSC's disclosure increment. Keep
the copied future clock and the log amplitude independent of the actual
current jump and its prior. Suppose an entropy calculation compares the
first-order seam predictor at covariance a(C_h+qE_v) with its common
pre-jump predictor at covariance aC_h. The exact discrepancy is

    Ecal=2 E integral_0^H dh integral nu(dq)
        integral_(a_0)^(a_1) da/a
        <J_q, [K_(a(C_h+qE_v))-K_(aC_h)] f_->_P.   (AVI5.1)

This is a specified scalar expression, not a claim that every other
term of a global entropy formula has already been derived. Cauchy--
Schwarz over the displayed joint integration, GSC1.2, AVI4.1 and AVI1.1
give

    |Ecal|<=C sqrt(H Gamma_P(f) Var_P(f)),
    Gamma_P(f)=integral Gamma_K(f)(H)dP(H).         (AVI5.2)

Indeed the first squared factor is at most
H log(a_1/a_0) integral nu(dq) E_P J_q^2
<=H log(a_1/a_0) Gamma_P(f). The second factor is exactly bounded by
the fixed-prior variance charge in AVI1.1. The q dependence of J_q is
harmless in this Cauchy--Schwarz step. The PRIOR and the reference
label f_- in K_C remain fixed across q, as required.

For 0<=f<=1, Var_P(f)<=1/4. Integrating over an original physical interval
of length T and using Cauchy--Schwarz again gives

    total absolute integrated correction
        <=C sqrt(H T E integral Gamma_K(f)dr).     (AVI5.3)

The purely quadratic disclosure remainder is at most
C H E integral Gamma_K(f)dr. Thus both are small in the actual
near-extremal energy regime, with no small-clock cutoff or coefficient
radial information budget.

## AVI6. Scope and the remaining global entropy interface

An independent copied future clock preserves the actual disclosure
compensator when its entire realization is included in the test's
initial randomness. This differs from revealing the actual future clock
in GSC4. The log-amplitude average is part of the chosen auxiliary
entropy; it is not a change to the actual kinetic generator.

AVI proves the fixed-prior vertical-injection estimate and pays exactly
the correction AVI5.1. One still has to derive the complete colored
entropy evolution, identify all entrance/exit and physical-transport
terms, and verify that its remaining coefficient/color current fits
this fixed-prior formula. In particular the full current location
inside a state-dependent heat interpolation is not automatically the
pre-jump prior. No spatial-overlap or target theorem is claimed here.
