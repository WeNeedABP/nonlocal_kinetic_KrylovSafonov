# Independent audit of local scalar-phase label exclusion

Date: 2026-10-28. Reviewer: `/root/source_geometry`.
Reviewed source: counter_ac_moving_label_rigidity.md, frozen Git blob
363d01128a03d183d9a48e0c1bc6c0f41b3305c1.
Verdict: **NO_GAP_FOUND** in the stated qualitative actual-law theorem.

The complete source was read. TFS1.2 had already been opened and checked
at blob 4485189182ba4780faeb435e6d169f94bf32ab90 for the independent
SPT/TCO derivations. The conditional short velocity tube is the same
actual-law estimate independently reconstructed there.

The decisive pathwise statement MCL2 is valid for arbitrary Borel g:
if g(y)=i outside a time-null set and y is AC, all attained wrong-label
values lie in the null image of that exceptional set. It is irrelevant
whether y is monotone or whether the equality holds at endpoints. This
is a forward null-image assertion, distinct from MNC's inverse-null-set
assertion for rough BV frames.

For the C1 phase, a nonzero spacetime derivative at one point supplies
one finite velocity direction with nonzero directional derivative.
After fixing that velocity, continuity gives a short ballistic segment
with phase endpoint gap at least c h. Choose a fixed small total velocity
tolerance epsilon and an initial spatial tolerance c_0 h so their
endpoint phase errors are less than, say, one quarter of that gap.
Then choose h small enough for both the geometric neighborhood and the
conditional stable tube estimate. These choices are compatible: the
velocity tolerance need not shrink with h. Positive initial phase-box
mass is multiplied by the conditional good probability; it is never
compared by subtraction to an unconditional noise error. Both tagged
laws therefore produce paths traversing one common interval J of
positive phase length, and MCL2 gives the contradiction.

If the phase is locally constant, tagged full support supplies positive
opposite-tag occupation of that open patch directly. This covers the
case in which all local derivatives vanish.

For the locally AC translating frame, the chosen velocity center
B_h=[c(s+h)-c(s)]/h+1 can diverge as h decreases, but the displacement
h B_h tends to zero by continuity of c. The conditional increment tube
bound is independent of this velocity center, and full phase support
applies to each fixed finite B_h. Thus the large center introduces no
probability or localization gap. The stated velocity error 1/8 is read
as the TOTAL deviation from the center; it is attained by taking both
the initial velocity-box radius and the subsequent increment tolerance
less than 1/16. With initial spatial error below h/16, the endpoint
error is below 3h/16 as claimed. A common interval of length h/2 remains
between the two endpoint values. The composed path is AC because c is
locally AC, so the same null-image argument applies.

The proof never conditions a compensator on the retained future tube.
It selects a positive-probability event using conditional estimates and
then applies a deterministic property to its paths. It also never
substitutes a singular BV frame for an AC frame. No density or local
factorization is inferred for an arbitrary Borel spatial classifier.
The result is therefore a valid local proper-geometry exclusion, not
an unrestricted label-rigidity or Holder theorem.
