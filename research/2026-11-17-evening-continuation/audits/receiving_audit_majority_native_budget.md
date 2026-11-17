# Independent audit of the common-bit majority budget

Date: 2026-11-17 UTC. Auditor: `/root/receiving_exit`.
Candidate: **MAG28 v1**, `notes/product_majority_native_budget_and_sharp_modulus_tradeoff.md`,
Git blob `5fca5f6b5f4b78c983b47342c5efaa8230b522d4`.
Verdict: **NO_GAP_FOUND in the stated native-budget and calibration scope.**
This is not a resolution of the small/continuous receiving debit, the
Gaussian common-flow problem, or the original Holder target.

## 1. Conditional law and exact polynomial calculus

The product is taken after fixing the ORIGINAL immutable bit I. This
is the necessary conditioning: the k paths are then independent under
one fixed probability law, and the fixed initial factor pi_i^(1-k)
in the unnormalized formula MAG3 is correct. No normalization by
present survival or live-label masses occurs.

For k=2m+1, differentiating the Bernoulli-majority polynomial with
respect to coordinate j gives the probability that exactly m of the
other 2m Bernoulli variables succeed. It is nonnegative, at most one,
and independent of the j-th coordinate. Under I=0 the event is
contained in the union, over subsets of m other coordinates, that all
their trials succeed. Taking expectation and using conditional path
independence bounds it by binom(2m,m) delta_0^m. Under I=1 the same
argument uses failures. The own-error bound uses subsets of m+1
coordinates and has the stated binomial coefficient.

The time-left-limit version causes no additional conditioning. The
uniform deterministic-time L1 bound passes to the left limit by
bounded convergence. In the CPB setting the process has no jump at a
fixed deterministic time; its jumps are actual phase jumps with a dt
Levy compensator, and true-stop freezing does not introduce a new
label reset.

The affine-in-each-coordinate property removes every one-coordinate
Ito jump remainder exactly. Different independent blocks have no
simultaneous nonzero jumps: each block has a countable jump set,
independence allows conditioning on that set, and the other block
has zero probability of a jump at each fixed time. Equivalently one
may use the finite-annulus exhaustion described in the candidate.
The martingales have no continuous parts. Thus MAG7 is the exact
semimartingale formula, rather than a first-order approximation.

## 2. Random measures, brackets, and native paired curvature

For the finite-variation estimate one first bounds

    TV(A_G) <= sum_j integral a_j(F_{t-}^{not j}) d|A_j|(t).

Conditional on I, the entire random measure d|A_j| is independent of
the other k-1 paths. Tonelli and disintegration of its expected
measure in deterministic physical time therefore give

    E_i integral a_j d|A_j|
       = integral E_i[a_j(F_{t-}^{not j})] E_i[d|A_j|](t)
       <= binom(2m,m) delta_i^m A_i.

This is valid even for singular continuous finite variation. No
unproved pointwise drift-density bound is used.

At a block-j jump, Delta G=a_j Delta F_j. Using a_j^2<=a_j and the
same independent-random-measure argument against the quadratic jump
measure yields the second MAG8 estimate. This also proves square
integrability of the asserted martingale remainder. Summing the
conditional estimates with the ORIGINAL pi_i is correct. If only
unconditional one-copy bounds are supplied, the explicit division
by pi_i is required; MAG28 retains it.

For paired curvature, affine dependence on f_j gives both exact
identities in MAG11, including the centered second finite difference.
The full row and all positive and negative marks remain present.
Multiplication by a_j>=0 permits the same absolute-value bound, and
the one-copy curvature random measure is independent of all other
paths conditional on I. MAG12 follows with no first-difference
cancellation assumption.

The transport identity MAG13 also has exactly the stated single time
derivative: the chain rule produces the sum of the k partial_t f_j
terms, together with their corresponding block velocity drifts. It
does not insert k copies of a derivative acting on the final g.

## 3. Stop and profile scope

