# Global endpoint nonconcentration does not replace the reference product law

Date: 2026-10-30. Author: `/root/same_law_clock`.
Status: complete correlated frozen-prior counterexample to a proposed
extension of ABR. It is not an actual evolving kinetic-law counterexample.

Question addressed: can the actual-reference quadratic rectangle bound in
`clock_actual_baseline_projected_rectangle.md` be transferred using only
the global velocity or full-phase directional nonconcentration bounds
proved in OBC, without information about velocity at a fixed position?

Answer: **no for those hypotheses alone**. The obstruction persists even
when BOTH position and velocity marginals have smooth bounded densities,
every affine phase projection has a uniform positive-power slab bound,
and the entire family of small-ellipsoid determinant bounds holds with
a positive exponent.

## GNI1. A correlated prior with strong global nonconcentration

Let X have a smooth probability density p supported in `(1,2)`, with p
positive on a compact subinterval, and put

    V=X^2.                                                  (GNI1)

Both X and V have smooth bounded densities; the latter is
`p(sqrt(v))/(2sqrt(v))` on `(1,4)`. Nevertheless V is determined by X.

For every unit phase direction `(a,b)`, every center c, and `0<rho<=1`,

    P[|aX+bV-c|<=rho]<=C rho^(1/2).                         (GNI2)

Indeed, if |b| is bounded below, the sublevel set of the quadratic
`ax+bx^2-c` in `[1,2]` has length at most `C sqrt(rho)`. If |b| is
small, `|a+2bx|` is uniformly bounded below there, giving the stronger
bound `C rho`. For example split at `|b|=1/10`.
The constants are uniform in direction and center. In particular this
law charges no affine hyperplane.

It also has a uniform ellipsoid bound. For every positive definite
2-by-2 matrix E and every center z,

    P[((X,V)-z)^T E^(-1)((X,V)-z)<=1]
       <=C (det E)^(1/6).                                 (GNI3)

Here is a proof that does not assume a particular ellipse orientation.
Let the displayed event have probability m>0, and condition on it.
The resulting X density is at most `||p||_infinity/m`. Three disjoint
quantile blocks of fixed positive conditional probabilities can therefore
be chosen with pairwise separations at least `c m/||p||_infinity`.
For three independent conditional samples, their parabola triangle has
oriented doubled area

    (X_2-X_1)(X_3-X_1)(X_3-X_2).

Its squared expectation is `6 det Cov(X,X^2)`. The quantile blocks give
the lower bound `c(m/||p||_infinity)^6` for that determinant. On the
other hand, support in the ellipse implies `Cov(X,X^2)<=E`, hence its
determinant is at most det E. This proves GNI3.

Combining GNI3 with the slab bound GNI2 shows, for ellipse semiaxes
`r_1>=r_2`,

    P[ellipse]<=C [min(1,r_1)min(1,r_2)]^(1/3).             (GNI4)

For both axes at most one use GNI3; for a long ellipse use its enclosing
thin slab and GNI2. Thus this prior satisfies OBC-type determinant-ratio
upper bounds with a fixed nondegenerate covariance proxy and every
power `p<=1/6`, up to a structural constant. In particular such endpoint
estimates with `l^2/L^2<=1/3` cannot distinguish it from an admissible
candidate prior. The target permits arbitrary ellipticity contrast.

These statements continue to hold, with uniform constants, after adding
independent Gaussian noise in the velocity coordinate. They also hold
for Gaussian noise whose variance depends on X but stays between fixed
multiples of one reference variance: compare the Gaussian kernels
pointwise and then average the translated versions of GNI2--4.

## GNI2. The same genuine stable rows and interior bridges

Use the exact Gaussian-clock row family PHR5--7:

    P_(x,q)=N(0,a_q(x)q),
    a_q(x)=1+epsilon cos(n_jx),      q in I_j,

with `q_j=n_j^(-1/(alpha+1/2))`, `h_j=q_j^alpha`, and the same lacunary
bands. Its physical row is even and uniformly stable-comparable, as
proved in PHR6. If desired, choose different fixed positive variances
on two disjoint macroscopic q-bands so that the global ellipticity
ratio permits `p<=1/6`; this does not affect the small-band calculation.

At each hypothetical pre-jump point now use GNI1 instead of the
Haar-times-zero prior. At bridge fraction `r in [1/4,1/2]`,

    M=X^2+sqrt(a_q(X)q r)G.

The terminal projected observation before its auxiliary Gaussian is

    Y_h=T_h(X)+h sqrt(a_q(X)q r)G,
    T_h(x)=x+h x^2.                                       (GNI5)

For all sufficiently small h, T_h is a uniformly smooth increasing
diffeomorphism on a neighborhood of the support of p, with derivative
`1+2hx` bounded above and below. Thus terminal projection does not mix
different X fibers in this example: it is essentially an invertible
change of the position coordinate.

Add the HZS auxiliary Gaussian of variance
`theta h^2(q(1-r)+R_h)`. The total conditional variance is

    h^2[q r a_q(X)+theta(q(1-r)+R_h)].                      (GNI6)

The projected density is uniformly bounded above, independently of
the matched scale, q, h, R_h, and theta in a fixed positive interval.
Indeed T_h pushes p to a density with uniformly bounded supremum, and
GNI6 is comparable with one fixed variance. The Gaussian comparison
and convolution bound give the assertion. Therefore all corresponding
fine power entropies `integral m_theta^p`, for fixed p>1, stay bounded.

The interior phase prior in GNI5 also retains all global concentration
properties in GNI1--4, uniformly in the clock size. Its velocity
marginal even has a uniformly bounded density, by the same comparison
after pushing X through `x -> x^2`.

