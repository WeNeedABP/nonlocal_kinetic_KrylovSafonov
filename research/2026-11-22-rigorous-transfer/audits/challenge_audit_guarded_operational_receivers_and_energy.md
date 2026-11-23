# Audit of guarded operational receivers and annular native energy

Date: 22 November 2026. Auditor: `/root/proof_challenge`.

Source: `../notes/communication_guarded_receivers_and_operational_annular_energy.md`,
exact Git blob **9cc05e52dab05fc2e7878228b802602371b9fb48** (GAR35).

Verdict: **NO_GAP_FOUND in the stated scope.** No repair requested.

## Receiving source

For a live source |v|<2R, the elementary inequality
`|v'-v|<=(1+2R)(1+|v'|)` gives the stated domination of the prescribed
bounded-tail density by the stable receiving density. At the same actual
(t,x), receivers inside the outer phase/height guard have F<H. Every
receiver outside that guard is an actual terminal receiver, even when the
law uses a stronger inner physical guard or other honest stopping rules.

The killed compensation identity includes the first terminal jump. The
sum of F over jumps into the outer guard's complement is pathwise at
most the actual terminal F: there is only one such jump, and there is
none if another termination occurs first. Both sides are nonnegative;
truncating F and using monotone convergence retains the full tail. The
receiver condition is predictable from the fixed field and the continuous
calendar/position coordinates. No conditional law after a future exit is
used. This proves GA6 and hence GA7, including its separate H times clock
debit for receivers that remain live.

The output is exactly a bounded-height first moment for the newly defined
receiving source. It is not an unproved identification of that source with
a continuation or a trace at a selected meeting time.

## Native energy

Inside the receiving guard, both heights lie in [0,H], so the Lipschitz
constant a of exp(-aF) gives squared feature difference at most a^2 H^2.
For an exiting receiver, the triangle estimate through the value 1 and
`(1-exp(-z))^2<=z` give the two displayed terms
`2a^2H^2+2aF(receiver)`. The first is integrated against a finite annular
mark mass and the actual row upper bound; the second is precisely the
already compensated true terminal-height term. Thus GA8 has the stated
constants and applies over all operational occupation, including paused
calendar intervals. A continuous auxiliary drift does not alter this
jump-compensation calculation.

Comparison with the original PDE row multiplies a nonnegative receiving
integrand by at most Lambda/lambda_*. It does not change the occupation
measure, field, or receiving state. Therefore GA9 requires neither an
original-law density nor a source/receiver symmetry identity.

## Parameter scope

The complete outer tail has finite stable mass above every positive
epsilon, namely C epsilon^(-sigma). Setting a=alpha/2 and
epsilon=alpha^beta gives the powers alpha^(2-beta sigma) and alpha in
GA11; the stated strict range beta<2/sigma is exactly sufficient at fixed
guards and uniformly bounded clock and terminal-height budgets. No
classical derivative constant or auxiliary observation error appears.

The exclusion of marks below alpha^beta is material: their stable mass is
infinite, and this compensation argument supplies no small-mark estimate.
The separately proposed RNA35 negative-action construction may pay those
marks through a different original-field chain identity, but that stronger
construction is not a premise of GAR35. GAR35 remains valid for the wider
HSC/DAH guarded-law class stated in its source and does not imply spatial
overlap or resolution of the repository target.
