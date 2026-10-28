# Independent reconstruction of the sparse-annulus Holder theorem and restricted approximation

Date: 2026-10-28. Auditor: `/root/entropy_approximation/square_dini_audit`.

Frozen candidates read in full:

- SAH, `entropy_approximation_sparse_annulus_holder.md`,
  `ffc05970d289e5b31921cdf3bcaadf612a8c3885`;
- SBA, `sparse_annulus_restricted_tva.md`,
  `22b7bc61cd4a731a5086e0ad3d592c95e65228fe`.

Verdict: **NO_GAP_FOUND** in the new coefficient-class theorem, including
the restricted classical approximation and fixed-exponent compactness
closure, with the inherited EDH geometric theorem explicitly retained as
an input. The result is a proper-class theorem and does not resolve the
unrestricted exact target.

Provenance: this auditor initially inspected the alternative MRP/LSP route,
identified that unrestricted TVA would lose the annular class, and discussed
the fixed-exponent simplification before the main write-up. Thus this is a
separate reconstruction, not a claim of blind or independent discovery.
The precise fixed-order essential-source passage and the fixed-time
Hilbert-class example were clarified after this auditor's comments.
The separate adversarial SAH audit was read only after the main geometry,
quantifiers and stability arguments below had been reconstructed.

## 1. Dependencies read and inherited scope

Read in full for this review:

- STF, `same_time_sharp_failure_profiles_20261027a.md`,
  `13af34dfef791bb2d2ff03f3a6b14ffc1cb20e43`;
- NLB, `near_local_weighted_holder_blowup_20261026b.md`,
  `2ff92ef6aa9d1194fdce93e7cd52a9d6e6b63879`;
- TVA, `two_sided_classical_viscosity_approximation_20261027a.md`,
  canonical source `4ea38731d3b7478b40173aba2bde5e2674200c79`;
- JSR, `nonlocal_jensen_uniform_residual_20261026b.md`,
  `9c63ba6f8b53bc2c04584a7c1f2e65d29cfbdc38`;
- SNR, `semiconcave_nonlocal_positive_residual_20261026b.md`,
  `594a4db14327feba93ed9ff74de82388c22f8c84`;
- EDH, `entropy_approximation_square_dini_holder.md`,
  `33be1fbd4882c82c9ad125709b199092016940f8`.

TVA's local materialization differs from its canonical source only in
terminal whitespace, verified by exact comparison after trimming that
whitespace. JSR's correction of SNR6's obsolete negative L-infinity claim
is used; that obsolete claim is not imported.

The auditor earlier reconstructed EDH's new entropy and classical interfaces;
its scoped audit is `entropy_approximation_square_dini_holder_audit.md`,
`39b7866e652343bc1d27840535a18167bd8e59c7`. As there, the full inherited
CB/NB covering and oscillation machinery is an established dependency,
not newly re-audited line by line in this note. The new use of EDH is only
its exact one-band specialization, checked below. No MRP/LSP realization
or stochastic overlap theorem is needed for SAH.

## 2. The quantifiers and coefficient geometry are preserved

For each input kernel, ONE constant a0 and ONE global logarithmic band set
A are fixed across all base variables. Rough dependence is arbitrary only
inside those bands. This global condition is essential: base-dependent
band locations would not have the compactness property used here.

EDH supplies one Euclidean exponent gamma for every single band of width
at most W, uniformly in its radius. Fix once
`0<alpha<min(1,sigma,gamma)`. If any finite gap L has a uniform weighted
same-time alpha estimate, STF2 already gives a positive Euclidean estimate.
Otherwise, for each `L_n->infinity`, select a normalized classical input
with that weighted seminorm at least n. This is exactly the contradiction
sequence needed by STF. Alpha does not vary with n. The logical conclusion
is existence of a finite gap admitting this fixed same-time estimate;
the subsequent positive Euclidean exponent follows from STF2.

The individual seminorms are finite by compact classical derivatives, used
only for that finiteness. The fixed nested-box reduction and increasing
top-time caps use lower/lateral margins independent of any future margin.
Kinetic dilations and Galilean translations preserve the coefficient class:
all logarithmic band endpoints are translated by one number, while their
gaps and widths are unchanged. Amplitude normalization, subtraction of a
constant and changing the solution's sign do not change its linear kernel.
The baseline constants lie in a compact interval and have a convergent
subsequence.

For the support limit, intervals of length W separated by `L_n` either
escape every compact log interval or one interval has a bounded left
endpoint along a subsequence. In the latter case that endpoint converges,
and every other endpoint escapes because its distance is at least `L_n`.
The limit is one finite interval, not a half-line or an interval with an
endpoint at infinity. Exponentiation gives an empty set or one band with
positive finite inner radius, and almost-everywhere indicator convergence
away from zero. Boundary spheres are increment-null. Dominated convergence
on each compact increment annulus is therefore available even for infinitely
many original bands.

