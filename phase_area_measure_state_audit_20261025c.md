# Independent audit of the phase-area measure-state transfer

Date: 2026-10-25. Reviewer: `/root/phase_selection/audit_pas`.

## Identification, provenance, and verdict

CANDIDATE_VERSION: complete source `phase_area_measure_state_20261025c.md`,
initial frozen Git blob `e8ecbcfdcb18034d75b34c14b4aa81ea04b2a106`, verified
from the local source before this review. The revised PMS4 source has
Git blob `b69b152f75533bd63c6c1373a9ecca55f3329206`; its changed section
was inspected in the narrow recheck below.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: a separate LLM worker from the author,
assigned to review PMS after completing the PSM audit. Read the complete
candidate. Dependencies inspected in full were
`global_phase_area_barrier_20261025b.md`, blob
`1aaa2706ac10b9120878b42fcd16ebc6d07c99fb`, and the PSM source initially at
`742c106273284264135fc3968dbca38cf922b1a8`, with its endpoint-clarified
revision `1bf4b3e110c9c44a5d50c37ec4971c46b7db6634` checked separately.
No new subagent, numerical certificate, or formal proof system was used.
No source or shared checkpoint file was edited by this reviewer.

SCOPE_CHECKED_AND_NOT_CHECKED: PMS1--PMS4 and the scope conclusions in
PMS5, for the stipulated actual conservative transition family and
conditional-iid simultaneous-tail construction. The coefficients must be
the deterministic own-coordinate rule specified in PMS1. Integer beta>=2
and the GPA population restriction are retained. Positive h is used for
the bounded optional-projection argument. Unregularized inequalities are
understood as extended-value monotone limits, and integrability must be
available wherever a finite supermartingale assertion is desired. The
actual semigroup construction is an input; no new raw measurable-kernel
martingale problem is constructed here. There is no spatial-rank selection
or projected-occupation conclusion.

VERDICT: **NO_GAP_FOUND** in this stated auxiliary scope.

ISSUES / PRECISIONS: the PMS4 conditional-iid proof is naturally written
for an initial probability law and the same nonanticipative own-coordinate
killing rule applied to each coordinate. General finite initial mass is
handled by degree-N homogeneity. If different coordinate-specific rules
are allowed, conditional survivor laws need not be identical and their
product expectation is not a single J_h. The displayed unconditional
inequality PMS4.1 nevertheless has the direct domination proof in Section
5 below, without that ambiguity. These are scope/normalization
clarifications, not a failure of the claimed contraction. The exact
posterior-selection factors are algebraic upper charges; no uniform
bound as cell masses vanish is proved or implied.

## 1. Positive mixture, convexity, and exact degrees

For integer beta>=2, the Gaussian integral for det(M)^(-beta/2) uses a
beta-by-2 real matrix Y and the positive weight exp(-tr(Y C_h Y^T)).
Almost every Q=Y^T Y is positive definite. Completing the square in the
phase center b in R^(2d) gives

    exp[-tr(Q S(z_1,...,z_N))]
      =(N/pi)^d(det Q)^(d/2)
        integral_b product_i exp[-(z_i-b)^T(Q tensor I_d)(z_i-b)]db.

The normalization follows because the Gaussian b integral has value
(pi/N)^d(det Q)^(-d/2) after extracting the centered scatter factor.
Tonelli therefore represents J_h(mu) as a positive integral of
`(integral g dmu)^N`, with 0<g<=1 and weights independent of mu. This
proves convexity and degree-N homogeneity of J_h. Measure domination
monotonicity also follows immediately from its original nonnegative
N-fold integral; it does not require the Gaussian representation.

For m=mass(mu)>0,

    Psi_h(mu)=m^(1-N)J_h(mu)=m E_(mu/m)^N F_h.

At each feature this is the perspective of the convex scalar function
r^N. Explicitly, in a mixture of mu_1 and mu_2, normalize by its mixed
mass and apply scalar Jensen with weights proportional to the two
masses. This proves convexity of Psi_h and degree-one homogeneity. The
zero measure extension is consistent because, at h>0,
0<=Psi_h(mu)<=||F_h||_infinity mass(mu).

The monotonicity C_h increasing in h, established in PSM, makes F_h and
both functionals increase as h decreases to zero. Pointwise increasing
limits preserve the extended-valued convexity and homogeneity. No
Gaussian matrix-rank assertion is being made at noninteger beta: Holder
can bound some real-exponent moments but does not prove the exact
functional convexity or contraction being used here.

