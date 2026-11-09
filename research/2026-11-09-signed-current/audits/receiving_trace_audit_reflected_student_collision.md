# Independent audit: natural Student reflected-kernel collision bound

Date: 2026-11-09 UTC. Reviewer: `/root/receiving_trace`.
Source: `../notes/natural_student_reflected_kernel_collision_bound.md`,
blob `d436e6f147bc89ef977885ed574c64fdc2d9f424` (SRK).
Result: **NO_GAP_FOUND in the full-tail kernel and safe-composition scope**.

I read the entire note and independently reconstructed SRK5--11. I suggested
the earlier paired reservation in EPR, but did not derive SRK's three-factor
bound; that estimate and its operator orientation are independently checked
here. The stronger final-current or transport conclusions excluded by the
source are not asserted in this audit.

For the natural Student with exponent `d+sigma`, one of two arguments is
at least half the size of their sum. Bounding that factor by the Student
at the sum proves SRK5. Integrating proves the ordinary convolution bound.
The two-region split `|z|>=|y|/4` proves the scaled convolution bound,
including the Jacobian `2^(-d)`. Applying SRK5 to `z-v` and `-z`, then
using the scaled convolution at `y-2v` and at `y`, proves SRK7 exactly.
There is no missing incoming or receiving region in this estimate.

For small marks, the two factors in the reflected kernel have bounded
relative first and second derivatives; the second factor acquires the
fixed factors two and four. Bounded-translation Student ratios transfer
the Taylor bound to the original starting point, uniformly in the
receiving variable. Its integral costs `int_(|w|<=1)|w|^2 nu`, finite
for every `sigma<2`. For large marks, `nu(dw)<=C r(w)dw` and the positive
shifted kernels reduce to the full three-factor integral. The original
term has finite stable tail mass. This proves both inequalities in SRK8,
including the additional product kernel needed for the reflected gain.
No absolute first velocity moment occurs.

Multiplication by an arbitrary source-increment-even row bounded by Lambda
and absolute integration gives SRK9. Integrating a bounded receiving test
then yields exactly `L_q J_+` and `L_q J_-` in SRK10: the collision acts
on the STARTING variable of the gain kernel. No derivative or adjoint
transfer through the measurable physical coefficient is used. Applying
the result colorwise to the nonnegative common-copy losses gives SRK11,
with the true product/reflected receiving priors. The coefficient is
indeed `C Lambda`, not the reserved half coefficient, so no automatic
absorption follows.

The global multiplier `epsilon_s r(v)` also makes the paired channel a
genuine bounded-rate subkernel after reducing epsilon_s. It leaves the
original selected cohort and physical law unchanged. The result does
not extend as written to a compact multiplier with zeros, nor does it
bound `J_- L_q`, a transport commutator, or a posterior copy derivative.
These exclusions are mathematically necessary and explicit.

Thus SRK provides a valid relative full-collision kernel estimate in the
safe operator orientation, compatible with EPR's receiving measures.
The target native current and its transport/reverse-composition terms
remain unresolved.
