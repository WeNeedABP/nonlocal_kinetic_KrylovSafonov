# Parent audit of the all-mark Poisson birth budget

Date: 2026-10-26. Reviewer: `/root`.
Reviewed proof: `all_mark_poisson_birth_color_budget_20261026b.md`,
Git blob `38a35ca10bfb3119edeacaa32f37ef83885c79f5`.
Verdict: NO_GAP_FOUND for the stated auxiliary budget. This is an
inherited-context written audit, not formal verification or a target proof.
The reviewer proposed the count-product route and entropy alternative;
the author supplied the complete stopped/injection/generation proof.

## Exact original-channel interface

I read the complete LFD source (blob
`46e75c748cd18c5b2c2212a035d919add418e4b9`).
Its construction removes an even finite density p from the additive
stable baseline, retaining a positive additive baseline, and interlaces
the nonnegative finite remainder and the full qH channel. This realizes
the exact SCI marginal kernel, including arbitrarily small reset
increments. Treating the finite channels as uncompensated while retaining
their sum avoids an unaccounted compensation drift. The individual
post-jump solution value is kept even on a terminal overshoot.

The PMB gate must be predictable and the active velocity region must
support the fixed lower bound qH<=K. These are explicit hypotheses.
A pure cutoff does not have the full channel; PMB correctly retains its
missing receiver-ball error.

## Stopped product and limiting operations

For F=F0+M+integral b and the stopped original count N, the finite-count
product rule is

    F_tau N_tau = integral N_- dM + integral N_- b dr
                                  + sum_tag F_post.

There is no F_pre in the last sum: the cross-jump term supplies exactly
F_post-F_pre. Simultaneous independent jump sources have probability zero;
a terminal tagged exit remains included. Localize at the nth candidate
event. The bounded stopped color and bounded source make M square
integrable on a finite horizon; with bounded N_- its stochastic integral
has zero expectation. Endpoint, tag sum, and drift terms are bounded by
a constant times the full candidate count, which has finite expectation.
Dominated convergence therefore removes this localization without any
assumption on N squared times the outgoing energy.

The source correction is at most e integral_0^T qr dr=e qT^2/2,
and hence at most (qT/2)delta. A dummy absent path justifies the identical
calculation for a finite injection mixture of mass at most one.

## Count envelope and entropy alternative

For every integer n>=0, NG<=nG+(N-n)_+ proves the discrete tail envelope.
The displayed Poisson positive-part identity follows by shifting the
Poisson mass function. Its order delta log(1/delta)/log log(1/delta)
is verified both by the Chernoff choice and by the terminal tail event;
the latter is only count-level sharpness, as the proof explicitly says.

For the entropy alternative, pad G to G' in [0,1] with E G'=delta,
and put rho=G'/delta. Then E rho=1 and
E rho log rho<=log(1/delta). The exponential variational inequality and
Poisson domination give, for every a>0,

    E NG <= delta [log(1/delta)+mu(exp(a)-1)]/a.

Choosing a=log(1+log(1/delta)/mu) proves the stated explicit bound.
Neither this argument nor the discrete envelope assumes independence
between the terminal color and the Poisson count. The separate cap
E NG<=mu handles delta=1, and mu=0 is trivial.

## Generations and scope

Virtual rate gamma H multiplies the original integral by gamma/q;
it does not change the parent dynamics. If gamma T<=1, total generation
mass is at most one. Source mass is bounded by gamma T times the
previous deficit. The monotone-envelope recurrence then yields the
stated fixed-generation estimate; it supplies no uncontrolled choice
of the number of generations and no overlap lower bound.

Thus all original marks, finite predictable injections, source errors,
and pure-cutoff receiver holes are accounted for. The remaining
spacetime occupation overlap is an additional unproved mathematical
obligation, not a consequence of this budget.
