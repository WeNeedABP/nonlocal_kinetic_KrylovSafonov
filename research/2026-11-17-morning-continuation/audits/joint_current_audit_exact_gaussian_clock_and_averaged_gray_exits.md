# Independent audit of the exact Gaussian clock and averaged gray exits

Date: 2026-11-17 UTC. Auditor: `/root/joint_current`.
Target: GEC27 version 1,
`../notes/audit_pressure_gaussian_exact_score_clock_and_averaged_gray_exits.md`,
frozen blob `7adf0764a24d1fc4ee58d9aa92308c91dd8d2b50`.

**Finding: NO_GAP_FOUND within the stated auxiliary clock and restricted
native contradiction.** The resulting condition is gamma<1 as written.
The unrestricted target remains open, and no enlargement over the
inherited small-contrast regimes has been established.

I read the complete target and reconstructed its score constant,
all-mark radial integral, amplitude optimization, actual-law selection,
stopped raw martingale/fold estimates, and common-exit terminal average.
The exact CPB/STF inputs are used at their declared inherited scope.

## 1. Covariance convention and the score factor two

The Gaussian covariance is C=2theta K, rather than theta K. From
the GSP two-by-two covariance inverse,

    L_s^T K^-1 L_s=2(a+2)R^-2 Id,

so its Gaussian score covariance is
G=(a+2)theta^-1 R^-2 Id. Also partial_s C=-2theta r^a L_sL_s^T;
the Gaussian density derivative is therefore -theta r^a D_s^2 p_C.
These conventions give the exact copy contribution -2theta r^a F.

For the SAME latent population and Gaussian observation,

    D_s^2 p_C=(|zeta|^2-tr G)p_C.

The Brier first variation weights are u^2 for color zero and
(1-u)^2 for color one. Applying it to the preceding identity and
using the common unit-heat formula DB[D_s^2P_i]=2F gives

    E[e^2|zeta|^2]=tr(G)B+2F.

Thus the factor two in GEC7 is correct. This calculation is
homogeneous for a subprobability. At a positive covariance floor,
conditional differentiation gives |D_su|^2<=E_y[e^2|zeta|^2],
and the latter has a finite Gaussian integral. No finite Fisher
information or latent phase density is assumed in advance.

## 2. Full receiving marks and the optimized exponent

Pairing the original increment-even row at each actual sender gives
exp(-k|w|^2/2)cosh(zeta.w)-1 exactly. Its nonnegative cosh-minus-one
part is bounded below using lambda and its quadratic term on ALL
marks; its negative part is bounded using Lambda on ALL marks.
No source-receiver symmetry enters.

If A=int(1-exp(-|w|^2/2))nu(dw), scaling and differentiation give

    (1/2)int ww^T exp(-k|w|^2/2)nu(dw)
       =[sigma A/(2d)]k^(sigma/2-1)Id.

Substituting k=(a+2)theta^-1R^-2 yields exactly c_+ r^a times the
score square and C_- B/r with the constants in GEC14. The full
source is legitimate in L1: small paired Gaussian differences
cost O(|w|^2) and large differences cost at most a fixed multiple
of the latent mass. Multiplication by the bounded nonnegative
Brier first variations preserves that full-row passage.

Combining the physical term, the score identity, and the copy term
gives 2(c_+-theta)r^aF. The admissible retained-Fisher condition is

    theta^(sigma/2)
       <=[lambda sigma A/(2d)](a+2)^(sigma/2-1).

Before selecting theta, the residual B/r coefficient equals

    A(Lambda-lambda sigma/2)[(a+2)/theta]^(sigma/2).

It decreases as theta increases, because Lambda-lambda sigma/2>0.
The largest admissible theta is therefore the stated optimum within
this family. At that value the Fisher terms cancel and

    gamma=d(a+2)[2Lambda/(lambda sigma)-1]
          =d(2+sigma)/sigma * [2Lambda/(lambda sigma)-1].

The equivalence with GEC2 is algebraically correct. Its interval
contains a ratio Lambda/lambda>=1 only when
(d+1)sigma^2>4d, i.e. sigma>2sqrt(d/(d+1)). This is a sufficient
condition for this mechanism, not an optimality theorem for the
target or for other kernels.

## 3. The one actual removal measure and terminal averaging

The killed forward equation uses the actual receiving sink. The
Brier first variations lie in [0,1], so continuous removal costs
at most the removed mass. At a time atom the exact secant integral
along removal has the same bound. Initial gray removal is placed
in the initial alive measure. Thus the distributional inequality
dB>=-gamma B/(T-s)ds-dK is justified with one fixed stop.

Multiplication by (T-s)^-gamma has the sign in GEC21: its ordinary
derivative is +gamma(T-s)^-gamma-1. Integrating and then averaging
T gives exactly GEC23. For each fixed exit time v,

    int_(max(T_a,v+r_f))^(T_b)(T-v)^-gamma dT
       <=(T_b-s_0)^(1-gamma)/(1-gamma)

