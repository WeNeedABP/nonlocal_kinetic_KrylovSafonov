# Independent audit of the exact-posterior no-power interpolation example

Date: 2026-10-28. Auditor: `/root/audit_new`.
Verdict: **NO_GAP_FOUND**, for the explicitly analytic statement and scope.

Audited source: `row_dini_information_no_power_interpolation.md`, Git blob
`5d2f61d110af19ac0d70ed3ea3d647782816418a`. This is a full independent read
and reconstruction, not a formal verification. The auditor also read BDC
and BSD in full and fetched/read the complete `scalar_entropy.md` at commit
`1bfb01e27183c1518f1899b9a008181d7a7c453f`, blob
`b38f928464bd6784d3904bd2f47507a0cd29cb7c`, to check the exact auxiliary
generator and its positive-scale L1 differentiation facts.

1. The sparse spatial intervals really are disjoint, and each interval's
   distance from the entire opposite support is at least `0.99 delta_n`.
   Charging the first marginal therefore proves the bound for **every**
   opposite-tag subcoupling. The masses sum to one across both tags, and
   `sum m_n log(1/delta_n)` is finite. LDB/LDN gives the stated variance
   Dini integral; no Shannon Dini integral is used.
2. The retained nth pair differs by exactly `h_n^(1+1/sigma)` in space.
   Exact triangular scaling, followed by convolution with the two common
   probability kernels, gives a fixed overlap times `m_n`. Binary variance
   is at least half that overlap and entropy at least twice variance.
   The prior itself is an L1 phase density, so the zero-scale tag trace and
   `H(0+)=0` also follow directly from L1 approximate-identity convergence.
3. A vertical observation shift transfers to the independent Cauchy factor.
   Its log derivative is bounded by one and its global ratio by
   `2(1+u^2)` and its reciprocal. Both tagged convolved densities retain
   those bounds. Bernoulli KL is bounded by `min(Delta^2/8,|Delta|)` in
   the log-odds difference, giving a uniformly finite full vertical energy
   for every `0<sigma<2`. The small-jump and large-jump integrals converge
   for precisely these endpoint restrictions.
4. The relative-entropy comparison is valid without a lower departure
   posterior: its error uses the vertical log-odds control between the
   intermediate and final posteriors. The exact Bernoulli chi-square
   expression is `r(1-r)(exp(Delta)+exp(-Delta)-2)`. Thus its logarithm
   is bounded by `C min(Delta^2,|Delta|)`, as claimed.
5. For `r/s<=4`, the two sheared displacements differ by the vertical
   vector `(0,(1-r/s)w)`. Stable change of variables gives `(r/s)^sigma`;
   the remaining error is bounded by the integrable weight `psi(3w)`.
   The `r=0` case is separately paid. Averaging over `[h/4,h/2]` correctly
   compares both B and M-minus-B energies, each of total weight `c/2`.
6. The bounded convex regularization in NPI7 supplies an exact integrated
   entropy identity, not merely a Fatou inequality. On positive scale
   intervals, the L1 generator facts justify truncation and the Lipschitz
   perspective chain rule. Its Bregman divergences increase to Bernoulli
   KL because the second derivatives increase; uniform convergence of
   the convex functions pays both endpoints. This yields
   `H(h)=integral_0^h J_B(s) ds`.
7. If any negative-power M-minus-B integral were finite, reducing its
   exponent to at most one half and using the preceding comparison would
   force `H(h)=o(h^gamma0)`. The explicit lower values
   `H(exp(-n^2))>=c n^-6` contradict this. The unweighted integrals remain
   finite and therefore have vanishing microscopic tails.

The example uses one fixed prior and the exact same triangular posterior
family throughout. It genuinely excludes an analytic power gain from
the displayed budgets alone. It does **not** supply a physical-time
kinetic equation, a compact velocity prior, an actual stopping identity,
or immutable labels along a stable kinetic law. Those distinctions are
essential and are correctly preserved in the source. No conclusion on
the authoritative Holder target follows from this audit.
