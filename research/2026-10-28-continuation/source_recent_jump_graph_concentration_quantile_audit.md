# Independent audit of recent-jump graph concentration

Date: 2026-10-28. Reviewer: /root/l1_quantile.
Audited source: source_recent_jump_graph_concentration.md, Git blob
73ebc23681a134788070df13b4397cba9743214f.
Verdict: NO_GAP_FOUND in RJG1--5, including its stated limitations.

The following points were reconstructed independently.

1. A fixed diffuse finite channel is marked on the original paths. Its
   simple counting process has compensator q dt in the enlarged
   filtration. No assertion about the independence of the original
   future dynamics is made. Tonelli identifies the postjump occupation
   with the recent-count weighted original occupation, and conditional
   expectation on dt times probability gives the claimed Radon--Nikodym
   density r_epsilon. Its integral is exactly the launch length m.

2. There are only finitely many marked jumps on the compact launch
   interval almost surely. At each such time, right continuity of V,
   continuity of X, and continuity of a test F identify the short-time
   average with its postjump value. The bound by ||F|| infinity times
   N(I), which is integrable, justifies the expectation limit. The jump
   compensator is used only after this limit; it is never used under
   a future-conditioned law. The receiver has zero mass on any Borel
   graph by its Lebesgue mark density, even when the incoming spatial
   law is singular.

3. The whole-law graph hypothesis holds outside one pathwise time-null
   set. Restriction to finitely many random postjump intervals therefore
   preserves it. On a Lusin compact K for the finite Borel b, its graph
   is compact. Portmanteau hence gives M_epsilon^x(K)->0. Exhausting
   almost all of mu by these compacts proves r_epsilon->0 in mu-measure.
   The equality M_epsilon^x(K)=M_epsilon(G_K) genuinely uses the whole-law
   graph premise; it is not available for an isolated singular component.

4. Fixed mass and convergence to zero in measure imply the displayed
   L1 separation 2m, divergence of every Lp integral with p>1, and
   divergence of relative entropy. Bounded convergence in measure on
   the finite measure space justifies the cutoff passages. The negative
   part of r log r is bounded by 1/e and tends to zero in measure.

5. On a deterministic interval of length ell, compensation gives
   E N=q ell and E[N(N-1)]=q^2 ell^2. These identities can first be
   stopped at N=n and then passed to the limit; the deterministic
   bounded intensity supplies the required second-moment bound.
   Jensen for z log z, n log n<=n(n-1), and
   integral ell=epsilon m, integral ell^2<=epsilon^2 m give exactly
   the logarithmic entropy upper bound. Jensen for z^2 gives the stated
   inverse-epsilon second-moment bound. Thus the necessary divergence
   is consistent with every quantitative upper bound in the source.

The actual result is a necessary posterior-concentration condition.
It gives neither a lower rate of entropy divergence nor the missing
uniform-integrability bound. An arbitrary binary spatial tag does
not provide the velocity-graph support needed for the compact-graph
argument. No claim toward resolving either gap was used in this audit.
