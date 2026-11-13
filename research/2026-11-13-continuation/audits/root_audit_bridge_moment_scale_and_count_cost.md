# Root audit: bridge moment scale and conditioning cost

Date: 2026-11-13 UTC. Auditor: /root.
Source: BMT v2, notes/bridge_moment_closure_scale_and_count_cost.md,
Git blob 7febc7cc5a0fd2749a0d811c21143d2a77765926.
Verdict: NO_GAP_FOUND in the stated moment comparison and failure of
the available quantitative bounds. No lower bound on actual fine risk
or obstruction to every bridge argument is certified.

I read the complete source against FBR v4, RMP and NDP. Conditioning the
independent broad Poisson clock on n total marks makes its times the
ordered uniform points on [0,T_b]. Thus no mark in the last interval
of length u has probability (1-u/T_b)^n, giving E A_c<=T_b/(n+1).
This is a clock statement; the physical state is not independent of
the clock history.

Conditional on the full broad schedule, the between-mark law has
exactly the old broad mechanism removed. Each receiving velocity is
fresh eta_R. The natural Lyapunov bound, and the finite removed term
bounded above by a_R< v >^p, give uniform normalized endpoint and
integrated p moments. Choosing the fixed broad prefactor small for
the prescribed p is legitimate before construction. No maximal-path
estimate is needed or claimed in v2.

Testing normalized moments against a spatial Student convolution costs
C(1+R/rho)(1+|V/R|^3). The moment-valued TV change on a leg is therefore
C u(1+R/rho), including the displacement of its initial spatial point.
The last-reset age average supplies BMT3. The no-reset branch keeps its
original eta receiver, with its exponentially small buffered-age
probability, rather than being relabeled as eta_R.

The RMP interpolation exponents and covariance exceptional-set estimate
are unchanged. At R^2=n/T_b the resolution error is O(1/(R rho)+1/R^2)
plus the displayed exponential term. It does not control the inverse
covariance on the exceptional set or the uncopied law.

Finally a_R=c R^(-D-2sigma) and n~R^2 give
log(1/p)>=n[log(n/(a_R T_b))-1]>=c R^2 log R.
The resolvable logarithmic length is at most O(log R), while GAC's
nonnegative-clock denominator is no larger than that length. Inserting
the KNOWN upper fine-budget bound C/p cannot yield a vanishing
comparison. The note correctly labels this as failure of those bounds,
not a lower bound C/p for the actual risk or a target counterexample.
