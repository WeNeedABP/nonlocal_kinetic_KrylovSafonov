# Independent audit of the positive-age-integral blur diagnostic

Date: 2026-10-30. Auditor: `/root/fixed_cutoff`.
Frozen source: `scalar_age_integrated_entropy_blur_diagnostic.md`,
`dbbcffeb8970d270a5b89b1fad307523b8689a1c`.
Verdict: **NO_GAP_FOUND in the stated measure-only counterdiagnostic.**

The complete AID source was read and every displayed bound reconstructed.
The full RUD source and its elementary Fourier/entropy argument had
already been read during the RAI/RTE interface review.

## AIDA1. The age representation and common domination

Each p_n is a probability density. Integrating its pointwise upper bound
a_n^(-1) over its age interval gives

    integral_0^(delta_1) dmu_h/dQ dh
       <=sum_n delta_n/a_n<=sum_n 2^(-n-2)<1.

Thus the whole accumulated age population is dominated by Q, and every
delta C_delta is its positive restriction to ages at most delta. Both
monotonicity in delta and the density cap 1/delta follow. There is no
independent choice of a different cohort at each delta hidden here.

For delta<=delta_N, all its age components have index at least N, so
C_delta is supported on the SAME fixed B_N. The union bound gives
Q(B_N)<=2^(-N-1), hence its relative entropy is at least
(N+1)log 2. In particular failure of UI follows from fixed small sets,
not merely a moving-support example.

## AIDA2. The exact Gaussian comparison and slow divergence

The p_j Fourier modes lie at multiples of m_j, with coefficients of
modulus at most one. The RUD Gaussian sum therefore gives the stated
bound at every observation width epsilon>=delta_(j+1). If delta lies
between delta_(n+1) and delta_n, C_delta is a convex mixture of p_j,
j>=n, and every such threshold is at most delta. Convexity of entropy
against the FIXED uniform Q proves KL(C_delta*G_delta||Q)<=delta^2.
The Gaussian leaves the denominator Q unchanged.

For the unblurred upper bound, summation by parts gives exactly

    sum_(j>=N)(delta_j-delta_(j+1))(j+2)
           =delta_N(N+2)+sum_(j>=N+1)delta_j.

The omitted final boundary vanishes by geometric decay, and the remaining
tail is at most delta_N. The normalized complete-tail entropy bound is
therefore (N+3)log 2. Mixing a partial p_n term with the complete tail
N=n+1 proves the upper bound (n+4)log 2, while the preceding fixed-set
bound gives (n+1)log 2. The recursion forcing
inf_(delta<=delta_n)Psi(delta)>=n^2 consequently makes their ratio to
any prescribed diverging Psi tend to zero.

The constraints on delta_n can all be imposed before selecting m_n.
The latter tend to infinity, so the equal mass in every periodic cell
also proves the stated weak convergence, uniformly over late-index
mixtures. No boundary regularity of the fixed B_N is used.

## AIDA3. Scope retained

The construction strengthens RUD by adding one exact positive age
integral and monotonicity of delta C_delta under one dominating measure.
It contains no postbirth path law, stable compensator, receiving Gaussian
velocity, or phase moment/source identity. It therefore rules out the
abstract BASE-measure/blurred-entropy inference only. It does not refute
the original kinetic target or an argument that genuinely uses the
missing actual dynamics.
