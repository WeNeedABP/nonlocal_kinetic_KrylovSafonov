# A common graph and fixed endpoint domination do not close the hidden-innovation gate

Date: 2026-11-01. Author: `/root/carrier_packing`.
Status: complete static diagnostic candidate; independent audit requested.
This is NOT a kinetic process, a martingale problem, or a target
counterexample. It identifies exactly which further information cannot be
replaced by the static consequences already established in TGI. In
particular, its experiments do not have a common causal path realization
or a stable jump compensator.

## CGS1. Statement and relevance

Fix `0<sigma<2`. There exist one bounded Borel function `b:R->R`, one
finite phase-time measure

    rho(dt,dx,dv)=1_(0<t<4, |x|<2) dt dx delta_(b(x))(dv),

one fixed positive-mass source set

    S={(s,x,b(x)):1<s<2, |x|<1},

and a sequence of STATIC experiments with `r_j down to 0`,
`a_j=1/j`, `h_j=a_j r_j^sigma`, `epsilon_j=h_j r_j`, having the following
properties. The scales r_j may be chosen from a sufficiently sparse
subsequence of `4^(-m)`.

1. The source `(s,X,v)` has exactly the normalized restriction of rho
   to S, and `v=b(X)`.
2. Independently of the source, choose the TGI pair of separated time
   fractions theta and two standard Gaussian coordinates A,B,
   restricted to the radial ball
   `A^2+B^2<(R_*/r_j)^2`. Write
   `q_theta=sqrt(theta_1^2+theta_2^2)`,
   `e_i=theta_i/q_theta`, and `c_theta=e_1-e_2>=c_*>0`.
3. The terminal phase point is `(s+h_j,Y_j,b(Y_j))`; its law is bounded
   by `C a_j^(-2) rho`, with C independent of j, and its probability of
   belonging to the SAME set S tends to one.
4. Retaining the exact source/clock/spatial-sum label
   `L_j=(s,X,v,theta,A)`,

       Y_j=X+h_j v+epsilon_j q_theta A+R_j,
       |R_j|<=epsilon_j a_j^(1/sigma).                 (CGS1)

   The last bound is pathwise, hence also conditional on the complete
   source and both Gaussian coordinates.
5. The exact common-field decoder has

       [(b(Y_j)-v)/r_j-(e_1+e_2)A]/c_theta -B ->0
                                                    in probability. (CGS2)

Consequently the raw conditional information `I(B;Y_j|L_j)` diverges,
whereas adding independent spatial Cauchy noise of size
`delta epsilon_j` gives

       I(B;Y_j+delta epsilon_j C_1 | L_j)
                              <=C_sigma a_j delta^(-sigma). (CGS3)

This reproduces the STATIC source, common-field, endpoint-domination,
kinematic-center, reconstruction, and observation-width conclusions of
TGI. Thus these conclusions alone, even with a bounded time-independent
graph and `sum_j a_j=infinity`, contain no contradiction. A closure must
use a genuine cross-time/cross-scale property of the actual kinetic law.
The full conditional remainder-velocity estimate of TGI3 is not claimed
for this diagnostic, and cannot be inferred from (CGS1).

## CGS2. Separated periodic digit fields

For j sufficiently large put

    M_j=ceil(j),       Lscale_j=j^(1/4),
    amp_j=r_j Lscale_j.

Choose dyadic periods eta_j, each strictly finer than all earlier digit
cells, and choose M_j to be a dyadic integer between j and 2j instead
if needed. This harmless choice makes all digit partitions nested. Set

    D_j(x)=floor(M_j frac(x/eta_j)) in {0,...,M_j-1},
    b_j(x)=amp_j D_j(x)/M_j,
    b(x)=sum_(j>=j0) b_j(x).                            (CGS4)

Choose r_j and eta_j recursively so that all the following hold:

    sum_j amp_j<1,
    sum_(k>j) amp_k=o(r_j),                             (CGS5)
    h_j/(smallest cell width among indices k<j)->0,
    h_j times the number of earlier cell boundaries in [-2,2]->0,
    eta_j<=epsilon_j a_j^(1/sigma),
    eta_j/(epsilon_j a_j^(1/sigma))->0.                  (CGS6)

