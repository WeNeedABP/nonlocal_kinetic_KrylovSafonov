# Uniform localized-patch hitting bounds from all subsets of the actual proposals

Date: 24 November 2026 UTC. Author: `/root/current_transfer`.
Identifier: **CPH38**, version 1.
Status: written controlled-law auxiliary lemma; independent audit requested.
It extends the probability estimate used in RPH38/RPF38 to bounded
predictable increment-even rows. It is not an estimate for arbitrarily
small target scales, a full transition-density theorem, or a current
comparison for the Gaussian objective.

Exact preceding sources read: RPH38,
`challenge_localized_patch_reference_history.md`,
6cf874c54ccfe8565e95d61bbfd8880388170d3f; RPF38,
`challenge_localized_patch_full_remaining_age.md`,
6e9ee5b79c484baa58a6db9da37e1278c12bb038; their independent review
`transfer_audit_localized_patch_reference_histories.md`,
db6449488fe553e767686b63155ec313ed304172; and RSH38,
05fec1305fd6a28c0be26d8963bd4a61f4a6e362, for the exact normalized
kinetic direction. The subset argument below does not assume the
independence of accepted jumps that held for RPH's constant row.

## 1. Law, geometry and the scale restriction

Fix 0<sigma<2, m=2/sigma, A_1=(m+2)/2,
B=sqrt(m(m+2))/2, and one compact normalized time interval I.
Its endpoints are fixed structurally; examples are [-theta,0] and
[-theta,1]. Put

    l(u)=(1-A_1 u,Bu).

This vector is bounded above and away from zero on I. Consider the
original full stable jump experiment, starting from zero, with activity
epsilon and any predictable acceptance row

    0<=q(u,h)<=Q, q(u,h)=q(u,-h).                    (C1)

The row may depend on the whole available past, including the sending
phase. Construct it from a Poisson proposal measure of intensity
epsilon du nu_sigma(dh) da, 0<=a<=Q. Accept when a<=q(u,h).
All physical marks are present. The same proof applies to finite
annular approximations and their native limits.

Let X denote its terminal displacement in the free coordinates.
Write C_I={h l(u):u in I,h in R} for the closed double cone.
Fix a compact target set K separated from zero. If a stronger
off-cone conclusion is desired, assume dist(K,C_I)>0.

For every fixed N there are structural c_N,C_N,rho_0>0 such that,
for 0<epsilon<e^-1, 0<rho<rho_0 and

    epsilon rho^(-sigma)[log(1/epsilon)]^sigma<=c_N, (C2)

one has uniformly in the actual predictable row and z in K,

    P(X in B_rho(z))<=C_N epsilon rho^2+C_N epsilon^N. (C3)

If K is also off C_I, the stronger bound is

    P(X in B_rho(z))<=C_N epsilon^2 rho^2
                                         +C_N epsilon^N.       (C4)

The condition is essential to this proof. For epsilon=C k^(-sigma/2)
and rho=k^-gamma with any fixed gamma<1/2, it holds for all large k.
Thus it includes both optimized patch radii in RPH and RPF.

## 2. The deterministic proposal density

The image of du nu_sigma(dh) under (u,h)->h l(u) has density

    n(z)=c_sigma/B |h(z)|^(-2-sigma)
                        1_{u(z) in I},
    h(z)=z_1+(A_1/B)z_2, u(z)=z_2/[B h(z)].          (C5)

The Jacobian is B|h|. On the cone, |h| is comparable to |z|.
Consequently, for n_a=n 1_(|z|>=a),

    ||n_a||_1<=C a^-sigma,
    ||n_b||_infinity<=C b^(-2-sigma)                (C6)

for every positive a,b. The upper row bound Q may be included in
these constants. These are PROPOSAL measures, independent of which
marks the actual predictable row accepts.

## 3. A small-noise event uniform over adaptive acceptance

Choose

    a=rho/[K_N log(1/epsilon)],                     (C7)

with K_N a sufficiently large fixed constant. Let M be the compensated
accepted sum of proposals whose phase increment has norm below a.
Because q is increment-even, the symmetric-annulus compensation
vanishes. The endpoint decomposition is therefore exactly

    X = sum_(accepted large proposals) z_j + M.      (C8)

Changing from the original physical compensation cutoff to the
Euclidean phase cutoff introduces no drift. This uses evenness and
is also valid when sigma>=1. Large jumps need no first moment.

