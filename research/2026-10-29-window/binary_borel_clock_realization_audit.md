# Independent audit of the arbitrary-Borel-clock finite-head realization

Date: 2026-10-30. Reviewer: /root/binary_current.
Candidate: BCR, coupling_borel_clock_reciprocal_holder_realization.md,
410ff5f5412a4c820db4fed9a6b8d607264bded4.

**Verdict: NO_GAP_FOUND in the new BCR2--5 realization interface and
its composition with the audited reciprocal Holder argument.**
This supports the stated proper-class strengthening to arbitrary
Borel clock functions. It does not assert existence of the full
arbitrary-Borel original state law or solve the unrestricted target.

BCR and CMS were read in full. The exact dependencies for this audit are:

- CMS, coupling_critical_mark_sobolev_entropy.md,
  6eb65bf51ef6c5830d713226ca219a5dbd142e3f;
- RSH, root_reciprocal_sparse_local_holder.md,
  0068a879fb27a210bcb8cea35635da2ae98b4b0f;
- its original-classical/closure audit,
  binary_reciprocal_holder_realization_audit.md,
  a84e2393629045014dbf1e64fcf8b4af32edd9e2;
- PEA, root_factorized_power_occupation.md,
  6b070a27abe74cc07f319026ce1036ddfd7f0b54, PEA1's exact scalar
  actual-law phase occupation consequence, with the full independent
  audit coupling_audit_factorized_power_occupation.md,
  4008fd383d09be5fe7eb1c1e0b1fe9f29bb7a79f;
- BCS, trace_bounded_copy_spectrum_uniform_occupation.md,
  9787c61555d466c8384379df896b0bb8ee569412, at its established
  arbitrary-measurable-phase and missing-shell scope.

PEA's full analytic proof is inherited from its separate audit, rather
than re-certified here. Only its explicit scalar-factor occupation AC
corollary is needed. The previous RSH audit supplies the exact
STF/STE/DSC/OCM/OLU/TFS interfaces and both conditional limits.

## BCA1. The scalar baseline is an existing exact law

For the bounded positive continuous scalar coefficient a0 g(v),
the displayed small-mark approximation has a literal additive-stable
plus finite-proposal construction, with the same fixed stable bounds.
The smooth-test error is O(delta^(2-sigma)). Stable controlled
compactness supplies an actual limit, and continuity of the prescribed
scalar test generator identifies its exact coefficient. Compact
containment and arbitrary initial probability are paid as in the
existing realization arguments. No arbitrary-Borel existence theorem
is invoked.

The baseline satisfies PEA1 with the one-dimensional factorization

    b(v)=a0 g(v),       c(w)=1.

Its actual phase occupation is therefore absolutely continuous.
This applies separately under either initial tag and for arbitrary
initial phase probabilities. A uniform quantitative bound will not be
transported through the next change of law; only zero occupation
of deterministic null sets is required.

## BCA2. Finite-head equivalence pays all exceptional equation bases

For fixed N, the head/reference ratio lies in the fixed interval
[1-epsilon/a0,1+epsilon/a0], bounded away from zero. On the support of
chi, the absolute velocity is at least a fixed v_*>0. A head term
can therefore change the coefficient only when

    |w| >= v_*^2/M_N,

up to the fixed annular support constant. This gives a deterministic
finite upper bound on the total affected reference intensity for
that N. An upper compact support bound on chi is unnecessary for
this argument; its vanishing near zero suffices.

The predictable ratio is Borel even for arbitrary Borel clock
functions. Its stochastic exponential is a true L2 martingale by
the bounded finite-rate square/Gronwall estimate. Its logarithm is
a finite sum of bounded log ratios plus a finite compensator integral,
so it is strictly positive. Conditional mean one retains the entire
initial tagged law. The two finite-horizon path measures are equivalent.

The new compensator is exactly the original finite-head row k_N.
The truncation drift correction is absolutely convergent because
the changed marks are separated from zero, and it vanishes by their
evenness. Transport and the absence of continuous velocity covariance
are unchanged.

