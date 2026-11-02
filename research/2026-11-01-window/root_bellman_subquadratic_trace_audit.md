# Independent audit of the all-order subquadratic crossing barrier

Date: 2026-11-02. Auditor: `/root`.
Source: `carrier_packing_bellman_subquadratic_pair_trace.md`, Git blob
`f28f0148c38e4053c1bed0817d1efcb058e52bdb`, BPT1--5 read in full.
Verdict: NO_GAP_FOUND in the stated auxiliary trace theorem.

I independently reconstructed the normalized even/odd profile estimates
in `root_subquadratic_barrier_parameter_lemma.md`, including the
sigma<=1 far-tail positivity mechanism. The two regimes are distinct:
convexity and uniform continuity near q=1 when sigma>1; a uniformly
bounded negative integral and diverging positive tail as q approaches
sigma from below when sigma<=1. The chosen q is fixed before all
limits and stays below both1 and sigma.

The local Hölder estimate for the odd profile is also valid: its
derivative lies between q S^(q-1) and S^(q-1), and S>=|Y|. Integration
of |Y|^(q-1) gives a uniform q-Hölder bound. This pays deletion of
large lower-floor marks by a constant independent of the state and
regularization. No full-tail lower bound is needed for the reduced law.

The D-only convolution is legitimate for arbitrary history-dependent
rows because the unaveraged inequality holds for every admissible row.
At the observed state the actual row is held fixed under the integral;
it is not evaluated at a shifted state. The positive crossing measure
has the stated sign. The a-regularized trace weight increases to
|Y|^(q+1), and its monotone passage is valid.

Stopping before unbounded phase values justifies Ito for the regularized
test. Its endpoint growth is only |Y|^q+|D|^(q/(1+sigma)); selecting
q<q'<sigma provides uniform integrability from the stable upper maximal
estimate. Thus the proof does not assume a global moment of order q+1,
which can be infinite. The nonnegative generator inequality and Fatou
are sufficient for the trace bound.

At a right-moving zero, the outgoing monotone segment contributes the
full one-sided weight Y^q, including an initial stopping-time visit.
Such visits are countable; finite collections have disjoint outgoing
segments, so Fatou and exhaustion prove the claimed conditional count.
For the buffered time bound, the first-hit probability is controlled
by either a velocity excursion of size B or the initial pair position
lying within 6Bh of the target level. The inherited spatial PTC bound
and independence pay the latter. Conditional restart and the ordinary
area formula then give the tube estimate with the same time exponent.

The resulting power p0=1+q is strictly below min(2,1+sigma). It does
not reach sigma, prove trace domination by one-particle occupation,
or close the unrestricted Holder target. In particular, a Lusin
restriction of an arbitrary graph leaves mixed restricted/complement
crossing terms; the improved power does not silently remove them.
