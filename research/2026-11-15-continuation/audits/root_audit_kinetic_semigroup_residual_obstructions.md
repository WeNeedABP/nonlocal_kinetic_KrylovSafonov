# Root audit: full kinetic semigroup and residual obstructions

Date: 2026-11-15 UTC. Auditor: /root.

CANDIDATE_VERSIONS:

- KSR v1, `../notes/lag_kinetic_critical_semigroup_residual_has_a_sharp_pointwise_obstruction.md`,
  Git blob `b3c92373f04c223ea2f61f792bde3e2ff1847871`.
- KLF v1, `../notes/lag_kinetic_residual_obstruction_survives_a_fixed_lower_age_face.md`,
  Git blob `52d4fba40310d3071e370307ccd058ba784e9094`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Root read both entire candidates and
independently reconstructed the positive age-measure argument, Cauchy
Fourier slice, input-generator identities, full-tail ballistic asymptotic,
and incompatible parameter inequalities. Root proposed testing the full
kinetic semigroup, but did not supply these calibration calculations.
Written review only; no formal verification or external expert review.

SCOPE_CHECKED_AND_NOT_CHECKED: KSR1--16 and KLF1--12, including the actual
constant-row tests and the restrictions of the obstruction. The earlier
ASC/DCA discussion is context, not a new audit of every historical copy
identity. No native signed-integral counterexample or classical target
counterexample is certified. No positive mixture extension is included
in the frozen sources being reviewed.

VERDICT: NO_GAP_FOUND within this scope.

## 1. General semigroup factorization and actual current

The positive age measure 1_(t>=a)dt/t is locally finite and has finite
Laplace transform for every positive dual parameter. Convolution with
the KCO random-time probability has transform E_1(bx). Uniqueness in
this class gives the exact age-measure identity. Positive Fubini then
proves K_a Q=Q K_a=K_b for any conservative semigroup, with extended
nonnegative values allowed. The generator identities are asserted only
on legal finite tests. No self-adjoint functional calculus is needed.

For the kinetic semigroup, the kernel contains the input flight b v.
The generator acts in that INPUT. Differentiating the actual parent
population at T_horizon-tau and the lower age gives

    -B_q K_tau-P_tau/tau
       =-H_tau+(A L_0-L_q)K_tau,

with the literal source sign negative. This confirms KSR5. At a fixed
positive reference floor, the full transition and its input-velocity
derivatives have integrable large-age suprema. Even pairing and the
finite large-mark rate give the full original action. The potentially
unbounded-looking input transport is controlled after age integration
by B_A K=-P_a/a+H_a and the already bounded L_0 action. Thus its
legality does not require a uniform first moment of the original V.

## 2. Fourier slice and the exact coefficients -3 and +5

Changing eta=k xi in the two-dimensional Fourier integral has Jacobian
|xi|. The two signs of xi give the factor 1/(2pi^2). After shifting
k by 1/2, the exponent is q(h)=h^2+1/4 inside |h|<=1/2 and |h|
outside. The outer integral is exactly 1/(x^2+1/4).

The cancellation of the x^-2 term is exact. In the next term,

    int_0^(1/2)(h^2+1/4)^2 dh=7/120,
    -1/4+6(7/120)=1/10.

The final density coefficient is therefore 1/(20pi^2 x^4), with a
uniform differentiable remainder from the bounded rational integral.
This is an exact full Cauchy law calculation, not a guessed two-jump
tail equivalence.

On the phase diagonal, differentiating
A^-2 b^-3 g(-v/(Ab),0) gives p_b'=-3p_b/b-T_input P_b. Combining
with the backward equation yields A L_0 P_b=2p_b'+3p_b/b. Integration
by parts produces exactly A L_0 K=5H-2P_a/a. At v=0 this is -3H.
At fixed v!=0, P_b is a positive constant times b plus O(b^3), so
H grows logarithmically while K stays finite and P_a/a stays bounded.
The resulting limiting ratio is +5.

The two constant physical rows force the displayed KSR parameter
interval, and its endpoint as theta increases to one is 5/3. The
natural application has 0<=theta<1. If KSR6 were stated with a negative
theta, replacing it by zero only weakens the inequality and still gives
the contradiction; no division by 3+theta at theta<=-3 is necessary.
This harmless reduction makes the claim for all theta<1 precise.

## 3. Off-diagonal identity and every ballistic tail

At receiver position delta, the scaling derivative contains the extra
-(2delta/b)partial_delta p_b. Combining with the backward equation and
integrating gives

    A L_0 K_a=5H_a-2P_a/a+2delta partial_delta H_a,

with partial_delta at FIXED lower floor. This matches KLF2.

The slice f has |f|+|y f'|<=C(1+|y|)^-4 and integral 1/pi, the
actual velocity marginal at zero. On s in [1/2,2], the substitution
y=(s-1)/epsilon gives a uniform integrable fourth-power majorant.
It proves both J_n/epsilon->1/pi and the differentiated limit
J_4'->1/pi. The latter uses int(-y f')=int f; it is not inferred
from an undifferentiated asymptotic.

The three complementary ranges are paid separately. Their bounds are
O(epsilon^4), O(epsilon^3) or O(epsilon^4 log(1/epsilon)), and
O(epsilon^n), exactly as stated for n=3,4. These are negligible at
order epsilon and also apply to the differentiated integrand. Thus
the entire half-line, including very large reference ages, is retained.

The resulting constants are K_0~v/(pi A delta^2) and
H_0~v^2/(pi A delta^3). The logarithmic derivative of H_0 is
-4+epsilon J_4'/J_4, tending to -3. For the actual positive floor
a=delta^2, the omitted lower integrals and their fixed-floor delta
derivatives have the displayed O(a^4/delta^4) and O(a^4/delta^5)
bounds. Relative to H_0 these vanish. The lower face vanishes relative
to H as well. KLF8's ratio is therefore 5+2(-3)=-1.

## 4. Scope of the fixed-contrast failure

The +5 test with q=lambda and the -1 test with q=Lambda force

    Lambda/(1+theta)<=A<=5lambda/(5-theta).

For theta<1 the largest possible allowed contrast is strictly below
5/2. In both tests C K and every fixed finite multiple of P_a/a vanish
after division by H, so neither payment can change the contradiction.
Two different fixed sender velocities allow both row values to be
placed in one admissible measurable increment-even coefficient.

This disproves exactly the proposed universal pointwise residual bound
with a strict H fraction, including a fixed extra lower face. It leaves
open an actual posterior-weighted native cancellation, a different
kernel, or another genuine favorable term. The paper's classical
regularity target is not refuted by these kernel calibrations.

ISSUES: No version change requested. Any extension to infinitely many
diffusion amplitudes needs a separate uniform-tail interchange check;
it is not covered by the two audited candidates.
