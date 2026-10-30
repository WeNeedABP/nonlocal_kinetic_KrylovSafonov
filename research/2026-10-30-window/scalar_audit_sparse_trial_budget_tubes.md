# Independent audit of the arbitrary sparse trial budget

Date: 2026-10-30. Reviewer: /root/scalar_defect.
Verdict: **NO_GAP_FOUND** in
cutoff_sparse_trial_budget_tubes.md (STB),
19f4d7f0336d8c498ce5ed1a09483fe3d003c278, read in full.

The complete CHP/RFT recurrence was independently reconstructed in
scalar_audit_recursive_hyperplane_tubes.md,
0f607aad7481dd51593522c55a9d2a655570bbe9. STB's additional points are
checked here without changing either frozen source.

For a subsequence with h_(j+1)<=theta_0 h_j, the actual later annulus
[t-h_(j+k+1),t-h_(j+k+2)] has length at most
h_j theta_0^(k+1). Thus exactly the summable thresholds from RFT give
the bad-block bound K q_j theta_0^(1+k/2). Equality of time ratios was
never needed for the pathwise sum or the conditional maximal estimate.
The reset term is controlled by Qh_j/q_j=Q R_j^sigma, which stays small
after the stated initial discard because R_j is nonincreasing.

The trial is measurable before every one of its future annuli; each
bad event is measurable at its own right endpoint. Conditioning there
permits the same universal retained-history terminal bound. The capped
finite barrier exp[-a_* sum_(l=j)^(N-1)q_l] has the same ratio bounds,
including indices beyond N. Hence the proof really gives an exponential
of the finite sparse prefix sum, without a continuous interpolating
radius function or monotonicity of q_j.

Choosing K_0 with 4^(-K_0)<=theta_0 partitions every finite original
prefix into K_0 residue classes. One captures at least 1/K_0 of its
total q mass. The complete infinite subsequence in that class still
satisfies all geometric inequalities and tends to zero. Its retained
prefix is exactly the selected indices above the tube threshold. The
choice depends only on deterministic scale data and the tube width,
so no future-path measurability issue enters the conditional argument.

For fixed reset rate, the discarded prefix has finite budget
S_initial. The tail bound exp[-c(S_epsilon-S_initial)] is exactly the
displayed C exp(-c S_epsilon), C=exp(c S_initial). If the retained tail
is empty, S_epsilon<=S_initial and this bound is at least one; the
trivial probability estimate pays that case. No positive trial has
been assumed at every tube width.

The sparse-critical example has
R_j=A r_j^(1/(1+sigma)), h_j=r_j/(4R_j), so
q_j=1/[4A^(1+sigma)] and 2h_jR_j=r_j/2. A fixed large A pays both the
small trial threshold and the modulus margin. The resulting rate is
exp(-c q N_epsilon) for the ACTUAL selected sequence. An arbitrary
sequence can have arbitrarily large gaps, so the absence of a universal
power or logarithmic width rate is correctly retained.

The theorem remains conditional on its spatial hyperplane geometry.
It does not construct a sparse cover of measurable PSH fields, transfer
a terminal bound to an arbitrary stopping time, or remove the source
trace obstruction. No unrestricted Holder conclusion is inferred.