The distinction between individually frozen labels and a classical
joint phase profile is essential and correctly stated. Individually
frozen F_j remain independent adapted path functionals conditional
on I, so MAG6--9 remain valid. After one copy stops they need not be
functions only of its current, continued phase. The literal profile
MAG10 is used only before the minimum of the individual true stops.
Restricting a nonnegative curvature or transport integrand to that
joint alive event only decreases the independent individually
stopped estimate. This does not assert independence after conditioning
on joint survival, and it does not discard the true joint receiving
sources.

The physical generator is a sum of block-axis kinetic jump
generators. The proof uses no isotropic stable lower bound in kd
dimensions. Constants depending exponentially on a FIXED k and
fixed original color probabilities are allowed in the theorem as
written. A growing-k use would need a separate uniform constant and
box-error check; MAG28 does not claim that use automatically.

## 4. Fine geometry and the threshold tradeoff

The elementary implication MAG15 is correct. If fewer than m+1
coordinates were at most delta^(1/(m+1)), there would be m+1
coordinates all strictly larger than that value. The event that all
those Bernoulli trials succeed has probability greater than delta,
contradicting G<=delta. Complement symmetry gives the analogous
upper-good statement. The two sets of m+1 coordinate indices
intersect in a set with at least one index.

At that index the original field gap is at least
1-2 delta^(1/(m+1)). Substitution into the original sharp modulus
gives, for fixed k, the lower separation of order

    exp[-C delta^(1/(m+1))/alpha].

The equal-coordinate vectors t and 1-t show that the root of delta
is intrinsic to this algebraic inference. This example is used as a
modulus diagnostic, not as a PDE solution or target counterexample.

At a polynomial logarithmic observation floor R=L^(-K), the
guaranteed Gaussian separation argument therefore requires
delta^(1/(m+1)) of size at most alpha log L. Taking the corresponding
delta of size (alpha log L)^(m+1) cancels the alpha^(m+1) improvement
when the budget is divided by the gray threshold. The resulting
inverse power of log L is not a positive power of alpha. The
candidate correctly refuses to insert the amplified numerator while
retaining the original one-copy threshold geometry.

This calibration is a limitation of that geometry-plus-mass proof.
It is not a lower bound on the actual posterior-weighted receiving
debit. In particular, other ordinary copies at a true receiver can
provide additional Hellinger factors; controlling those factors over
the whole backward covariance strip is a further task.

## 5. Joint reference padding

The final source paragraph has the stated scope. One joint evolving
reference is enough to pad the two nonfactorized majority colors.
On the k-block phase, the reference lower bound is c^k times the
product reference base, so the same pointwise RPS calculation gives
C^k p epsilon^(p/2-1). It does not require epsilon^(-k).
The product nominal reference solves the sum of the independent
nominal block generators. This exact reference cancellation concerns
its generator, and does not replace any actual state-dependent row.
All k native block sources and their observation clocks remain.

The immutable conditional-color product does factor at deterministic
product observations. The majority live-color decomposition usually
does not. MAG28 explicitly preserves that distinction and does not
infer an endpoint product formula from the gradient estimate.

## 6. Conclusion and exact remaining obligation

No repair is requested. MAG28 establishes the amplified native
semimartingale, paired-curvature, and transport budgets under its
stated one-copy assumptions, together with the exact threshold
tradeoff. Its use in SGC still requires a true receiving-posterior
estimate or a complete signed cancellation that is valid at every
covariance age, includes stop overshoots and continuous exits, and
uses the unchanged shared-bit law.

Relevant inputs were checked against CPB v2
`9c264371414cff9e6206dfe9c9abb6c36147c00d`, LLS28 v2
`12f94bb7bb1c9c144cc4ff0fc75151c92c8faba0`, NFI28 v1
`040f8c6b715545b29c935fd4468f87581242210e`, and EPT28 v2
`26f10ae6d60fdf826302cda310551bfc3f53124a`.

Fixed research window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
