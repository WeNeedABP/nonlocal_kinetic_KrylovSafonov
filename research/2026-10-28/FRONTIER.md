# The current frontier and the new compactness manuscript

**Status, 28 October 2026.** The unrestricted all-order Euclidean interior
Hölder estimate remains unresolved. The material collected here adds proofs,
scoped obstructions, and quantitative interfaces to the existing program.
It neither withdraws the established near-local and restricted-kernel
theorems nor supplies the missing all-order spatial rigidity step.

This reconciliation uses repository state
`8a13ae54de19358f105aa1e4070f6c9af8f3ab6e`. The compactness manuscript's
original source baseline was
`055480d0f65a62d408e1dc4648bffb9277e7092a`. The six intervening commits
contain further results that must be read together with the manuscript,
especially the Hilbert-factor closure and the exact spatial-label/reset
route. Historical manuscripts in this collection retain their original
proof scope; this note states the combined frontier.

## 1. Established results retained from the current repository

The target is the statement in [the original problem](../../launch_message.txt):
bounded classical solutions, arbitrary measurable increment-even
stable-comparable kernels, full receiving-velocity tails, and an ordinary
Euclidean interior Hölder estimate with constants depending only on
$d,s,\lambda,\Lambda$. Increment evenness is not source–receiver symmetry.

| Result | Current conclusion and limitation | Sources |
|---|---|---|
| Near-local regularity | For every fixed $d,\lambda,\Lambda$, the exact target holds for $s>\bar s(d,\lambda,\Lambda)<1$. The threshold is existential and contrast dependent. | [Exact corollary](../../near_local_exact_target_corollary_20261026b.md); [fresh chain audit](../../near_local_chain_fresh_audit_20261027a.md) |
| Hilbert-factor kernels | The all-order estimate holds with an additional bounded Hilbert factor norm $R_H$, including arbitrary time dependence in the stated representation. The original hypotheses do not bound $R_H$ structurally. | [Hölder corollary](../../hilbert_factorization_holder_corollary_20261027a.md); [time-dependent entropy](../../time_dependent_hilbert_factor_entropy_20261027a.md); [closure audit](../../hilbert_factor_holder_closure_independent_audit_20261027a.md) |
| Two-sided approximation | A bounded continuous fixed-order viscosity Pucci sandwich has classical approximants retaining exact ellipticity, exact source bound, and full receiving tails in the stated topology. | [TVA](../../two_sided_classical_viscosity_approximation_20261027a.md); [receiving compacts](../../two_sided_approximation_receiving_compacts_20261027a.md) |
| Parameter openness | Classical Hölder regularity and the stated positive-growth continuous-viscosity Liouville property are equivalent; good parameters form an open set. Closedness is not proved. | [Equivalence and openness](../../good_parameter_openness_liouville_equivalence_20261027a.md) |
| Quantified continuation | A structural continuation radius is available after spending exponent and constant budgets. Its iteration can still degenerate at a positive lower order. | [Order-continuation radius](../../quantitative_order_continuation_radius_20261027a.md); [endpoint criterion](../../parameter_continuity_and_endpoint_criterion_20261027a.md) |

In particular, the former classical-to-viscosity approximation gap must not
be reintroduced as a current obstruction. One-sided Jensen smoothing alone
does not close that gap, but TVA supplies a separate two-sided construction.
Likewise, the completed Hilbert-factor theorem is stronger than a merely
conditional entropy-to-Hölder statement for that additional kernel class.

## 2. The exact label and genuine-reset route already available

The [limiting spatial-label reduction](../../limiting_spatial_label_partition_20261027a.md)
retains one actual conservative predictable kinetic law and one immutable
binary tag $I$, with

$$

I=\chi(t,X_t)\qquad dt\otimes P\text{-almost everywhere}

$$

for a fixed Borel function $\chi$. The two tagged projected occupations
are mutually singular. Their common forward coefficient does not assert
Markov uniqueness or a common Markov semigroup. The corresponding
[independent reconstruction](../../limiting_spatial_label_independent_audit_20261027a.md)
and [parent reconstruction](../../late_reduction_parent_reconstruction_20261027a.md)
remain part of the evidence chain.

