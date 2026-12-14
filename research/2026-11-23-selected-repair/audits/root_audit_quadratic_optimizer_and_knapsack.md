# Independent audit of the quadratic actual optimizer and low-gray reduction

Date: 23 November 2026. Auditor: `/root`.
Subject: **QKO37**, `notes/repair_quadratic_risk_actual_optimizer_and_knapsack.md`,
exact Git blob `111ac9a40127c5d79e377ffae7a4770a8d177a1e`.
Verdict: **NO_GAP_FOUND within its fixed-stage, fixed-positive-age-band scope**.
The low-gray selected decision/copy current remains an open estimate.

## Sources and actual-law check

I read the complete QKO source, re-read the complete SLO35 theorem and proof
at `4ffe43a1adbaaf37816e643bd8aa0240c35c258b`, and checked the extension
against the exact QRC37 and PMI37 formulas. The SLO source expressly permits
any bounded jointly locally continuous annular raw objective. It does not
require a particular exponential entropy or deterministic covariance bound
once those abstract objective premises have been independently proved.

For QKO's weighted quadratic risk, the displayed first variation is correct
by the posterior Euler identity. Its global bound is independent of the
prior and the observer realization. At a fixed deterministic limiting time,
almost every observer has no boundary atom, and a common future covariance
segment supplies a positive matrix lower bound on a time neighborhood.
On the declared positive-age band the universal potential is continuous;
its positive convolution kernel converges locally uniformly and in L1.
Weak convergence of the priors and boundedness of xi give local uniform
convergence of the two arrays. The limiting denominator is positive on
each output compact. A source-compact Gaussian tail bound handles the
backprojection outside that compact. The global objective bound then
permits dominated convergence over the observer.

These are the premises used in SLO's strict-reference repair, quadratic
regularization, lagged-marginal construction and passage of the integrated
value gap. The reconstructed row remains a bounded finite-annular
perturbation of the full stable kinetic background. Fixed-row forward
uniqueness identifies the occupation limit with its genuine Markov law.
The new optimizer therefore exists for this objective on this declared
strip; it is not obtained by reusing the old exponential optimizer.

## Exact algebra and quantitative reductions

- Differentiating xi with respect to f_i gives `(2i-1)/(2H)`, so K6 is
  the correct height derivative. The exponential gray term makes both
  derivatives nonpositive under the stated fixed R condition.
- For the active field,
  `Y(f_i+u)+a L_1 f_i=-c-eta-delta J_i`. For the inactive plateau,
  `Y(f_j+u)+a L_1 f_j=-C-2eta+a L_1 f_j`. These identities give K7
  with the true signed pc term. Shifting the standard knapsack dual
  multiplier by p gives rho>=p in K8; its lower bound cannot be dropped.
- At c<0, feasibility gives `-c<=Q N_E`. The comparator in K9 binds
  the original constraint. K10 follows from optimizing the raw objective.
  Its formal complete current is evaluated on the optimizer's actual
  prior and decision, not on a newly evolved comparator law.
- The comparator source difference is exactly bounded by Q J_xi.
  ACP's paired action and actual source budget therefore prove K11.
  Pointwise comparator feasibility supplies its own favorable gray
  birth, so the absorption is valid without a comparator history.
- At D<H/4, negative paired active curvature forces both receivers
  below H/2 in that same active cap. The other cap is H at each receiver.
  This proves K12--K13. Expanding the receiving quadratic loss after
  translating the output variable gives the two squares in K14 and
  the residual `-2(xi-r) delta^2 r`. The gray remainder is the exact
  exponential Taylor remainder. The residual contains the source loss,
  not Delta xi; the source explicitly retains this distinction.
- Differentiating PMI's explicit Student profile twice gives its
  `(s+rho^sigma)^(-2/sigma)` derivative bound. The exact projected
  clock cancels the potentially large slope on the late half of the
  future integral; the near half has only fixed positive/inverse
  covariance moments. Gaussian L1 derivatives and both derivatives
  of exp(-gamma P) give K16, including the full large-mark bound 4.
  Since the actual prior is independent of the observer, the high-gray
  source mass multiplies the averaged bound C/(T-t). Markov's inequality
  and PGC yield K17 with no hidden posterior weight.

Putting these comparisons into QRC's exact complete current proves K18
with the displayed paid source measure. The source, high-gray and mixed-field
debits have the claimed closing size on a polynomial age floor. The first
term and favorable squares have not yet been combined into a closing lower
bound. No floor or gray energy may be counted twice in such a later estimate.

## Limits of the conclusion

This audit verifies existence and exact reduction for one predeclared
terminal, cutoff, controlled annulus, classical stage and objective.
It does not establish a uniform optimizing law at the singular terminal
face, justify choosing a new terminal after constructing the law, or
transfer optimality to a changed gray penalty. The full target and the
remaining low-gray current obligation are unchanged.
