# Independent scoped review of the Hilbert coefficient-label continuation

Date: 27 October 2026. Reviewed in full: `work/continuation_radial.md`, together with the inherited
AE4--AE5 arguments in `sources/angular_entropy.md`, the scalar entropy
mechanism, and the relevant comparison interfaces in
`sources/conditional_holder_bridge.md` and `sources/projected_hitting.md`.
This is a written independent-agent mathematical review within the current
collaboration, not formal verification or external peer review.

Frozen reviewed candidate SHA-256:
`3e0ca1936d748bcabc31c84d1b6d6b18acd579b6c4a0969b47c0ddea4c7f6b71`.

## Verdict

**NO MATERIAL GAP FOUND within the stated bounded-classical scope and the
explicitly inherited AE4/SE1/CB/NB inputs.** The theorem is a genuine
nonperturbative subclass theorem for every fixed `0<sigma<2`. It permits a
separable infinite-dimensional label space and infinitely many possible
radial coefficient fields. It does not establish the unrestricted original
kernel theorem or a projected occupation estimate uniform in label budget M.

The constants may depend on M, the fixed order, dimension and ellipticity.
No endpoint-order uniformity, weak-solution extension or arbitrary rough
martingale-problem existence result has been proved by this argument.

## 1. Dimension-free auxiliary posterior bound

For a Hilbert-valued bounded label a, the posterior `b_h` is a Bochner
conditional mean. Jensen gives `||b_h||<=M` and
`R_h=int p_h ||b_h||^2<=M^2`. This is a bound on the total variance.
It is not the sum of n separate estimates by M^2.

For finite-dimensional projections, the quadratic perspective identity
gives

    -dR_h/dh = int p_h(y) ||b_h(y+l)-b_h(y)||^2 nu_Bh(dl) dy,

in the same integrated/regularized sense as SE1. Positivity of each label
component is unnecessary: the cancellation uses the quadratic perspective,
not the scalar coefficient lower bound. That lower bound is used later for
the actual posterior coefficient, which is still positive.

Every short-jump step in AE4 uses only positive scalar weights and the
inequality `||u+w||^2<=2||u||^2+2||w||^2`. Hence the Hilbert-valued version
has the same constants. The common-observation identity is the Hilbert
conditional-variance identity, and its two-edge proof likewise has no
dimension factor. The logarithmic telescope needs only
`0<=R_h<=M^2`. Its geometric-logarithmic series converges for every fixed
positive sigma.

In a separable Hilbert space, finite orthogonal projections commute with
Bochner convolution and the scalar denominator. The projected squared
differences increase to the full squared difference. Tonelli and monotone
convergence therefore pass the bound with the same M^2 constant. The
argument never approximates the actual kernel by possibly non-elliptic
partial sums of its factorization.

## 2. The radial factorization is used at the correct place

At fixed physical time, radius and angle,

    b_(r,theta,h) = kappa(t,r,theta)-lambda/2
                   + <b^A_(theta,h),B(t,r,theta)>.

The crucial hypothesis is that kappa and B are independent of the base
variables x,v. Thus they are fixed under phase-space convolution and have
the same values at both receiving endpoints. Their time dependence causes
no derivative term because auxiliary smoothing is performed at fixed
physical time. Cauchy--Schwarz gives the scalar coefficient-difference
bound by the Hilbert posterior difference.

The scalar posterior remains in `[lambda/2,Lambda-lambda/2]` because it is
the posterior of the actual scalar coefficient `k-lambda/2`. The possible
size or signs of individual Hilbert coordinates cannot invalidate the
positive pair inequality.

It would be incorrect to allow arbitrary x,v dependence in B or kappa
under this proof. It would also be incorrect to sum componentwise generator
norms. The manuscript does neither: it justifies the physical generator
using `S_h((k-lambda/2)mu_t)`, whose L1 norms and second velocity derivative
norms are uniformly bounded directly by the bounded scalar coefficient.
The small-radius O(r^2) bound and large-radius finite mass justify the
radial integration. Evenness of the actual coefficient permits the
symmetric second-difference formula. A Borel antipodal choice supplies
even factor representatives if desired.

These observations make the inherited entropy rectangle valid with error
`C M^2` per unit physical time. The initial scale entropy has integrable
logarithmic growth, and the scale-one entropy is bounded. Thus the displayed
`C[1+T+TM^2]` bound has the correct dependence.

