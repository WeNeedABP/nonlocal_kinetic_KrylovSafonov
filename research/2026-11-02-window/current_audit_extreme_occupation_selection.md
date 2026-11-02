# Independent audit of extreme occupation selection and born-path uniqueness

Date: 2026-11-02. Auditor: /root/signed_current.
Source: `rank_extreme_occupation_sourced_uniqueness.md`, frozen
`fe96093eb5ff81840b0ddfdd509d852e04a2dad4`.
Verdict: NO_GAP_FOUND in EOS1--9 in the stated scalar bounded-jump
auxiliary scope. In combination with the separately audited ECI
clock theorem, this removes the extra right-process premise for the
regular anchored-clock conclusion on a REPLACEMENT whole-graph law.
It does not settle the exact research target.

## AES1. Compactness belongs to the global class

The row action set and joint continuity/boundedness of A^k f were
checked in the independent ABR audit. Since the jump cutoff is fixed,
the jump term of a compactly supported phase test vanishes outside
a fixed enlarged phase compact set. The v f_x term is likewise
bounded. Thus the core-coordinate curves are uniformly Lipschitz.

The concave cutoffs chi_R(W), W=1+sqrt(1+x^2)+v^6, lie in
C_c^infinity+constants. The row-wise Lyapunov inequality can therefore
be integrated in every forward-equation point before a path law has
been chosen. Gronwall and Fatou give the claimed common moment bound.
Uniform phase tightness, compactness of the action space, and diagonal
Arzela--Ascoli then give uniform weak compactness of mu and weak
compactness of xi. The time marginal of every xi is Lebesgue measure;
it has no endpoint atoms. This makes the time-restricted generator
integrals pass to the limit, and proves closedness of the class.

The countable real-coordinate embedding is locally convex and affine,
and its topology on this compact set agrees with the displayed weak
topology. No cost-zero subclass is asserted to be compact. The absence
of an artificial saturated moment constraint is important for the
positive perturbations later in the proof.

## AES2. The exact Choquet theorem and Borel support transfer

I independently opened the complete primary Bishop--de Leeuw paper:

https://www.numdam.org/item/AIF_1959__9__305_0.pdf

Theorem 4.2, printed pages 316--317, states the required result for a
compact metrizable convex subset of a locally convex space: its
extreme set is a G_delta, and each point has a probability barycenter
carried by that set. This is precisely EOS2's setting.

Equality of barycenters for the xi coordinate is equality of finite
Borel measures on time, phase and action. Integrating either of the
two nonnegative Borel costs then gives zero component cost almost
everywhere. This step does not require either cost to be continuous.
The row graph is Borel because the deterministic feedback is a Borel
map into the compact metrizable row space. Retaining the FULL action
measure dt mu delta_k makes the row-mismatch cost zero; preserving
only a barycentric coefficient would not have this consequence.

Every component keeps the same initial law because that initial law
is fixed throughout the global convex class. The chosen extreme
component may have a different subsequent marginal curve. The whole
graph and the feedback are retained dt-almost everywhere, which is
the scope needed for the actual martingale law and ordinary graph
arguments. Any later pressure objects must be recomputed for this
component, as EOS9 explicitly requires.

## AES3. Realization and dominated perturbations

For a general point of the class, disintegration of xi followed by
the primary Kurtz--Stockbridge superposition theorem gives its
barycentric deterministic feedback law. On the selected zero-row-cost
component, this is the SAME prescribed Borel row. ABR's Lyapunov
construction pays physical cadlag paths and nonexplosion; its jump-time
marking attaches a fresh genuine annular source. No old hidden source
history is claimed to survive selection.

For a homogeneous difference delta with zero initial data, domination
by C mu permits both mu+epsilon delta and mu-epsilon delta. Their
total mass stays one, their source-free equations hold under the SAME
feedback, and their action occupations have the same Dirac row.
They lie in the global class. Extremality therefore forces delta=0.

For sourced flows, all source atoms cancel in the difference, including
an atom at time zero. Core tests of that difference are absolutely
continuous in time. Domination by the uniformly tight mu upgrades
core continuity to weak continuity of the signed measures. This
checks the premise needed by the extremal perturbation without
assuming each individual sourced curve is continuous.

## AES4. Full born paths, not just one-time laws

The cylinder argument in EOS6 is valid. A bounded nonnegative test of
the birth metadata changes the two sources in the same way and keeps
domination. After the first deterministic observation time following
birth, weighting by its bounded observed phase test produces two
future martingale measures with the same initial submeasure. Their
homogeneous forward flows remain dominated by C mu. Iterating this
argument proves equality of every finite cylinder and every birth
test. Cadlag path Borel structure is determined by rational absolute
times, the terminal value, and the birth metadata. The cemetery
convention handles observations before birth.

At a randomized stopping time tau, the H-weighted actual future and
the comparison beta_H K have the same birth law. Both are actual
fixed-row martingale mixtures. The second is dominated by the
unweighted born-path measure because beta_H<=beta_1; the first is
dominated because 0<=H<=1. Thus both alive marginals are bounded by mu.
EOS6 applies and proves the full-future conditional independence
claimed in EOS7. There is no appeal to a pre-existing transition
family at off-support states.

The mixed stopping-rule argument includes the selection coin in the
past. Conditional independence then equates the two future kernels
on their overlapping birth-state measures. In the application, both
rules are built in the SAME actual history filtration with independent
initial levels/times/coin; this joint enlargement preserves the
martingale problem. The assertion should not be read as a theorem
about joining two arbitrary individually admissible enlargements.

## AES5. Combined scope with ECI

The global class, primary Choquet representation, preservation of two
Borel zero costs, actual realization, positive perturbations, born-path
cylinders and mixed sampling are all accounted for. The resulting
replacement law satisfies the dominated-flow uniqueness hypothesis
of `root_extremal_flow_clock_identification.md`.

The independently audited clock-energy proof then identifies the
regular anchored partner clock, and its bounded whole-partner-path
marks, without MAC's separate Borel-right premise. This is a genuine
scope extension of the regular anchored factorization. It does not
make the postbirth BASE source follow the ordinary graph transition,
identify an unanchored phase clock singular to occupation, pay the
singular-pressure component, or control the signed inverse-gap flux.

Supporting audits: `current_audit_borel_feedback_realization.md` and
`current_extreme_flow_clock_energy_audit.md`. No external Markov-
selection theorem beyond the precisely checked superposition and
Choquet theorems has been imported.
