# Independent audit of polynomial regression, Student score, and global current legality

Date: 2026-11-13 UTC. Auditor: /root/current_bound.
Source audited: **PGRS version 1**, immutable blob
**3c8c348a7e3b15516f1748669c431284c87ee92b**,
notes/polynomial_regression_student_score_and_degree_gain.md.
Verdict: **NO_GAP_FOUND in the stated fixed-degree auxiliary scope.**
This does not establish either missing uniform bound in PGRS Section 5,
or resolve the original target.

## 1. Exact experiment and physical estimate

The audit keeps the SAME actual natural parent population and original
birth coordinate S. The only added variables are independent
Y with density eta and a fixed Gaussian epsilon Z. At c=L-tau,
O=X_c+tau Y+epsilon Z and D=V_c-Y. A physical velocity jump changes
D by its actual mark and leaves O unchanged. The combined reverse
transport is -D dot grad_O. Thus the source contains neither an
unaccounted population replacement nor an observation-noise generator.

For a polynomial P of fixed degree N, expand its small-mark increment
in nonconstant monomials in w. The small stable Gram form is positive
definite on this finite coefficient space. Uniform small-row comparison
therefore controls the coefficient norm by Gamma_(Q,small)P.
The canonical small drift is uniformly bounded because the original
q is increment-even and the Student ratio is 1+O(|w|) on small marks.
The remaining compensated small moments are absolutely integrable.
This proves the small part of PGRS5. The bounded full large-mark rate
gives the large part by Cauchy--Schwarz. The moments required for the
square are finite when 2N<n+2sigma. No constant uniform in N follows
from this finite-dimensional argument.

## 2. The score derivative and current signs

With parent (x,v) fixed, direct differentiation of

K(o,d)=eta(v-d) phi_epsilon(o-x-tau(v-d))

gives (partial_o-tau^{-1}partial_d)K
=tau^{-1} grad eta(v-d) phi_epsilon.
The Gaussian derivatives cancel, including their signs.

Differentiate the UNNORMALIZED conditional normal equations and then
integrate in d. The derivative of the test polynomial is one degree
lower and is killed by residual orthogonality. This gives exactly

partial_o g_N-tau^{-1}partial_D g_N
=Pi_N[(I-g_N) tau^{-1}grad log eta(Y)].

The actual score, including its correlation with I, is retained.
The contraction property of the same conditional projection proves
PGRS9 without a moment-matrix inverse estimate.

For the squared residual, reverse transport contributes
+2 E[R_N D dot grad_o g_N]. Reverse physical evolution contributes
+2 E[R_N L_Q g_N]-E Gamma_Q g_N.
Derivatives of the optimizing coefficients vanish by the conditional
normal equations. The full large-mark negative square remains present.
Since D dot grad_D g_N is still of degree at most N, the derivative
identity gives PGRS11. Centering D is legal because h_N belongs to
the degree-N conditional polynomial space.

The next-degree residual is orthogonal to
(D-bar D) dot h_N. Hence PGRS14 follows with the indicated positive
difference g_(N+1)-g_N. Conditional Cauchy--Schwarz and the exact
multiplication norm then prove PGRS16. Young's inequality applied
to PGRS5 gives PGRS12 after a harmless change in the fixed C_N.

## 3. Global legality: the conditional inverse derivative estimate

This is the principal additional check.

At a fixed (S,O,X,V), the conditional density of Y is proportional to

eta(y) exp(-|y-b|^2/(2r^2)),  b=(O-X)/tau, r=epsilon/tau.

Write y=b+r z. Bounded grad log eta and r<=1 give

exp(-C|z|) <= eta(b+r z)/eta(b) <= exp(C|z|).

Both Gaussian normalizing integrals are positive and finite uniformly
in b and r. Consequently this conditional measure is sandwiched,
up to structural constants, between the two fixed integrable weights
exp(-|z|^2/2-C|z|) and exp(-|z|^2/2+C|z|).

On polynomials of fixed degree N the norm of every fixed derivative
in the upper weight is bounded by the polynomial norm in the lower
weight. This follows from equivalence of finite-dimensional norms;
the polynomial's translation V-b is irrelevant because the inequality
holds for every polynomial in z. Returning to D gives the factor
r^{-2|beta|}. Averaging over the actual posterior of (X,V), with the
same nonnegative mixture weights on both sides, proves PGRS21.
There is no inverse-Gram assumption hidden in this step.

