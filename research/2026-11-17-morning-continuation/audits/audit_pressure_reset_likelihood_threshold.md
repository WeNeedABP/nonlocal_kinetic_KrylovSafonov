# Audit of the optimized reset-likelihood threshold

Date: 2026-11-17 UTC. Reviewer: `/root/audit_pressure`.

```text
CANDIDATE_VERSION: RLT27 v1, blob 596f74253fe27011b17fca135d258b40d8fa2aba
REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate-worker algebra and probability reconstruction.
SCOPE_CHECKED_AND_NOT_CHECKED: Exact finite-horizon deterministic-rate marked
 reset likelihood; RLT1--12 and their bounded-observable scope. No new
 diffusion limit, strong spatial trace, native long-horizon extension,
 or microscopic decoder comparison is certified.
VERDICT: NO_GAP_FOUND
```

The complete frozen RLT source and complete ARH source were read. ARH's
exact source hash is `a9062efc0d77201e1f26605018251cc48eaa855b`.
The reviewer did not derive RLT with its author. This is a written
mathematical review, not formal verification or an audit of every older
fast-reset dependency.

## Exponent substitution and the direction of the threshold

ARH4--6 give the genuine deterministic-rate count likelihood and exact
Poisson q moment used by RLT. A deterministic compensator in the stated
marked construction gives the Poisson marginal; no independence of the
count and W is needed.

With `D=log(1/delta)`, Holder gives the numerator

    A(n^q-n)-(q-1)[A(n-1)+D].

For `beta=[D+A(n-1)]/(An log n)` and
`q=1+log(beta)/log(n)`, this is exactly

    An(beta-1-beta log beta)=-An I(beta).

The chosen q is greater than one exactly when D exceeds
`D_n=A(n log n-n+1)`. The denominator is the same q, yielding RLT4.
The source correctly says that this choice minimizes the numerator;
it does not incorrectly identify it with the quotient's global minimizer.

When `g=D-D_n`, beta equals `1+g/(An log n)`. Under the stated
small-relative-gap condition and log(n) bounded away from zero, Taylor
expansion of I and of the denominator gives
`-g^2/[2An(log n)^2](1+o(1))`, with the claimed sign.

## Matching bounded-observable obstruction

For E={log L>=D}, the positive density identity gives

    P(E)=E_Q[L^(-1)1_E]<=e^(-D).

Under Q the log likelihood has mean D_n and variance
`V_n=An(log n)^2`. If D_n-D is positive and much larger than sqrt(V_n),
Chebyshev gives `Q(E)>=1-V_n/(D_n-D)^2`. Thus a bounded P-small error
can become Q-probability tending to one on precisely the stated side
of the threshold. The source explicitly does not identify this count
event with a native classifier or curvature error.

## Weights and the physical horizon

The count-weighted bound follows from Cauchy--Schwarz, W^2<=W, and
Poisson moments at mean An. For noninteger fixed powers, Lyapunov
interpolation from the next integer gives the displayed power of 1+An.
The resulting polynomial is dominated by exp(-c An) when beta stays
strictly above one and An tends to infinity.

At H=nT the formulas are

    A=a nT, M=aT n^2,
    D_n=aT n[n log n-n+1],
    V_n=aT n^2(log n)^2.

These retain the physical time change. Under RLT11, the native horizon
cost CH=O(n) is lower order than n^2 log n. The actual beta is eventually
above one by a fixed amount. If it is unbounded, choosing any fixed
beta_0>1 below that lower bound in the same Holder calculation is valid
because the bound decreases with D. This proves exp(-c_eta n^2)
without assuming the actual beta stays bounded.

For `n=c sqrt(log(1/alpha)/log log(1/alpha))`, direct substitution gives
`aT n^2 log n~(aT c^2/2)log(1/alpha)`. On the opposite fixed-factor
side, `D_n-log(1/alpha)` is of order n^2 log n and dominates
sqrt(V_n), of order n log n, validating the count-event obstruction.

The review found no gap in these formulas. The original native budget
through H=nT is expressly retained as an input. The comparisons between
different accelerated laws, quantitative trace estimates, and older CAC
provenance are not independently recertified here; no such result is
needed for the audited likelihood calculation.
