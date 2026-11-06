# Independent audit of the conditional global-cost classical bridge

Date: 2026-10-26. Reviewer: `/root/assignment_coupling`.
Result: **NO_GAP_FOUND after an explicit interior-box nesting repair.**
Frozen source: `global_signed_cost_classical_bridge_20261026b.md`,
Git blob `06239f1ec8bbbaf13f406406fbb4ba9e8f989dea`.
Also read completely: SWI `503c7a3cbdbb14f8e482ff176c6261210d97cf10`
and the authoritative target in `launch_message.txt`.

This audit concerns a CONDITIONAL implication. No global cost/control
satisfying GSC1--3 has been supplied. Scalar control constructions do
not by themselves prove the target for every d.

## Actual stopped process and the needed cutoff premise

The finite SCI joint construction in SWI has exact original coordinate
transition probabilities in the joint filtration. Its finite proposal
clock plus shared fixed additive process makes the common comparison
stop admissible for each coordinate martingale. The shared additive
noise cancels in the difference process. Signed finite-band flows may
be noncentral; the complete coordinate compensators still cancel as
SWI specifies. The proof uses no anticipative endpoint coupling.

GSC3 is an explicit required IMPLEMENTATION premise. Its displayed
sufficient error GSC4 follows for the cutoff-exact finite signed bands
and centered microscopic exterior covered by SWI, with uniform normalized
admissibility and homogeneous Hessian control. It must not be inferred
unchanged for an arbitrary all-scale signed plan that pairs tiny marks
with larger partners. That setting has a separate mixed first-order
term and needs its own convergence estimate. No impossibility of the
faster rate is established here. The conditional bridge remains valid
when GSC3 is verified by any sufficient local consistency bound.

Fixing ell>0 first ensures bounded control rates on the stopped compact
annulus. On pre-stop states G is locally smooth, and exit-triggering
values are retained. Its growth beta<sigma makes large velocity
overshoots integrable under the marginal stable tails. The regularized
stopped jump formula therefore yields GSC6 with its NONNEGATIVE terminal
cost and its full negative drift. This use is exactly what the stated
SWI implementation and overshoot assumptions provide.

## Expected time, overshoots, and physical exit payment

Because beta-sigma<0 and rho<R before stopping,
rho^(beta-sigma)>=R^(beta-sigma). Thus GSC6 bounds E tau by
2 R^(sigma-beta)G_initial/c_*. The direction of this inequality is
correct. The comparison G>=c_G rho^beta at the ACTUAL terminal state
also bounds the upper-separation failure probability by
G_initial/(c_G R^beta), including overshoots.

A smooth bounded marginal cutoff can be chosen zero on the inner
starting box and at least one outside the larger physical box. Its
derivatives are uniformly bounded on the fixed transition regions.
Small increments are paid by a Hessian bound, large increments by its
boundedness, and transport by the bounded pre-stop velocity. Hence
its generator is uniformly bounded at active sources. Applying the
coordinate martingale at the common stop gives exactly the physical
exit bound 2C_Q E tau. Nonnegative unused terminal cutoff values at
other stops do not invalidate that upper bound.

Spatial exit occurs continuously at a boundary strictly inside the
original spatial strip; velocity jumps retain their full original
receivers. Time-budget failure has probability at most E tau/T.
Together these give the stated O(G_initial) failure probability with
constants independent of ell and the microscopic cutoff. Classifying
simultaneous lower hits as failures whenever another failure occurs
correctly avoids hiding an exit in the success event.

## Classical comparison and the order of limits

SWI's marginal occupation absolute continuity and exact exterior
correction are the required interface for the ORIGINAL essential
norms. The proof does not replace the exterior solution by a cutoff
without paying its receiving correction. Interior continuity gives
the pointwise bound by the essential M there; clipped exterior
representatives are handled by the cited SCI correction. The common
stop comparison therefore has source error at most
(H+e_f(eta))E tau for each coordinate.

On successful lower-hit events both endpoints are in a compact
classical region at the SAME time and have kinetic separation at most
ell. Their original-solution modulus tends to zero. Failure costs at
most 2M. Combining these facts with the preceding bounds proves GSC13.
For fixed ell, eta can tend to zero through admissible finite processes;
only inequalities are passed to the limit. Then ell tends to zero.
The individual modulus and Hessian constants disappear, so neither is
an extra parameter in the final estimate. No limiting joint process,
infinite shrinking-scale chain, or fixed-eta contraction at all smaller
separations is assumed.

## Time modulus and the repair made during this audit

The initial version applied the equal-time estimate to an earlier
endpoint that could lie outside its initially stated target box. The
author corrected this by first proving equal-time regularity on
(3/8,1) x B_(2/3) x B_(2/3), using ambient radii 3/4 and a fixed
backward horizon below 1/8. For time comparison from the final target,
the one-coordinate path is stopped in B_(5/8) x B_(5/8) and h<=1/8.
Thus its nonexit endpoint and the fixed reference point lie in the
region where the earlier-time estimate applies. These are structural
fixed margins; no new hypothesis is introduced.

The physical exit probability is O(h). On the nonexit branch position
displacement is O(h). The original stable maximal bound yields
E min(1,|Delta V|^beta)<=C h^(beta/sigma) for beta<sigma. Combining
the equal-time estimate with the stopped one-coordinate formula gives
the slower power h^(beta/(1+sigma)); source and exit terms are smaller
on h<=1. Larger h is handled by boundedness. Finally the spatial and
temporal increments imply the Euclidean exponent beta/(1+sigma),
which lies in (0,1), with the correct essential norms.

The exact remaining premise is a global all-angle negative cost margin
with the stated actual implementation, uniform constants, and target
dimensional scope. This audit supplies none of that missing premise.
