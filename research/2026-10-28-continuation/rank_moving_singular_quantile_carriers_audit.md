# Independent audit of moving singular quantile carriers

Date: 2026-10-28. Reviewer: /root/coupling.
CANDIDATE_VERSION: dccf3955bbedb73b43d735c099838c59bc4a0aff
REVIEW_MODE_AND_ACTUAL_PROVENANCE: a separate worker read the complete MSC
source and reconstructed the coding, measure, and continuity-equation steps.
SCOPE_CHECKED_AND_NOT_CHECKED: MSC1--4's deterministic construction and its
explicit failure to furnish two transport currents. No actual stable law,
two-current L1 counterexample, or Holder conclusion is certified.
VERDICT: NO_GAP_FOUND.

The fat Cantor construction has positive interval lengths at every stage:
the length of each stage-n interval is
2^(-n)[1-sum_(j<=n)2^(j-1)ell_j]>e 2^(-n)>0.
Every level-n interval has exactly e 2^(-n) remaining Cantor mass, because
the remaining deletions are identical within its descendants. This proves
the independent fair-bit assertion for normalized Lebesgue time on E.
The two children of a level-(n-1) interval are disjoint closed sets separated
by a positive gap, so the left/right code is genuinely unique, including
endpoints. Compactness and cylinder diameters give the asserted homeomorphism.

For nu_b, the first n blocks give mass 2^(-mn) to each allowed cylinder.
This tends to zero and rules out atoms, including binary-ambiguity points.
The fixed-bit carrier has Lebesgue measure at most 2^(-n) for each n.
For two codes agreeing through level n-1, all cumulative masses at the
corresponding cylinder endpoints agree. Inside a cylinder the possible
CDF difference is at most its common mass 2^(-m(n-1)); in a zero-mass
cylinder it is zero. The first different time digit separates the times
by at least ell_n, giving the exact uniform-norm Lipschitz constant 1/c.
Linear interpolation across each gap preserves this constant, by splitting
an interval at the two adjacent endpoints. The uniform spatial Holder
modulus follows by covering with binary cylinders. Thus joint continuity
and all claimed endpoint values hold.

Averaging nu_t over E makes the formerly fixed digit in every block an
independent fair digit. Checking finite binary cylinders proves that this
average is e times Lebesgue measure. Hence no time-independent null set
can carry nu_t at almost every time. Each individual interpolated measure
is still singular, since it is a mixture of only two singular measures.
There is no exchange of a time average with a claim of joint absolute
continuity: projecting a singular spacetime measure can have a density.

For G=a+C, the lower increment bound G(b)-G(a)>=b-a makes its inverse
1-Lipschitz. Therefore G_#da has density at most one. Strict continuity
also gives G_#(D_aG)=Lebesgue on [0,2], checked first on half-open intervals.
Pushing the mutually singular measures da and nu_t through this injective
homeomorphism preserves singularity. Consequently their two densities
are indeed complementary binary functions. Weak continuity follows from
uniform convergence of G and weak convergence of nu_t. The joint Borel
partition assertion is only needed for almost every time and follows from
the spacetime Radon--Nikodym derivative, as stated.

The most fragile interface is the missing second current. The reference
paths define j_1=G_#(G_t da), with |j_1|<=c^(-1)mu_1. In a nontrivial
interpolation gap, C_r-C_l is continuous and nonzero, so G_t da is a nonzero
signed measure; injectivity makes j_1 nonzero. If an integrable-velocity
second path law existed, its current j_0 would be absolutely continuous
with respect to dt mu_0. Adding the two continuity equations gives
partial_x(j_0+j_1)=0 on the whole real line. A spatially constant current
with finite total variation in x is zero. The two currents are supported
on mutually singular spacetime measures, so each would be zero, a
contradiction. This also covers a different proposed first path law:
an integrable one-dimensional current with a given density evolution is
unique, since the difference of two such currents is a spatial constant.

ISSUES: none identified in the stated scope. In particular the construction
does not satisfy the actual opposite transport-current premise, and the
source explicitly retains this limitation. It refutes the fixed-carrier
principle, not the two-L1-density rigidity question.
