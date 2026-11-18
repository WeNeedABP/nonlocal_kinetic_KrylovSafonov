# COM-HMC30-A1 — Independent review of the deterministic-profile Hölder deduction

Date: 2026-11-18. Reviewer: `/root/communication`.

**Verdict: NO_GAP_FOUND for HMC30 in its explicitly stated classical domain.**

Reviewed source: `scalar_radial_profile_occupation_and_holder_bridge.md`,
frozen blob `184e39a61669320a86be09b4da6d97b60743d16f`.
I had independently reconstructed HAO30 in audit
`d784e19ede76506a6a8596913c6940d22a74500a`. This review checks its use
for masked radial profiles and, in particular, the complete inherited
growth and tail interfaces requested by the root worker. Forecast's
separate review covers the new mask construction as well; no result of
that review was used to reach this verdict.

## 1. Exact dependency versions read

The complete mathematical texts read were:

- CB1--CB7 including the post-audit ledger:
  `research/legacy-root/notes/undated/conditional_holder_bridge.md`,
  blob `2cd23572809bca17986841017590f6810fba2d10`.
- Its current imported independent audit, including the full revised
  essential-norm addendum: `conditional_bridge_audit.md`, blob
  `459c2645d03de762cdd828034494921b31aad6ec`.
- PH1 and PH2 in `projected_hitting.md`, blob
  `74d190becf40462d9a469b9a74a21972569cb871`.
- NB2 in `nonlocal_bridge.md`, blob
  `98b0ccf67dd52113fa215e4a5e93707b4d44edf3`.
- The time-measurable classical selector repair in TWK29, blob
  `2935c517ecc445e2ff44bf8a5835468821201f91`.

The older whole-file hashes appearing inside the historical audit are
provenance references. The actual complete proof and audit inspected
here are the available imported blobs just listed.

