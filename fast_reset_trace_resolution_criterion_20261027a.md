# A precise qualitative fast-reset trace criterion for the unrestricted target

Date: 2026-10-27. Author: `/root`.
Status: complete conditional assembly of the audited LSP, FGR, FRF, FMCa and FSD
results. The trace premise below is OPEN. No unrestricted Holder theorem
or admissible counterexample is asserted.

Sources read in full for this assembly:
`limiting_spatial_label_partition_20261027a.md`,
`finite_gaussian_reset_equivalence_20261027a.md`,
`fast_reset_actual_random_flight_coupling_20261027a.md`, and
`fast_reset_martingale_cancellation_20261027a.md`, and
`fast_reset_free_semigroup_duhamel_20261027a.md`.
Their separate reconstruction files are retained. The exact target is
`launch_message.txt`, with its unchanged marker copy in `checkpoint.md`.

## FRTC1. The law to which the premise applies

Fix one parameter tuple in the exact target and put sigma=2s. If that
estimate fails, LSP constructs an ACTUAL conservative predictable kinetic
law P, with X'=V, no continuous velocity martingale, zero symmetric-
truncation drift, and an increment-even original velocity jump compensator
between positive structural stable bounds. It also constructs a nontrivial
immutable initial binary tag I and one Borel chi(t,x) satisfying

    I=chi(t,X_t), dt tensor P-almost everywhere.

The two initial tag masses are positive, the initial positions lie in one
compact set, and the initial velocity law has a fixed positive moment.
These are part of LSP's compact full-annulus launch, not assumptions about
an arbitrary phase density or a Markov projection. Restrict to a fixed
finite horizon [0,T] and choose any positive observation interval [t0,T].

For EACH finite q>=1, use exactly FGR's equivalent change of law to add
receiving-velocity resets with deterministic compensator

    q gamma_q(u)du dt,     gamma_q=N(0,q Id).

Call this law Q_q. Its original predictable stable component remains in
place, and its joint initial tagged law is unchanged. The same chi remains
exact under Q_q. The resets are actual events, not fictitious convolution
of an evolved velocity prior. The total auxiliary generator is not claimed
to belong to the original increment-even target class.

Let U be uniform on [t0,T] and G a standard spatial Gaussian, both independent
of the path and of each other. Define the Gaussian-observed binary risk

    R_q(r)=E_(Q_q) Var(I | U,X_U+rG),       r>0.

This is an observation functional, not a claim that the ACTUAL unsmoothed
position has a density. Physical time U is observed exactly.

## FRTC2. The open premise needs no structural rate or uniform exponent

The following qualitative statement for the particular LSP law would be
sufficient to exclude it:

    There exist q_n->infinity and r_n->0 such that
          q_n^(1+1/sigma) r_n ->infinity,
                         R_(q_n)(r_n) ->0.              (TRACE)

The sequences may depend on this one law P and its chi. No convergence
rate is required. A special sufficient case is r_n=q_n^(-kappa), with
ONE law-dependent kappa in (0,1+1/sigma). This expands the earlier
kappa<1 criterion by using FSD's actual-law Duhamel comparison. The earlier
version is preserved in commit169fe39e8e4c549446d5010c072123c30b248407.

There is NO need here for a bound uniform over every admissible process,
every Borel partition, or every fixed parameter tuple. Proving (TRACE)
for every possible LSP failure law would nevertheless prove the structural
target estimate, by contradiction.

Equivalently, it suffices to produce Borel predictors g_n(t,y) with values
in [0,1] and

    E_(Q_qn)|I-g_n(U,X_U+r_n G)|^2 ->0,                  (PRED)

with the same sequence conditions. The implication (PRED)->(TRACE) is the
defining minimizing property of conditional expectation. Conversely, the
conditional mean of I given the observation is such a predictor on the
standard Borel observation space, with squared error exactly R_q. The
predictors may depend on n and the law; they need not be chi evaluated
at a noisy point.

## FRTC3. Proof that (TRACE) resolves the fixed-tuple failure

