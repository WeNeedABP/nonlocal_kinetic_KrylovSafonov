# Root supplement: compact-block recent covariance lower bound

Date: 2026-11-17 UTC. Reviewer: /root.
Frozen RPO26 v2: ec9cdb5a1be2e221940719be5f2ab638778a3212.
Main audit: 611de8921c7a8399f914030222a7d19bd5de41ee.

The compact-block corollary was co-derived by the main auditor.
Root independently read its complete statement and proof, and the
full every-output conditioning argument and audit, before publication.

For a compact smooth 0<=chi<=1 positive on an open ball, the eta Gram
of psi=(1,V) is positive definite: an affine polynomial zero on that
ball is the zero polynomial. RPO16 applied to the finite bounded
smooth test list chi, chi v_j and chi v_j v_k therefore gives
E[chi psi tensor psi |S,Y,I=i]>=c Id at every nonzero color output.

Testing on (-a dot b,a) gives, for every vector a and center b,

    E[|a dot(V-b)|^2 |S,Y,I=i]>=c(|a dot b|^2+|a|^2).

The first inequality remains meaningful as an extended integral.
The actual global second moment, bounded observation kernel and
strictly positive output denominator give a finite conditional
second moment at every output when d+2sigma>2. Taking b to be the
conditional mean is then legitimate. Mixed-color covariance and
nonzero reversed-color Brier-loss mixtures inherit this lower
floor by the variance decomposition.

This lower bound supplies neither a uniform upper covariance nor
closeness to the full receiver covariance. The scale relation ties
recent age h to observation width epsilon. It gives no lower floor
for the unchanged ordinary parent as epsilon tends to zero at fixed
h. The full literal source in RPO23 remains unpaid.

Verdict: NO_GAP_FOUND for the compact-block addition at exactly this
scope. This is an internal written mathematical check, not formal
verification or external expert certification.