## GNI3. The exact quadratic coefficient loss stays positive

At epsilon zero, set

    s_theta^2=h^2[q r+theta(q(1-r)+R_h)],
    p_h=(T_h)_#p,
    phi_h=T_h^(-1).

Then the projected density and first coefficient-label variation are

    m_theta=p_h*g_(s_theta^2),
    b_theta=[p_h cos(n_j phi_h)]*g_(s_theta^2).              (GNI7)

By the exact algebra ABR21--22, the quadratic amplitude loss of the
coefficient potential is

    J_j=integral b_theta0^2/m_theta0
              -integral b_theta1^2/m_theta1.               (GNI8)

It is nonnegative by data processing. On q in I_j, h in J_j,
`r in [1/4,1/2]`, and `R_h/q_j in [1,2]`, the numbers
`n_j s_theta` remain in fixed positive compact intervals, with a
uniform gap between their squared values for theta_0 and theta_1.

For clarity, the high-frequency asymptotics needed here follow directly
from the Gaussian integral, not from an unproved pseudodifferential
statement. Uniformly on compact sets where p_h is positive,

    m_theta(y)=p_h(y)+o(1),
    b_theta(y)=p_h(y)
       exp[-(n_j s_theta phi_h'(y))^2/2]
                         cos(n_j phi_h(y))+o(1).           (GNI9)

To verify it, write the convolution with a standard Gaussian variable z.
Since `s_theta=O(1/n_j)`, Taylor expansion gives

    n_j phi_h(y-s_theta z)
       =n_j phi_h(y)-n_j s_theta phi_h'(y)z
                         +O(h z^2/n_j),

and `p_h(y-s_theta z)=p_h(y)+O(|z|/n_j)`. The derivatives are uniformly
bounded and `phi_h'=1+O(h)`. Integrating the cosine against the Gaussian
gives GNI9; Gaussian tails pay the Taylor truncation.

The conditional Cauchy--Schwarz bound

    b_theta^2/m_theta <=[p_h cos^2(n_j phi_h)]*g_(s_theta^2)

controls the tails and the regions where p_h is small. Exclude such a
region with arbitrarily small p_h mass, use GNI9 on the remainder,
and then restore it by this bound. Finally,

    integral p_h(y)cos^2(n_j phi_h(y))dy
       =integral p(x)cos^2(n_j x)dx ->1/2.

It follows uniformly over the compact matched parameters that

    integral b_theta^2/m_theta
       =(1/2)exp[-n_j^2 s_theta^2]+o(1),                  (GNI10)

because `phi_h' ->1` as h~h_j decreases to zero. Hence, for all large j,

    J_j>=c>0.                                             (GNI11)

This proves a positive loss already at the EXACT quadratic level used
in ABR. If a fixed small coefficient perturbation epsilon is desired,
the corresponding p=1 potential loss is `epsilon^2 J_j+O(epsilon^3)`
with a uniform remainder. Here is a short direct check. Write
`Q_epsilon=m_epsilon+epsilon b_epsilon` and
`J_epsilon=integral b_epsilon^2/m_epsilon`. The mass terms in
`integral Q_epsilon^2/m_epsilon` are independent of theta, so the
amplitude loss is exactly epsilon squared times the amplitude loss of
J_epsilon. If `c_epsilon=b_epsilon/m_epsilon`, then `|c_epsilon|<=1`
and differentiation gives

    J_epsilon'=integral(2 c_epsilon b_epsilon'
                                  -c_epsilon^2 m_epsilon').

The Gaussian variance score is
`(u/(2v_epsilon))(Z^2-1)`, with `|u/v_epsilon|<=C` uniformly on these
mixtures. Therefore both `||m_epsilon'||_1` and
`||b_epsilon'||_1` are uniformly bounded. Hence
`|J_epsilon-J_0|<=C|epsilon|`, proving the uniform cubic remainder
without any lower bound on the mixed density. One fixed small epsilon
retains the lower bound `c epsilon^2` for all large j.

## GNI4. The projected rectangle still diverges

The future-clock event in GNI3 has uniformly positive probability by
the elementary Poisson construction in PHR4. On that event the leverage
denominator is at most `C q_j`. Integrating the actual bridge length
factor q dr, the q-band nu measure, and the h-band length gives

    q_j/q_j * q_j^(-alpha) * h_j ~ 1.

Thus each band contributes at least c to the quadratic projected
rectangle, or `c epsilon^2` to its fixed-small-perturbation version.
Summing the lacunary bands diverges. Every projected fine power entropy
remains bounded, and all global nonconcentration statements above remain
uniform across the bands.

The labels `cos(n_j X)` are fixed throughout the terminal-lag average.
There is no terminal-dependent choice hidden in the example. Their
persistence comes from the correlation `V=X^2`: the map `X -> X+hV`
retains their spatial information over the whole h-band. Global velocity
diffuseness gives no cancellation because the observed position already
determines which velocity value is present.

## GNI5. Consequence for the research route

This counterexample rules out replacing ABR's reference product-law
input by global velocity density, global directional Frostman bounds,
no-affine-hyperplane-mass statements, or the available low-power
ellipsoid bounds alone. Even their conjunction does not pay the
projected rectangle.

The extra information must use actual physical evolution, a conditional
velocity statement at fixed position, or another property that excludes
the persistent correlated priors above. The example itself is static
and is NOT claimed to be preserved by the stable kinetic dynamics.
Consequently it neither disproves the target nor rules out a nonlinear
estimate using the actual source/curvature budgets. It identifies exactly
why the new OBC global endpoint estimates, although useful, are not by
themselves the missing nonlinear extension of ABR.
