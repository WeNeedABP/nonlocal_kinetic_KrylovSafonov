# Reconstruction of the receiving adjoint and autonomous exit bound

Date: 2026-10-26. Reviewer: `/root/entropy_flux`.

CANDIDATE_VERSION:

- `dynamic_receiving_adjoint_tube_20261026b.md` (DRA), hash
  `88296a5a7feb82b2d4088ddafba440b3f40e3957`.
- `autonomous_receiver_boundary_domination_20261026b.md` (ARB), hash
  `eba31f8bfd8729f29ad3a130cbad2ff8a916966a`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate agent reconstruction of both
complete written sources. The reviewer suggested ARB's initial-offset
geometry before its author wrote the proof, so this is a coauthor-aware
reconstruction, not a fresh-context independent test. No formal or expert
certification is claimed.
VERDICT: NO_GAP_FOUND in the explicitly stated auxiliary scopes.

## DRA reconstruction

In backward physical time, `F_r=u F_x-LF-h`. Taking a receiver density
satisfying `rho_r=u rho_x+L* rho+q` gives
`(rho F)_r=u(rho F)_x+(L* rho)F-rho LF+qF-rho h`.
Velocity duality removes exactly the two full receiving collision terms.
The moving endpoints a'=-V0, b'=-V1 give the boundary expression in
DRA1.2. Its signs agree with the actual receiver dynamics Y'=-U:
right outflow has speed `(V1-u)+`, and left outflow `(u-V0)+`.
No original-source kernel is exchanged with the receiving kernel.

For a genuine receiver with its original generator in the joint
filtration, F along that process has drift -h. The stopped value identity
therefore has the exact sign in DRA2.1 and must retain all exit channels.
Applying the jump chain formula to eta(F) gives the positive convex
Bregman remainder in DRA3.1. This new receiving-path energy is not the
original source energy. DRA4's positive-measure domination implication
is correct and needs the full physical clock/source record, as stated.

For DRA5, `L0 cos(nu)=-c_sigma n^sigma cos(nu)` and
`cos(nu)^2=(1+cos(2nu))/2` give

`L_n^2 cos(nu)=c_sigma^2 n^(2sigma) a_n(u)
 [cos(nu)+gamma 2^(sigma-1) cos(2nu)]`.

The candidate's bounded second-generator estimate follows. Twice Dynkin
has remainder bounded by `C0 t^2 n^(2sigma)/2`. At
`t=b n^(-sigma)` its first term is at most
`-b c_sigma gamma/4` for large n, and the chosen b makes the remainder
at most `b c_sigma gamma/8`. Testing total variation against cos(nu)
proves the displayed nonvanishing lower bound. All constants depend
only on the fixed parameters, not n. The bounded time change establishes
the actual velocity process and makes the Dynkin calculation legitimate.

To check killing, choose a smooth bounded function vanishing near the
fixed support of H and at least one on |u|>=1/2. Its stable generator
is bounded independently of n, as is a_n. Stopped Dynkin bounds the exit
probability by C t. Removing paths changes a bounded-test expectation
by at most C t_n, preserving a positive asymptotic variation lower bound.
Thus this is a dynamic small-time obstruction, not merely an unbounded
derivative. It disproves uniform near-identity freezing, not uniform
boundedness of evolved densities or the target estimate.

## ARB reconstruction

For autonomous `L=a(u)L0`, the speed measure `m=du/a(u)` is the correct
reference. The time-changed resolvent is `G_beta(f/a)`, where G_beta is
the symmetric stable resolvent with bounded real killing beta/a.
Its symmetry in Lebesgue measure yields resolvent symmetry in m, then
semigroup symmetry. Positivity and conservativity give
`p_r=a^(-1)P_r(a H) <= (a_+/a_-)||H||infinity`.
The measure m is sigma-finite; no finite stationary probability on the
whole line is claimed. Borel a and bounded positive bounds suffice.

Conditionally on receiver velocity and source boundary paths, all initial
offsets share the same displacement integral. The alive offsets are
therefore the intersection of the initial interval with the running
upper/lower constraints in ARB3.1. Running extrema of absolutely
continuous functions are absolutely continuous, and their respective
removal rates are bounded by `(U-V0)+` and `(V1-U)+`. Intersection and
clipping cannot increase these rates. The final single surviving offset
has zero Lebesgue mass. Hence there are no time atoms in the spatial exit
sublaws, including at jumps of a boundary velocity or of U.

Integrating the pathwise offset bound against the velocity law uses the
ENTIRE boundary record's independence from U. This is essential; an
unconditional velocity density alone would not prove the same inequality
on the retained source record. Independence and the density bound give
ARB1.1 with its exact C_H/l factor. Restriction to receiving velocity
survival only reduces this nonnegative spatial exit measure.

The added filtration clarification is material: conditioning on future
source boundaries establishes this geometric comparison but does not
establish optional source martingale identities in the enlarged
filtration. Any source marked-measure deficit must already be proved for
the original source law. Combining with receiver Dynkin also requires
genuine stopping times. The final version explicitly retains both points.

## Scope checked and not checked

ARB proves a quantitative boundary exit-law comparison for the specified
autonomous receiver, independent boundaries, and uniform initial spatial
offset. It does not supply a near-extremal initial receiver color, a
specified exit-channel lower bound, or the corresponding result for a
general position-dependent kernel. DRA's full rough-adjoint existence is
conditional where stated. Neither auxiliary note resolves the exact
Holder target or constructs an admissible counterexample to it.

ISSUES: no material gap found after the filtration/stopping clarification.
NEXT OBLIGATION: retain a small initial receiver gap and establish an
appropriate full-record exit domination without ARB's proper-subclass
restriction; alternatively use an explicit common reference measure to
extend the boundary theorem with its additional premise visible.
