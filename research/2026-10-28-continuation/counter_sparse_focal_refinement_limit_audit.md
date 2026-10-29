# Independent audit of the sparse focal refinement limit

CANDIDATE_VERSION: `counter_sparse_focal_refinement_limit.md`, Git blob
`553e52cf552fd509c455ee812d2e5f63303f319e`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate full reading and reconstruction
by `/root/source_geometry`, not the candidate author. The reviewer read the
current local RGL and RWC proofs, FRC and DFL, and fetched/read the complete
nonkinetic input audit at main `334618b78943dc99502a3a640645c4ce9b95ac32`,
blob `5d6c4e72c7cc39b886cdf0430f6423f6fd67cb30`. This is an independent
written mathematical check, not a formal certificate.

SCOPE_CHECKED_AND_NOT_CHECKED: SDF1--SDF4 actual-family compactness statement
and SDF5's application to a permitted superlacunary KES antecedent. The
review reconstructs the new geometric and measure-limit steps. RGL's
actual entropy/communication theorem and RWC/MRP martingale compactness
are explicit dependencies, whose displayed interfaces were checked; their
earlier analytic source theorems were not independently reproved here.
The unrestricted classical Holder target is not settled by this result.

VERDICT: NO_GAP_FOUND within the stated fixed-mask and actual-law hypotheses.

## 1. Annular geometry, including zero and signed focal factors

Fix R>1. Eventual source-shell separation gives an index J beyond which
the multiplicative distance between consecutive shells exceeds R^2:
r_j/(2r_(j+1))>R^2. Taking epsilon_R R<r_J removes the finitely many
earlier shells from every scaled annulus c A_R with |c|<=epsilon_R.
The ratio of that annulus's outer and inner radii is R^2. If it met two
later shells, its radial range would have to contain points separated by
a strictly larger ratio, which is impossible. Nonadjacent shells only
increase this required ratio.

For c!=0, scalar dilation preserves |w|^(-d)dw and the log mass of a
single complete shell is exactly |S^(d-1)|log 2. Reflection does not alter
the radial mask. Therefore the squared perturbation integral over A_R is
at most H^2|S^(d-1)|log 2, independently of which one shell is visible.
At c=0 the theorem explicitly requires k=a_0, so its annular cost is zero.
No value of the original Borel kernel at increment zero is evaluated.

The conclusion needs eventual asymptotic separation, not disjointness of
every early shell. Early overlaps are excluded by the same small-factor
choice. It also does not require continuity in the base variable or that
the control be a specified composition a(Y,cw): the actual support bound
SDF1.2 is sufficient.

## 2. Vanishing exceptional occupation time is enough

On the compact relaxed-control space U, F_R(u)=||u-a_0||^2 over A_R is
lower semicontinuous. The reason is that weak-star convergence in the
finite reference measure implies weak L2 convergence on a fixed annulus,
where all relevant measure-density ratios are bounded. Its sublevel C_R
is closed, although F_R need not be continuous.

The only controls that may violate F_R<=B occur when |c_n|>epsilon_R.
Their EXPECTED time mass tends to zero by SDF1.3. For the deterministic
expected occupation measures Pi_n=E eta_n, with mass T, this yields

    liminf Pi_n([0,T] times C_R)=T.

Weak convergence of the random retained controls implies weak convergence
of their expected measures: bounded continuous control-measure functionals
are uniformly bounded by T. Closed-set Portmanteau then gives limiting
mass T on C_R. Nonnegativity upgrades zero expected mass outside C_R to
almost-sure zero mass there. Intersecting the full-measure statements for
integer R and then exhausting increments proves the GLOBAL bound B.

This order is essential. The proof never asserts a finite global budget
for a finite-stage row. It fixes a physical annulus first, takes the
actual-law limit, and only then exhausts the increment space.

Annular Jensen preserves the same B on the predictable barycenter of the
relaxed controls. Thus neither time mixing nor control mixing increases
the required square budget. Uniform smallness of c_n is unnecessary;
convergence in actual physical-time occupation probability is precisely
what the expected closed-support argument uses.

## 3. Actual characteristics and tagged branches

The uniform initial beta moment and the stable upper bound give compact
containment and the stopping-time increment estimates needed by the
retained path/control construction. The limit martingale generator is
linear in its control, continuous on compact smooth phase tests, and has
uniform small-jump second-moment tails tending to zero. Hence the RWC/MRP
passage retains literal transport, the even stable interval, zero
symmetric-truncation drift and absence of an extra Brownian covariance.
It does not pass a discontinuous Borel coefficient pointwise along paths.

The initial tag is retained in the martingale filtration. On each branch
of positive limiting probability, conditioning preserves the actual
characteristics and the global pointwise row constraint. The finite
initial beta moment also survives and remains finite after division by a
positive branch mass. RGL's exact hypotheses therefore apply separately
to both nonzero branches; no shared state-Markov coefficient is needed.

RGL2 supplies absolute continuity of the phase occupation. RGL3 supplies
strictly positive spatial occupation on every positive-volume spacetime
set inside every positive interior time interval. Together these imply
equivalence of each nonzero branch's spatial occupation to dt dx on the
full open time interval, by countable exhaustion. This is stronger than
topological support and correctly excludes a Borel spatial classifier
in the limiting law.

The argument does not infer that an arbitrary prelimit Borel separator
survives weak convergence. It proves the opposite architectural fact:
any additional tightness or common continuous separator that WOULD retain
disjoint spacetime carriers is incompatible with this limit class.

## 4. Application to the fixed KES mask

The freshly read nonkinetic input audit records a constant baseline and
bounded perturbations only on shells [1/n_j,2/n_j). At each finite stage,
the required two-scale tests hold for sufficiently large next frequency;
therefore one may also impose n_(j+1)/n_j tending to infinity. This is a
choice of an admissible construction, not a claim about an uninspected
already chosen frequency list. Translations and Borel gluing change the
base dependence while preserving the increment mask. The Haar receiving
channel is extracted from the original generator, not an added mask term.

A focal pulse has the physical multiplier khat(x+(T_j-t)v,(T_j-t)w),
so its effective scalar is c=T_j-t. Free buffers use a_0 and may be
assigned c=0. Maximum pulse length tending to zero therefore implies
SDF1.3 even when total pulse duration does not tend to zero. The uniform
initial moment premise remains in force; a fixed compact KES initial
phase law supplies it, and the stable upper bound preserves the uniform
finite-horizon moment control across the actual finite restarts.

No product-coordinate drift cancellation is needed in SDF's proof. Thus
the result complements the separate focal drift-debt theorem and does
not contradict FRC's valid buffered finite-grid constructions. Each
finite grid may still have singular endpoints while every nonzero
limiting spatial time-occupation is equivalent to Lebesgue measure.

## 5. Limits of the exclusion

The decisive uniform object is one fixed asymptotically sparse radial
mask. Changing coefficients inside that same mask is harmless; changing
the mask across refinements can defeat the fixed-annulus conclusion.
Likewise, pulsewise rescalings that keep the effective increment dilation
away from zero are outside SDF1.3. Arbitrary non-sparse masks, arbitrary
Borel coefficients, and non-focal constructions remain uncovered.

No correction to the frozen candidate was required. The result is a
rigorous obstruction to this particular dense-refinement mechanism,
not a proof of the unrestricted Holder estimate or a counterexample.