## 3. Fixed-alpha STF compactness and the essential-source passage

STF3's weighted normalization gives expanding boxes with radius
`R_n=c b_n/r_n`, locally controlled same-time alpha seminorms, vanishing
rescaled source, and the indispensable outer-tail estimate

    (A_n^osc)^(-1) R_n^(-sigma)
         <=C (S_n^semi)^(-1) R_n^(alpha-sigma) -> 0.

STF's scalar phase envelopes control the additive time level and produce
time equicontinuity at this fixed alpha. Thus the locally uniform ancient
limit has the displayed subcritical growth and retains the normalized
same-time gap at the terminal cap. No already-proved Holder estimate is
used to manufacture this compactness.

Each original normalized equation satisfies the RESTRICTED extremal
sandwich with its own mask S_n. It is this inequality, not merely the
unrestricted sandwich of the saved STF conclusion, that is passed to
the limit. On a compact increment annulus, local uniform convergence of
receiving values, convergence of a0_n and convergence of the masks give
both restricted extremal limits by dominated convergence. On a patched
test's small-increment region the uniform Hessian pays
`C epsilon^(2-sigma)`. The intermediate large tail is
`C M^(alpha-sigma)` and the remote original tail is the vanishing term
above. These yield the claimed restricted viscosity equation.

There is an important fixed-order detail in the essential-source argument.
For a large fixed receiving radius M and all sufficiently large n, all
receivers with `|w|<=M` lie in the classical equation neighborhood of the
original normalized function. Its truncated restricted extremal and its
transport derivative are continuous in the base: the radial mask is fixed
in the base, and the local classical Hessian provides an integrable bound
near w=0. Bound the remaining original tail absolutely by
`C M^(alpha-sigma)+e_n`. The resulting almost-everywhere inequality between
continuous quantities extends to every base in the contact neighborhood.
Only then patch the touching test inside its small velocity ball.
After the n limit, send M to infinity, with the small-increment limit
handled by the test Hessian. This never evaluates an essential source
representative at a prescribed contact. It also never discards the entire
outside-small-ball tail, which would be invalid at fixed sigma.

## 4. Restricted one-sided approximation is valid

For SBA's fixed E, left kinetic translations keep w unchanged, and the
time/velocity reflection sends w to -w, preserving E. The whole-velocity
inf/sup envelopes therefore preserve the appropriate restricted one-sided
viscosity inequalities. The original SNR construction does not restrict
receiving velocities, so no tail receiver is lost.

For the concave scalar integrand the exact Jensen defect is

    (Lambda-lambda)1_E(w)[E(q^+)-(Eq)^+].

It vanishes off E and is bounded by the old JSR defect on E. The SNR
Alexandrov-point argument and Hessian-measure L1 bound require only bounded
positive multiplier coefficients and base-translation invariance; both
hold for these masked integrands. In particular their full operators are
locally integrable, allowing the convolution step. The transport commutator
is unchanged. JSR's small/middle/large split then gives compact-uniform
one-sided residual convergence, with no larger Jensen error.

The reflected-sign construction provides the two separate smooth barriers.
The same common cutoff patch produces ordered global barriers constant in
phase off a compact set. On the good neighborhood the spatial cutoff is
one, and the velocity patch changes only remote receivers, costing at most
`C||u||_infinity R^(-sigma)` for either restricted extremal. This verifies
the two-sided barrier input without assuming one convolution preserves
both inequalities.

## 5. Exact off-band baseline and the single classical equation

The additive baseline `c_E=lambda on E, a0 off E` is positive, even and
translation invariant. The nonlinear remainder is supported on E and has
finite measure. The smoothed extrema differ from the exact ones by at most
`(Lambda-lambda)eta nu(E)` in the sum of their errors. The affine time
corrections make the barriers sub- and supersolutions with the required
source H.

Expanding the mixture of the two smoothed extrema gives exactly

    c_E(j)+(Lambda-lambda)1_E(j)
       [theta beta(delta_j w/eta)+(1-theta)beta(-delta_j w/eta)].

At most one beta factor is nonzero. Thus the realized multiplier stays in
the original interval and is EXACTLY a0 outside E. It is even because the
second difference is even. No small-jump cutoff outside E has been inserted.
The final source on the desired cylinder is `(2theta-1)H`, with absolute
value at most H, not H plus an uncontrolled approximation error.

The classical existence step also preserves the proof's requirements.
The Levy process with density `c_E nu` exists as an additive process. In
moving coordinates its transition is convolution with the probability law
of `(-int r dZ_r,Z_t-Z_s)`. This gives a positive contraction evolution,
strong continuity on BUC and commutation with all phase derivatives.
These properties do not need an explicit stable density or a regularity
theorem for the target class.

