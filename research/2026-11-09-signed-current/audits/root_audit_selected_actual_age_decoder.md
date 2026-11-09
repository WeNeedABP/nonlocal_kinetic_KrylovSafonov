# Root audit of the selected actual-age spatial decoder

Date: 2026-11-09 UTC. Auditor: `/root`.

Frozen source: `notes/selected_actual_age_binary_spatial_decoder.md`,
Git blob `e4a51c7f736f7bc47cd2fd042d2a0b1da3b7f3a9` (SAD v3).
The source preserves v1 `7dc527ad2878160fa81a29d8d5c48322a9ead078`
and v2 `2b2ccc112fb34b1c46fcc5eb53e3ce50350bd2cd`.

Verdict: **CHECKED in the stated common-law physical-record scope.**
The two stronger baselines in Sections 7 and 8 are different and must
not be interchanged. No independent-copy fidelity or spatial density
score is proved.

## Actual selection and versions

The first-source window is one subinterval of one original path.
Pathwise substitution therefore bounds its occupation by the original
occupation without a source-count factor. Revealing an independent
uniform age at time zero preserves the common law. The resulting record
measure is bounded by `dt mu_t/h` and retains physical time; hiding
the birth time does not invalidate a deterministic `(t,x)` decoder.

This occupation domination also justifies the ordinary spatial trace
at almost every selected deterministic age. It is not a theorem at
every stopping graph. OPS separately pays the full-phase stopping
posterior and its maximal error. Binary thresholding converts spatial
quadratic risk directly to error probability; the logarithmic first
moment bound for the unthresholded stopping posterior follows by
integrating the maximal tail. The two conversions are correctly kept
separate.

## Compact birth and the local common-population estimate

The bounded compact product source lies below the actual stable floor
on its bounded receiving set after one fixed small rate choice. It is
only a marking of the original path. Its lack of increment evenness is
not used to postulate a separate drift-free residual process.

At its first accepted event the velocity is bounded. Conditional on
the complete stopping history, the large-jump rate and the bracket of
the symmetrically compensated smaller jumps give `C h R^(-sigma)`
for the short-age velocity maximal tail. Both physical time faces in
the local occupation test are accounted for: the incoming face is zero
and the terminal face gains this factor `h`. The bounded collision
test costs `C h R^(-sigma-1)`, while its nonnegative transport
derivative controls the high-velocity slab. This proves SAD19 without
a first absolute velocity moment, including `sigma<=1`.

The ordinary receiving average `g_R` is one deterministic function
under the original law. The lower stable receiver bound and Jensen
give the `R^sigma` energy cost on `|v|<=R`. OPS gives `hD` for the
selected risk term; the full physical receiving energy gives `D`
without age amplification before division by the window length.
Balancing `R^sigma D/h` and `R^(-sigma-1)` yields
`R=(A h/D)^(1/(2sigma+1))`. Thus both the local ordinary population
and the actual age record have error `C_A[D+(D/h)^gamma]`, with
`gamma=(sigma+1)/(2sigma+1)`. The claimed condition
`theta<gamma/(1+gamma)` is exactly the condition that this error is
`o(h)` for `h=D^theta`.

## Global source-inflow estimate and information faces

For the smaller source-inflow baseline, conditional maximal velocity
control alone gives the global window tail `C h^2 R^(-sigma)`.
Compensation of the first genuine source gives SAD32 with the
predictable first-event convention and the bounded incoming velocity
mask. Position and tag are unchanged at birth. The receiving-average
decoder therefore has birth error `C kappa[D+R^sigma D]`, with no
unbounded incoming-velocity tail. Ordinary trace null sets remain null
under this bounded compensated source measure.

The choice `R^sigma=h/sqrt(D)` gives global arrival error
`C sqrt(D)` and birth error `C kappa h sqrt(D)` when
`h=D^theta`, `0<theta<1/2`. These are respectively `o(h)` and
`o(h^2)`. This choice does not furnish the same bound for the entire
unbounded-velocity ordinary population.

The birth and arrival records have exactly the same total tag masses,
because each selected path contributes once to each. Their physical
time supports differ and are retained. Bayes risk is bounded by the
common binary decoder error, so `Info=tag_mass-Risk` gives SAD38.
The perspective linearization in SAD39 is the exact square completion;
its remainder is bounded by the same decoder error. It supplies a
bounded Borel comparison test, not its differentiability or a paid
transport action.

Structural tag masses require FPC's stated source-mass hypotheses.
The conservative CPB law, prebirth alive flag, true exit cost, and
prelimit errors are retained; their diagonal must be chosen before
claiming the small `o(h)` comparison. All source/arrival support edges
must also remain in a subsequent hidden-age equation. Those obligations,
and the independently copied-score comparison, are still open.
