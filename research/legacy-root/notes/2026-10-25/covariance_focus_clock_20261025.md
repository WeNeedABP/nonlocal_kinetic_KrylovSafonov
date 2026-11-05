# An exact covariance focus clock for actual martingale populations

Written by `/root/fresh_projected_mechanism`, 2026-10-25.

Status: author-checked auxiliary lemma. It makes the phase-slope residence
idea quantitative for a fixed population selected from the past. It does
not permit conditioning on a future concentration event or repeatedly
reselecting a spatial cluster without a new accounting argument.

Work in one spatial and velocity dimension throughout. The all-sigma
completed process with finite second initial position moment (in particular,
bounded initial states) in
`completed_current_rigidity_interface_20261025.md`, frozen
`4dbd7e759845b0249ad6e667d6fd61aacbfc5373`, is one admissible setting.
More generally, only square-integrable martingale velocity and integrated
position are used. No Gaussian law or regularity of coefficients is assumed.

## CFC1. Covariance identities conditional on the past

Let s be a deterministic time, or a bounded stopping time after shifting
the clock, and select an event E in the information available at s with
positive probability. Work under the conditional population law given E.
Assume X_s and V_s have finite second moments in the selected conditional
population, V is a square-integrable martingale after s, and
X_t=X_s+integral_s^t V_rdr.
For a stopping-time s, every covariance below is indexed by elapsed time
tau and evaluated at (X_(s+tau),V_(s+tau)); t denotes that elapsed clock in
the displayed differential identities. Assume that predictable quadratic
variation has density q_r (in the shifted clock when applicable), and define

\[
 A(t)=\operatorname{Var}(X_t\mid E),\quad
 B(t)=\operatorname{Var}(V_t\mid E),\quad
 C(t)=\operatorname{Cov}(X_t,V_t\mid E),\quad
 a(t)=\mathbb E[q_t\mid E].
\]

The covariance matrix is positive semidefinite. At almost every time,

\[
 A'=2C,\qquad C'=B,\qquad B'=a\ge0.
 \tag{CFC1.1}
\]

Indeed E[V_t|E] is constant, E[X_t|E] is affine, the velocity square
identity gives B'=a, and the product rule for XV has drift V^2 because X
is continuous finite variation and the velocity increment has conditional
mean zero. These arguments remain valid for arbitrary predictable state
dependence of the jump intensities.

For the CCR completion, q_t=1_(t<tau_*) integral_(|w|<=R_*)w^2 k_t(w)dw.
Thus a(t)<=a_1=C_sigma Lambda R_*^(2-sigma). Before an initial interval in
which survival drops below one half, a(t)>=c_sigma lambda R_*^(2-sigma).
For a population selected at a later time, the lower statement requires
that population to be live at its selection time and uses its own future
survival bound. The upper bound is unconditional and always retained.

## CFC2. Regression phase, residual width, and Riccati form

Where B>0, define the regression phase and residual spatial variance

\[
 \theta=C/B,\qquad S=A-C^2/B\ge0.
\]

Their exact equations are

\[
 \boxed{\quad \theta'=1-(a/B)\theta,\qquad S'=a\theta^2\ge0.\quad}
 \tag{CFC2.1}
\]

In particular a negative phase always increases at speed at least one.
The phase is not an arbitrary coefficient-dependent velocity field: it is
the actual regression coefficient of one fixed population.

Equivalently, where A>0, put

\[
 b=C/A,\qquad P=B-C^2/A\ge0.
\]

Then

\[
 A'=2bA,\qquad
 b'=-b^2+P/A,\qquad
 P'=a-2bP.
 \tag{CFC2.2}
\]

This is the exact Riccati evolution with a nonnegative covariance-pressure
term. The determinant obeys

\[
 (AB-C^2)'=aA\ge0.
 \tag{CFC2.3}
\]

Where the determinant is positive, its logarithmic derivative is aA/(AB-C^2).
The nonnegative production in CFC2.3 is an exact second-moment identity,
not an entropy bound for the actual density.

## CFC3. Quantitative residence near a spatial focus

Suppose on an interval I that B>=b_0>0 and 0<=a<=a_1. Choose ell>0 such that

\[
 \ell a_1/b_0\le1/2.
 \tag{CFC3.1}
\]

While |theta|<=ell, CFC2.1 gives theta'>=1/2. In fact the same lower bound
holds on the entire half-line theta<=ell: it is at least one when theta<=0.
Consequently theta cannot cross the strip [-ell,ell] in the decreasing
direction, and cannot reenter it after leaving through its upper edge.
Its residence in that strip is a single interval up to endpoints, of length
at most 4ell. Thus

\[
 \boxed{\quad
 |\{t\in I:A(t)\le\ell^2B(t)\}|\le4\ell.
 \quad}
 \tag{CFC3.2}
\]

The implication follows from C^2<=AB, which gives
|theta|<=sqrt(A/B)<=ell on the displayed concentration set. The set
{A<=ell^2B} itself need not be an interval; it is contained in the phase
strip interval. The argument uses only absolute continuity and the
almost-everywhere differential equation, so no pointwise differentiability
of a is needed.

This formalizes one aspect of fleeting terminal focus. A population with
spatial standard deviation at most ell times its velocity standard
deviation can have that covariance ratio for only O(ell) time once its
velocity variance is bounded below and its noise production bounded above.
The estimate is uniform over all measurable base dependence allowed in
CFC1. A spatially concentrated population spread over a complicated set
can nevertheless have a large A, so CFC3.2 is not an arbitrary-set estimate.

## CFC4. What conditioning preserves and what resetting changes

Conditioning once on any event known at the starting time preserves the
martingale property and all identities above. They also hold separately
for each member of a fixed countable past-measurable partition, with its
own initial covariance. Conditioning instead on a future receiving set
does not preserve the martingale property; CFC1.1 cannot then be used.

At a deterministic reselection time, the law of total covariance is exact:

\[
 \Sigma=\sum_i p_i\Sigma_i+
          \operatorname{Cov}(\mathbb E[(X,V)\mid E_i]),
 \tag{CFC4.1}
\]

where Sigma is the parent covariance and E_i is a partition available at
that time. The last matrix is nonnegative. Its diagonal entries are the
ordinary conditional-mean variance losses; its off-diagonal entry can
reset the signs of the individual C_i. Therefore a parent phase clock is
not automatically inherited by its selected spatial subpopulations.

For completeness, the two-dimensional determinant inequality gives

\[
 \sqrt{\det\Sigma}\ge\sum_i p_i\sqrt{\det\Sigma_i}.
 \tag{CFC4.2}
\]

One elementary proof first uses monotonicity of determinant on positive
matrices and then the two-dimensional Minkowski determinant inequality.
For positive definite M, diagonalize M^(-1/2)NM^(-1/2):
sqrt(det(M+N))>=sqrt(detM)+sqrt(detN) reduces to
sqrt((1+l_1)(1+l_2))>=1+sqrt(l_1 l_2), which is the arithmetic-geometric
mean inequality. Approximation covers semidefinite matrices, iteration
covers finite sums, and monotone finite-partition limits cover countable
partitions. This proves CFC4.2 without a Gaussian interpretation.

CFC4.2 controls the sum of residual covariance areas at one partition.
It does not bound the number of future reselections, the entropy loss under
conditioning, or an unweighted sum of focus-window lengths across a tree.
That missing reset accounting is precisely what prevents the fixed-population
focus clock from proving projected uniform integrability. No covariance
flatness rate for the polar of a singular Hessian measure is inferred.
