# Independent audit of the static two-outcome score experiment

Date: 2026-11-09 UTC. Auditor: `/root/native_regularization`.
Source: `../notes/static_two_outcome_selection_preserves_copy_scores.md`,
blob `30d4bf1ccdd13ad233d9881c22319e839360a485` (SCE).
Verdict: **NO_GAP_FOUND for the finite-cutoff static experiment and its
stated copy-derivative interface**.

## 1. Likelihood factorization and scores

The latent Z and the independent readout O are fixed during the learning
experiment. Conditional on O=o and a specified observed history, the
proposal intensity is tag-blind and independent of Z. Multiplying that
intensity by the Bernoulli flag probabilities gives respectively
`p_H(o,w)q(z,w)` and `p_H(o,w)(M-q(z,w))`. The compensator of the
TOTAL observed proposal process is `M int p_H nu`, independent of Z
at this fixed history. Thus the adaptive likelihood factors exactly
as SCE4--5, including the no-event likelihood. Revealing BOTH flags
is essential to that compensator statement.

The common factor depending on o cancels from the posterior. The two
remaining convolutions have positive reweighted latent measures and
the original fixed copy kernel. Every finite history weight is bounded
by M to the power of its event count, so these measures are finite for
that history. The inherited relative kernel derivatives therefore
give the same posterior first/second score bounds, independent of the
cutoff and history length. The joint observed-history density need
not share these relative scores, as the source correctly states.

Where a history has zero readout likelihood, the convolution formula
provides a natural extension of its posterior for the curvature
selector. This does not assert a receiving trace for an actual
physical process. The phase variable is not moved by accepted marks.

## 2. Current, information gain, and the uniform clock

For one symmetric mark, completing the two receiving squares gives
exactly `T=G_+-J` with J>=0. The posterior changes at the two flags
are `c/a` and `-c/(M-a)`. Multiplication by their conditional rates
therefore yields the total Bayes gain
`p[c^2/a+c^2/(M-a)]`. Hence the selector `p=T_+/G` lies in [0,1]
and pays precisely T_+ in the learning derivative.

The square-root denominators are at least a and M-a. Consequently
the same-history Hellinger intensity is at most `pG/U^2`, which is
`T_+/U^2`. The covariance bound `|c|<=M_0 U` then gives SCE12.
The small-mark posterior curvature bound and the trivial bounded
intensity bound give

    chi<=C min(|w|^2/r^2,1),
    int_K chi nu<=C r^(-sigma).

All constants have the stated dependencies and are independent of
the finite cutoff. No global large-mark relative-score estimate is
needed; the second part uses the bounded intensity directly.

The conditional point-process affinity argument can be applied at
each fixed initial readout because the bound is pathwise on the SAME
observed histories for the two tag hypotheses. Its affinity lower
bound and Cauchy--Schwarz give the Brier-risk lower bound in SCE14.
The total proposal rate is tag-blind, so there is no hidden no-event
posterior drift. The exact finite-rate jump calculation proves
SCE15 with the current history distribution. It does not prove the
same expectation under the original prior at positive learning time.

## 3. One-step and copy-age identities

For the one-step channel, the null-outcome probability is
`1-theta int p nu/L`, independent of the latent phase at fixed o.
The two flagged densities are respectively
`theta p N_i/(ML)` and `theta p B_i/(ML)`. Homogeneity of the
quadratic perspective gives SCE17 exactly. In particular
`M Phi(P)-Phi(N)-Phi(B)=P G` has the correct normalization.

Differentiating that exact formula produces ALL three terms of
SCE18, including the selector and any varying learning/cutoff
normalization. Under a common pure Gaussian heat derivative,
`partial_tau Phi(P)=Delta Phi(P)+2P|grad u|^2`. Subtracting the
three perspectives therefore gives SCE19 with its displayed signs.
For a smooth fixed selector, integration by parts gives SCE20.
The Gaussian example is a separate derivative calculation; it is
not an assertion that a Gaussian kernel has the uniform global
relative scores assumed in Section 1.

These equations preserve the actual three distinct posterior
populations. Neither the selector derivative nor the remaining
Dirichlet terms are bounded by score preservation alone.

## 4. Exact conclusion

SCE repairs the adaptive score premise for this static, finite-cutoff,
two-outcome experiment and gives a genuine risk floor plus an aligned
learning derivative. It does not construct a single infinite-cutoff
adaptive history, differentiate a native physical law, or identify the
learning derivative with a physical/copy rectangle derivative. Those
limitations are explicitly retained in the source, and are essential
before this lemma could be used in a target closure.