After the temporary scalar cap, the finite-E remainder is globally
Lipschitz. Receiving-value monotonicity and a finite central Lipschitz
payment make `N+C Id` order preserving, so Picard construction and its
order-preserving version give existence and comparison between the barriers.
The cap is inactive on that interval. Differentiated Picard equations have
the highest derivative only linearly, with bounded coefficients and finite
increment measure, so induction and Gronwall give all bounded phase jets.

The coefficient continuity at velocity infinity is not lost. Derivatives
of the baseline applied to the compact phase part of a barrier may be
put on that phase part. At large velocities, contributing receivers have
`|w|` comparable to `|v|`, giving the stated `|v|^(-d-sigma)` bound. The
finite-E nonlinear part vanishes for sufficiently large velocity. Therefore
the correcting coefficients tend to their time-dependent constants and
their phase derivatives decay. After `x=y+tv`, large velocities can first
be discarded with this uniform bound; on the remainder ordinary uniform
continuity gives time continuity in every BUC^k norm. The full baseline
generator is continuous on the resulting C_b^2 functions by the finite
second moment near zero and finite jump mass at infinity. This justifies
the classical time equation as well as the exact selector formula.

## 6. Uniform EDH specialization and Liouville closure

For a single band of log width W,

    int |k-a0|^2 min(1,|w|^sigma)nu(dw)
       <=(Lambda-lambda)^2 |S^(d-1)| W.

The scalar factor has norm product a0<=Lambda. Thus EDH's exponent gamma
and estimate constant are uniform in the band's radius and in a0. The
restricted approximants meet that precise classical hypothesis. Passing
their estimate to the locally uniform limit gives the bounded continuous
restricted viscosity estimate. Approximation parameters may depend on the
band and the test cylinder; the estimate constant does not.

For the ancient limit, clipping at height `C R^alpha` leaves the equation
region and its fixed multiple of receiving velocities unchanged. The
altered tail costs `C R^(alpha-sigma)`. After kinetic dilation, both the
solution bound and the scaled source bound are `O(R^alpha)`, and the band
is merely replaced by E/R. At a fixed negative time, two fixed phase points
have scaled Euclidean separation at most C/R. Consequently their difference
is at most `C R^(alpha-gamma)`, which tends to zero.

All cylinders can terminate strictly before time zero, and the approximation
limit is taken at each fixed R before R tends to infinity. Constancy in phase
at every negative time and continuity at the cap already contradict the
sharp terminal pair. SBA additionally obtains constancy in time from the
scalar viscosity equation c'=0. Comparing equal-time points is essential:
it avoids imposing an unnecessary `alpha<sigma gamma` when sigma<1.

The contradiction supplies a finite sufficient gap and a uniform fixed
same-time estimate. STF2 and the fixed nested-box localization return the
claimed positive Euclidean Holder estimate on the exact target interior.
This proves existence of structural constants, without a numerical value
for the sufficient gap.

## 7. Strict coefficient-class enlargement and exact limitation

The final SAH7 example correctly assumes lambda<Lambda and chooses positive
epsilon below half the contrast. The Rademacher labels use x_1 on a diffuse
phase cube and are independent of time. This matters because EDH allows
time-dependent increment factors `c(t,w)`.

At almost every fixed time, average a prospective bounded Hilbert factor
and residual over the sufficiently small bands using critical measure.
Each band has the same positive mass `|S^(d-1)|W`. Jensen and a finite
uniform residual budget imply `sum_j ||e_j||_2^2<infinity`. Hilbert-valued
Bessel gives `sum_j||int R_j b dmu||^2<=int||b||^2dmu`, while the averaged
increment factors c_j are uniformly bounded. Pairing the coefficient on
band j with R_j yields
`epsilon=<u_j,c_j>+int R_j e_j dmu`. Since u_j tends to zero, all sufficiently
large residual norms are at least epsilon/2, a contradiction. This argument
is valid separately at almost every time, so it excludes the full
time-dependent-factor EDH class, not just its time-independent subclass.

The new class permits infinitely many fixed-width full-amplitude bands
without a finite square-Dini budget. The theorem does not infer that such
a budget exists; it uses EDH only after support compactness leaves one band.
Base-dependent band locations or baseline values are outside the proved
class. No counterexample to the unrestricted theorem, arbitrary-kernel
spatial label exclusion, or full target resolution is claimed.

## Most fragile steps and final disposition

The load-bearing new interfaces are the fixed-alpha failure quantifiers,
the large-receiver essential-source passage at fixed order, and the exact
off-band selector in SBA. Each was reconstructed above. The strict-class
example was repaired to use non-time Rademachers and a fixed-time Bessel
argument; that repair is included in the frozen source.

No remaining mathematical obligation was found inside this new proper-class
proof beyond its explicitly inherited EDH/CB/NB theorem dependencies. The
unrestricted kernel problem remains unresolved.
