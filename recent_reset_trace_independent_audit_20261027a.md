# Independent audit of the recent-reset projected trace criterion

Date: 2026-10-27. Reviewer: `/root/final_actual_law`.
Verdict: **NO_GAP_FOUND in the conditional criterion and its diagnostic.**
The age-density uniform-integrability premise remains open, and even its
conclusion is fixed-law projected absolute continuity rather than target
closure.

Frozen candidate `recent_reset_projected_trace_criterion_20261027a.md`,
blob `38ae4a4f8b96326663c822f1762f76c40f240730`, was read completely.

## Exact age measure and weak limit

Before the first reset the age is infinity, so the measure nu_h contains
no artificial initial birth. On each path it is exactly the sum of the
time integrals over the first h units after each reset, truncated by the
next reset and the final horizon. There are finitely many resets almost
surely. Right continuity gives the stated post-reset test value at each
one, and the sum is dominated by ||F|| times N_T with expectation qT.
The reset-mark compensator applies because position is continuous at a
reset, so the base variable in F(t,X_t,u) is predictable. Thus the weak
limit is exactly qmu(dt,dx)gamma(du). All original jumps remain present
in the intervening age intervals.

The Radon--Nikodym density of the projected age measure is precisely
h^(-1)P(A_t<h | t,X_t), understood under finite occupation. The total
mass bound qT and the pointwise upper bound 1/h are correct, and by
themselves imply no uniform integrability.

## The Borel-test passage and conditional support

If the displayed f_h are uniformly integrable relative to mu, approximate
a bounded Borel base test b by bounded continuous b_m in L1(mu). For a
fixed cutoff M, the error against f_h mu is at most M||b-b_m||_L1 plus
twice the uniform bound of b times the f_h mass above M. Sending m to
infinity and then M to infinity proves the asserted uniform approximation.
The product with a bounded continuous velocity test is harmless.

For B_psi defined by zero conditional expectation of nonnegative psi,
rho has zero psi-weighted mass over B_psi. Since nu_h is absolutely
continuous relative to rho, the same is true for every nu_h. The paid
Borel-test limit then gives q mu(B_psi) integral psi gamma=0. Strict
Gaussian positivity makes the last integral positive. A countable family
of nonzero tests supported in rational balls gives full support of the
conditional velocity law at mu-almost every base point. This excludes
PSH's hyperplane-supported conditional laws on a singular projected part,
under the stated PSH bounded-test hypotheses.

## The free-reset diagnostic

With no original component, initial V=0 and an independent singular
Frostman position Z, the no-reset part of mu is exp(-qt)dt Law(Z).
After any reset, the position at a fixed later observation time is Z
plus a nondegenerate Gaussian conditional on its clock. The age indicator
is clock-measurable, so every projected nu_h is Lebesgue absolutely
continuous. Testing the fixed null support of Z would give zero for
each nu_h but a positive value for qmu. Hence the premise must fail in
this example. Its common Frostman bounds survive independent translations
and mixtures, exactly as claimed. It deliberately omits the stable lower
bound and is not a counterexample to the requested theorem.

The candidate correctly separates this unpaid projected young-age trace
from fixed-law absolute continuity, uniform density control over changing
laws, and actual overlap of the two conserved tags.