For clarity, the coefficient estimate PGRS22 can be seen from the
exact Taylor identity, valid for each multi-index beta,

partial^beta P(0)
=sum_(|kappa|<=N-|beta|)
  (-D)^kappa partial^(beta+kappa)P(D)/kappa!.

Take conditional expectations, use Cauchy--Schwarz term by term,
and then PGRS21. Since r<=1, every derivative factor is bounded
by r^{-N}. Squaring the finite sum yields precisely a constant
times

r^{-2N}(1+E[|D|^{2N}|S,O]) E[P(D)^2|S,O].

For g_N the last conditional norm is at most one. For the vector h_N
it is at most C tau^{-2}, by PGRS9 and e_N<=1.

Thus E[|D|^2 |h_N|^2] is bounded, on a fixed positive tau interval
with fixed epsilon>0, by a constant times 1+E|D|^{4N+2}.
Indeed the only conditional moment product is bounded by
(1+M_(2N))(1+M_(2N+2)); conditional Holder or the elementary
comonotone-moment inequality bounds this by C(1+M_(4N+2)).
This proves the claimed transport integrability.

## 4. Full jump, spatial boundary, and time passage

The full polynomial increment bound and NDP4 give, pointwise in
the actual parent and auxiliary receiver,

Gamma_Q^V g_N <= C_N |coeff(g_N)|^2
                      (1+|V|^{2N}+|Y|^{2N}).

For small marks this follows by the nonconstant Taylor expansion;
for large marks use the actual full moment bound and D=V-Y.
After conditioning, the coefficient estimate multiplies two moments
of degree at most 2N. Conditional Cauchy--Schwarz bounds their
integral by a moment of degree 4N in (V,Y). This verifies the
global square estimate stated in the source. The physical mean
then follows directly from PGRS5 and Cauchy--Schwarz.

The expanding spatial cutoff produces a boundary term controlled by
E[|R_N|^2 |D|]. The same coefficient argument bounds it using degree
4N+1 moments. Its tail tends to zero by integrability. Integration
by parts in D can first be made with velocity cutoffs; the required
boundary tails are controlled by the same fixed-degree moments.

For almost every birth S, on compact output and positive-tau sets,
the finite moment matrix is continuous, positive definite, and locally
absolutely continuous in time at the fixed classical natural stage.
Its inverse is therefore bounded on each such compact set. One can
differentiate its finite matrix formula there. The estimates above
then permit integration over S and removal of output and velocity
cutoffs in the distributional time identity. Uniform path moments
strictly beyond 4N+2, supplied by the FIXED NML lift, supply the
time-integrable domination. This proves the global chain-rule
interpretation claimed by PGRS on each fixed positive floor.

The constants used for this legality passage may deteriorate as
epsilon or the positive floor tends to zero. The source explicitly
retains that limitation. Its separate score estimate, rather than
these coefficient constants, is the structural estimate proposed
for later use.

## 5. Value faces and conditional degree averaging

Every polynomial space contains the scalar output predictors. Thus
the risks are decreasing with N and bounded above by the original
product-output Brier risk. The existing fine logarithmic budget
therefore applies uniformly over admitted degrees in one fixed
dimension.

The initial full (O,D) kernel is exactly PGRS18. On compact x,o,d,
restricting |Z|<=1 gives a uniform positive lower bound when
L is in [L0,2L0]. The global upper bound follows from bounded eta.
Combining the two genuine initial color masses gives a positive
full conditional variance floor, uniform over ALL predictors.
This is the same exact kernel independently established in the
AFRP audit ef6b3b051c02868c3549f9d5d43ebafac80e0655.

Under the explicitly conditional hypothesis mathfrak M_N<=M_*,
Cauchy--Schwarz in degree and
sum_(N<K) Delta_N=e_0-e_K<=e_0 give PGRS20 with K^{-1/2}.
The subsequent integration uses dtau/tau=-dz and the two fine
logarithmic budgets, so its unweighted transport cost is as stated.

No estimate in this audit bounds the actual conditional multiplication
norm uniformly in degree or output. No estimate controls the growth
of C_N or its resulting exponential comparison factor. The full
negative physical square remains available, but its ability to pay
those two costs is an unresolved mathematical obligation.
