# Dynamic fixed-partition obstruction to a trace from path coupling

Date: 2026-10-27. Author: `/root/final_actual_law`.
Status: complete auxiliary construction; independent reconstruction requested.
This is NOT a kinetic stable-process counterexample. It isolates why the
strong actual/free coupling in FRF or FMCa, even together with ATF-type
spatial Frostman estimates and equivalence to one fixed reference law,
does not by itself prove the missing uniform noisy-label trace.

The construction is one-dimensional. It has continuous absolutely
continuous positions, cadlag velocities, one fixed initial tagged law,
one fixed Borel spacetime partition, equivalent laws, arbitrarily fast
strong path coupling to a nondegenerate Gaussian spatial reference, and
uniform spatial Frostman bounds of every exponent below one. It does not
have the original increment-even stable characteristics or genuine
Gaussian-reset characteristics. Those dynamical properties must still be
used in any successful trace argument.

## DFP1. An explicit dense null subgroup carrying a large Frostman measure

Let dist(y,Z) denote distance to the integers and define

    G={x in R: dist(2^(n!) x,Z) ->0 as n increases},
    H=G+Q.

G is Borel, additive, invariant under sign change and under integer
translation; these facts follow directly from the limit and the triangle
inequality for distance modulo one. Thus H is a Borel additive subgroup
containing Q, and in particular is dense.

G has Lebesgue measure zero. On [0,1], apart from the null set of ambiguous
binary expansions, the event dist(2^(n!)x,Z)<=1/4 says that the two binary
digits immediately after position n! are either 00 or 11. For n>=4 these
pairs are disjoint. Under Lebesgue measure they are independent events
of probability one half. The probability of their holding for all n from
any fixed index onward is therefore zero. Membership in G implies this
event eventually. Integer translation and a countable union show that
G, and hence H=union_(a in Q)(G+a), are null on all of R.

Define a compact Cantor set C in [0,1] by forcing its binary digits at
positions n!+1,...,n!+n to be zero for every n>=4, and allowing every
other digit to be freely zero or one. Let Z have the independent fair
distribution on these free digits. Then C is contained in G: after
shifting n! digits, its fractional part is at most 2^(-n).

Let F(m) be the number of forced positions among the first m digits.
Then F(m)/m tends to zero, since up to scale n! the total forced count
is O(n^2). A binary cylinder of length 2^(-m) therefore has Z-probability
at most 2^(-m+F(m)). For every 0<eta<1 this is at most C_eta 2^(-m eta).
Covering an interval by at most two dyadic intervals of comparable
length gives, simultaneously for every real a and 0<r<=1,

    P(|Z-a|<r)<=C_eta r^eta.                              (DFP1.1)

Thus the same compactly supported probability is Frostman of every
exponent eta<1, while being supported in the null subgroup H. Choose
once and for all a number c in (2,3) outside H, which exists by nullness.

## DFP2. Rational polygonal approximations and one fixed label

Let W be Brownian motion with variance 2t, independent of Z and of a
Bernoulli tag I with P(I=0)=P(I=1)=1/2. Work on [0,1]. For each integer n,
choose a finite dyadic time grid and dyadic value grid, and define P_n
to be the polygonal interpolation of the rounded W-values at its time
nodes. Set its values at the first two nodes to zero, so that P_n(0)=0
and its right initial velocity is zero.

Every segment of P_n has rational intercept and rational slope. Refining
both grids makes P_n converge uniformly to W. More quantitatively, for
any prescribed a_n>0 decreasing to zero, the deterministic grids can be
chosen so that

    E sup_(t<=1)|P_n(t)-W_t| <= a_n.                       (DFP2.1)

Indeed the interpolation error is bounded by a constant times the
Brownian modulus of continuity on the time grid plus its value-rounding
error. Uniform continuity of the continuous path and dominated convergence
give (DFP2.1); the maximal Brownian norm has finite first moment. The same
choice can enforce any specified finite list of moment estimates, or
all fixed finite moments by a diagonal choice of grids. Overriding the
first node adds only the modulus on the first time interval.

Define, at level n,

    X^n_t=Z+(1-I)c+P_n(t),
    V^n_t=the right-continuous piecewise constant derivative of P_n.

The initial law (I,X^n_0,V^n_0)=(I,Z+(1-I)c,0) is independent of n.
Positions are absolutely continuous and X'=V almost everywhere;
velocities are cadlag with finitely many jumps at each level.

Now define the SAME Borel set at every level,

    A={(t,x): x belongs to H+tQ},        chi=1_A.         (DFP2.2)