There is no compatibility problem. First choose the next r_j arbitrarily
small relative to the finitely many earlier periods and amplitudes; then
choose its eta_j arbitrarily small relative to epsilon_j and the earlier
dyadic cell widths. Future amplitudes are chosen still smaller. For
example impose the stronger tail inequalities
`amp_(j+1)<=2^(-j) r_j`, and shrink further at every later step. This
also makes the sum in (CGS4) converge uniformly to a bounded Borel b,
with `0<=b<=1`.

The source X is uniform on (-1,1). Every D_j(X) is exactly uniform on
its M_j possible values, since eta_j divides the length of this interval.
No independence between different D_j is required below. The new A,B,
theta are independent of X.

## CGS3. Construct the endpoint by replacing one fine digit

Let

    T_j=(e_1+e_2)A+c_theta B,
    k_j=round(M_j T_j/Lscale_j),
    d_j=(D_j(X)+k_j) mod M_j,
    y0_j=X+h_j b(X)+epsilon_j q_theta A.                (CGS7)

Write the unique half-open cell representation, ignoring endpoints of
zero probability,

    y0_j=eta_j m +(eta_j/M_j)(d0+u),
    m in Z, d0 in {0,...,M_j-1}, 0<=u<1.

Replace only its j-th digit:

    Y_j=eta_j m +(eta_j/M_j)(d_j+u).                  (CGS8)

Thus `|Y_j-y0_j|<eta_j`, proving (CGS1). Define the terminal velocity
to be b(Y_j). This definition is an experiment on source variables; it
is NOT a specification of a velocity path between source and endpoint.

With probability tending to one no cyclic wrap occurs in (CGS7).
Indeed for a fixed integer k, a uniform D has wrap probability at most
`min(1,|k|/M_j)`, so after averaging the tight Gaussian T_j,

    P(wrap)<=C/Lscale_j+1/M_j ->0.                    (CGS9)

On the no-wrap event the j-th contribution satisfies

    b_j(Y_j)-b_j(X)=r_j T_j+O(r_j Lscale_j/M_j).       (CGS10)

The ratio Lscale_j/M_j tends to zero.

## CGS4. Earlier digits stay fixed and later digits are negligible

The radial cutoff gives `|A|<=R_*/r_j`; hence, pathwise,

    |Y_j-X|<=h_j(1+C R_*)+eta_j ->0.                 (CGS11)

For each j the earlier sum `b_<j` is constant on a finite dyadic
partition of every bounded interval. By (CGS6), the uniform source X
lies within the right side of (CGS11) of an earlier boundary with
probability tending to zero. Outside that event,

    b_<j(Y_j)=b_<j(X).

Without the radial cutoff the same statement follows by first bounding
the Gaussian A and then letting that bound grow. The later contribution
is bounded by `2 sum_(k>j) amp_k=o(r_j)` uniformly. Combining these facts
with (CGS9)--(CGS10) proves

    b(Y_j)-b(X)-r_j T_j=o_P(r_j),                    (CGS12)

which is exactly (CGS2). The same displacement bound, and the uniform
source time, imply return to S with probability tending to one. Notice
that all experiments use the same b and the same rho.

## CGS5. Endpoint domination by the fixed reference measure

Here is the quantitative density estimate; it does not assume that a
small spatial displacement preserves absolute continuity.

Condition on theta. Its q_theta is bounded above and below. In the
untruncated experiment A has a Gaussian density of width comparable to
epsilon_j in the y0 coordinate. The truncated joint Gaussian pair has
density at most twice the unrestricted pair for all sufficiently large
j, so proving an upper bound for the latter and dropping the radial
indicator proves the same bound for the former.

First consider the map

    x -> z=x+h_j b_<j(x).

