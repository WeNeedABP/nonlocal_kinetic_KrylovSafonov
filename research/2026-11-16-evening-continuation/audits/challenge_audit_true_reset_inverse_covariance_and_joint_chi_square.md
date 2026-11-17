# Written audit of the true-reset inverse-covariance certificate

Date: 2026-11-17 UTC. Reviewer: /root/challenge_geometry.
CANDIDATE_VERSION: TRP26 v1,
notes/root_true_reset_inverse_covariance_and_joint_chi_square.md,
Git blob fc5e1223aa0cfe5aa211609131fdb15df498462e.
VERDICT: **NO_GAP_FOUND at the actual ordinary-law positive-noise
and critical determinant scopes.** No uniform zero-noise budget,
spatial density, or communication conclusion is certified.

## Review mode and actual provenance

I read the complete frozen TRP proof and reconstructed every
normalization, coupling inequality and matrix step. NML v2 and
RPO v2 were read completely during this run; I authored RPO's
young-leg estimates, while the compact-block corollary was
co-discussed with /root/fourier_contrast. I had also checked the
proposed last-reset/coupling idea before root froze TRP. These
contributions are disclosed: this is a written independent
reconstruction of the frozen argument, not a blind external review.

For NPB I separately reopened the primary Serre theorem and wrote
the full audit, now rebound to NPB v2 at blob
5f6ee6aeac73a3c5e4436995bef8b6cfe4eb2879.
No numerical simulation, automated proof or expert certification
is claimed.

## 1. Parameter and full-law moment legality

The condition d+2sigma>2 permits
max(d,2)<r<p<min(d+2sigma,2r): d+2sigma>d automatically,
and p can be chosen just above r. In particular p>r and p>2,
while p<2r makes p/(p-r)>2 as used in Holder.

NML gives uniform fresh-eta path-supremum moments at all strict
orders below d+2sigma, uniformly in spatial birth location and
time. The ordinary complete path from S supplies the same
aggregate moments over any later subinterval. No spatial moment
is needed here: the coupling starts the two legs at the SAME old
parent position, so that position cancels from their difference.

The assumed full second moment and bounded positive K_epsilon
make every conditional second moment finite at every output.
If a dimension lift is used, TRP correctly requires rebuilding
the entire native law rather than identifying projected posteriors.

## 2. Finite-channel removal and true age weights

The selected channel is genuinely a constant-rate eta reset.
Subtracting a_*(Pi_eta-Id) leaves a positive jump mechanism and
its induced canonical drift. It would be incorrect to assert
that the residual row is even; TRP does not do so.

For a deterministic leg age a, conditioning the full marked
construction on zero selected resets yields exactly the residual
continuation. The density e^(a_*a)1_(N_a-N_0=0) has expectation one.
It retains the dependence of the actual trajectory on reset times.
Therefore the residual fresh-product moments are bounded by
e^(a_*H) times the NML moments. Its bounded-feature generator
differs by the explicitly bounded finite reset term, and its
quadratic jump measure is smaller. TRP5--6 are valid without a
residual ellipticity or evenness assumption.

In the last-reset decomposition, the parent at t-a has its actual
ordinary law. A reset contributes a_* da and no subsequent reset
contributes e^(-a_*a); the intervening continuation is residual.
Hence the total mass of the component with a last reset in (t-h,t)
is alpha_h=1-e^(-a_*h), and w_h integrates to one. The complementary
no-reset continuation starts from the actual law at t-h and has
mass e^(-a_*h). This verifies TRP7--8, including the TRUE rate,
the normalized component and all old histories. It is not the
artificial h^(-1) recent-source population.

## 3. Young residual Gram estimate

For Z_a=int_0^a V_s ds, the residual product-start p moment gives
E|Z_a|^p<=Ca^p. At a<=c_0 epsilon, Markov's inequality leaves a
fixed fraction of paths with |Z_a|<=epsilon; Student translate
comparability then proves TRP10.

The bounded-feature martingale decomposition gives
E|beta(V_a)-beta(V_0)|^2<=Ca. In the first term of the stated
two-term decomposition, Holder uses exponents p/r and p/(p-r).
Bounded beta upgrades its L2 increment to an L^q increment for
q>=2 at cost a^(1/q)=a^(1-r/p). The other factor uses the
p-th displacement moment. The second term costs
(a/epsilon)^theta, with r+theta<p. Thus all exponents in TRP11
are correct and its conditioning is only on pre-receiver initial
history; no future path is frozen.

Taking a<=h=c epsilon and epsilon<=1 bounds the errors by
C(c^alpha+c^theta). A fixed sufficiently small c therefore
works for the finite compact test family at every epsilon.
Multiplying each conditional estimate by its OWN noisy mass
before integrating parent positions and reset ages proves the
same matrix floor for nu_h. This averaging does not presume a
spatial density or a lower mass on individual parent fibers.

The compact receiver block is strictly positive because affine
polynomials cannot vanish on an open ball. Testing on
(-b dot z,b), then taking z to be the actual conditional mean,
gives TRP13. It is only a covariance LOWER bound; no missing
unbounded conditional upper moment is used.

## 4. Student chi-square and the coupled marginals