For every fixed finite $q>0$,
[finite Gaussian reset equivalence](../../finite_gaussian_reset_equivalence_20261027a.md)
adds genuine receiving-velocity resets by an equivalent change of law and
preserves this same exact tag and the joint initial law. The original
predictable stable component remains present. The auxiliary total reset
generator is not asserted to be increment-even, and a fresh receiving
product law is not asserted to remain a product after evolution.

The [free-reset Duhamel estimate](../../fast_reset_free_semigroup_duhamel_20261027a.md)
keeps the original actual dynamics and uses the free process only in
backward tests. Its tagged Gaussian-observed comparison has error

$$

C_T\bigl[q^{-\sigma}+q^{-1-\sigma}r^{-\sigma}\bigr],
\qquad \sigma=2s.

$$

Consequently the comparison error vanishes if
$q^{1+1/\sigma}r_q\to\infty$. Under the recorded reference-overlap
hypotheses, the [critical-prefactor corollary](../../critical_prefactor_reset_overlap_20261027a.md)
also gives a positive observed tag-risk floor at

$$

r_q=Lq^{-1-1/\sigma}

$$

for one sufficiently large fixed $L$. At this endpoint the comparison
error is bounded by $CL^{-\sigma}+o(1)$, not claimed to vanish.

The remaining [trace criterion](../../fast_reset_trace_resolution_criterion_20261027a.md)
is therefore a prediction problem for the same limiting failure law after
its genuine reset tilts. It would suffice to find one permitted sequence
$q_n\to\infty$ and Borel predictors $g_n$ with

$$

\mathbb E_{Q_{q_n}}
\left|I-g_n(U,X_U+r_{q_n}G)\right|^2\longrightarrow0,

$$

at either the supercritical scales above or the specified large-prefactor
endpoint. Here physical time $U$ is observed, and $G$ is independent
standard Gaussian noise. The premise is open. Exact zero-noise labels for
each fixed $q$ do not interchange the limits $r\downarrow0$ and
$q\to\infty$.

## 3. What the new full-energy and renewal results add

See the [compactness manuscript](manuscripts/all_order_kinetic_compactness.pdf),
especially Sections 11–14, and its
[LaTeX source](manuscripts/all_order_kinetic_compactness.tex).

### 3.1 Full energy before taking the limit

For a bounded classical profile $0\le U\le1$,
$TU=L_kU+H$, $|H|\le\varepsilon$, choose a color defect
$G=U$ or $1-U$, and put $\delta=\mathbb E G(Z_0)$.
The stopped Bernoulli-variance identity gives

$$

\mathbb E\int_0^\tau\Gamma_kU(Z_t)\,dt
\le\delta+\varepsilon T_*.

$$

This is the full original jump energy, including arbitrarily small jumps,
with actual velocity overshoots retained. Removing a fixed finite even
channel of rate $q$ preserves the full original energy under discounted
residual occupation:

$$

\mathbb E_{\rm res}\int_0^{\tau^{\rm res}}
e^{-qt}\Gamma_kU(Z_t)\,dt\le\delta+\varepsilon T_*.

$$

These estimates preserve information from the original classical
sequence. They complement the full-original energy already used in the
[directed future-copy balance](../../standard_unrevealed_future_copy_balance_20261027a.md).
They do not remove that route's remaining
[macroscopic mixed reveal current](../../finite_scale_mixed_current_reduction_20261027a.md).

Multiplication by a fixed smooth bounded velocity test has an
$O(\sqrt{\delta+\varepsilon T_*})$ tested commutator. Velocity translation
or differentiation introduces a shifted coefficient or occupation that
this estimate does not control. Thus it does not yet justify a transport
chain rule for the limiting Borel label.

### 3.2 Original-jump renewal domination

For one fixed actual parent law, mark a finite channel of original jumps
of rate $q$, restrict births to a fixed interior Borel set $B$, and
retain their actual following segments for age $\ell$. Normalize the
child occupation by $q\ell$. If $w$ is its density relative to parent
occupation $\mu$, the localized count gives

$$

\int w^2\,d\mu
\le \left(1+\frac1{q\ell}\right)\mu(B).

$$

Higher relative moments are also controlled, and the same bounds hold
after spatial projection. The future generator and the physical
observation time are unchanged.