## 2. Conservative marginal evolution

First let mu be a probability measure. Start the actual N-particle tail
coupling with iid initial law mu and use the same own-coordinate
coefficient rule. Conditional on the common clock, the coordinate states
are iid with common law mu_t^clock; their unconditional marginal is
mu P_(s,t). Thus bounded continuity of F_h, or its positive representation,
permits Jensen in the random probability measure:

    Psi_h(mu P_(s,t))
       <= E Psi_h(mu_t^clock)
        = E F_h(S_t)
       <= E F_h(S_s)=Psi_h(mu).

The second inequality is the actual coupled supermartingale proved in
PSM, not a pointwise independent-coordinate generator calculation. For
probabilities J_h=Psi_h. For a general finite measure of mass m, a
conservative transition preserves m; scaling the probability argument
by m or by m^N gives the two contractions in PMS1.2. Zero initial mass
is trivial. Monotone convergence then proves the corresponding
unregularized inequalities; a finite initial right side ensures a finite
later one.

This step would not be justified for a joint coefficient rule depending
on other particle coordinates: conditional iid could then fail, and the
marginal need not be the stipulated own-state transition family. The
source correctly excludes that use even though PSM's pointwise coupled
estimate permits such broader predictable coefficients.

## 3. Common-clock optional projection and stopping times

Let F_t be the full coupled filtration and G_t its usual augmented
common-clock subfiltration. At deterministic times, conditional iid
gives

    Y_t:=Psi_h(mu_t^clock)=E[F_h(S_t)|G_t].

Since G_s is contained in F_s,

    E[Y_t|G_s]
      =E[E[F_h(S_t)|F_s]|G_s]
      <=E[F_h(S_s)|G_s]=Y_s.

Thus the optional projection is a bounded G-supermartingale for h>0.
Furthermore E Y_t=E F_h(S_t) is right-continuous in t by bounded
convergence and the cadlag joint paths. With the usual G augmentation,
the standard right-continuous supermartingale version is therefore
available, and bounded optional sampling applies.

The stopping-time conditional-iid statement deserves its own check.
For a discrete G-stopping time tau, condition separately on each event
{tau=t_j}, which is G_(t_j)-measurable; the deterministic-time product
identity gives conditional iid given G_tau. For general bounded tau,
choose discrete tau_n decreasing to tau. The right-continuity of the
coordinate paths gives convergence of bounded continuous coordinate
tests at tau_n. The usual filtration property gives
G_(tau_n) decreasing to G_tau. Conditional-expectation convergence then
passes the product identity to tau. Products are bounded, so this can
be done for any finite collection of bounded continuous coordinate
tests, which determines the joint conditional law.

Equivalently, condition on the entire common clock: a G-stopping time
is fixed under that conditioning, the particles are functions of
independent private marks and initial samples, and their past state
laws depend only on the clock up to the selected time. This is precisely
the nonanticipative own-coordinate construction stipulated by PMS.

Consequently, at common-clock stopping times, the right-continuous
version can be identified with the phase-area functional of the
conditional probability law, not merely with unrelated deterministic-time
versions. A particle-position stopping time normally reveals private
marks and does not have this argument. A current spatial-rank filtration
cannot be substituted for G without proving a new conditional-law result.

## 4. Partition algebra and posterior-selection cost

For a finite decomposition mu=sum_j mu_j, expand its N-fold product.
All cross-label terms have nonnegative integrands. Keeping just the
same-label tuples proves

    sum_j J_h(mu_j)<=J_h(mu).

On the other hand, degree-one convexity implies subadditivity:
apply convexity to the average of the K measures and then multiply
by K to obtain

    Psi_h(mu)<=sum_j Psi_h(mu_j).

For nu<=mu with mass(nu)=p mass(mu), p>0, domination of J and exact
normalization give

    Psi_h(nu)<=(p m)^(1-N)J_h(mu)=p^(1-N)Psi_h(mu),
    E_(nu/(pm))^N F_h<=p^(-N)E_(mu/m)^N F_h.

For the finite partition, p_j>=p_min implies
p_j^(1-N)<=p_min^(1-N). Substituting in

    sum_j Psi_h(mu_j)=m^(1-N)sum_j p_j^(1-N)J_h(mu_j)

