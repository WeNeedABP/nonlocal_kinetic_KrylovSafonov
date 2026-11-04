# Independent audit of the fixed-profile all-point Hunt selection

Date: 4 November 2026. Auditor: /root.
Source: comm_fixed_profile_hunt_selection.md,
Git blob 14bef5e94e3b23037833b936e145fc4dfdbb01c8.
Disposition: NO_GAP_FOUND in the stated phase-family theorem.
This is a written mathematical reconstruction, not formal verification.

## Nonemptiness, varying births and compactness

The full MRP construction was reread. Its all-birth realization through
MRP2--5 uses only the initial moment bound and the fixed continuous
profile with sub-beta growth. Near-binary initial values enter later,
when proving the small energy and fidelity conclusions. Thus those
values are not an omitted premise of FHS's all-point existence claim.

The absorption convention is necessary and correct: at physical T
the phase freezes at its actual terminal point, so U(T,Z_T) freezes
with it. A single cemetery value would generally change the martingale.
The elapsed clock, relaxed controls and phase state form Polish
canonical spaces. Stable upper bounds give compact containment and
Aldous estimates uniformly on compact birth sets. The finite measure
m makes the weak-star action set compact metrizable.

For births (s_n,z_n) tending to (s,z), the deterministic time coordinates
converge uniformly and the active-time indicators converge off one
Lebesgue-null endpoint. The generator of a compact smooth phase test
is bounded and jointly continuous in phase and weak-star action.
Skorokhod convergence at almost every time, together with the control
time marginal dr, therefore passes the controlled martingale identities.
The stable increment estimates exclude a jump at the moving limiting
absorption time. The limit is frozen afterward. This verifies the
jointly closed birth graph, not only closedness at one fixed birth.

The exact U constraint passes separately: continuity supplies convergence
at deterministic times, and 4a<beta supplies fourth-moment bounds and
the needed square uniform integrability. No derivative of U is used.
The compact-section Borel selection and measurable maximum operations
are consequently legitimate. Repeated maximization gives Borel graphs
with nonempty compact sections; their nested countable intersection
has the same properties.

## Stopping-time optimality and uniqueness of the phase projection

Right-continuous augmentation preserves both families of martingales
by reverse conditional convergence and their L1 right continuity.
This explicitly includes the time-zero germ. Conditional optional
sampling then gives admissible continuations at any stopping time;
the actual jump at the stopping time belongs to the retained prefix.
Pasting a continuation preserves U because its initial value is the
same deterministic U at the birth phase.

The discounted objective has the correct elapsed-time convention.
After a stop rho its future contribution is multiplied by
exp(-q rho). If a conditional continuation is not the next maximizer,
replacing it on a positive-probability past event strictly raises that
objective and preserves all earlier ones by induction. This proves
conditioning and pasting stability at every finite stage and then
at the countable intersection. It does not require Feller continuity.

All rational Laplace parameters and a countable dense C0 state core
determine one-time expectations. Equality of Laplace transforms gives
equality almost everywhere in elapsed time; right continuity then
gives equality at every elapsed time. Conditioning at successive times
determines all finite-dimensional phase laws, and rational-time
cylinders determine cadlag phase paths. Hence the entire PHASE law
is unique within the final fiber, although the control law need not be.
Projection of a Borel selector gives one Borel family, and the same
conditional argument gives its strong Markov property for actual
stopping times. Mixtures and retained initial labels use this same
family; their budgets must be recomputed on it, as stated.

## Quasi-left continuity and the precise right-process scope

For marks bounded away from zero, the predictable jump compensator
has a finite rate and a dr density. Its mass on a predictable stopping
graph is zero. Letting the mark threshold decrease through a countable
sequence excludes every nonzero velocity jump at such a time. Spatial
position and the saturated physical clock are continuous. Cadlag paths
therefore give quasi-left continuity along announcing sequences.
The terminal absorption convention introduces no jump. These properties,
normality, and the Borel strong Markov family give the asserted Hunt
and right-process conclusion on the locally compact Polish phase space.

Root directly opened and checked the cited primary source pages:

- Cardona--Kapitanski, arXiv:1707.04778v2, Theorem 2 and Section 3.6,
  Theorems 14--15, for measurable maximization and stopping-time selection.
- Costantini--Kurtz, arXiv:1901.10770v3, Lemma 2.8 and Section 4.1,
  especially Lemma 4.6, for the controlled cadlag compactness and pasting
  framework. FHS reconstructs its own hypotheses instead of applying a
  theorem for another path class without checking it.
- Albeverio--Ma, https://www.numdam.org/item/SPS_1991__25__374_0.pdf,
  printed p.375, Definition 1.1 and its remarks, for the stated
  right-process terminology and Hunt inclusion.

The audit does not additionally assert one universal Borel feedback
multiplier valid under every possible initial occupation. FHS selects
one Borel PHASE law family with admissible actual controls; EPM's
separate occupation argument supplies feedback versions for its
selected mixtures. No stronger universal-control conclusion is needed
for the theorem actually stated here.

Finally the family is constructed for one FIXED continuous profile.
No uniform modulus of its transition laws, positive overlap, prelimit
whole-velocity-graph identity, or preservation of this selection under
alpha tending to zero has been proved. Those remaining interfaces are
explicitly kept open in FHS6, so this valid realization result does not
resolve the unrestricted target.