For the sole external geometric input I also reopened the primary
[Imbert--Silvestre arXiv:1608.07571v3 text](https://arxiv.org/html/1608.07571v3),
Corollary 10.2 and Lemma 10.9, on 2026-11-18. The corollary is a geometric
statement about measurable sets and delayed kinetic cylinders. It has
the factor `(m+1)/m` used in CB5, with leakage `C m r_0^sigma`; the
preceding union-of-stacks lemma has the reciprocal factor. No PDE
regularity theorem or cancellation assumption from that paper is used.

## 2. The new occupation premise is supplied for the actual selected class

For a deterministic profile `0<=b(t,r,omega)<=1`, conditioning and
Gaussian smoothing commute with multiplication by b. The observed
actual row is therefore exactly

`lambda+b(t,r,omega)(A_omega(y)-lambda)`.

Its endpoint contrast is b times the contrast of the one angular
feature. The actual full-row entropy estimate retains the stable
lambda coercivity and charges at most the unmasked feature debit.
All the subsequent HAO operations apply to that same feature. In
particular no subordination formula for the masked generator is
asserted. The occupation constants are independent of the profile.

Truncating b below eta gives an additive symmetric small-jump process
plus a finite-rate, Borel, state-dependent acceptance mechanism. The
recursive interlacing has a well-defined actual prestate at every
proposal, independent future driving noise, strong Markov restart,
and exactly the asserted compensator. No uniqueness claim about a
limiting rough martingale problem is necessary.

Before exit from a bounded velocity box U, the projected occupation
is bounded by the unrestricted occupation of `B times U`. Hölder and
HAO give the displayed power of `|B|`. The exponent of the elapsed
horizon is positive because `D(gamma-1)<1`; it can be bounded by one
on the normalized interval. This supplies the quantitative PO modulus
uniformly over every start, cutoff eta, and admissible profile.

Backward spatial drift is obtained by reflecting the position
coordinate; deterministic time arguments are reversed, not realized
paths. Translations, Galilean changes and kinetic rescalings preserve
the form of b and the same bounds. Conditional restart therefore uses
the same modulus at every required state and time.

## 3. Why the inherited hitting and growth proof really applies

PH2 splits the actual marks at a fixed fraction of the velocity radius.
The large count and small compensated martingale give the uniform
short-time confinement estimate; neither density nor a far-tail first
moment is used. PH1 then turns PO of the bad time-position projection
into a lower bound for the first real jump landing in the high set.
Its stopped compensation uses the predictable terminal trace and
retains continuous entries and all actual exit values.

CB2's separate accessibility construction changes only a finite
large-mark channel to deterministic prescribed windows. It proves an
open-box entrance event under that auxiliary law, and transfers its
positive probability back by the actual likelihood bound. The
small-jump error is estimated under the changed law before transfer.
The auxiliary steering law need not satisfy HMC's profile restriction
or PO: only the original explicitly constructed law does. Thus
restricting the selected original rows introduces no new gap here.

In CB3, the nearly-full threshold is chosen in one fixed inner window
using PO and confinement, before the stack length m is selected. Open
accessibility then connects any stack point to that window. This
separates the m-independent density threshold from the possibly small
m-dependent success probability. CB4 doubles the spatial/velocity
scales only until a fixed radius is reached, so its macroscopic final
connection never asserts a uniform probability of hitting an arbitrary
tiny box. The geometric sum of time lengths stays in the fixed
comparison region.

CB5 applies the cited purely geometric corollary to every sufficiently
dense cylinder, including cylinders whose forward stack leaves the
original early box. The larger fixed comparison region contains the
whole stack. Its radius restriction and the eventual condition
`m r_k^sigma<=1` pay the boundary leakage. The resulting recurrence
`e_(k+1)<=a_m e_k+C b^k`, with both factors below one, yields the
half-measure-to-point result. All these arguments depend only on
ellipticity, the explicit comparison law, and the quantitative PO
modulus. HMC supplies those premises without a hidden law transfer.

## 4. Essential norms, the profile selector, and actual comparison

Initial pointwise clipping to the essential bound changes no interior
classical value or derivative. By Fubini it changes no receiving
velocity integral for almost every time-position pair. On compact
interior comparison regions, altered exterior velocities are separated
from the sender, so this is an ordinary integrable tail argument.
The essential-source inequality is consequently preserved almost
everywhere.

Multiplying the nonnegative supersolution by the compact velocity
cutoff decreases every receiving value while preserving the sender and
its kinetic derivative. Thus the generator inequality has the correct
lower-extremal sign. For the angular class its infimum is obtained by
the sign of the complete radial integral `J_omega G`; for a profile it
is the sign of `J_{b,omega}G`. These are measurable, even selectors
inside the original class, not unrestricted mark-by-mark selectors.

For each fixed good time, paired small-mark control and bounded
receiving tails make this infimum continuous in the sending phase.
Fubini and phase continuity upgrade its a.e. phase inequality to every
comparison phase at almost every time. The exceptional set is one
deterministic null set of times, hence contributes nothing to any
stopped Dynkin time integral. No time continuity of b is needed.

Restoring lambda below eta changes the tested generator by at most
`C ||D_v^2G|| eta^(2-sigma)` on the fixed classical compact, or by the
stated uniform absolute small-increment modulus in the broader domain.
Adding the corresponding nonnegative time correction gives an actual
supersolution for the explicitly interlaced law. The correction is
sent to zero for this fixed solution before extracting the uniform
oscillation conclusion. Its derivative bound is not being asserted
uniformly over all solutions.

All stopped exit values are the genuine values of this nonnegative
function, including velocity overshoots. No gray killing, artificial
zero boundary, or omission of the last marked receiver occurs.

## 5. NB2 and the exact scope of the conclusion

At each invocation of one-scale oscillation, the equation's rescaled
row remains in the deterministic-profile class. NB2's nested amplitude
intervals give its full velocity envelope; this uses earlier scales,
not merely the current interior bound. Clipping the normalized
function changes only exterior receivers. On the half-velocity ball
their distance from the sender is bounded below by half their radius,
so the explicit tail source tends to zero with the chosen small
Hölder exponent. The additional half-scale loss is included in
`r=rho/2`.

For each fixed iteration index the selected cutoff error is first
sent to zero. The resulting structural oscillation constants then
advance the induction; no common eta sequence or accumulated Hessian
error is required. The final localization stays inside the exact
time-position equation domain while retaining the full velocity strip.
The conversion from kinetic oscillation to a Euclidean exponent
`beta/(1+sigma)` and the essential supremum terms are unchanged.

Consequently the stated interior Hölder estimate follows for HMC's
deterministic-profile class, with structural constants only. The
classical interpretation is exactly CB7's: local continuous kinetic
derivative and the specified uniform absolute second-difference
control (in particular local C1 in time/position and C2 in velocity).
No assertion is made for a broader conditionally convergent PV-only
domain. Arbitrary phase-dependent radial oscillations, including the
general folded research selector, remain outside this theorem.
