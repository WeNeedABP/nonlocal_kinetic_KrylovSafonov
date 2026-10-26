# Independent audit: pressure-weighted reset clocks

Date: 2026-10-25. Reviewer: `/root/phase_selection/audit_pas`.

## Frozen sources, provenance, and verdict

The complete initial PWR source was reviewed at Git blob
`1f95ad63d435c6efe7d5e7af105f40d0025917dc`. The compatible-reference marking
clarification produced `fffbb372ff4033ca5fb47d61ea9e2ecee67e1533`; the
reset-admitting stopping repair produced
`ecf5d9b7f5274ff51dbee378f782b99e774da376`. The final notation repair and
complete changed-line recheck concern exactly
`pressure_weighted_reset_clock_20261025c.md`, Git blob
`0d9de783ffffba648f4c92959cb9e0d07f6fe9b5`.

Dependencies read and checked for the interfaces used here:

- `capped_reset_linear_energy_20261025c.md`, blob
  `904587d099a0406943af82a1ac6e2aa88ba6ee34`;
- `finite_reset_extremal_control_20261025b.md`, blob
  `5e7d758ef83ce3e1565f6b862e2028f02dd31c29`;
- the compatible marked-reference construction in RCE3 of
  `renewal_clock_entropy_20261025c.md`, blob
  `1319c5bd1ee465e2915e8779ee32d3fdd49ef451`.

All blob identifiers were computed from the local bytes with
`git hash-object --no-filters`. This review reconstructed the signed-measure
argument, pressure-clock formula, crossing domination, cap deletion, and
finite-bin deficit estimate independently; it did not inherit an author's
confidence verdict. No candidate source or shared checkpoint was edited by
the reviewer.

**Verdict: NO_GAP_FOUND in the final frozen, explicitly scoped auxiliary
result.** The initial arbitrary-stop observation interface required the
material repair recorded below. The result concerns specified actual
one-dimensional comparison laws with stopped Dynkin and independent
proposal constructions. It proves neither existence for every raw measurable
martingale problem nor joint clock-phase overlap, and it does not close the
original kinetic regularity target.

## PWR1: the signed BV density argument

Evenness permits the symmetric second-difference representation for the
bounded clipped affine test. On increments of magnitude below R, the second
difference is bounded by C|w|²/R; above R it is bounded by CR. Integrating
against the stable upper bound gives
C Lambda R^(1-sigma)[1/(2-sigma)+1/sigma]. This verifies the full-tail
generator bound for every sigma in (0,2). There is no receiving-velocity
moment hidden in this calculation.

For a smooth clock test, stopped Dynkin gives the distributional spatial
derivative of M_psi as the negative of the bounded endpoint measure minus
the displayed clock and generator measures. Their total variation is at
most

    C R ||psi||_infinity + C R ||psi'||_L1
       + C(qR+C_R)||psi||_L1.

The terminal velocity may overshoot R: only ell_R(V_tau), which remains
bounded, is used there. The occupation measure itself has total variation
at most R²||psi||_L1, including for signed psi.

If a finite signed measure M has a finite measure derivative DM, then
M convolved with a smooth compact approximate identity is smooth, belongs
to L1, and vanishes at both spatial infinities. Its supremum is at most
one half the total variation of its derivative. The uniform supremum
bound and weak measure convergence therefore give an L-infinity density
for M; lower semicontinuity supplies its BV bound. This reconstructs the
otherwise delicate measure-to-density step without presupposing absolute
continuity.

Smooth approximation of a BV clock test can keep its supremum and total
variation bounded and converge almost everywhere in time. In fact the
occupation measures converge in total variation, with difference bounded
by R²||psi_n-psi||_L1. The bounds then pass to the limit. Endpoint values
of psi are immaterial for this dt-defined occupation measure, so an atom
of Dpsi at a possible stopping time creates no missing convention.

## PWR2: reset formula and the repaired stopping interface

Before the first reset, conditional Cox survival is
xi_t=exp(-integral_0^t h). The rate q a(t)V_t²/R² and independent receiving
mark H give the stated joint submeasure exactly. Integrating the receiving
mark and then testing the clock yields (q/R²)m_(a phi). The BV product
inequality supplies the claimed bounded linear map on real BV clock tests.
The bound j/K follows from |v|<R and |u|<r, hence |u-v|<R+r. It is a
finite addition and need not be increment-even.

There was a genuine scope issue before the stopping repair. PWR1 allows
arbitrary stops with bounded pre-stop velocity. Such a stop could be first
entry into the reset receiving region: a proposed reset can then have
tau=S, making every event S<tau fail, while the pre-reset Cox expression is
positive. More generally, receiving-mark-dependent killing would change
H into a filtered receiving measure. Thus PWR1's arbitrary-stop hypothesis
alone is insufficient for PWR2.3.