when 0<=gamma<1. Tonelli uses the SAME K for every horizon and
therefore includes arbitrary time atoms. At gamma=1 the missing
uniform bound is logarithmic, and above one it is a negative power
of r_f. The proof does not cover those cases.

The full generator's gain at a killed jump and its true receiving
sink are present before estimation. Bounding the remaining sink by
its total mass is a valid lower inequality for Brier; it does not
claim a sharper joint killed-current cancellation.

## 4. A native row in the original ellipticity interval

From the pointwise CPB Pucci inclusion,
N=-TW_j-mL_1W_j satisfies |N|<=c A+h_j. The regularized quantity
A_eps lies in [0,A] and differs from A by at most
(eps/2)int min(|w|^2,1)nu(dw). Fixed-j second-difference and tail
dominators make both quantities continuous.

The clipped quotient in GEC27 has a strictly positive denominator.
The row is continuous in the base, even in w, and lies in EXACTLY
[lambda,Lambda]. In the unsaturated case its raw residual has size
at most eps; in the saturated case the residual is at most
c(A-A_eps)+h_j. This proves GEC28 without an inverse curvature
factor. When c=0 the row is simply lambda and the same residual
bound follows directly from the original inclusion.

The additive lambda-stable baseline plus the nonnegative finite
proposal perturbation outside an inner cutoff constructs the actual
fixed-cutoff law. Uniform structural moment and stopping-increment
bounds give tightness. The smooth-test generator error is
O(cutoff^(2-sigma)), and the fixed limiting generator is continuous.
The exact martingale problem therefore passes to the limit. The
vanishing omitted quadratic variation excludes a new continuous
velocity martingale. The compact initial tagged mixture and its
unchanged original bit can be retained in this construction; no
Markov uniqueness or all-birth selection is required here.

This law is correctly distinguished from CPB's expanded-interval
folded law. No absolute-curvature or separate absolute-transport
budget is transferred to it.

## 5. Raw fidelity, genuine gray exits, and skipped flips

The row-uniform CPB range and true-overshoot bounds use only the
structural row upper bound, so they apply to this new actual law.
Before its own box exit, W_j is a bounded classical test with drift
g_j of size eta_j. Its stopped martingale identity may be multiplied
by the birth-measurable sign 1-2I. The exact formula
|clip(w)-I|=(1-2I)clip(w)+I, together with initial fidelity and the
raw overshoot, proves GEC32 at every bounded stop in the stated
scope. No pointwise conditional error or new receiver is inferred.

For H_0=min(w,1-w), the concave jump formula has a nonnegative
sum of receiving concavity remainders. Its expectation is bounded
by the initial fold height, the O(alpha) overshoot, and H eta_j.
This gives GEC34. At a first gray removal before the box exit the
actual receiving fold is at least delta; otherwise its negative
part is controlled by the same overshoot. This gives GEC35 for
the actual combined stop, including initial gray states.

A direct lower-to-upper jump has remainder 2b-1, and a reverse jump
has remainder 1-2b, each at least 1-2delta. Thus actual skipped-band
flips are O(alpha). Continuous crossings must first meet the killed
band. The current-component classifier consequently differs from
the ORIGINAL I only through the paid initial wrong component or
one of those actual flips. This proves GEC37 without asserting
that stopping alone separates the original colors.

## 6. Coarse/fine faces and the restricted conclusion

The sharp modulus is used only on the pre-exit box and gives the
stated separation. With delta=alpha log log(1/alpha), that gap is
at least a negative fixed power of log(1/alpha). The Gaussian fine
scale R_f=log(1/alpha)^-K_f with K_f>C+1 makes its crossing error
at most alpha. Thus the alive fine Brier risk is O(alpha), while
the total actual gray removal is O(1/log log(1/alpha)). The box
error vanishes at fixed alpha before these parameters change.

The initial coarse face uses the SAME tagged compact initial law,
after removing only its small initial gray mass. Both colors retain
positive mass. The covariance C_(0,T) ranges over a compact positive
set as T ranges over [T_a,T_b], so lower Gaussian likelihoods on a
common output ball give a uniform positive Brier face. No positive-
age overlap or unchanged killed product receiver is assumed.

Applying the common-exit averaged inequality yields the upper bound
C alpha log(1/alpha)^(sigma K_f gamma)+C/log log(1/alpha), which tends
to zero, against that positive coarse face. This proves the claimed
restricted contradiction when gamma<1.

The final target-shaped implication is conditional only on the
declared inherited failure-to-classical-profile reductions of
CPB/ROR/AHB/STF. It is qualitative in the resulting Holder exponent.
The note accurately records that inherited SH/SCH/RLC already prove
small-contrast regimes; no comparison or new enlargement is asserted.
The unrestricted contrast/order problem remains unresolved.
