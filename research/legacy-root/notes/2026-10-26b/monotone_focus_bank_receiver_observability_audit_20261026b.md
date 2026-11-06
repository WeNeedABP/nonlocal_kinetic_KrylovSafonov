# Audit of monotone future-bank receiving observability

Date: 2026-10-26. Reviewer: `/root/clock_hessian`.
Frozen candidate: `monotone_focus_bank_receiver_observability_20261026b.md`, Git blob 5ac1fb14b6afa5107c817053d72dddbc3692c39d.
Verdict: NO_GAP_FOUND in MFB1--5's explicit global-calibration and finite-frequency scope.

I reconstructed the following points from the frozen candidate.

* The Haar law of the sum of N cosines is nonatomic by conditioning on N-1 coordinates. On its compact support, uniform continuity of its distribution function permits a finite scalar grid with uniformly small interval and ramp probabilities. Monotone links have total variation at most one, so the weighted threshold-bracket errors remain bounded by the largest grid/ramp error, independent of the link. The finitely many continuous threshold ramps admit uniform real Fourier approximants; shifting by the uniform error preserves pointwise upper/lower bounds. The resulting coefficientwise envelope is finite and uniform over all links. This envelope, rather than a varying coefficient-sum bound alone, justifies time-dependent links.

* A receiving Fourier mode is exactly exp(i Lambda_m x) times a fixed unit phase and hat H(B_m-r Lambda_m). The fixed focal ages enter only through B_m. Taking absolute values before time integration makes the estimate uniform over every possible source position path, and over arbitrary time dependence of the bounded bracket coefficients. The finite sum gives MFB3.4 literally. If Lambda_m=0, the nondecaying contribution is explicitly retained as T|hat H(B_m)|.

* For bounded-degree multiindices, the stated strong separation makes the largest active term at least lambda_j-M sum_(i<j)lambda_i>lambda_j/2. Thus Delta_M>=lambda_1/2. M, B and the needed separation may depend on N and accuracy; no uniform-in-N conclusion is silently used. The argument concerns this uniformly bracketable test family and does not assert high-dimensional phase-vector total variation mixing.

* Stable lower comparability on bounded source and receiver velocity ranges gives the original Gamma coercivity. For each alive source state, Jensen bounds the receiver loss by (R_F-i)^2. Both R_F and the Haar mean c lie in [0,1], so |(R_F-i)^2-(c-i)^2|<=2|R_F-c|. Multiplication by an alive event costs no independence assumption, because the error bound is uniform in position. Summing the two branches costs at most 4 Epsilon_rec; only then is m_i>=p0 inserted. The minimum of c^2+(1-c)^2 is 1/2. Combining with the square-triangle upper bound and dividing by two yields exactly d0+d1+C(E0+E1)>=p0|J|/4-2 Epsilon_rec.

* Choosing Epsilon_rec<=p0|J|/16 leaves p0|J|/8. All receiver marks remain on the original occupied time-position bases. The field identity is required on receiving states as well as occupied source states. The candidate correctly excludes mere current-law calibration or an unspecified almost-sure posterior version, and explicitly retains the additional receiver error when that identity is unavailable.

Provenance: the child had already communicated the Fourier/bracketing idea. I suggested the first-mean Jensen reduction before the source was written. This review independently checks the displayed construction and constants after seeing the candidate; it is not a blind independent discovery of the main idea.