For tags of size $\epsilon$, the stable lower bound supplies
$q_\epsilon\asymp\epsilon^{-\sigma}$. With
$\ell_\epsilon\to0$ and
$\liminf q_\epsilon\ell_\epsilon>0$, the child densities converge weakly
in every finite $L^p(\mu)$, $p>1$, to $\mathbf1_B$. Consequently
every fixed Borel carrier can be tested in the limit. If
$q_\epsilon\ell_\epsilon\to\infty$, convergence is strong.

The parent law and birth set are fixed in these convergence statements.
The high tag rate is obtained by marking smaller original jumps; their
receiving velocities approach their birth velocities. No Gaussian reset
law is created. Applied separately to two parents, the theorem returns
their respective birth occupations, not one common occupation.

### 3.3 Why these bounds do not settle the recent-reset trace

The [recent-reset criterion](../../recent_reset_projected_trace_criterion_20261027a.md)
concerns a different limit: one fixed finite-rate Gaussian-reset law,
with reset rate $q$ fixed and age $h\downarrow0$. Its projected young-age
density is

$$

f_h(t,x)=\frac1h\,
P(\text{age}<h\mid t,X_t=x).

$$

It asks for uniform integrability of $f_h$ relative to the ordinary
projected occupation. The reset-count version of the new renewal bound
does not establish this. If $W_h(t)$ counts all resets in
$(t-h,t]$, then
$\mathbf1_{\{\mathrm{age}<h\}}\le W_h(t)$, with age infinite before the
first reset. Conditional Jensen and the same factorial-count argument
give only

$$

\int f_h^2\,d\mu\le q^2+\frac qh

$$

when $\mu=\mathcal L(U,X_U)$ is normalized on a positive-time
observation interval and $h$ is smaller than its left endpoint. For
unnormalized occupation, multiply the right side by the interval length.
Here $\mathbb E W_h(U)^2=(qh)^2+qh$; alternatively the same bound
follows directly from the factorial-count argument. It diverges as
$h\downarrow0$, so it supplies no uniform-integrability conclusion.
This is a limitation of this estimate; it is not a lower bound for the
actual conditional second moment.

The [recent-reset information criterion](../../recent_reset_information_criterion_20261027a.md)
states a sharper sufficient estimate. At a normalized positive-time
observation $U$, let $B_h=\mathbf1_{\{\mathrm{age}<h\}}$. Uniform
projected young-age entropy is equivalent to

$$

I(B_h;X_U\mid U)=O_q(h).

$$

The elementary binary-entropy bound is only
$O_q(h\log(1/h))$. The missing logarithm is not removed by the renewal
second-moment bound. The desired information estimate would supply the
fixed-law Borel trace, full conditional velocity support, and—under the
recorded projected-hyperplane hypotheses—fixed-law projected absolute
continuity. It would still not supply uniform changing-$q$ densities,
two-tag overlap, or the critical-scale predictor criterion by itself.

## 4. The nonkinetic counterexample has a different scope

Section 14 of the compactness manuscript constructs, on a velocity circle,
one increment-even uniformly stable-comparable Borel generator with two
actual càdlàg martingale laws starting from Haar probability and spending
almost every time on disjoint Haar-null velocity carriers. The construction
uses the [finite-shell invariant calculation](../../invariant_measure_probe.md),
an infinite-scale singular invariant measure, gluing on exact occupation
carriers, and a shift to the first marked Haar reset.

This refutes a generic common-generator occupation-mixing principle for
arbitrary martingale selections. It does not refute the kinetic target,
the exact spatial-label reduction, genuine-reset equivalence, or positive
Gaussian-observed spatial overlap. Its observed state is the noisy velocity
variable; there is no literal spatial transport and no asserted
$(t,x)$-occupation segregation. The two laws are not asserted to arise
from one prescribed approximation or one common Markov selection.

The useful lesson is to preserve the original classical sequence and the
specific actual-law selection. A full-dimensional receiving law at isolated
reset times cannot be identified with ordinary time occupation without a
trace argument. The circle construction does not determine whether the
kinetic spatial trace in the preceding section holds.

## 5. Failed implications that should remain explicit

