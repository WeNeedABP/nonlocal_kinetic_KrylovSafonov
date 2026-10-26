# Independent audit of the factorial Poisson count envelope

Date: 2026-10-26. Reviewer: `/root/clock_hessian/general_prior_passive`.
Reviewed whole file: `factorial_poisson_tail_envelope_20261026b.md`, frozen Git blob `65bb52e0de57f17d8d8c08f57a08011934144ae1`.
Verdict: **NO_GAP_FOUND** in its scalar optimal-envelope theorem, its stated conditional FVG substitution, and its generation-threshold asymptotics. The original-law genealogy and survival premises are inputs and are not re-proved by this scalar audit.

For `w(k)=binom(k,n)`, stochastic domination and `0<=G<=1`, `E G<=delta` give, for every nonnegative threshold `a`,

    E[G w(N)] <= a delta+E(w(N)-a)_+
               <= a delta+E(w(P_mu)-a)_+.

With `delta=Q_mu(j+1)+alpha p_mu(j)` and `a=w(j)`, the upper-tail selector `G_*=1_(P_mu>=j+1)+alpha 1_(P_mu=j)` attains equality. The possible initial plateau of `w` causes no problem: if `j<n`, all its positive values are selected, and the missing selected boundary mass has weight zero. Termwise cancellation of factorials gives

    (n!/mu^n)E[G_* binom(P_mu,n)]
       =Q_mu(j+1-n)+alpha p_mu(j-n).

This establishes optimality over every coupling allowed by the scalar hypotheses, rather than assuming independence. The conventions `Q_mu(k)=1` for `k<=0`, `p_mu(k)=0` for `k<0` correctly handle `j<n`. Adjacent threshold choices give equal formulas when `alpha` is zero or one. For fixed `mu,n`, the endpoint limits are zero at `delta=0` and one at `delta=1`.

The FVG substitution is algebraically valid under its displayed input inequality and actual-born-mass lower bound. In particular, replacing an upper count envelope by the exact smaller one does not alter the original-law or killing hypotheses. The survival lower bound is explicitly restricted to the geometry covered by the independently audited FVG result.

For `n=j-k`, the exact formula reduces to

    R=Q_mu(k+1)+alpha p_mu(k),

so `Q_mu(k+1)<=R<=Q_mu(k)`. Thus `k->infinity` is sufficient for vanishing. If `k` is bounded above, `R` has a fixed positive lower bound, including the case of negative `k`, where the conventions give `R=1`. This is an optimal count-information limitation and is not claimed to be an attainable kinetic example.

Finally, `log(1/Q_mu(j))=j log j+O_mu(j)` and the adjacent-tail characterization imply `j=(1+o(1))L/log L`. For `k=ceil(sqrt(j))`, the Poisson tail gives the displayed upper bound `exp[-(1+o(1))sqrt(j) log(sqrt(j))]`. For `n=floor(a L/log L)`, fixed `0<a<1`, one has `k=(1-a+o(1))L/log L` and hence `R=delta^(1-a+o(1))`. These deductions preserve the fixed-`mu` qualification.