The final source explicitly requires PWR2 onward to admit every H-mark
at an active reset. Its concrete time/spatial/velocity-domain exit convention
does so, because X does not jump at the reset and H lies strictly within
the velocity domain. General pre-reset disabling rules have the same
property. The arbitrary-stop statement remains valid for PWR1. This repair
is sufficient and is not a silent change in the claimed generality.

## PWR3: actual crossing and arbitrary-set lower domination

On the stated event, X is absolutely continuous and strictly increasing
on the leg, with derivative V at almost every time and V>=c_*. The
one-dimensional substitution formula therefore gives

    integral V_t² 1_E(X_t)dt >= c_* |E|

for every Borel E contained in I, including sets without interior. Since
xi>=exp(-qT), integrating this pathwise inequality over the event of
probability p_* gives exactly q exp(-qT)a_*c_*p_*/R².

The retained-noise skeleton is legitimate within the explicit proposal
interface. Prescribe finitely many large proposals in bounded time and mark
windows, restrict their thinning uniforms to a region accepted by the lower
ellipticity bound, and forbid the other proposals above r_0. This has positive
structural probability. Condition on the complete large-proposal
configuration, rather than on an acceptance event depending on small noise.
The remaining small proposal drivers are independent; their accepted
compensated increments remain a martingale, with conditional quadratic
variation at most C Lambda T r_0^(2-sigma). Doob's inequality then keeps
both velocity and its time integral within the prescribed margins with
conditional probability at least one half after r_0 is chosen small.
Increment-evenness is what removes the truncated drift. All small original
jumps remain present.

This proves the stated positive crossing in a sufficiently large fixed
comparison geometry for compact starts. It is not a claim that every
arbitrary source cylinder already contains such a skeleton. PWR3 explicitly
retains the localization and kinetic rescaling obligation for a target
application.

## PWR4: marking, capping, and the common phase submeasure

The marked reference construction matters. A separate reset clock that
jumps only under the modified law would not define an absolutely continuous
change of the corresponding augmented reference path law. Instead the
reference jump intensity is K dw dU, the multiplier is 1+j/K independent
of the current U, and the tag test is U<=j/(K+j). Under the modified law
the tagged and residual intensities are respectively j and K. Under the
reference law the tag intensity is Kj/(K+j). The first tag is therefore
an adapted finite-rate stopping observation under both laws, and the
likelihood and CLR moment arguments apply with the one-reset flag.

In the equivalent independent-driver realization under the modified law,
the path before the first added reset is exactly an original K path. Its
active likelihood cap is a functional of this original pre-reset path.
Using the same original trajectory and hazard clock couples the capped
and uncapped observations so that capping only deletes observations.
An original jump that first crosses the cap disables later additions;
a reset that first crosses the cap is itself retained. Consequently
mu^C<=mu and the receiving H remains independent and unfiltered.

The extra original-path cap time is a permitted pre-reset stopping rule
in PWR1, so the upper density bounds persist. CLR's p=2 likelihood bound
with J=q gives removed probability at most exp(AqT)/C. The maximal capped
likelihood is (1+A)C, yielding precisely the cited linear gap and original
energy transfer. No second moment of the energy is required.

For each of the two labels, the set where zeta_i^C<c_0/2 inside I has
measure at most 2 epsilon_C/c_0, because the uncapped density is at least
c_0 there. Taking the union yields 4 epsilon_C/c_0. At the stated cap
size the common set has measure at least |I|/2, and the displayed common
phase submeasure has total mass at least c_0|I|/4. The final source
correctly records this as total phase mass, not as mass on an earlier
arbitrary spatial set E.

## PWR5--6: finite bins and the exact limitation

Positive t_a and a positive lower bin length permit uniform preparation,
pause, and positive-speed crossing windows for compact starts. A separate
event is used for each bin; simultaneous crossings by one trajectory are
not needed. The skeleton geometry, finite-proposal probabilities, and
small-noise margins can all be fixed uniformly over the finite collection.
The survival factor exp(-qT) already accounts for the absence of earlier
resets.

Write d_(i,k)=zeta_(i,k)-zeta_(i,k)^C>=0. Disjointness of the clock bins
gives sum_k integral d_(i,k)<=epsilon_C for each label. On each bad set
for label i and bin k, d_(i,k)>=c_bin/2 almost everywhere. Summing these
deficits before taking the union gives |I\F|<=4 epsilon_C/c_bin, without
an extra N. Dependence of c_bin on the minimum bin length is essential and
is explicitly retained.

Matching phase submeasures in finitely many bins does not match exact
clock times. A bounded map BV_t to BV_x is also compatible with a graph
measure such as dt delta_(x=t), so the entire clock-test family alone does
not imply joint absolute continuity. The missing conditional clock entropy
or affinity in PWR6 is a real additional premise. This audit validates the
phase and finite-bin auxiliary conclusions only; it supplies no inference
that the exact-clock synchronization or full target has been proved.