## 3. Actual-coefficient closure and essential sources

Setting the actual coefficient to lambda below epsilon preserves the
factorization by replacing B with its restriction to radii at least epsilon
and replacing kappa by the same admissible baseline modification. M is
unchanged. The process is explicitly constructed from additive small-jump
Levy noise and finite-rate dominating proposals above epsilon; no limit
process for a general measurable infinite-activity coefficient is needed.

This process has a global weak forward probability law. Applying the
new entropy result yields spacetime absolute continuity from every
deterministic starting state. Stopped occupation is dominated by its global
law. Consequently a fixed null exceptional set of an a.e. source inequality
has zero expected occupation. This is the required interface; continuity
of a rough coefficient is not silently assumed.

For the cutoff classical nonnegative test G, the operator approximation
cost is bounded in absolute value by
`C ||D_v^2G|| epsilon^(2-sigma)`. The use of absolute value is correct;
there is no sign assumption on a radial aggregate or on individual second
differences. Multiplication by the velocity cutoff decreases the collision
term at comparison centers because the original supersolution is
nonnegative at all receiving velocities. The cutoff is supported inside
the region of classical velocity regularity. Its derivative bound affects
only the vanishing approximation error, not final constants.

The stopped Ito comparison retains real jump exits and their nonnegative
receiving values. The added function `e_epsilon(t+1)` has zero collision
term and the needed transport derivative on the normalized time interval.
Full entropy gives the projected occupation modulus after restricting
velocity to the fixed stopping ball. This supplies exactly the inherited
comparison bridge, including conditional restarts. An unrestricted
extremal selector is neither asserted nor needed.

Kinetic translations, Galilean shifts and dilations compose A with the
transformed base variables and replace the time/radial arguments of B and
kappa. They preserve the norm bound M and ellipticity. The time-reflected
version and spatial reflection needed for backward characteristics have
the same property.

## 4. Infinite-shell and sparse examples

For a countable measurable radial partition, a sequence of amplitudes with
uniform pointwise square sum defines a strongly measurable ell2-valued
label: coordinate measurability and separability suffice. The radial
profile is the corresponding unit vector. The claim is therefore valid
even if arbitrarily many different shell indices are used across the base
domain, as long as the simultaneous pointwise square sum is bounded.

In particular, at most m active full-contrast shell defects at each
base point/direction give `M^2<=m(Lambda-lambda)^2`, independently of the
total number of possible shells. No counterexample to this sparse claim
was found. The existing many-shell forward-concentration construction
activates many independent full-amplitude fields simultaneously and does
not satisfy a uniform bound of this kind. Switching a single active shell
through time does not preserve all old microscopic invariant biases for
free; the other stable jump scales remain present.

The finite-mixture and square-summable-amplitude examples have the claimed
factorizations. Time-dependent measurable radial partitions also work:
the auxiliary proof freezes physical time, and the explicit actual-law
construction only needs predictable measurable coefficients.

## 5. The sign-cube obstruction is intrinsic

For `k(epsilon,j)=c+delta epsilon_j`, arbitrary state-independent baselines
cancel on averaging against independent Rademacher signs. If the factor
profiles have norm at most one, then

    delta N = E <A_epsilon, sum_j epsilon_j B_j>
            <= M (sum_j ||B_j||^2)^(1/2) <= M sqrt(N).

Thus every such factorization has `M>=delta sqrt(N)`, regardless of Hilbert
dimension. If profiles vary inside one radial piece, choose one admissible
radius in each of the finitely many pieces at a common fixed time/angle;
for a.e. formulations choose from the full-measure intersection of the
finitely many relevant identities. Sign patterns can be realized on
disjoint positive-measure base sets, so this is not an exceptional-point
artifact.

This proves that the new structural budget is not automatic from
ellipticity. It does not prove failure of projected occupation or backward
Holder continuity when M diverges.

## Overall assessment

The new ingredient is a correct common Hilbert posterior budget that
replaces counting radial labels. The main source of mathematical strength
is precisely the difference estimate before radial integration. The proof
correctly avoids both illegitimate infinite sums of generators and an
extremal selection outside the structural class. The manuscript should
retain its explicit subclass/full-target distinction and the provenance of
its inherited analytic and comparison inputs.
