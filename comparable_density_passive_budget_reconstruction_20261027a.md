# Reconstruction of the comparable-density logarithmic passive budget

Date: 2026-10-27. Reviewer: /root/viscosity_approximation.
Frozen candidate: `comparable_density_logarithmic_passive_budget_20261027a.md`,
`9b5fc3d3dc738b07d2bb2d4dedd14813823c841c`.
Verdict: NO_GAP_FOUND in CDL1--CDL8's stated frozen-prior scope.

The reviewer authored UPL, the candidate's uniform-prior input, and had
suggested a different restricted-order derivative-energy argument.
The candidate's normalized-heat temporal telescope was derived by its
author. This record is separate reconstruction of that written extension,
not independent provenance of the shared UPL framework.

## CDRA1. Weighted heat energy and quotient smoothing

The exact perspective derivative is

    d/dt integral p_t(m_t-F_bar)^2
                         =-2 integral p_t |grad_G m_t|^2.

The coefficient bounds survive heat smoothing. Comparing the weighted
mean with the Haar mean and using the torus spectral gap gives
E(t)<=C_rho b_0^(-1)||grad_G m_t||_2^2. Hence the displayed
exponential decay, unweighted gradient integral, and time-weighted
gradient integral follow with constants depending only on the density
bounds and b_0 in the stated way.

For CDL3, the semigroup quotient
P_(t-s)(p_s m_s)/P_(t-s)p_s is exact. Subtracting g(x)=m_s(x) inside
each differentiated convolution is essential. The anisotropic translation
inequality follows by integrating grad_G g along the translated segment.
It gives ||m_t-g||_2<=C sqrt(t-s)||grad_G g||_2. The first derivative
then consists of a Gaussian first-derivative increment integral and the
term (g-m_t)grad_G p_t. Both have the asserted bound.

The second quotient identity retains the two symmetric gradient products.
Its three types of terms have bounds, respectively,

    C(t-s)^(-1/2)||grad_G g||_2,
    C(t-s)^(-1)||m_t-g||_2,
    C(t-s)^(-1/2)||grad_G m_t||_2.

The already proved estimates therefore give the Hessian bound. The
normalized heat equation then gives the time derivative bound. No
derivative of the original measurable density is required, and the
Gaussian derivative moments in the G metric have constants independent
of the matrix condition number.

## CDRA2. The band telescope gives the full order range

Averaging the quotient bounds over the earlier intervals specified in
CDL4 gives the asserted gradient and Hessian bounds at t and 2t.
For intermediate r in [t,2t], the interval [r/8,r/4] is contained in
[t/8,t/2], so the time derivative has norm at most C r^(-1)sqrt(d(t)).
Integration proves the L2 bound for g_t=m_t-m_(2t). The energy-band
integral is exactly paid because a fixed earlier s is charged only for
2s<=t<=8s; its two weights integrate to log 4 and 6b_0s.

The stable seminorm interpolation inequalities use the first derivative
for D_M^(1/2), and the second derivative for Phi_M. Their radial integrals
converge for every 0<sigma<2. Inserting the local band estimates yields
the exponents t^(-sigma/4) and t^(-sigma/2), respectively.

The telescope to the constant weighted mean at infinite heat time is
valid in L2. Applying the seminorm triangle inequality to finite sums
and then Fatou is justified by the nonnegative band bounds. After
multiplying by the appropriate power of u, the resulting sequences have
weights 2^(-k sigma/4) and 2^(-k sigma/2). Both are summable for every
positive sigma. Minkowski in du/u pays them by the band integral; under
s=2^k u the added factor 1+b_0u is at most 1+b_0s. This proves both
square-function estimates with the exact extra weight needed later.

## CDRA3. Current, color regularity, and copied covariance

The weighted centered-current identity is the same exact quadratic
identity as UPL, with a_j=P(rho r_j) and
c_j=P(rho F r_j)-m a_j. The density a_j is at most C_rho g_q.
Conditional Cauchy--Schwarz yields

    integral |c_j|^2 <=C_rho g_q(j)^2
                      integral p_u Var(F|S),

because p_u^2<=C_rho p_u. Thus the true observation weight is retained.
The negative square and covariance terms give the full absolute q
bound in CDL6.3 before any current sizes are omitted. Kinetic scaling
and the two square functions produce CDL6.4 exactly.

The comparison predictor F(S) bounds pre-posterior loss by the Haar
translation energy of F, multiplied by C_rho. Parseval therefore places
only the color's Fourier coefficients in CDL7.1. The scalar logarithmic
integral gives the logarithmic color norm and a covariance condition
number logarithm. The inequality V_Haar<=V_rho/c_rho justifies replacing
the unweighted variance in the latter term. The Holder alternative uses
the same predictor and the minimum of its increment bound and V_rho.

Finally UPL's Schur inverse identity pays the regression multiplier by
inverse covariance moments; the remaining condition-number logarithm
requires only logarithmic positive trace moments. SCM supplies these
without a finite first trace moment or any independence assumption.
All these checks preserve absolute convergence over the full quadrant.

## CDRA4. What this review does not infer

The extension permits a measurable, arbitrarily oscillatory spatial
density bounded between two fixed positive constants. It still fixes
the hidden velocity and requires those density bounds. Neither the
candidate nor this review supplies them for actual evolving kinetic
occupation laws or conditional spatial laws after revealing velocity.
No projected overlap theorem or resolution of the unrestricted Holder
problem follows without that additional interface.
