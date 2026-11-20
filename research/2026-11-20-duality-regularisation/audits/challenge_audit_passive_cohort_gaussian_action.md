# Independent audit of the passive-cohort physical Gaussian action

Date: 20 November 2026. Reviewer: `/root/native_challenge`.

Reviewed the COMPLETE current PCA34 version 2,
`notes/duality_passive_cohort_gaussian_action_and_spatial_gate.md`,
exact blob **3710d0e6cea1ad431bf78085cb535ef008c943ba**. Version 1
is separately preserved at **bf9c38ce90c06044bf4856179254c2be683aad0d**.
Read completely at this audit the actual ODP32 source
**9edd85a43b8cd33bbb186cfeefc1c6de509875ac** and ZDH32
**5fcd0ff1ad0dec78abb7b96852d4e9f9d7622c78**. This review covers
the finite-stage Markov premise as well as the affinity algebra.

**Verdict: NO_GAP_FOUND in the stated genuine finite-stage law and
scalar native passage.** The original-position communication lower
bound remains open, as the candidate expressly states.

## 1. The needed Markov family is available at the declared stage

ODP Section 4 realizes its law by a full additive constant-ell kinetic
stable process and finitely many independent annular proposals.
After freezing the deterministic self-consistent flow M, its accepted
row q_M is a Borel function of current time/state/mark. Its dependence
on the earlier marginal flow is then a fixed deterministic parameter,
not dependence on an immutable entrance label or a future random
path. Interlacing the state-only acceptance decisions with the
independent baseline therefore defines a common time-inhomogeneous
Markov kernel from any deterministic current state.

PCA correctly does not re-solve a feedback fixed point after changing
the initial state, splitting the two cohorts, or removing a finite
Gaussian band. A strict fraction of the additive stable baseline has
the common Gaussian variance-mixture representation. Removing one
finite Q band leaves the same fixed acceptance rule and another
additive baseline, hence an actual residual Markov propagator. Its
row need not satisfy the original source inequalities: it is used
only in the exact last-jump decomposition, not as a new native law.

The construction is specific to this actual finite stage. It does
not establish Markovness for an arbitrary predictable-history law
or a limiting rough martingale problem. PCA retains this distinction.

## 2. Native passive-label approximation and the literal classifier

The own-height expectation bound applies at the honest stopped
state, including its true exit value. Jensen for the decreasing
convex power feature gives PCA4. On a live point with own feature
g_I, the sum of the two absolute label errors is at most
`2(1-g_I)+epsilon`, using `g_0+g_1<=1+epsilon`. Removed passive
mass contributes at most the actual exit probability. This proves
PCA5 with its stated integral, rather than half-integral, TV norm.

The Hellinger continuity estimate follows by inserting and subtracting
one square-root factor and using Cauchy--Schwarz; each cohort mass is
at most one. The resulting PCA6 is consequently valid after the
source-box index limit at fixed native parameters.

The stronger version-2 bound also checks directly. For the classifier
`Ihat=1_(W_j>=1/2)`, any live error forces

    H_I >=(1/2-c0 alpha)/alpha,

because the exact native field has `G_I>=-c0 alpha` and `E_j>=0`.
The original own-height first moment therefore bounds its decision
error, with the entire exited mass charged separately. If e0,e1 are
the errors on the two decision sets, the affinity is bounded by

    sqrt(e0[p1-e1])+sqrt(e1[p0-e0])
       <=sqrt((e0+e1)[1-e0-e1])<=sqrt(e0+e1).

Here p0+p1=1 are the immutable anchor probabilities. This yields
PCA6a--c without a power-feature or cap diagonal. It does not assert
a source inequality for the conservative continuation after exit.

## 3. Last-jump Duhamel and the distributional gain

For a finite band B, its independent constant-rate compound Poisson
component has rate lambda_B and transition P_B. Sorting paths by
their last B jump gives the displayed exact measure identity PCA7:
before that jump the full process is retained, and after it only
the no-B residual propagator acts. This is the correct last-jump,
rather than first-jump, orientation.

Affinity is jointly concave and homogeneous, including for singular
measures, and increases under a common Markov kernel. Applying both
properties to PCA7 gives, for every s<t,

    exp(lambda_B t)h(t)-exp(lambda_B s)h(s)
       >=int_s^t exp(lambda_B u)lambda_B H(P_B nu(u))du.

Thus the left-hand function minus the integral primitive is
nondecreasing. Separately, the full Markov family makes h itself
nondecreasing. Its distributional derivative is a nonnegative
measure and dominates
`lambda_B[H(P_B nu)-h]dt`. Concavity inside the mixture P_B gives
PCA8 with the individual Q gains. Each such gain is nonnegative by
the same Markov data processing.

Increasing finite Q bands is legitimate because the physical nu_i
and h are unchanged across the estimates. Only the auxiliary residual
propagator changes. Monotone convergence against the fixed measure
dh yields PCA9 and hence the all-scale gain bound by h(T)-h(0).
No differentiability or Lebesgue density of the physical phase law
has been used.

## 4. Spatial consequence and preserved limitation

For a fixed velocity core and a Q band comparable to its squared
radius, every shifted Gaussian velocity kernel has a common Gaussian
lower bound. Disintegrating the core measures over their arbitrary
spatial marginals therefore proves PCA10; singular spatial measures
are handled with the common dominating marginal rho_0+rho_1.
PCA11 follows by the finite-band gain inequality and rearrangement.

This supplies an upper bound for a time-retaining spatial affinity.
It does not supply the positive lower bound needed to contradict
the two persistent native cohorts. In particular weak convergence,
common support, or overlap after a separate phase observer cannot
replace such a lower bound. ZDH16 already identifies the corresponding
original-position common-part gate. PCA9 adds a genuine all-scale
physical velocity affinity action on the actual Markov construction;
it must not be inserted as though it were the different FCH observer
and arithmetic-height action.
