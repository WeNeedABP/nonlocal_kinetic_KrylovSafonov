# Independent audit of original-classical row-preserving realization

Date: 2026-10-28. Reviewer: `/root/audit_row`.

**CANDIDATE_VERSION:** `row_original_classical_martingale_realization.md`,
blob `e1d7c45d9de47a7899638bd64c6e40d005e209c3`.
The reviewed revision explicitly records the time pullback in ROR2.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE:** Separate-agent written reconstruction.
The complete ROR, STF, STE and DSC notes were read, together with the NPC
contact proof and MRP3--MRP6. TBI and RWC were independently reconstructed
in this reviewer's accompanying audits. No formal verification was used.

**SCOPE_CHECKED_AND_NOT_CHECKED:** ROR1--ROR6 as a realization theorem for
the stated retained original-classical sequence; the use of STF/STE/DSC's
exact stated hypotheses; and the failure quantifier in ROR7. This is a
dependency/interface audit, not a fresh complete review of every inherited
NLB, ZEP, FVO, TVA/TRC or entropy argument. Those imported results retain
their recorded proof and audit obligations. The separate RSH audit records
the resulting whole-chain logical implication and its scope.

**VERDICT: NO_GAP_FOUND**, in this scope.

## Imported versions and interface check

The following exact source versions were inspected through the repository
at commit `f0facf83758920f6cf2fb3cba366c25200ba59b2`:

| Source | Source blob | Role |
| --- | --- | --- |
| STF, `same_time_sharp_failure_profiles_20261027a.md` | `13af34dfef791bb2d2ff03f3a6b14ffc1cb20e43` | Complete original classical blowup sequence and tail bounds |
| STE, `sharp_temporal_extension_of_same_time_profiles_20261027a.md` | `a1de247bcedcfc1a67087f94cacc7252ab3a76b2` | Sharp temporal modulus and two-anchor range |
| DSC, `direct_same_time_contact_overlap_reduction_20261027a.md` | `05030514477db8193b9b0181d14d1831ad114ec6` | DSC1--DSC3 only in the application |
| NPC, `near_extremal_parabolic_contact_projected_separation_20261027a.md` | `de5434dcea9a21f5884e8b07aa4c7bdfd4507dc3` | Controlled-contact hypotheses behind DSC3 |

MRP3--MRP6 were inspected in the local file
`sharp_profile_relaxed_martingale_realization_20261027a.md`, blob
`74b07ee9ef94a56ec8cd337d53bcc21f7a6770ff`.

STF3 gives the intermediate same-time growth and the original whole-strip
bound `C/A_n`. STF3.3 gives `e_n=C A_n^(-1)(R_n^orig)^(-sigma)->0`.
STF4 supplies locally bounded time anchors and local uniform convergence.
STF5 gives the exact sharp modulus, the cap-time zero/one anchors and
the unrestricted homogeneous viscosity sandwich of the limit. Thus ROR1's
listed inputs are actual retained properties of that sequence; they do not
need class-preserving viscosity approximation.

The row class is invariant under the Galilean change of base variables,
velocity dilation and time translation used in the blowup. The baseline
becomes `a_n(r_n w)` under dilation and remains deterministic. Source and
solution normalization do not change the multiplier. Consequently a fixed
row-window hypothesis on the original sequence supplies the exact ROR1.1
needed for the rescaled sequence.

## Most fragile step reconstructed: tails and almost-everywhere equations

Fix a radius `R_j` first. Continuity of the limit on a compact past-time
strip permits a sufficiently small shift `epsilon_j>0` with uniform error
`1/j` on that compact. Local convergence, vanishing sources, exhaustion of
the equation region and `e_n->0` then permit one sufficiently large
`n(j)` satisfying all listed demands. This order avoids a uniform-modulus
assumption over growing compact sets. The shift also keeps the finite
classical calculation strictly before the ancient terminal cap.

With `U_j(t,z)=u_n(-epsilon_j-t,z)`, the time-dependent generator identity
for spatial drift `-V` is

    (partial_t - v.grad_x + L_(k_n(-epsilon_j-t))) U_j
       = -h_n(-epsilon_j-t).

