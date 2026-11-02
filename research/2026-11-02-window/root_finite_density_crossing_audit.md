# Independent audit of actual crossing support on the finite-density set

Date: 2026-11-02. Auditor: /root.
Candidate: rank_crossing_finite_density_support.md, FDC1--7, blob 2646cdc87ad4dd4ccd56cd5d85a4139da340dae5.
Dependencies inspected in full: PCT1--5, CPT1--4 and PCM1--5; PRC's exact crossing and rank-variation interface was already inspected during the current window. QHI and QSL were also reconstructed.
Status: CHECKED; NO_GAP_FOUND in the stated actual crossing theorem and conditional PRC corollary. No lower-source trace closure follows.

## AFC1. Conditional chronology

On the globally bounded-velocity pair event, a crossing in a forward time-position box forces both positions at its deterministic left face into an interval of radius (1+B)r. This initial event is predictable. CPT4 gives a uniform conditional bound for all later bounded-patch crossing speeds, with no starting-state moment or Markov assumption. Dropping the future global restriction only enlarges the nonnegative sum. Independence of the original copies then gives the square of the one-copy initial spatial mass.

For separated velocity bins, the bounded monotone transform has uniformly bounded drift and bracket rates under the original row. Its first epsilon exit therefore has conditional probability O(r), uniformly in the complete initial history. Before that exit the initial velocities must lie in the expanded target bins. After it, CPT4 can be restarted at the actual exit, including a visit at the exit itself. The initial-position event stays measurable there. This pays the exceptional term by O(r) times the square of the initial spatial mass. A future trace is never inserted into compensation.

## AFC2. The one-sided covering step

For a compact subset of the set of good forward-box bounds, choose a point of minimum time in each closed square of a fine mesh that meets the compact set. A radius-2delta forward box centered there contains the compact portion of that square. The number of selected squares times delta^2 is controlled by the volume of a shrinking neighborhood of the compact set. Finite-measure inner regularity then gives the asserted domination. In particular the argument works at the left face of each box and does not invoke an unproved asymmetric differentiation theorem.

Countable exhaustion by uniform upper-density and scale bounds yields absolute continuity of the restricted crossing measure. It does not imply that the complement has zero crossing mass.

## AFC3. Graph substitution is performed only at ordinary times

The ordinary graph implies the usual fixed-time identities for the velocity-bin phase marginals at almost every time. Lebesgue differentiation in position, followed by Fubini, identifies their absolutely continuous densities as rho times the corresponding graph-bin indicator. Disjoint expanded bins make the product of these densities zero, also when rho=0.

The already established absolute continuity of the crossing trace on the finite-density set permits exclusion of the ordinary differentiation exceptional set. Uniform smallness of the bin product at small radii, the refined forward estimate, and the same compact covering argument then show that the bin crossing measure vanishes there. The exit term has one extra factor of the box radius and disappears. Countably many separated rational bins cover every strict velocity pair.

This proves the graph conclusion without evaluating the Borel graph at any crossing time and without assuming dt dx is dominated by dt mu_t.

## AFC4. Passage to precise quantile support

At a positive finite ordinary derivative of the quantile, continuity of Q excludes a nontrivial CDF plateau at that rank. If x is a support point with that rank, then x=Q(m). The two derivative inequalities at m+/-delta bound the spatial mass of a radius-r interval by 8r/q. Hence such a crossing point lies in the finite upper-density set.

The simultaneous support assertion is valid: almost every continuous position path belongs to the support of its law on the Polish path space C([s,T]); evaluation at any time is continuous, so that path belongs to the corresponding marginal support at every time. This avoids a random-time null-set substitution.

Under the explicitly retained whole graph and PRC's exact representation, bounded-velocity exhaustion therefore carries the positive crossing primitive and its rank projections on the precise set q=0. For uncancelled rank variation, exhaust the positive crossing speeds away from zero before removing their weights; transversality and PRC's conditional count domination then give the stated zero mass of |dR| on q>0.

The remaining distinction is substantial. Support on the ordinary zero derivative set does not give complementarity with the full Stieltjes derivative of Q, nor an L2-valued normal force. The new result leaves the lower-source receiving trace and the target estimate unresolved.
