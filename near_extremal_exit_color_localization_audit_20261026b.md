# Independent audit of near-extremal exit-color localization

Date: 2026-10-26, 20:12 UTC. Reviewer: `/root/assignment_coupling`.
Frozen source: `near_extremal_exit_color_localization_20261026b.md`,
Git blob **7e42801245a34540bcb5cb80d109c6537602c90c**.
The full source was read and its fragile steps reconstructed independently.
SCI1--SCI4 of `steering_classical_interface_20261026.md` were reread from
the saved repository version (blob 764547c3adad09528467d3acd4cd30ac93844a29).
UCE, HCF and the prior focused UCE audit supply the already inspected
bounded-color interfaces; they are not re-audited in their entirety here.

**Verdict: NO_GAP_FOUND in the probabilistic budgets, Gaussian seam bounds,
and unsmoothed observation trace claimed by the frozen source.** This
verdict does NOT establish the complete stopped full-clock chain rule,
the retained signed-current estimate, or the target Hölder theorem. Those
remain expressly open in the source.

## NCA1. Two issues corrected during this review

The submitted earlier version used one symbol tau both for a stop bounded
by T and for an exit whose probability by T should be small. If tau<=T,
then P(tau<=T)=1; the stated structural small-exit estimate would be false.
The author corrected this to actual geometric exit rho, integration horizon
tau=rho wedge T, and dead/reset flag only at rho. Additional arbitrary
source stops have no automatic structural small-probability bound. The
frozen version makes these distinctions explicitly.

The smooth extension F^I cannot represent a dead color after phase-space
re-entry: the true dead color stays I while F^I can again equal f. The
frozen version now uses a reference selected by the PRE-JUMP hidden branch:
F^I(endpoint) for an alive prestate, and I for a dead prestate. The actual
endpoint color updates the alive/dead flag. This convention is necessary
for the asserted exit-only discrepancy. It also prevents paying a reset
once as an endpoint update and again as an additional entropy jump.

The author separately included every nonjump geometric exit, including
possible continuous velocity-boundary hitting. Such exits are color seams
but are not jumps in the phase Lévy compensator.

## NCA2. Original stopped law and energy budget

In the SCI application, K in these calculations is the actual admitted
approximating kernel K_epsilon, retaining the full additive stable baseline.
The approximation error belongs to e. No equality between that kernel and
the original target kernel below the approximation scale is required.
SCI justifies the original drift using the source essential norm and
retains exact receiving values at exit; neither may be replaced by an
unproved receiving-law estimate.

Condition on an initial label I if it is random. D=F for I=0 and D=1-F
for I=1 is bounded between zero and one, has drift beta with |beta|<=e,
and original jump bracket Gamma_K(f). Optional sampling and the square
identity yield

    E D_tau <= epsilon_I+Te = delta,
    E int_0^tau Gamma_K(f) dr
      = E D_tau^2-E D_0^2-2E int_0^tau D beta dr
      <= epsilon_I+3Te <= 3delta.

The original stopped value includes an exit-triggering jump. The reset
correction is (I-F_rho)1_{rho<=r}; its total variation over [0,T] is at
most D_tau, hence has expectation at most delta. No predictability of
this finite-variation correction is asserted or needed for this bound.

For alive current jumps the actual color increment is f_post-f_pre on
stays and I-f_pre on exits. The pointwise square inequality gives exactly
NCL3.1. The original exit-jump compensator has at most one actual term,
including its true overshoot, so its expected integrated square reset
cost is at most E D_tau<=delta. In particular the displayed estimates
give the explicit safe bound

    E int_0^T Gamma_b dr <= 8delta.

Every nonjump reset has expected squared size at most delta separately.
It must not be inserted into the Lévy integral Gamma_b. After the flag is
dead, all endpoint color increments are zero, including after re-entry.
Directional Gaussian disintegration preserves this exact endpoint energy;
it does not require the color to be a function of the phase alone.

Thus bounded-color HCF/SLC and the coefficient-one defect estimate can
use the same true endpoint colors and the bound on Gamma_b. Their asserted
error scale follows once applied inside the applicable chain rule; that
chain rule is not established by this energy calculation alone.