The reviewed ROR2 explicitly uses this pulled-back coefficient thereafter.

Multiplying by the smooth phase cutoff gives `W_j=U_j` with equal
derivatives on the stopping region. At a base velocity of magnitude at
most `R_j`, the collision difference vanishes for receivers of magnitude
at most `2R_j`. At larger receivers, `|v'-v|>=|v'|/2`. Up to the original
expanding velocity radius, the intermediate STF bound gives

    integral_(2R_j<|v'|<R_n^orig)
      |U_j(v')-W_j(v')| |v'-v|^(-d-sigma)dv'
       <= C_T R_j^(alpha-sigma).

Terms involving the bounded time anchor and the fixed spatial base are
absorbed by the same estimate. Beyond `R_n^orig`, the original whole-strip
bound gives at most `C A_n^(-1)(R_n^orig)^(-sigma)=C e_n`. The spatial
cutoff is identically one at the base and affects no receiving velocity,
since a velocity jump leaves position fixed. This proves ROR2.2 and the
vanishing residual. The bounded extension has norm at most
`C_T(1+R_j)^alpha`, by local approximation on the entire cutoff support.

If the original bound is essential, first clip exterior values to it.
Interior classical continuity ensures no interior value changes. Fubini
shows that, for almost every `(t,x)`, the changed receiving velocities
form a null set. At each compact interior base velocity they are separated
from the base, so the tail integral is absolutely convergent and unchanged.
Thus the original equation survives almost everywhere, which is all the
later occupation calculation requires.

The row condition and ellipticity can also be repaired on an exceptional
base set. To make this precise, choose a Borel representative of the joint
coefficient, symmetrize and clip it to the stable interval. Fubini preserves
the original rows almost everywhere. Define good bases by the countable
log-window constraints; these are Borel. At the remaining bases use the
Borel deterministic baseline. Increment-null exceptions do not affect a
centered generator. This produces the extension asserted in ROR3 and
preserves the original equation almost everywhere in its good region.

Replacing the coefficient only on `|w|<delta_j` by the **same baseline**
sets part of its square remainder to zero. It therefore preserves every
row-window bound, whereas replacing it by an unrelated constant need not.
For the particular smooth `W_j`, centered differences give an operator
error at most `C Lambda ||D_v^2 W_j|| delta_j^(2-sigma)`. The globally
bounded derivatives are finite for each `j`; choose `delta_j` afterwards
to make the error at most `1/j`. No uniform derivative control is used.

TBI gives an actual law for this fixed cutoff and a phase density at each
positive deterministic time. As checked in the TBI audit, conditioning on
exogenous proposal times/marks leaves independent additive baseline noise
on the final positive-age interval. Acceptance decisions are functions of
the past and are not conditioned on separately. Consequently a spacetime
null base set has zero expected time occupation. The almost-everywhere
source estimate and exceptional-base repairs above are therefore valid
inside the stopped jump formula. The density bound may depend arbitrarily
on `j`; only avoidance of null sets is needed here.

## Stopping, overshoots and martingale passage

The stopped formula retains the value of `W_j` at a genuine jump overshoot.
The global cutoff bound and the stable phase moment estimate imply

    P(tau_j<=T) <= C_T R_j^(-beta),
    |Y_j(t)| <= C_T(1+sup_(r<=T)|Z_r^j|)^alpha + 2/j.

The second bound uses local approximation before exit. At exit, the phase
supremum is at least `R_j`, so the global `C_T R_j^alpha` bound gives
the same conclusion. Because `4alpha<beta`, the fourth moments of `Y_j`
are uniformly bounded and their squares are uniformly integrable.
The accumulated drift has expected absolute value at most
`T(H_j+1/j)->0`.

Retain the deterministic baseline, tagged phase path and relaxed controls
jointly. MRP4's generator-continuity argument supplies an actual predictable
limit control. For fixed `L`, apply RWC's closed-sublevel argument separately
on each rational-origin window of length `L`, with the same bound `B`.
The countable intersection has full time-probability measure. For any fixed
bounded row, the integral over a sliding finite logarithmic annulus is
continuous in the logarithmic origin, by absolute continuity of the annular
integral. The bound therefore extends from rational to all origins.
Annular Jensen transfers it to the predictable barycenter. The deterministic
baseline is common to all limiting rows.

At each deterministic time, the limit phase law has no fixed jump, by the
uniform stable increment bound. On the event of no exit, `Y_j(t)` is within
`2/j` of `u(-t,Z_t^j)`; exit probability tends to zero. Continuity of `u`,
path convergence and uniform integrability identify the limit and pass
the martingale identities with bounded tests of the joint past, including
the initial tag. Rational-time identities and right-continuity extend to
all times. This yields the asserted true square-integrable martingale,
without requiring the limit profile to be differentiable.

## Sharp source and tag budgets

STE6's logarithmic overshoot estimate plus the stable beta moment gives
`E dist(M_t,[0,1])<=C alpha` and its squared counterpart `C alpha^2`.
There is a uniform spare power because `2alpha<beta/2`; logarithmic
factors can be absorbed in that gap. Constants need not depend on `L`
or `B`.

For an initial binary tag, the elementary inequalities

    r^2-r <= dist(r,[0,1])+dist(r,[0,1])^2,
    M_0-M_0^2 <= |M_0-I|

and the martingale mean identity give
`E(M_T^2-M_0^2)<=C alpha`. This is the full martingale energy. The
profile martingale may have a continuous part even though velocity has
none; the proof correctly does not discard it. Its actual jump-square
energy is bounded by the full energy.

Tanaka's formula for clipping at zero and one gives the continuous
predictable BV source in MRP6. Jump corrections have continuous predictable
compensators because actual jumps have a `dt` compensator; any continuous
martingale local-time term is also continuous. The expected variation is
at most the final overshoot expectation. The martingale part after clipping
is square integrable: its jump sizes are the clipped increments, bounded
by those of `M`, and its continuous martingale coefficient is bounded by
one. The fixed initial tag remains in the filtration, giving the uniform
mean deficit. The deterministic clipped profile preserves the sharp
same-time modulus. Thus these are precisely the LSP1 inputs claimed.

## DSC purity and the failure quantifier

DSC1--DSC3 use the limit's unrestricted viscosity sandwich and exact sharp
same-time contact. The raw unit pair gives a fixed-radius velocity support
test with `O(alpha)` jets and a lower pair-transport derivative. NPC's
remote receiver bounds use the sharp modulus; at zero lag the same-time
bound suffices (STE also supplies its full `1+O(alpha)` version). The cap
contact is handled from negative times. Thus DSC3 supplies the common
compact receiving law and `O(alpha)` initial deficit for this profile.

Unrestricted TVA/TRC appears inside the proof of this intrinsic profile
statement. Its auxiliary kernels are **not** the kernels of the actual
law in ROR. The application uses DSC3, not the later DSC4 classical
realization. Hence no row constraint is silently transferred through
those auxiliary approximants.

For a fixed `L` and fixed structural parameters and `B`, failure of every
uniform positive Euclidean estimate implies failure of each small
same-time exponent, since STF2 converts a same-time estimate into a
positive Euclidean one. STF then retains a classical failure sequence
inside that fixed class. If no finite `L` works, this can be done separately
for `L_n->infinity` and `alpha_n->0`; no uniform approximation rate over
`L_n` is required. This is the quantifier order used by ROR7 and RSH3.

## Issues and repairs

No material gap remains in the reviewed version. The only clarification
requested during review was the explicit elapsed-time pullback of the
coefficient and source; it is present in the frozen version above.
The audit does not remove the stated classical convention (local `C1` in
time/position and `C2` in velocity with compact derivative continuity),
nor does it independently certify all inherited sharp-profile and entropy
theorems. Its conclusion is the class-preserving realization from their
precise stated inputs.