It is Borel since it is a countable union, over b in Q, of the inverse
images of H under (t,x)->x-bt. Its spatial sections are dense and null.
For I=1, on each polygonal segment X^n_t=Z+a+bt with a,b rational,
so X^n_t belongs to H+tQ. For I=0, membership would imply

    c belongs to H+tQ.

The latter can occur only for t in
union_(b in Q\{0}) (c-H)/b, a fixed Lebesgue-null set; b=0 is excluded
because c is outside H. Hence for every level n,

    I=chi(t,X^n_t) for dt times probability almost every (t,path).
                                                               (DFP2.3)

The exceptional time set is independent of the sampled path and level.
The exact spatial label is therefore genuinely fixed; it is not changed
along a sequence of laws or evaluated on a changing time coordinate.

Conditioning on P_n(t) and I and using independence of Z gives

    P(|X^n_t-a|<r | I)<=C_eta r^eta                      (DFP2.4)

for all n,t,a,r and every eta<1. This is stronger than the small positive
spatial exponent supplied by ATF. It still allows singular spatial laws.

## DFP3. Equivalent laws and arbitrarily fast strong path approximation

Introduce an independent level N with fixed weights w_m>0, sum w_m=1,
and use (X,V)=(X^N,V^N). Let P be this law on the augmented space,
or its pushforward to tagged kinetic paths. For each n choose 0<eps_n<1
and tilt only the level weights to

    Q_n(N=m)=(1-eps_n)1_(m=n)+eps_n w_m.                 (DFP3.1)

The Radon--Nikodym derivative relative to P is
eps_n+(1-eps_n)1_(N=n)/w_n, strictly positive and finite. Thus Q_n and P
are equivalent, including after pushforward to the path space. Their
initial tagged law is the same, and the exact fixed partition (DFP2.3)
holds under each. All their spatial Frostman constants remain uniform.

Let the Gaussian reference path be

    Y_t=Z+(1-I)c+W_t.

It has the same fixed initial tagged law in position. The grids can be
chosen with a_m<=1, so the base mixture error in (DFP2.1) is at most one.
Then the same coupling on the augmented space satisfies

    E_(Q_n) sup|X-Y| <= a_n+eps_n.                      (DFP3.2)

Both numbers can be prescribed arbitrarily small. Higher-moment versions
follow by the same grid choice and level tilt. Thus weak convergence can
be replaced by arbitrarily fast strong path convergence without curing
the fixed-label issue. The changing equivalence constants are essential:
no uniform integrability of these likelihoods is asserted.

## DFP4. Positive Gaussian-observed risk at a shrinking scale

Let U be independent uniform time in [t_0,1], t_0>0, and G_0 an independent
standard spatial Gaussian. At time t, the reference Y has tagged densities
given by the two translates of the convolution of the compact law of Z
with N(0,2t). They are both strictly positive everywhere. On any fixed
compact interval their values have a common strictly positive lower
bound, uniformly for t in [t_0,1] and after adding Gaussian noise of any
variance between zero and one. Hence, for some c_*>0,

    E Var(I | U,Y_U+rG_0)>=c_*,             0<=r<=1.      (DFP4.1)

Gaussian L1 translation and the Lipschitz binary-risk integrand give

    |E_(Q_n) Var(I | U,X_U+rG_0)
          -E Var(I | U,Y_U+rG_0)|
                       <=C r^(-1)(a_n+eps_n).           (DFP4.2)

Given ANY prescribed r_n decreasing to zero, choose a_n+eps_n=o(r_n).
The observed risk under Q_n then stays at least c_*/2 for large n,
although its zero-noise risk is exactly zero for every n by (DFP2.3).

The fixed reference law P also has risk tending to zero as r decreases
to zero. This follows from exact label visibility: approximate chi in
L2 of its finite projected occupation measure by bounded continuous
functions, use continuity under X->X+rG_0, and bound Bayes risk by the
resulting prediction error. No density of that occupation is required.
Thus even a fixed-reference trace, equivalence of all laws, strong path
mixing, and uniform Frostman bounds do not commute these two limits.

## DFP5. What this obstruction does and does not establish

The example satisfies the observation and path-geometry properties just
listed, with dense null spatial color sections of full Hausdorff dimension.
It is compatible with ATF's exclusion of thinner sections. It supplies
no even stable-comparable velocity kernel and no actual finite Gaussian
reset construction. Its extra polygonal velocity jumps are an explicit
violation of those dynamics, not a proposed admissible replacement.

Consequently DFP is not a counterexample to the original target or to a
trace theorem proved from the full dynamics. It shows precisely that
the full dynamical information cannot be discarded after proving FRF or
FMCa. The missing estimate remains uniform fine spatial-label control
under the changing genuine reset laws, at some scale q^(-kappa), kappa<1.