FRF's free random flight has, at positive physical times, tagged position
laws converging in total variation to the two initial position laws
convolved with N(0,2t Id). Their common mass on a fixed ball has a strictly
positive lower bound c_*>0. The no-reset atom and the initial velocity
flight are paid explicitly in FRF5. This reference lower bound remains
uniform after any further Gaussian observation with variance at most one.

FSD retains the actual original predictable component and uses the free
reset semigroup only as a backward test. It proves, uniformly in physical
time t<=T, the tagged Gaussian-observed L1 comparison bound

    C_T[q^(-sigma)+q^(-1-sigma)r^(-sigma)].

Every free-clock branch is included. In particular the final no-future-
reset edge is the second displayed term; it is not discarded. The original
kernel may read the entire history and tag. Only its even stable upper
bound and the genuine deterministic reset compensator enter this estimate.
The proof does not assume an actual position density or an unconditioned
future coefficient independent of the reset clock.

Writing r_n=q_n^(-1-1/sigma)L_n with L_n->infinity, the comparison error
is at most C_T(q_n^(-sigma)+L_n^(-sigma)), which tends to zero. The binary
risk integrand ab/(a+b) is Lipschitz in the sum norm. Therefore

    liminf_(n->infinity) R_(q_n)(r_n) >=c_*>0.           (MIX)

This contradicts (TRACE). LSP had followed from failure at one fixed
parameter tuple, so exclusion of all its possible failure laws proves the
existence of the structural alpha and C requested at that tuple. Applying
the criterion for every tuple proves the full exact target. This is a
sufficient criterion, not an equivalence for arbitrary predictable kinetic
laws or arbitrary Borel partitions.

## FRTC3a. A sufficiently large fixed prefactor at the critical flight scale

There is a useful further weakening when only contradiction, rather than
vanishing total-variation error, is required. Let C be the FSD comparison
constant including the binary-risk Lipschitz constant, and c_*>0 the free
risk floor just used. Choose a finite L_*>=1 such that

    C L_*^(-sigma) <=c_*/4.

For any noise sequence with r_n->0 and r_n>=L_*q_n^(-1-1/sigma), FSD gives
limsup risk-comparison error at most c_*/4. The free-reference convergence
error tends to zero. Hence the ACTUAL observed risk has liminf at least
c_*/2. It is therefore already sufficient to prove a zero-risk trace at

    r_n=L q_n^(-1-1/sigma)

for ONE fixed L>=L_* and one diverging subsequence. Both L and the
subsequence may depend on the particular failure law. A quantitative
choice is L_*=max(1,(4C/c_*)^(1/sigma)). Any predictor MSE tending to zero
at those scales gives the same contradiction.

This statement does NOT assert vanishing total-variation error at the
critical scale. The allowed nonzero comparison error is made smaller than
the positive reference risk by choosing one sufficiently large prefactor.
The above supercritical TRACE criterion remains a convenient sufficient
version that needs no explicit risk floor; this critical-prefactor variant
identifies the weakest presently paid observation scale for contradiction.

## FRTC4. Why currently established facts do not prove (TRACE)

For each fixed q, exact visibility implies R_q(r)->0 as r->0. Indeed
approximate the bounded Borel chi in L2 of that fixed finite projected
occupation measure by bounded continuous predictors and then let r->0.
The constants and approximants may depend on q. This proves a different
order of limits from (TRACE).

The base law's logarithmic noisy trace, equivalence Q_q~P at each finite
q, positive almost-every-time spatial Frostman exponents, and arbitrary
fast strong coupling to a Gaussian reference do not by themselves commute
these limits. FET and DFP give separately audited measure/path constructions
showing the precise limitations. They omit the original stable and genuine
reset characteristics and hence are NOT counterexamples to (TRACE) with
its full law-specific hypotheses.

The next executable mathematical action is therefore to build predictors
(PRED), or prove a small-error trace estimate directly, using those actual
characteristics. All source/reset/mixed-current terms must remain on the
same evolved law. The covariance-determinant tail approach in PWI and the
macroscopic mixed-copy current in FMC are separate sufficient routes.
Failure to prove (TRACE) does not establish that the target is false.