| Tempting implication | Exact limitation now retained |
|---|---|
| Finite Dini uncertainty implies spatial-label rigidity | The scalar profile $j(t,h)=c h^\gamma$ can vanish at $h=0$, have finite Dini mass, and satisfy the available one-sided transport-in-scale inequality. Integrated small-scale tails do not control a diagonal trace or a relative error without another estimate. |
| Binary purity makes the coefficient charge negligible | The improved charge contains $V^2$, but $\int pV^2=o(\int pV)$ is false in general. Adjacent interval populations have a fixed ratio $1/5$. The diagnostic is measure-theoretic, not a kinetic counterexample. |
| Changing the entropy removes the exponent loss | The Rényi weight decreases one coefficient, but conversion back to binary uncertainty loses the corresponding power. The stated curvature barrier applies only to the specified class of endpoint-dominated uncertainties. |
| Relative domination alone gives overlap | Uniform relative $L^p$ bounds survive weak convergence, but a common nonzero child limit must still be constructed. Separate convergence to the two parent restrictions does not do this. |
| Carrier preservation controls normalized velocity increments | Lusin approximation gives an unscaled $o(1)$, not $o(\epsilon)$. A Borel velocity graph need not remain a graph after a kinetic blowup. |
| Strong averaging retains a tagged directional segment | For the specified full-age persistence event, its probability is at most $\exp[-c\ell_\epsilon\epsilon^{-\sigma}]$. It vanishes in the regime yielding strong relative convergence. This is not an impossibility theorem for all constructions. |
| A receiving value outside the killed velocity ball can be used as a new solution starting point | The equation cylinder must first be enlarged to include the receiver and its stopped continuation. Receiving bounds alone are insufficient; TVA/TRC permit the required fixed enlargement before approximation. |
| Arbitrary path coupling preserves optional-stopping estimates in the joint filtration | It preserves marginal maximal bounds. A joint stopping time preserves the sharper martingale estimate only with the needed coadapted martingale property. |
| A coefficient perturbation estimate under the original occupation controls a changed law | The change of occupation requires a separate argument. Infinite-rate coefficient replacement can have infinite relative square cost. |
| Fixed-law absolute continuity settles the reset route | Quantitative comparison of changing reset laws at the prescribed noise scale remains necessary; fixed-law density or a fixed-law zero-noise trace alone does not provide it. |

The existing repository's
[static](../../frostman_equivalent_law_trace_obstruction_20261027a.md) and
[dynamic](../../dynamic_fixed_partition_frostman_obstruction_20261027a.md)
trace-transfer obstructions remain complementary. They omit the original
stable/genuine-reset characteristics and therefore do not refute a closure
that uses those characteristics. Likewise,
[full signed passive obstructions](../../canonical_full_signed_passive_obstruction_20261027a.md)
concern a different revealed observation; they do not invalidate the
unrevealed future-copy balance.

## 6. Combined remaining obligations

The current program has several sufficient routes, each with a precise
unpaid step:

1. **Actual reset trace:** prove the FRTC/CPO predictor estimate at the
   already paid observed-overlap scale for one solution-selected failure
   law. The stable dynamics must enter; equivalence, Frostman control, and
   strong path approximation alone have scoped obstructions.
2. **Original evolved copy current:** pay the finite-scale macroscopic
   mixed initial-label reveal in the directed future-copy construction.
   Reference signs, source terms, full energy, and microscopic mixed
   horizons already have the recorded estimates.
3. **Projected covariance:** control the small-determinant tail in
   [projected compensated integrability](../../projected_weighted_compensated_integrability_20261027a.md)
   without imposing regularity on the conditional hyperplane. The
   [regular](../../regular_conditional_hyperplane_exclusion_20261027a.md)
   and [little-critical-modulus](../../critical_modulus_conditional_hyperplane_exclusion_20261027a.md)
   cases are established additional classes; arbitrary Borel fields remain.
4. **Controlled common occupation:** use the full classical energy and
   actual renewals to construct a nonzero common weak limit of two
   occupations uniformly dominated in relative $L^p$, or prove an
   appropriate transport chain rule for the same Borel spatial label.

The new estimates constrain these obligations and provide additional tools.
They do not collapse the distinctions between fixed and changing laws,
continuous and Borel tests, phase and spatial observations, or formal and
justified transport identities. Internal scoped reviews provide additional
scrutiny; none of these statements is a claim of formal verification or
external peer review.
