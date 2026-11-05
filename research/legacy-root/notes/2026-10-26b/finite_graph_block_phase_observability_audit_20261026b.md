# Audit of finite graph-block phase observability

Date: 2026-10-26. Reviewer: `/root/clock_hessian`.
Frozen source: `finite_graph_block_phase_observability_20261026b.md`,
`ded6329b35ed4e4ba3b86fa4ad1e9fe2c7b41497`.
Verdict: **NO_GAP_FOUND in FBO1--7's stated finite-block scope**.

The reviewer read the complete source and reconstructed the following
arguments, rather than relying on the author's verdict.

1. If `ell<=T'<=L` and T is odd, its inverse derivative lies in
   `[1/L,1/ell]`, while `|w|/L<=|T^{-1}(w)|<=|w|/ell`. The endpoint density
   therefore lies between `phi_q(w/ell)/L` and `phi_q(w/L)/ell`.
   These are exactly `(ell/L)phi_(ell^2 q)` and
   `(L/ell)phi_(L^2 q)`. Heat convolution preserves oddness and the two
   derivative bounds, so the current interpolation has the same result
   with elapsed Brownian time s, including no hidden centering term.

2. Nonnegative Markov kernel composition preserves each pointwise measure
   inequality; no state derivative of the maps is taken. The constant
   amplitude reference has covariance `sum q_j(-d_j,1)(-d_j,1)^T`.
   Expanding its determinant gives `sum_(i<j)q_i q_j(d_i-d_j)^2`.
   The two-block triangular density has Jacobian `1/tau`, and its
   conditional second factor is evaluated at the recovered prevelocity
   `(x_0-x)/tau`. These facts remain valid for Borel prestate dependence.

3. Compact starts and target box, compact positive size bounds, and a
   positive separation make the Gaussian minimum strictly positive.
   For late operational times `s>=theta q2`, the same constants work.
   Applying a common submeasure of mass `m_*` to `f^2+(1-f)^2>=1/2`
   gives FBO4.2. The square triangle inequality loses exactly a factor
   two in FBO4.3; conditional Jensen gives FBO4.4. At the endpoint the
   projection error is zero, as the file explicitly records.

4. The density quotient against `|w|^(-1-sigma)` is bounded by
   `C q^(sigma/2)`. Thus the original same-prestate collision energy
   controls both endpoint and interpolated color increments. Jensen
   and a triangle inequality control their difference. With
   `nu(dq)=c q^(-1-alpha)dq`, the annular q integration is precisely
   `C log(q_+/q_-)`; this is a compensator statement, not a conditional
   clock trace estimate silently replaced by occupation.

5. Direct differentiation along the transport segment gives
   `(partial_r-v partial_x)F=-L_KF-h`, not just `-h`. At finite rate,
   `|L_A F|^2<=Lambda_A Gamma_A(F)` follows by Cauchy--Schwarz.
   The stated seam, finite-rate factor, and future-conditioning caveats
   are therefore necessary and correctly retained.

No full infinite-clock observability follows: the lower comparison
factor is `(ell/L)^n`, which vanishes with step count unless ell=L.
This audit does not approve treating small total omitted q as a density
perturbation. A separate frozen-map cascade probe is being recorded.

Provenance: the parent `/root` proposed the finite-block question;
the child author supplied the Gaussian-envelope composition proof.
This review was performed after reading that proof, with independent
reconstruction of its identities and constants, not blind discovery.