The earlier digit partition has minimum cell width ell_j>0. Since
`h_j ||b_<j||_infinity=o(ell_j)`, this piecewise translation sends
Lebesgue measure restricted to (-1,1) to a measure of density at most
3: at a fixed z, only its own cell and the two adjacent original cells
can contribute. The remaining drift satisfies

    |h_j(b(x)-b_<j(x))|<=C epsilon_j Lscale_j.

The integral over z of the supremum of a Gaussian of width epsilon_j
under shifts of size at most `C epsilon_j Lscale_j` is at most
`C(1+Lscale_j)`. Therefore, uniformly in y and theta,

    integral_(-1,1) g_(epsilon_j q_theta)
                         (y-x-h_j b(x)) dx
                                      <=C(1+Lscale_j).        (CGS13)

For the digit replacement, fix an output y, its output digit d, and a
possible old digit d0. The corresponding preimage y0 differs from y
by `(d0-d)eta_j/M_j`. On that branch, the map from A to output y has
constant derivative epsilon_j q_theta. Its branch indicator includes
the requirement `d_j(x,A,B)=d`; for an upper density bound discard that
indicator. Sum over the M_j possible old digits, integrate B out, and
apply (CGS13) to each shifted y. This gives the endpoint spatial density
bound

    ||density(Y_j)||_infinity<=C M_j(1+Lscale_j)
                                    <=C j^(5/4)<=C a_j^(-2). (CGS14)

The radial cutoff is part of the constructed experiment; without it the
Gaussian tail would leave the compact support of the displayed rho.
It and (CGS11) keep the endpoint in (-2,2) for all large
j. Source time is uniform on (1,2), and its deterministic translation
stays in (0,4). Since terminal velocity is precisely b(Y_j), (CGS14)
is the asserted domination by the fixed graph measure rho. Constants
absorb the fixed normalization of its source restriction.

## CGS6. Exact information statements

For the untruncated Gaussian pair B is standard normal independent of
L_j. The radial truncation changes their joint law by total variation
tending to zero. Equation (CGS2), fixed equiprobable finite Gaussian
quantizations, and the finite-alphabet entropy bound imply, exactly as
in TGI7,

    I(B;Y_j|L_j)->infinity.                           (CGS15)

On the other hand the label determines y0_j and (CGS1) gives the
pathwise remainder bound. If C_1 is an independent standard Cauchy
variable, the conditional channel/reference-entropy argument gives

    I(B;Y_j+delta epsilon_j C_1|L_j)
      <=C E log(1+|R_j/(delta epsilon_j)|^2)
      <=C_sigma (eta_j/epsilon_j)^sigma delta^(-sigma)
      <=C_sigma a_j delta^(-sigma).                  (CGS16)

The elementary inequality `log(1+u^2)<=C_sigma |u|^sigma` is valid for
every `0<sigma<2`. Thus even the complete noisy-channel cap can coexist
with the common graph, fixed reference measure, and uniform source.

## CGS7. What this diagnostic does and does not exclude

The experiment uses an adaptive fine-digit replacement after the
Gaussian spatial displacement. It can encode a continuous hidden mark
in an arbitrarily small displacement. Its common field reads that
mark at velocity scale r_j. The fixed reference measure and the exact
`a_j^(-2)` scale of endpoint domination do not prohibit this.

There is no construction here of a family of compatible trajectories
with `X'=V`, and no predictable stable row realizing the replacements.
In particular (CGS12), an unconditional convergence-in-probability
statement, cannot replace the actual conditional velocity maximal
estimate: the rare wrap and coarse-boundary events can be known from
the source and the selected skeleton. A full path law would have to
pay for those events using genuine remainder randomness while retaining
its uniformly nondegenerate symmetric compensator. That is extra
structure absent from this diagnostic.

Accordingly this file only closes the proposed STATIC inference from
common-field/Lusin/endpoint-domination facts to observation stability.
It leaves open a chronological or cross-scale argument using the full
actual-law characteristics, including the stronger conditional
remainder-velocity bounds. It does not weaken any proved actual-law
theorem in CPK, PCR, OCK, or TGI.