## NCA3. Cutoff sign and single accounting of jump exits

At an alive core point the cutoff equals one and all its relevant local
derivatives vanish. Direct subtraction of the velocity generators gives

    L_K F^I-L_K f = int (1-chi_post)(I-f_post) K.

The difference is supported outside the cutoff's one-neighborhood and
therefore away from the singular diagonal. Its sign is constant on each
initial branch. Exit compensation consequently bounds its expected L1
time integral by E[1_{jump exit}|I-F_rho|], which is at most delta.
No derivative of K, exit-density estimate, or pointwise drift norm outside
the alive core has been used.

For an alive prestate the remaining actual endpoint correction is

    I-F^I_post = chi_post (I-f_post)

on exits, and zero on stays. The two pieces add to I-f_post, the single
actual exit correction. One may estimate their L1 costs separately or
combine them; they are not two independent physical resets. For a dead
prestate both actual and reference colors are I. This verifies the frozen
pre-branch convention even on re-entry.

Equivalently, the first-order jump-color change equals the original
f-jump plus the exit correction. Its integral cancels the original
continuous -L_K f drift, leaving only that signed correction and the
original source. Applying the same reset again as an extra endpoint
entropy jump would be incorrect; the source explicitly rules this out.

## NCA4. Gaussian color seams and hidden-state trace

At a fixed phase law, with the same independent Gaussian observation O,
conditional expectation gives

    |E(E[b|O])^2-E(E[c|O])^2| <= 2 E|b-c|.

For infinitesimal endpoint mixtures the derivative with respect to a
color-density change is 2m, with 0<=m<=1; its absolute contribution is
therefore at most twice the L1 color change. Nonjump seams leave the phase
unchanged and can be paid as a finite-variation color measure. For jump
exits the comparison is between colors at the SAME endpoint phase in the
chosen accounting convention. Integration in h and da/a supplies the
factor H log(a1/a0). Hidden I/alive flags are not revealed to the observer.

At h=0 let m_0=E[b|Z]. Any deterministic g(Z) agreeing with f on the alive
core is an admissible predictor. Since b=g on alive paths and both are
bounded by one,

    E b^2-E m_0^2 = E Var(b|Z)
      <= E|b-g(Z)|^2 <= P(rho<=r).

This does not assume that dead paths avoid re-entry. The phase observation
alone need not reveal the hidden label, and the variance term explicitly
pays that information loss.

For independent Gaussian noise tending to zero in probability, data
processing gives R_h<=E m_0^2. To reconstruct the lower limit, use the
variational formula for R_h with one bounded continuous test function
approximating m_0 in L2(P). Its values at Z+G converge to those at Z in
probability and in L1/L2 by boundedness. Taking the approximation error to
zero proves R_h->E m_0^2, also after averaging the revealed copy. Uniformity
over a compact amplitude interval follows either from the same argument
or from Gaussian covariance monotonicity and its largest endpoint.
Finally |b^2-I|<=2|b-I| proves the trace lower bound in NCL6.3.

## NCA5. Structural exit probability and exact remaining obligations

For a fixed velocity margin m, split original velocity jumps at scale m.
Large jumps have expected count at most C T m^{-sigma}; the stopped small
jump martingale has quadratic variation at most C T m^{2-sigma}, giving
the same probability bound by the L2 maximal inequality. Increment
evenness removes the truncated drift. This is uniform in the SCI cutoff.
On the small-velocity-displacement event, position displacement is at most
T times a fixed velocity bound. With starting points in a strictly smaller
compact set and T below the fixed time/position margins, geometric exit
therefore has probability at most C T. This argument includes nonjump
velocity-boundary hitting and does not pay arbitrary extra stopping rules.

The trace loss is a structural small constant, not O(delta). The finite
color-seam and cutoff-source bounds are O(delta). Keeping those two kinds
of loss distinct is essential.

The frozen source still needs a complete stopped UCF derivation on the
augmented hidden-state law, with nonjump seam measures, actual endpoint
flag updates, and a consistent boundary-limit argument. It also still
needs the signed-current estimate on actual evolving priors and the final
spatial comparison. None is supplied or assumed by this audit.