For a small translate delta, fundamental theorem of calculus,
the relative gradient bound and comparability of unit translates
give chi-square at most C|delta|^2. For a large translate,

    K_1(u)/K_1(u+delta)<=C<delta>^r

bounds int K_1(u)^2/K_1(u+delta) by C<delta>^r. This verifies
TRP14 over all translations with no unhandled mark or output tail.

For each a, the first coupled path keeps the old parent's actual
velocity and follows the full law, so its endpoint marginal is
exactly mu_t. The second path shares only the parent position,
draws the actual eta receiver and follows the residual law,
so its endpoint marginal is exactly nu_a^t. The path difference
is bounded by a times the two path-velocity suprema. The first
moment estimate is taken under the ordinary complete path, not
uniformly conditional on an arbitrary old velocity; the second
uses the fresh residual product estimate. Thus the j=2,r bounds
in TRP15 hold.

At each output, Cauchy--Schwarz with positive weight K_new gives

    (E K_old)^2/(E K_new)<=E(K_old^2/K_new).

After integration, Tonelli and TRP14--15 yield TRP16. Crucially
m is the SAME ordinary endpoint density for every value of a.
Convexity of 1/x therefore permits age averaging with the true
w_h and proves TRP17. This is an integrated rare-output payment,
not an unsupported pointwise likelihood comparison.

## 5. Transfer to the unchanged ordinary covariance

The exact ordinary posterior weight of the component nu_h is
w(y)=alpha_h n_h(y)/m(y). Total covariance is the sum of the
component covariances and a nonnegative between-component term.
Thus Sigma_mu>=w Sigma_nu>=c_G w Id, with no change of ordinary
prior or field. Matrix inversion and TRP17 give

    int m tr(Sigma_mu^(-1))
      <=d/(c_G alpha_h)int m^2/n_h<=C/alpha_h.

On the declared positive-age strip h=c epsilon<=tau and
alpha_h is comparable to h, proving the C/epsilon rate.
For the remaining bounded range of epsilon, if desired, use
h=min(c epsilon,tau/2); the same argument changes only the
allowed tau-dependent constant. Thus no small-width asymptotic
is confused with a boundary-at-birth statement.

A positive ridge decreases the inverse matrix, so the uniformity
in zeta>=0 is justified. The same normalization works per original
nonzero color fiber because all fresh-product moment constants
scale with that original mass. No aggregate fidelity is divided
by a rare-color probability.

## 6. Determinant interpolation and exact criticality

NPB's unridged positive determinant estimate applies to the SAME
ordinary full-law spacetime tensor and this raw Student convolution.
The true endpoint and natural-drift budgets are unchanged; spatial
convolution does not increase them. It is uniform in epsilon.

Arithmetic-geometric mean gives
(det Sigma)^(-1/d)<=tr(Sigma^(-1))/d. Cauchy--Schwarz between
m^(1+1/d)(det Sigma)^(1/d) and m(det Sigma)^(-1/d)
therefore yields

    int m^(1+1/(2d))<=C epsilon^(-1/2).

The exponent is correct. Taking the corresponding L^q norm and
Holder on a fixed time strip times a radius-epsilon spatial ball
gives the exponent
d(1-1/q)-1/(2q)=0, q=1+1/(2d). It supplies no positive matching-scale
spatial concentration power.

Likewise the displayed translation comparison at a general age
has cost h^(-1)[1+(h/epsilon)^2+(h/epsilon)^r], optimized at
h comparable to epsilon. The Gram argument also uses that scale.
This is a limitation of this particular certificate, not a general
impossibility result for longer chronology.

## Final scoped assessment

The residual conditioning, age normalization, compact Gram,
chi-square marginal comparison, ordinary covariance mixture and
critical determinant conclusion are all supported. No repair to
the frozen mathematics is requested. The exact new supported
estimate is the ordinary positive-noise inverse covariance bound
C/epsilon, uniform in a nonnegative ridge.

The remaining target-facing obligation is to improve the critical
zero-noise rate or use a different signed native source/pressure
mechanism. The estimate does not by itself establish density,
same-clock two-color overlap, or the authoritative Holder claim.


## Version 2 rebind: explicit positive-age range

This addendum binds the audit to TRP26 version 2, blob
cfadade980cda049c7476be1e81c34a38b7079bf. I read the complete new version
against the audited v1. The mathematical change is the explicit choice
c<=tau/2 after fixing the young-leg constant, so h=c epsilon lies within
the available positive-age interval for EVERY 0<epsilon<=1. The choice
only reduces a fixed structural constant and preserves all preceding
Gram and chi-square estimates. The header and appended version history
record that clarification. All other proof formulas and conclusions are
unchanged. The retained small-epsilon wording in Section 5 is harmless
because the stronger choice in Section 3 already covers its requirement.

Verdict remains NO_GAP_FOUND in the complete scoped ordinary-law theorem.
The critical C/epsilon loss, exact original law, full natural tail,
residual drift, true rate a_*, both physical endpoints, and absence of
a zero-noise density or communication conclusion are unchanged.

Preserve the v1 audit b3ea8b45dcb98db95943cdd7b6353452d5252475 separately.
This rebind was performed after reading the supplied exact v2 blob.
