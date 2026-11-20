# Independent audit of actual costate jump energy and receiving capacity

Date: 20 November 2026. Auditor: `/root/native_challenge`.

Candidate: `notes/mollification_costate_actual_jump_energy_and_receiving_capacity.md`,
exact Git blob **32f9b1f0469358be3f714a0881cdf0391a7cb2a1** (CJE34).
The complete candidate was read. The complete current GOC34
**b6a1c46483001788ec0759b01f75c2ca90599b78** and CAT34
**e5f2ec304ea9b05755a28c0a556ba523a565c88a** were previously read and
independently audited in this run. This audit reconstructs the jump
argument directly from that finite Markov/conditional-value construction;
it does not treat the cited RPR audit as a substitute for a proof.

**Verdict: NO_GAP_FOUND in the stated attained finite GOC scope.**

## 1. Integrable stopped semimartingale and convex source

The full true exit value is frozen in Y, and the terminal value of a
surviving path is zero. Conditional optimal verification gives exactly
M=Y+integral(live g)=E[M_T|past]. The terminal variable and the total
running variation are integrable by CAT. Hence M and Y are of class D.
No square moment of the un-stopped stable process is being used.

For eta(r)=sqrt(1+r^2)-1 the convex semimartingale formula gives

    E(sum D_eta + continuous convex curvature)
       = E eta(Y_T)-eta(Y_0)+E integral eta'(Y_-) g.

The minus initial term is favourable, |eta'|<=1 and eta<=|.|. Localizing
the martingale first and using class-D uniform integrability for the
terminal convex term proves E5 with Fatou for the nonnegative curvature.
This is an L1 estimate, so no unmentioned L2 martingale theorem is needed.

## 2. The jump representative and all receiving values

At the fixed finite GOC stage the state-only selected rate is a bounded
finite-annulus perturbation of the constant stable baseline. The strong
Markov conditional value agrees with the deterministic value representative
at actual jump receivers; the predictable pre-value is its compensated
source representative. These two identifications can be made first for
bounded terminal/running rewards on each finite annulus. Conditional
class-D convergence and nonnegative Bregman Fatou then remove reward
truncation. An annular exhaustion includes the full physical baseline and
the finite selected proposals. Rejected proposals contribute zero.

At an exiting mark the receiving representative is exactly
-tau chi(t) F(t,z+(0,w)). It is never replaced by zero or by a pre-exit
value. Thus E6 has the actual selected q and the actual source mu, with
all receiver tails retained. The argument does not transfer to a different
union law or to a limiting phase-flat gauge without its own verification.

## 3. Receiving capacity and path capacity

For |s|>=1/2 the min(s^2,1) term proves E7. For |s|<1/2, uniform lower
curvature on a unit neighbourhood gives a quadratic Bregman lower bound;
convexity gives a fixed positive bound beyond that neighbourhood. The
truncated triangle inequality then proves E7 globally, including arbitrary
large receiving r.

On |u|,|v|<=R the physical lower kernel is at least
ell(2R)^(-d-sigma). Integrating E7 over u and then the original live source
law proves E8 from E6 and min(s^2,1)<=|s|. No occupation density or change
of original-position carrier enters this step. The true extension in E6
continues to apply whenever a displayed receiver is outside the actual box.

Finally |M_t|<=E[|M_T||past_t] and the L1 maximal inequality control the
martingale supremum. The remaining variation is bounded by integral|g|.
This proves E9, with cohort masses included. It deletes actual histories;
it does not estimate a deterministic flight or a reset-conditioned future.

## 4. Limits of the audited result

The cost is E_small=J+tau(CH+1)+stage debts. It is O(alpha) for fixed
allowance and only O(alpha d_alpha) for the growing allowance. E8 controls
receiving velocity fibres on original source positions. It supplies no
spatial density, no reverse of CAT/UVC's lower trace, and no estimate
eliminating THP's common time level. These limitations are stated correctly
in the candidate.