and using the same-label inequality proves PMS3.4. In particular the
equal-mass charge is K^(N-1). These formulas are exact in their
normalization powers and retain their extended-value meaning at h=0.
They are pathwise algebraic statements, so random G_tau-measurable
partitions cause no further difficulty after conditioning on G_tau.

The exact-location conditioning example is also valid. In one dimension,
take spatial uniform probability on [0,1] and an independent bounded
truncated-Gaussian velocity law. Its N-sample inverse-area moments are
finite for beta<N-2, which follows from the stipulated GPA population
restriction. Higher dimensions can be obtained by independent product
coordinates: the total 2-by-2 scatter is a sum of positive semidefinite
coordinate scatters, so its determinant dominates that of the first
coordinate. Thus the prior can be spatially absolutely continuous and
have finite energy in every stated dimension. Conditional on exact
position x, every sampled position equals x, A=0, and Delta=0. The
posterior unregularized energy is infinite. This is zero-mass-fiber
conditioning, not a positive-mass submeasure contradicting PMS3.3.

Starting a new actual coupling from a selected posterior is permitted
only after specifying that new joint future. Immediate energy
contraction starts from its charged posterior energy; alternatively
PSM's positive smoothing delay can be paid. Neither operation proves
that current rank-selected paths inherit the old coupling's energy.

## 5. Killing: unnormalized energy and probability conventions

For an initial probability law and the same own-coordinate killing
rule in every coordinate, define mu_t^clock,kill as the conditional
subprobability measure of its surviving state. Conditional iid of the
private coordinates gives

    E[F_h(S_t) product_i 1_{i survives to t}|G_t]
          =J_h(mu_t^clock,kill).

The common product-survival test is the original positive joint test
killed at its first coordinate death. PSM makes it a supermartingale,
provided pre-death characteristics are unchanged. Convexity of J_h
then gives the stated unconditional killed contraction. For initial
mass m different from one, multiply the probability calculation by
m^N; its product-survival expectation itself has the corresponding
m^(-N) normalization. This is why no degree-one perspective appears
in the conditional product identity for survivor subprobabilities.

There is also a simpler proof of PMS4.1 which needs no identical-rule
interpretation of that joint paragraph. A genuine killed evolution of
the same one-coordinate process satisfies measure domination

    mu P_(s,t)^kill <= mu P_(s,t).

Therefore

    J_h(mu P_(s,t)^kill)
       <=J_h(mu P_(s,t))<=J_h(mu).

The first inequality is measure monotonicity, and the second is PMS1.2.
This works for every finite initial measure and any specified killing
that only deletes trajectories from the conservative process. It does
not permit modifying the surviving trajectories' characteristics.

The factor mass^(1-N) in Psi_h is not monotone under loss of mass. Hence
the J_h argument cannot be divided by the new survival mass to obtain
a contraction for Psi_h; doing so incurs the precise type of charge
already calculated in PMS3. A common G-stopping death is a special
case: conditional masses are zero or one for probability initial data,
so conditional J_h and Psi_h coincide there. That exception does not
justify arbitrary per-particle survival normalization.

## 6. Exact permitted conclusion

The conservative actual marginal transition contracts the stated
integer-exponent iid energy, and the corresponding probability-law
functional is a bounded supermartingale under common-clock observations
at positive regularizer h. Killed evolution contracts its unnormalized
N-homogeneous energy. These are positive measure-state consequences
of the actual coupling, with the necessary own-state and filtration
hypotheses explicitly retained.

Turning discarded cross-cell tuples into local degree-one posterior
energy requires the factors p_j^(1-N). The proved contraction does not
sum them uniformly as cell masses vanish, and it gives no conditional-iid
claim under general particle or spatial-rank observations. The source
correctly leaves that additional selection mechanism unresolved and
does not promote the auxiliary result to an occupation or Holder proof.

## 7. PMS4 revision recheck

The author revised only PMS4, yielding source blob
`b69b152f75533bd63c6c1373a9ecca55f3329206`. Direct inspection confirms that
the measure-domination proof now establishes PMS4.1 first, with no
probability normalization ambiguity. The supplementary joint proof then
explicitly starts from a probability law, applies the same nonanticipative
own-coordinate killing rule to each coordinate, and extends to finite
mass by degree-N homogeneity. These changes implement precisely the
proof and normalization conventions checked in Section 5. The revised
complete auxiliary source retains verdict **NO_GAP_FOUND**, with the
filtration, integer-exponent, and no-selection-closure limits above.
