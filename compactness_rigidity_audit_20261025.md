# Whole written review of the velocity-fiber flatness lemma

CANDIDATE_VERSION: `compactness_rigidity_20261025.md`, Git blob `628bba883f666f40e5646874a589cdd99139be3c`, CR1--CR6 in full.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate worker `/root/backward_coupling` read the complete frozen candidate and reconstructed its envelope, first-order comparison, path intersection and time-modulus arguments. The worker inherited the repository target and earlier research context, was asked by root to review this argument, and exchanged messages with the author. An enlarged-cone precision issue in the preceding draft `0567cb413e872807c54df817038554b44e38b6a1` was reported and repaired before this verdict. This is written model scrutiny, not formal verification or external expert certification.

SCOPE_CHECKED_AND_NOT_CHECKED: The exact d=1 implication from uniform velocity-fiber oscillation <=epsilon to the additive C epsilon plus Lipschitz modulus, under the explicit local C1(t,x)/C2(v) domain and essential norms. The full-target velocity-flatness input is not proved or audited here. No assertion about higher dimensions, arbitrary-set occupation, or general Holder regularity is included.

VERDICT: NO_GAP_FOUND in the frozen candidate's stated auxiliary scope.

## Statement and kernel interface

The assumption is a supremum bound on each entire velocity fiber for every (t,x) in the stated larger region. It is materially stronger than a law-weighted small energy. The conclusion correctly retains additive C epsilon; it does not claim a contraction of epsilon.

CR2's essential-norm repair is valid. By Fubini the bounded exterior values give the separated tail estimate for almost every base, while interior continuity gives pointwise M there. Increment evenness permits the second-difference form. The truncated positive and negative extremal expressions use only Lambda and are continuous on compact classical sets by the integrable Hessian bound |w|^(1-sigma). The continuous transport derivative therefore extends both inequalities from almost every base to every comparison base. This does not evaluate h on a distinguished null set.

## Envelope reconstruction

At a maximizing velocity for G_c, comparison with v=c gives 4 epsilon |v-c|^2/r^2<=epsilon, hence |v-c|<=r/2. The corresponding statement holds for F_c. The candidate velocities lie strictly inside both the envelope domain and CR2's comparison region. Upper touching of G_c produces a joint local maximum of f-phi-penalty; its t,x derivatives equal those of phi. For |w|<r/2 the second difference of f is bounded above by the quadratic penalty's 8 epsilon |w|^2/r^2. On r/2<=|w|<m, fiber oscillation bounds it by 2 epsilon. Both contributions integrate to C Lambda epsilon r^(-sigma). The lower-envelope calculation reverses the sign. Substitution in the pointwise truncated inequalities gives CR3.4--5 with the displayed safe speed interval [c-r,c+r]. The comparison |G_c-g|,|F_c-g|<=epsilon is immediate from the fiber hypothesis and the competitor v=c.

The epsilon=0 passage is legitimate by running the same construction with any positive larger flatness parameter and then decreasing it to zero. Clamping an initially oversized epsilon to 2M preserves the hypothesis and supplies B<=C(M+H).

## Most fragile step reconstructed: one path at every prefix

After eliminating c and B, the subsolution inequality is W_t-r|W_x|<=0. The cone comparison must be performed on the ENLARGED cone |y-x|<=r(t-tau)+eta. Its base is exactly the one defining M_eta, and on its lateral boundary the argument of psi is eta, so the barrier dominates. The earlier draft's use of the original cone would not have supplied lateral domination because that argument would be zero there. The frozen candidate now states the enlarged domain explicitly.

Where psi varies, its time derivative is r psi' and the magnitude of its spatial derivative is psi'; the two cancel in W_t-r|W_x|, leaving the strictly positive kappa. Near y=x, psi is flat, so the absolute-value coordinate creates no nonsmooth test issue. The indicated short extension past the desired terminal time, with a positive barrier term blowing up at the later endpoint, handles a prospective maximum at the desired top time. Initial and lateral domination plus viscosity comparison give CR4.3 after the auxiliary parameters decrease to zero.

Applying this one-step bound on equal partitions and choosing each preceding maximizing endpoint gives a polygonal path with the required speed bound. Every subcone remains inside the full compact cone. The telescoped inequality holds at every partition point, not just the final one. Equi-Lipschitz compactness and uniform continuity of W pass it to every prefix of one limiting path. Applying the same argument to -W gives the lower-envelope version with the stated signs.

## Spatial and temporal geometry

For the upper path from the right point, c=a=1/2 gives backward slope <=-(a-r). For the lower path from the left point, c=-a gives backward slope >=a-r. Their signed separation starts at h and is nonpositive by Delta=h/[2(a-r)]. Continuity forces an actual common spacetime point. At that common point the two envelopes differ by at most 2 epsilon. Including the two endpoint comparisons gives 4 epsilon plus 2B Delta, exactly as asserted.

For the reverse difference one takes G_(-a) from the LEFT point and F_a from the RIGHT point. Their slopes again point toward each other, so the same intersection proof applies; no symmetry of f or of the base-variable coefficient is needed. The stated bounds Delta<=1/12 and displacement <=5/96 keep both cones strictly inside U. Large separations are controlled by 2M<=32M|x-y|.

For time increments, the two c=0 calibrated paths from the later point end within rh of the earlier position. The already established spatial estimate there adds 4 epsilon, while the envelope comparisons add 2 epsilon; thus CR6.1's 6 epsilon is consistent. Large time increments again use boundedness. Adding the original fiber oscillation at the requested velocities proves CR1.3.

## Compactness and limitations

For epsilon_n tending to zero and bounded M_n+H_n, CR1.2 gives an asymptotic common modulus in (t,x), while the fiber oscillation removes v dependence. On every fixed compact set the sequence is bounded and asymptotically equicontinuous; finitely many discarded terms are immaterial. A diagonal Arzela--Ascoli argument therefore gives locally uniform subsequential convergence to a velocity-independent Lipschitz function. The derivative bound follows by passing the displayed finite-difference estimate to the limit.

The intersection of two calibrated curves is essential to this proof and is justified only in one spatial dimension. The review did not replace it by an intersection of higher-dimensional cones. No full-target conclusion follows until the missing uniform fiber-flatness input, or a proved adequate substitute, is supplied.

SOURCE_AND_HYPOTHESIS_CHECKS: No external research theorem is load-bearing. The review checked the elementary viscosity barrier argument directly, the classical second-difference integrability, compactness of calibrated paths, all geometric margins, and the exact extra flatness hypothesis.

ISSUES: None material remain in the frozen version. The preceding enlarged-cone issue was a proof presentation defect with an explicit repair, not a counterexample to CR1.
