# Independent audit of local dual-density patch exclusion

CANDIDATE_VERSION: `rank_local_density_exclusion.md`, Git blob
`b73a9df44e28a7ab6fe24439c0e070482d0aeb7b`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate complete reading, formula
reconstruction and primary-source measurability check by
`/root/source_geometry`, not the candidate author. The reviewer previously
reconstructed frozen RCD2--RCD4 (`90033a4b...`) in its own audit. This is
written mathematical scrutiny, not formal verification.

SCOPE_CHECKED_AND_NOT_CHECKED: RLD1--RLD5, including local CDF differentiation
with exterior singular measures, localization on a future staying event,
past-measurable path reconstruction, predictable known-path jump support,
and exclusion by stable infinite activity. The earlier LSP/full-support
construction is an explicit input, not re-audited here. No density patch
is constructed and no unrestricted Holder theorem is certified.

VERDICT: NO_GAP_FOUND within the stated actual-compensator, label,
full-support and local-density hypotheses.

## 1. The coincidence lemma uses the original law throughout

If the entire cadlag path W is F_t0-measurable, then
(omega,t) -> 1_(Delta W_t(omega)!=0) is measurable for the product
F_t0 tensor Borel((t0,t1)). Joint evaluation and left-limit evaluation
are Borel on cadlag path space; the latter can also be obtained by
evaluating at (t-1/n) joined with t0 and taking the limit.

Every product rectangle A times (s,t], with A in F_t0 and s>=t0,
belongs to the predictable sigma-field, since A belongs to F_s.
These rectangles generate the product sigma-field after t0. Thus D_W is
predictable even though W need not be continuous. Its time support is
countable on each sample path, hence has zero Lebesgue measure.

For any increment annulus away from zero, the actual intensity has a
finite deterministic upper bound. Predictable compensation therefore
gives zero expected actual jump count on this support. Exhausting jump
sizes, including the finite tail above one, proves that V never jumps at
a W jump time, outside one null event. On the event of path coincidence,
every jump of V in (t0,t1) would be a W jump, so V would have no jump at all.

For each epsilon, the survival indicator for jumps of sizes between
epsilon and one has the ordinary compensator balance. Its finite
intensity is bounded below by c_epsilon tending to infinity. Consequently
the no-such-jump probability on (t0,t1) is at most
exp[-c_epsilon(t1-t0)]. Passing epsilon to zero proves zero probability
of no velocity jump. This argument never conditions on the coincidence
event or on any future staying event.

The full compensator premise matters: an extra singular-time jump
component or a finite-activity model would require a different statement.
Here the stated actual density bounds give both diffuse time and infinite
small-jump activity, exactly as used.

## 2. The CDF variation estimate genuinely localizes

Fix compact J and K strictly inside the hypothesized open density patch.
The reference path weight W_B bounds reference velocities over J and is
constant as a random variable while time varies. It may be nonadapted,
but only the ordinary pathwise continuity equation is used under that
weight. The current bound |j_B|<=B r_B follows locally by domination.

The FULL reference CDF must indeed be retained: using only the CDF of a
spatially restricted measure would introduce boundary fluxes. RLD keeps
the full CDF and mollifies it. For observed x in K, its derivatives use
only reference measures within the compact kernel radius of x. For small
r this lies inside the density patch, so no density or current bound is
needed outside it. At almost every time, local absolute continuity also
gives continuity of the full CDF at every observed x in K; atoms outside
the patch cause no difficulty.

The future event E is used only as a bounded multiplier of a pathwise
variation inequality. The E-weighted observed occupation is dominated
by the original tag-0 occupation. Segregation supplies rho_0 r_B=0 and
rho_0 j_B=0 locally, allowing the same mollification-error subtraction
as in RCD. Local Holder duality pays finite exponents, bounded convergence
against rho_0 pays the p=infinity endpoint, and the p=1 endpoint uses
bounded rho_0 and strong L1 convergence. All convolutions require only
a slightly enlarged compact subset of the patch.

The bounded CDF limit and the double-time variation inequality give a
constant opposite-tag rank on E after velocity localization is exhausted.
The monotone limit in B removes the reference velocity truncation. None
of these operations invokes a martingale under E-weighting.

## 3. The path is reconstructed without revealing E

For almost every deterministic time in J, the opposite-tag CDF is
continuous and strictly increasing on U, by local absolute continuity
and full support. Its restricted inverse is Borel, with a deterministic
default outside its range. Choose t0,t1 and a countable dense set G of
such good times also satisfying the rank identity on E. The sequence
Q_(1,U)(q,H_1(t0,X_t0)), q in G, is F_t0-measurable on the WHOLE
probability space. Its agreement with the actual X samples is only
asserted on E; this distinction is preserved correctly.

The map

    (x0,w) -> (x0+integral_(t0,q) w_s ds)_(q in G)

is Borel on R times the Borel subset of cadlag paths continuous at t1.
Riemann sums establish each integral coordinate's measurability. Its
image uniquely determines the continuous indefinite integral, because
G is dense. Right derivatives recover w before t1; terminal continuity
recovers w(t1). The map is therefore injective. Without the terminal
restriction, an arbitrary final jump would not be recoverable, so that
restriction is substantive and correctly included.

Lusin--Souslin supplies a Borel image and Borel inverse. Applying that
inverse to the already F_t0-measurable sample vector, and assigning the
zero reference path off the image, gives an F_t0-measurable cadlag W
without checking whether E occurred. The actual V has no jump at fixed
t1, by its diffuse compensator, so on E the actual path is in the map's
domain and is recovered exactly. Thus E is contained, up to a null set,
in the coincidence event excluded in Section 1.

## 4. There is a positive staying event to contradict

Full support at one good deterministic time a0 gives positive tag-0
probability to a compact interval K0 strictly inside K. Continuity of X
then keeps each such path in K for some path-dependent positive right
duration. The union over a countable sequence of deterministic shrinking
durations covers this positive-probability event. At least one duration
therefore yields positive probability of staying throughout a fixed J
inside the patch. This contradicts the zero staying probability just
proved. No uniform confinement estimate or conditioning on the future
is necessary for this existence step.

## 5. Primary-source check and exact remaining premise

The reviewer independently opened Jesse Peterson's authored Vanderbilt
notes, *Notes on operator algebras*, April 27, 2020:
https://math.vanderbilt.edu/peters10/teaching/spring2020/OperatorAlgebras.pdf

Theorem 3.9.11, printed page 61 (PDF zero-based page 60), states the
injective-Borel-map result used above, including Borel inverse on the
image. The theorem and its proof, and Corollary 3.9.4 on Borel subspaces,
were inspected. The domain here is a Borel subset of the usual Polish
cadlag space times R; the target is the countable product R^G. These
are exactly standard Borel spaces, so the application fits the source.

The resulting obstruction is local: even one open rectangle with dual
tagged spatial mass densities, including a whole-density L2 patch, is
incompatible with the all-time label and the stated actual stable source.
It does not show that any such rectangle exists. Singular behavior or
failure of the dual bounds on every open rectangle remains the precise
unpaid alternative. No correction to the frozen source was required.
