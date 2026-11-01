# Independent audit of the history-dependent covariance class

Date: 2026-11-01. Reviewer: `/root/stable_diagnostic/audit_entropy`.

CANDIDATE_VERSION: `stable_diagnostic_history_covariance.md`, HCG1--10.
Final inspected Git blob hash: `6bddc1ec92efc82eb75ed7614a7cd65f95179786`.
This revision explicitly states uniformity on every permitted original
and Palm incoming history, resolving the interpretation qualification.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate-agent reconstruction of
conditional Gaussian realizations, actual Palm insertion, covariance
relative entropy, future mark changes, and initial-time integration.

SCOPE_CHECKED_AND_NOT_CHECKED: The causal class whose non-A covariance
and A-mark schedules use the initial state, q-clock and A times/seeds,
but no non-A Gaussian innovations. Arbitrary initial probabilities
are allowed. This is an auxiliary adapted class, not the unrestricted
state-dependent kernel class of the target.

VERDICT: NO_GAP_FOUND under the stated uniform mark-kernel moment
interpretation. Uniformity should apply to every permitted incoming
history on which either schedule is evaluated (or to almost every
Palm insertion, which is all the integrated gate needs).

## Actual conditional covariance and its comparison

Condition on the non-A clock, initial phase point, A point times and
all A seeds. The matrices A_j and all A marks are then fixed; the
remaining xi_j are still independent standard Gaussians, by the
explicit restriction in HCG1. Thus the endpoint is genuinely Gaussian,
with its stated mean and covariance, rather than merely a process
with a specified predictable bracket. Finite sum q and the upper
matrix bound justify conditional L2 convergence of the non-A sum.

For every vector z in phase space,

    z^T S z=sum_j (L_(t-r_j)^T z)^T A_j
                                      (L_(t-r_j)^T z).

Termwise covariance comparability therefore proves
`lambda_0 S_0<=S<=Lambda_0 S_0`, and the same applies to S' even
when insertion changes every future covariance. The matrix
`S^(-1/2)S'S^(-1/2)` has all its 2d eigenvalues in
`[lambda_0/Lambda_0,Lambda_0/lambda_0]`. Its covariance relative
entropy is the sum of `(z-1-log z)/2` over those eigenvalues, hence
is bounded by a finite dimension/contrast constant. No covariance
commutativity is required.

## Palm coupling and changed means

Use the same ordinary A time/seed Poisson configuration, initial
point and non-A clock for original and inserted evolutions. Add one
independent insertion seed to both latent spaces; the original
schedule simply ignores it. The latent base probabilities are equal.
The inserted schedule is recomputed causally, including all future A
marks and non-A covariance rules. Campbell--Mecke on the A time/seed
configuration identifies its mixture as the actual Palm endpoint law.
No equality to an original translated trajectory is assumed.

Before insertion the schedules agree. With n ordinary A events
between r and t,

    Delta V=w_insert+sum_future(w_j'-w_j),
    Delta X=(t-r)w_insert+sum_future(t-r_j)(w_j'-w_j).

Cauchy--Schwarz for n+1 terms yields exactly HCG5. Conditional on
all point times and the complete non-A clock, the fresh A seeds
remain independent and retain their original law. The uniform
incoming-history moment assumption then implies
`E|w_insert|^2<=M_A` and
`E|w_j'-w_j|^2<=2E|w_j'|^2+2E|w_j|^2<=4M_A`.
Thus the mean-square bounds cost at most a constant times
`E[(n+1)(1+4n)]`, finite uniformly for the Poisson n of mean at most
kappa T. This verifies HCG6 without any initial moment.

If the phrase "conditional bound" were interpreted only as an
unmodified-law almost-sure statement with arbitrary off-support
values, a statement for every deterministic insertion r could have
null exceptional times. One may either require the uniform kernel
bound on the permitted inputs, as intended, or restrict the Palm
estimates to Lebesgue-almost every r using Mecke. The integrated
APG6 assertion is unaffected by null insertion times.

## Product entropy and its direction

Given the latent variables, the original observed law is the sum of
`N(m,S)` and rational velocity noise p_R. For the inserted observed
law use the product

    N(m'+(0,-Delta V),S') x p_R(. -Delta V).

Its sum is exactly the inserted endpoint plus ordinary observation
noise. Its Gaussian mean differs from m by `(Delta X,0)`, so the
relative entropy in the direction inserted versus original equals
its covariance contribution plus
`Delta X^T(S^(-1))_(xx)Delta X/2`.
The rational part is at most `L_R|Delta V|` by the bounded log score.
This proves HCG7 on the product space. Marginalization over the
latent variables and the observation split gives the desired
endpoint relative entropy upper bound. The reference latent law
is equal on both sides, so no unlisted likelihood cost appears.

Loewner inversion gives `S^(-1)<=lambda_0^(-1)S_0^(-1)`, and taking
the spatial principal block preserves this order. Since S_0 depends
only on the clock, HCG6 can first be applied conditionally on that
clock; no false independence between Delta X and S_0 is needed.
STE2's inverse spatial block bound then proves HCG8.

## Age and initial-time checks

Convexity in the Palm-age mixture and

    c_h(t) E_age[(t-r)^2]
      =(kappa/2)integral_0^t l^2exp(-l/h)dl/h
      <=kappa h^2

prove HCG9 with no normalization loss. The full clock remains the
same observed label throughout.

Near zero, the source correctly invokes the universal APG8 bound,
not the accepted-weight cap for an unweighted Palm cohort. Its
integrated cost is O(h[1+log(1/h)]) on `[0,h]` and
O(delta[1+log(1/h)]) on `[h,delta]`. On `[delta,T]`, the bound
is `C_R T+C h^2delta^(-1-1/alpha)`. Choosing
`delta=h^(alpha/(1+alpha))` turns the last term into O(h), verifying
HCG10 and APG6 for the stated class.

## Remaining restriction

The proof handles a real change of future covariance and finite
A marks after insertion. Its load-bearing assumption is the
independence of every covariance/mark schedule from the non-A
Gaussian innovations. Conditioning on a covariance adapted to
those innovations does not preserve independent Gaussian marks.
Nothing in this audit extends the result across that interface or
establishes the unrestricted mathematical target.