For a unit vector e and t>0, the exponential martingale estimate for
the bounded jumps gives

    E exp(t e.M)
       <=exp[C epsilon t^2 a^(2-sigma) exp(t a)].    (C9)

Indeed the predictable cumulant is bounded using
exp(t x)-1-t x<=C t^2 x^2 exp(t a) for |x|<=a and
the full small-jump second-moment integral. The estimate holds for
every predictable q in (C1); accepted jumps need not be independent.
It follows first on finite small annuli and then by their L2 limit.

Set t=1/a. By (C2), the exponent in (C9) is bounded uniformly.
If |M|>rho, one of its two signed coordinates exceeds rho/sqrt(2).
The Chernoff bound and (C7), with K_N large enough, therefore give

    P(|M|>rho)<=C_N epsilon^N.                      (C10)

No conditioning on a future small-noise event or on accepted large
jumps is used. An unconditional exponential martingale bound suffices.

## 4. Adaptive acceptance is handled by a sum over proposal subsets

On |M|<=rho, a hit in B_rho(z) implies that the sum of the ACTUALLY
accepted large proposals lies in B_(2rho)(z). Those accepted proposals
are one subset of the full finite Poisson proposal configuration.
Thus, regardless of their adaptive selection,

    P(X in B_rho(z), |M|<=rho)
       <= E sum_(S subset large proposals)
                            1_(sum_(j in S) z_j in B_(2rho)(z)).

The Poisson factorial-moment formula evaluates the last expression as

    sum_(j>=0) epsilon^j/j! int_(B_(2rho)(z))
                                      (Q n_a)^{*j}(y)dy.       (C11)

This is an upper bound by the expected NUMBER of successful subsets.
It needs no independence between accepted marks and the small noise.
There is no negative Poisson exponential in (C11), and none is
inserted. The j=0 term vanishes because the target is away from zero.

## 5. Convolution bounds with one or two necessarily large summands

Choose d>0 smaller than the distance of the enlarged target K+B_(2rho_0)
from zero. For every representation y=x_1+...+x_j with y in that set,
at least one |x_i|>=d/j. Hence, almost everywhere on the target,

    n_a^{*j}(y)
       <=j ||n_(d/j)||_infinity ||n_a||_1^(j-1)
       <=C j^(3+sigma)(C a^-sigma)^(j-1), j>=1.     (C12)

For the off-cone case choose d also smaller than its distance from
C_I. All x_i lie in C_I. Choose a largest summand x_i. It has norm
at least d/j, while

    |sum_(ell!=i) x_ell|=|y-x_i|>=dist(y,C_I)>=d.

Thus a SECOND summand has norm at least d/j. A union over ordered
pairs, followed by (C6), gives for j>=2

    n_a^{*j}(y)
       <=j(j-1)||n_(d/j)*n_(d/j)||_infinity
                                         ||n_a||_1^(j-2)
       <=C j^(4+2sigma)(C a^-sigma)^(j-2).          (C13)

The estimates remain valid if d/j<a: replacing a selected density
by n_(d/j) only enlarges it. The single-jump term is zero off the
closed cone. No integration over an unbounded first moment is used.

By (C2), epsilon C a^-sigma is bounded by one after adjusting c_N.
The factorial series of j^(3+sigma) and j^(4+2sigma) then converge
uniformly. Substituting (C12) into (C11) gives C epsilon times the
target area, and (C13) gives C epsilon^2 times that area. Since
the area is C rho^2, adding (C10) proves (C3)--(C4).

## 6. Other bounds and exact scope

The same dominating proposals and the truncated second moment give
the familiar uniform displacement estimate

    P(|X|>=r)<=min(1,C epsilon r^-sigma).            (C14)

One first excludes proposals of norm at least a fixed multiple of r,
then applies the martingale second-moment bound to the remaining
accepted jumps. This is uniform over (C1), including for large r.
It supplies uniform tightness over bounded normalized intervals.

All estimates are uniform over shorter intervals contained in the
declared interval I; their proposal density is bounded by its full
interval density. For a weak limiting law, one may apply the bounds
to slightly enlarged open balls and then let the enlargement decrease,
or use smooth bounded target majorants. The strict target/cone margins
and (C2) are retained. No new receiving value or killed process is
introduced in that passage.

The result uses the special deterministic kinetic directions and a
target radius larger, by the displayed logarithmic margin, than the
native fluctuation scale. It supplies uniform control of the localized
patch fidelity needed for a Bellman source-envelope construction.
It does not assert a density bound for arbitrary adaptive laws at all
scales, or any regularity theorem for the unrestricted target.
