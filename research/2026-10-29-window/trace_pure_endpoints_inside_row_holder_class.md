# Pure dense endpoint singularity inside a proved classical Holder class

Date: 2026-10-29. Author: `/root/receiver_trace`.
Status: direct corollary, author checked; independent reconstruction
requested. It is conditional on the newly written FPD construction and
on the repository's stated audited RSH implication. It is not a new
proof of the upstream RSH analytic chain.

Exact sources read:

* FPD, `trace_floquet_digits_pure_dense_endpoints.md`,
  `8350879cc0c1e6c8a60f0c1bdb0469baff87df56`.
* RSH, `research/2026-10-28-continuation/row_sliding_window_holder_theorem.md`,
  `9b9bbf3c8db64aa5099f63b8de36b37dce48b4f7`.
* Its complete assembly/quantifier audit,
  `research/2026-10-28-continuation/row_sliding_window_holder_theorem_audit.md`,
  `db524d3e1b333f7cc5657d7725692e3b8560366a`.

The RSH audit finds no gap in its implication from the inherited results
and newly audited interfaces. It explicitly retains EAD and the other
listed upstream analytic premises; this corollary retains that scope.

## ERH1. Fix the budget BEFORE obtaining the sufficient length

Fix d=1, sigma=2s in (0,2), and 0<lambda<Lambda. Set

    a_0=(lambda+Lambda)/2,
    epsilon=(Lambda-lambda)/4,
    B=2epsilon^2 log 2.

RSH1 now supplies a finite sufficient window length L_*(B), exponent
alpha_*>0 and constant C_*, depending only on d,s,lambda,Lambda,B.
Their numerical values are not supplied by that source. No value of B
depending on the subsequently selected L_* is inserted.

Modify the frequency recursion in FPD6 by imposing additionally

    M_(j+1)>4 exp(L_*) M_j for every j.                      (ERH1.1)

This is possible: FPD4--6 permit every new odd n_j, hence
M_j=n_j^(1/(1+sigma)), to be arbitrarily large after all old data are
fixed. The added lower bound leaves its mixing, preservation and
summable-covariance requirements intact.

## ERH2. Check the exact row hypothesis pointwise

The finite and infinite multipliers remain

    k=a_0+epsilon sum_j cos(n_j x+m_j(t)v)1_(E_j)(w),
    E_j={1/M_j<|w|<2/M_j}.

Use the deterministic even baseline a(w)=a_0, independent of all
physical variables. A radial window (r,exp(L_*)r) can meet at most one
of these shells. Indeed meeting consecutive fine and coarse shells
would require radial ratio at least

    M_(j+1)/(2M_j)>exp(L_*),

contradicting its window ratio. Nonconsecutive shells have still greater
separation. Endpoints of the annuli are immaterial to their integrals.
Consequently, at EVERY time and physical phase point,

    sup_(r>0) integral_(r<|w|<exp(L_*)r)
                    |k(t,x,v,w)-a_0|^2 |w|^(-1)dw
       <=epsilon^2 integral_(E_j)|w|^(-1)dw
       <=2epsilon^2 log2=B.                               (ERH2.1)

This is precisely RSH1.1 in dimension one. It holds uniformly for every
finite head and for the same infinite common coefficient. It does not
use a physical-variable derivative bound or a finite total logarithmic
budget over all scales.

## ERH3. The two conclusions coexist

FPD therefore supplies a well-posed actual kinetic law whose real spatial
marginal is purely singular at any prescribed countable dense time set,
and at a residual set of times, while the same multiplier satisfies a
known proper-class classical Holder theorem. Specifically, every bounded
classical solution for these coefficients in the exact target's domain,
with its saved classical convention and bounded source h, obeys the
RSH estimate

    ||f||_(C^(alpha_*)((1/2,1) x B_(1/2) x B_(1/2)))
       <=C_* [||f||_(L^infinity([0,1] x B_1 x R))
                         +||h||_(L^infinity((0,1] x B_1 x B_1))].

The constants are uniform in shell number, frequencies, reset counts
and their assignments. Since B was fixed from sigma,lambda,Lambda, no
extra varying parameter is hidden in that uniformity.

Thus this more separated version of the explicit FPD architecture cannot
be a fixed-parameter alpha_n->0 counterexample to the requested classical
estimate. Its forward endpoint singularity does not create that failure.

The conclusion is intentionally stated for the classical theorem RSH
actually proves. It is not a newly justified identification of all bounded
Borel semigroup data with classical solutions, nor a claim about Lebesgue
measure of the entire residual endpoint-time set. No positive-time
occupation label is supplied by FPD. The unrestricted exact target remains
unresolved outside the row-window hypothesis.