If a joint time/phase null set has zero baseline occupation, its
nonnegative occupation functional is zero almost surely. Path
equivalence makes it zero under the head law. This is exactly the
source/base-agreement interface needed for the a.e. original PDE.
No phase-generator continuity, no repaired exceptional coefficients,
and no uniform likelihood norm in N are required.

## BCA3. The test-equation tail can be chosen after each classical index

Fix an original classical prelimit and its compact C2 velocity test.
On its stopped compact phase region, every sufficiently fine shell
has marks of order 1/M_l, with bounded velocity prefactors. Its
centered second difference is bounded by its individual Hessian
times that squared mark size. The shell's stable mass is of order
M_l^sigma. Thus the omitted tail is bounded by

    C_j ||partial_vv test_j||infinity
                            sum_(l>N) M_l^(sigma-2).

After the original kinetic normalization, the fixed-index constant
may depend on that normalization and stopping region. This is
permitted: N_j is chosen AFTER that individual classical test, so
the geometric tail can be made at most 1/j. A uniform Hessian bound
across the failure sequence is not assumed.

The original receiving-tail cutoff is still paid separately by OCM.
The finite-head law retains the supplied global extension at every
base through the specified finite-head formula. Its phase occupation
AC pays the original PDE and extension-agreement exceptions. Hence
the stopped test has exactly the inherited vanishing source plus
the new 1/j tail debit.

Actual overshoots, stable beta moments, square uniform integrability
and the tagged/control filtration passage are unchanged. The exact
sharp limit field is realized as a true martingale. The limiting
coefficient need not equal the full original Borel state formula.
BCR explicitly does not make that stronger assertion.

## BCA4. The entropy input is uniform in the retained head

CMS's common-profile hypothesis is used correctly here. Reciprocal
inversion y=1/u turns the mark discrepancy into the translation

    f(y+1/(M_j r))-f(y),       f(y)=rho(1/y).

The geometric Fourier estimate

    sum_j M_j^sigma |exp(i xi/(M_j r))-1|^2 <= C |xi|^sigma

follows by splitting at |xi|/(M_j r)=1. The two geometric sums converge
because 0<sigma<2, uniformly in the first scale. Plancherel therefore
pays the entire shell family by ONE H^(sigma/2) norm of the common
profile after annular inversion. This is not an unjustified sum of
unrelated shellwise Sobolev constants.

Dropping later shells only decreases the nonnegative upper bound.
The scalar Jacobian background has the usual finite z-squared cost,
and the off-zero reciprocal pole/tail entropies require only boundedness
of the profile. CMS's two entropy rates and the first-moment drift
bound are consequently uniform in N and in all Borel clock phases.

The target with missing shells remains BCS with the same amplitude,
digit cost and lattice-dilation constants. The small physical-clock
entropy comparison is therefore uniform over the finite-head actual
laws. Conditioning those already constructed laws on an arbitrary
allowed past does not use their likelihood norm from the scalar
baseline: their actual characteristics, the entropy rate and BCS
apply directly after conditioning.

## BCA5. The strengthened proper-class conclusion follows

Apply the uniform reciprocal comparison before taking the inner
original blowup limit. Its error tends to zero at the shrinking
physical scale; the finite-head index can grow arbitrarily quickly.
The earlier audited RSH local conditional-L2 passage, outer OLU tag
passage, and density-cylinder communication then apply unchanged.

Accordingly the countable-reset continuity condition can be removed
for this classical proper class, with a common bounded annular
H^(sigma/2) profile and the supplied global reciprocal sparse
representation. The proof realizes finite-head original laws only.
It requires no existence claim for the full arbitrary-Borel
coefficient and no passage of its spectral representation through
the relaxed limits.

The uniform constants may depend on the fixed profile Sobolev norm,
cone, smooth scalar prefactor/cutoff, amplitude and geometric gap.
Arbitrary unrestricted mark profiles or spatial frequency complexity
remain outside this theorem.
