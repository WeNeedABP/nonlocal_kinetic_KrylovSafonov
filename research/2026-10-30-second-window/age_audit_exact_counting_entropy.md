# Independent audit of the exact averaged-source cohort entropy

Date: 2026-10-30. Auditor: /root/age_entropy.
Audited file: root_averaged_source_exact_cohort_entropy.md.
Frozen Git blob: 53c0da2bd6f9c29cf0559844a92097c0c1c224c8.
Conclusion: NO_GAP_FOUND in ACE1--ACE13 and the stated fixed-source
limitations. This reconstruction is independent of the root note:
ACS1--ACS6 had already derived the same exact source, exponential
moment, conditional recent weight and upper entropy estimate.

The source product term uses the receiving value at a selected jump
and has weight A_-/2. The term D_- d phi retains the actual predictable
row and any history dependence. The nonzero initial population and
the uniform comparison 1<=D<=1+T are both kept. Deterministic count
intensity suffices for the conditional Poisson formulas; no independence
of the entire trajectory and count is needed.

Starting from dA=dt-A_-/2 dN gives, conditionally at s,

    E[A_(s+h)|F_s]=exp(-qh/2)A_s+(2/q)(1-exp(-qh/2)).

Subtracting this from A_s and adding one proves ACE8 exactly, including
the signs and 0<=a_c<=1, 0<=b_c<=1/2. The count's stationary backward-gap
comparison yields the convergent exponential product for qA; it does
not extend the kinetic law to stationary negative time. Conditioning
W log(1+qA_s) before estimating it is essential and correctly removes
the spurious 1/(qh) multiplier in the upper entropy bound.

The perspective data-processing step works for finite measures:
nu is the output of W dP and mu of D dP, and

    D Phi(W/D)=W log(W/D)-W+D
                  <=W log W-W+D.

Thus the fixed-horizon bound follows with D<=1+T. Relative to the
unchanged rho, take D=1. Uniform integrability along families qh>=c0
is therefore a raw statement, not an observation-only conclusion.
It remains a statement about changing source families when q changes.

For ACE13, let E_h be the event of at least one selected jump in
(t-h,t]. Its probability is p_h=1-exp(-qh), and W=0 outside E_h.
For L=E W, Jensen under the conditional probability P(.|E_h) gives

    E[W log W]=p_h E[W log W|E_h]
       >=p_h (L/p_h)log(L/p_h)=L log(L/p_h).

There is no missing normalization or sign correction. At fixed q,t>0,
ACE9 gives L->1-exp(-qt/2)>0, whereas p_h/(qh)->1. Hence the lower
bound diverges as a positive constant times log(1/h). Together with
ACE10 this establishes logarithmic-order PATH-SPACE divergence.
An observation can collapse E_h with its complement, so the explicit
warning that this does not prove phase/base divergence is necessary
and correct.

Finally, the shrinking-receiver family has transverse normal moment
of order R^2, while q_R h of order one keeps its exact raw cohort
entropy bounded. This is consistent with fixed-R RSE and gives no
license to exchange its source-radius, spatial-blur and age limits.
The note preserves that distinction and does not claim target closure.
