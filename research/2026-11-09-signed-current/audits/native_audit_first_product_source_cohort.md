# Independent audit of the first product-source cohort

Date: 2026-11-09 UTC. Reviewer: /root/native_regularization.
Candidate: ../notes/first_product_source_cohort_native_ledger.md.
Exact blob: df7c59b45683c4dee3b570780eceb1469e283adc.
Verdict: **NO GAP FOUND under the stated common-family and native-risk hypotheses.**

## Inputs reconstructed

The complete candidate, CBR 5dd3b3572b229db29b7b87e036d95964a0d24507,
OPRT, and the full OPS maximal argument were read. In particular OPS
supplies the genuine maximal bound 4 r(T), not merely an ordinary-time
version at a random source time. The original phase family remains the
same after marking; independent auxiliary marking does not reveal future
phase noise. Strong Markov conditioning is used in that enlarged
past-observation filtration.

## First-event birth and mass

The indicator 1_(S>=s) is the predictable pre-first-event indicator.
Compensation of the actual dominated channel consequently gives
q ds m_s(dx,i) r_ell(v)dv exactly, with X unchanged by the jump.
Its independent product factor survives selection of the FIRST event;
all that selection changes is the incoming m_s. There is no Cox formula
or fictitious independent state-dependent clock.

The identity for the total birth mass p and the union bound
P(S<s)<=p give p>=q Delta(1-p-epsilon), hence FPC5.
Under either conditional tag law the source intensity is still at most q.
Combining P(S<s|I=i)<=q(s-a) with the assumed per-tag velocity tail gives
the stated lower bound on m_s's tag masses. If epsilon+q Delta<=1/2,
both conditional time-s tag proportions are uniformly positive.
This stronger time-fiber statement is necessary when S remains revealed;
total tag balance alone would not suffice.

The conditional spatial moment bound divides the incoming moment by
the same time-s mass lower bound. The new velocity has exactly r_ell,
whose sub-sigma moment is finite. The stated fixed-horizon propagation
uses only the actual upper-stable moment estimate.

## Orthogonal refit at the stopping-time birth

Given (S=s,X_S=x), the product velocity is independent of the tag.
Thus beta_s(x), not the old global phase posterior, is the correct
cohort birth posterior. OPS identifies the original deterministic
future trace with its cadlag version at this actual stopping time.
Orthogonal projection under the TRUE finite birth measure then splits
E[1_E(I-B_S) squared] into the cohort birth risk and the refit
(beta_s-bfine) squared. The maximal 4D estimate pays their sum.
No source-count multiplier is present because at most one event is retained.

## Descendants and the exact risk increment

Conditioning on S=s changes the initial tagged phase measure to nu_s.
Conditional on its receiving state and tag, its future is still the
original Q_(s,t). Thus the subprobability descendant measure
nu_s Q_(s,t) is exactly the restriction of the original law to that
birth cohort. This identifies both the law and its conditioning.

For every deterministic t>=b, comparing its optimal posterior b_s(t)
with the original b(t) gives

    integral r_s(t) ds
       <=E[1_E (I-b(t,Z_t)) squared]<=r(t)<=D.

At earlier times the same argument retains only S<=t. This is an
ordinary-time statement on the actual selected measure, not a
substitution at an unproved random time.

For almost every s, data processing for the common continuation makes
r_s(t) nondecreasing. Applying OPRT to this OWN cohort and integrating
its nonnegative full-row energy therefore gives precisely

    integral [r_s(T)-r_s(s)] ds,

which is nonnegative and at most D. The initial cohort risk is not
discarded with the wrong sign, and the original global risk increment
r(T)-r(s) is not incorrectly substituted for it. OPS on each normalized
cohort gives the maximal bound 4 r_s(T); multiplying by its birth mass
and integrating proves FPC12. Revealing s as an immutable coordinate
permits a common Borel posterior construction before Tonelli.

## Remaining score mismatch

CBR applies at the exact product-velocity birth with an arbitrary
attached admissible row. At positive ages, the candidate does not
assert that the vertical convolution factor survives. For a free
flight of age c, its inherited score direction is grad_v+c grad_x:
this follows directly by differentiating the source velocity in
mu(x-cv)r_ell(v). The same direction commutes with an additional common
convolution.

The zero-copy plane example correctly excludes a uniform pure-velocity
score bound from this product structure alone. Such a bound would
give bounded measure domination under vertical translations; weak
passage would give the same domination for two disjoint affine planes.
The example deliberately lacks the actual positive stable noise and
therefore does not refute quantitative smoothing from that additional
input.

All cohorts retain the true receiving state, original physical time,
original future family and full receiving energy. The positive-age
current/score propagation remains an explicit open obligation.

