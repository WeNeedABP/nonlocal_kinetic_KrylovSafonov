# Independent count-budget audit of the all-mark virtual-birth lemma

Date: 2026-10-26. Reviewer:
`/root/clock_hessian/general_prior_passive`.
Candidate: `all_mark_poisson_birth_color_budget_20261026b.md`, frozen
blob `38a35ca10bfb3119edeacaa32f37ef83885c79f5`.
Verdict: NO_GAP_FOUND in PMB's count, product, envelope and finite-generation
arguments under its stated original marked-channel/Dynkin interface.

The complete candidate was read. Before reading it, this reviewer had
independently derived the product identity and the exponential-moment
optimization. The actual receiver construction and source-null-set interface
are being reviewed separately by `/root/entropy_flux`; this note does not
silently replace those hypotheses by a new raw-process existence claim.

## APC1. Product identity and integrability

For the stopped actual color F and original common-mark count N,

    d(NF)=N_- dF+F_- dN+Delta N Delta F.

At a tag, the last two terms combine to F_post, including a tag that
triggers the retained stop. N_0=0. Stop first at the nth tag (and, if
needed, a standard martingale localization); N_- is then bounded.
The endpoint NF, the sum of tag colors, and the source integral are
bounded respectively by N_candidate, N_candidate and eT N_candidate.
The candidate Poisson count is integrable. Dominated convergence therefore
passes the expectation identity without requiring E integral N^2 Gamma
to be finite. The source bound e integral_0^T qr dr=e qT^2/2 has the
correct factor and direction. No independence of terminal color and
count is used.

## APC2. Exact optimal count envelope

For every integer n>=0,
NG<=nG+(N-n)_+ pointwise. Pathwise domination N<=P_mu and E G<=delta
therefore give the displayed upper envelope. The tail formula follows
from E[P_mu 1_(P_mu>=n+1)]=mu P(P_mu>=n).

Optimality is also correct: on a Poisson count space, maximize E[P_mu G]
over 0<=G<=1 with mass delta by assigning G to the largest count levels,
with a fractional cutoff level if necessary. The Lagrange dual is
inf_(t>=0){t delta+E(P_mu-t)_+}; this objective is affine between adjacent
integers because P_mu is integer-valued. Hence an integer minimizer is
available, proving exactly PMB2.1, rather than merely a convenient bound.

For the asymptotic upper bound, choosing
n=ceil(4L/log L) at sufficiently large L makes the Poisson Chernoff
exponent exceed 2L. Its contribution is O_M(delta^2), while n delta is
O_M(delta L/log L). Finite remaining L is absorbed into a structural
constant for bounded mu. The asserted sharpness follows along Poisson
tails delta_n=P(P_mu>=n): Stirling gives log(1/delta_n)~n log n,
and E[P_mu 1_(P_mu>=n)]>=n delta_n. The candidate correctly limits this
sharpness to count information/generic martingales, not kinetic PDE colors.

## APC3. Entropic closed bound, including endpoint conventions

For E G=d<=delta<1, the proposed padding
G'=G+[(delta-d)/(1-d)](1-G) lies in [G,1] and has mean delta.
The probability density G'/delta has entropy at most log(1/delta).
The Poisson moment bound and the entropy variational inequality give

    E NG<=delta[log(1/delta)+mu(e^theta-1)]/theta.

Choosing theta=log(1+log(1/delta)/mu) makes the two numerator terms equal.
Taking the minimum with E N<=mu gives PMB2.4. Applying the argument to
an envelope optimizer establishes that bound for Omega_mu itself.
The source's delta=0 and delta=1 conventions are correct. If mu=0,
all counts and budgets vanish; otherwise the displayed optimizer is
well-defined. This minor trivial case does not alter any claim.

## APC4. Injected mass, cutoff hole, and virtual births

Normalization by an absent dummy path is valid for a finite unconditional
injection measure of mass m<=1. Every real path has at most T future time
and a fresh rate-q candidate channel, so its count is Poisson-dominated.
Predictability of injection is needed here; conditioning on future source
success would invalidate that argument, and the candidate does not do so.
The source term becomes e m qT^2/2, bounded by (qT/2)delta.

For a pure cutoff, the reserved original channel has the receiving hole.
Since F<=1, filling it costs at most qTm||H||_infinity |B_1|epsilon^d.
That term is explicitly retained. The full-baseline case has no hole.

A virtual gamma H birth intensity on the SAME original occupation has
first-color expectation at most gamma/q times the original full qH mark
compensator. This comparison is between identical occupation measures,
not between a parent and a different receiver law. It therefore legitimately
uses the improved first-color budget before SRE starts the actual children.

## APC5. Finite-generation recurrence

Let R(delta)=1+L/log(e+L), L=log(e/delta). R decreases as delta increases,
whereas delta R(delta) increases on the admitted small-deficit range.
For clarity, the safe induction uses an UPPER ENVELOPE, not the possibly
smaller actual deficit: put U_j=(max(C_*,1)R(delta_0))^j delta_0.
Then delta_j<=U_j, U_j>=delta_0, and

    C_* delta_j R(delta_j)
       <=C_* U_j R(U_j)
       <=max(C_*,1) U_j R(delta_0)=U_(j+1).

For any fixed generation count the U_j remain in the small-deficit range
once delta_0 is small enough. Thus PMB4.3 and vanishing finite-generation
budgets are justified. No infinite-generation conclusion or uniform choice
of generation count from an uncontrolled solution modulus follows.

The candidate leaves the positive common projected occupation/overlap
obligation explicit. The count argument does not resolve that obligation
or the target Holder estimate.
