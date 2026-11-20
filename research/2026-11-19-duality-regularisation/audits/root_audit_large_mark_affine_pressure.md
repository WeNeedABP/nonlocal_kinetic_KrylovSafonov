# Independent audit of the killed-cohort affine pressure estimate

Date: 2026-11-19 UTC. Auditor: `/root`.
Candidate: `../notes/challenge_large_mark_killing_relative_gap_and_affine_pressure.md`,
Git blob `53f86b5832e0701e60a8f23cdbc1385388faf3ae`.

Verdict: **NO_GAP_FOUND** in the stated K18--K25 affine-pressure and
sharp-scaling conclusions, conditional on the independently audited
K1--K17 killed-gap and moment input. The complete candidate, the
focused K1--K17 audit `duality_audit_large_mark_relative_killing.md`
(blob `b414519d473f8a3444a11af50136d993164fbe8f`), and the full PWI
and FPI sources identified by the candidate were read.

This audit also opened and read the primary source, Denis Serre,
*Compensated integrability. Applications to the Vlasov--Poisson equation
and other models in mathematical physics*, arXiv:1803.02641v3,
<https://arxiv.org/pdf/1803.02641>, printed pages 5--6: determinant
measure, Theorem 2.2, and the measure-valued extension immediately
following that theorem. No new compensated-integrability theorem is
claimed here.

## 1. Exact current and finite divergence

The fixed Galilean coordinate is xi=X-(t-s)v_* and its velocity is
U=V-v_*. On the alive record, the affine tests 1 and U_j are
annihilated by the TRUNCATED even generator. Its remaining source
is minus the pre-kill hazard. This is precisely the second
representation K3(ii), obtained by subtracting the literal full-row
postjump receiving exit. Consequently K19 is the distributional
row-divergence identity, including birth and surviving terminal faces.
There is no separately evaluated divergent full-tail first moment.

The finite actual second moment in K17 makes every entry of Mmat a
finite measure. It requires no spatial moment. The mass identity
M_A(s+h)+int_s^(s+h) int kappa dmu_t^A dt=M gives D_0<=2M exactly.
For each momentum row, the birth cell contributes at most M epsilon,
the surviving terminal face at most C_R M epsilon by Cauchy--Schwarz,
and the integrated hazard at most
C Lambda R^(-sigma)h^(-1) times h C_R M epsilon. Thus every
D_j<=C_R M epsilon, j>=1. This verifies the componentwise scaling
rather than replacing all rows by the mass-row bound.

## 2. Reconstruction of the affine compensated-integrability input

Write n=d+1. For a finite positive symmetric matrix measure N with
finite row divergence, Serre's theorem and the whole-space cutoff
argument give

    ||density[(det N)^(1/n)]||_(n/(n-1))
                                      <=C_n ||Div N||_TV.

The cutoff error is bounded by C R^(-1)||N|| and vanishes as the
cutoff radius tends to infinity. This is applicable to matrix
measures, not just to initially smooth densities.

For a positive diagonal B, define N'=B(B_#N)B^T. Direct testing gives
Div N'=B B_#Div N. The determinant-measure L^(n/(n-1)) norm changes
by (det B)^(1/n): for densities its three contributions are
2/n from the matrix factors, -1 from the density Jacobian, and
(n-1)/n from the L^p integration Jacobian. Choosing b_j=1/D_j,
and using b_j=1/(D_j+eta) before eta decreases to zero if a component
vanishes, yields

    int density[(det N)^(1/n)]^(n/(n-1))
                         <=C_n (product_j D_j)^(1/(n-1)).

This reconstructs FPI2--3 with the correct dimension and Jacobian.

## 3. Spatial observation and same-population covariance

Convolution by a fixed spatial probability Gaussian preserves positive
symmetry and commutes with row divergence. Each component's total
variation cannot increase. The time-retaining convolved tensor is an
ordinary matrix density. Its entries are the SAME alive population's
spatially observed mass, first moment and second moment. Conditional
second moments are finite almost everywhere by the global K17 bound.
Its block determinant is exactly

    rho_delta^(d+1) det Cov(V | noisy current position).

Centering V by v_* does not change this covariance. Substituting the
componentwise divergence bounds in the affine theorem gives K21:
the right side is C_R epsilon M^((d+1)/d). Neither a velocity ground
nor a conditional density of V is required.

For every observation time in the final half of the interval, restart
the same original alive record h/2 earlier. The restart weight is
past measurable, and the old killing radius is at least R times the
new natural velocity scale. Its terminal law is exactly the current
alive population, so K22's risk and K21's covariance are on the
same carrier at the same fixed spatial blur.

For each conditional law, choose the conditional mean as the slab
center. Truncation only reduces the squared projection, so
Risk_(epsilon_0)<=lambda_min(C_delta)/epsilon_0^2. Also the geometric
mean of the covariance eigenvalues is at least the least eigenvalue.
Integrating gives a lower bound epsilon_0^2 kappa_* int rho_delta^p_*
for K21's pressure. Since epsilon_0 is a fixed multiple of epsilon,
K24 follows with the factor epsilon^(-1). The direction of both
inequalities in K23 is correct.

## 4. The sharp fresh-birth calibration

For the constant-row process with point birth and cutoff R epsilon,
the scaling t-s=h tau, x=h epsilon xi, v=epsilon u, h=epsilon^sigma,
removes epsilon from both the truncated jump generator and the killing
hazard. A Gaussian observation of width kappa h epsilon scales in
exactly the same way. Its normalized profile has positive surviving
mass, a finite L^p norm for p>=1 because of the Gaussian bound, and
is independent of epsilon. The change of variables therefore gives
K25 with exponent h(h epsilon)^(-d(p-1)). At p=(d+1)/d this is
exactly epsilon^(-1).

A probability time convolution at width h only changes the normalized
profile, so it cannot change this exponent. Paying a new mass-one
birth face at order h^(-1) intervals likewise restores delta^(-1).
The candidate correctly excludes a uniform unsmoothing conclusion
from this estimate. It does not use the calibration as a counterexample
to the target or to regularity of a fixed positive-age law.

The strongest audited conclusion is a natural-scale spatial pressure
bound for honest surviving cohorts, with relative true-exit debits
and actual finite moments. A relation between ages or a shared
long-lived current is still needed to improve its critical scaling.
