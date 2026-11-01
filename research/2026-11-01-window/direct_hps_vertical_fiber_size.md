# Superlacunary phase tests leave full-dimensional vertical fibers

Date: 2026-11-01. Author: `/root/direct_route`.
Status: deterministic theorem; a limitation of the current HPS phase
carrier, not a theorem that an actual conditional velocity law has
positive dimension. The actual law might occupy a smaller subset.

Source: `direct_hps_grouped_mode_recurrence.md` (HGR), blob
`8953817add652ceabd73953aed254e3c39f247f3`. Its superlacunary
conditions imply m_(j+1)/m_j tends to infinity. The same is true of
every increasing subsequence. Spatial frequencies are unrestricted
in the theorem below.

## VFS1. Arbitrary asymptotic phase prescriptions

Let m_n be positive integers with m_(n+1)/m_n tending to infinity.
Let k_n and theta_n be arbitrary real numbers. Fix any x in R and
any nonempty open velocity interval U. There is a compact set
K contained in U, of Hausdorff dimension one, such that

    dist(m_n v+k_n x-theta_n, 2 pi Z) ->0
                               for every v in K.             (VFS1)

In particular, convergence of these phase observations to an
arbitrarily specified sequence does not determine a unique v.
This is stronger than merely saying the corresponding level set
may have several points.

Proof. Write r_n=m_(n+1)/m_n and, after discarding finitely many
indices, assume r_n>e^4 and m_n>e^4. Put

    c_n=inf_(j>=n) log r_j,
    b_n=min(sqrt(c_n),sqrt(log m_n)),
    eps_n=exp(-b_n).

Then b_n tends to infinity, b_n=o(log m_n), and
eps_n r_n tends to infinity. Also

    sum_(i<n) b_i
       <=sqrt(n sum_(i<n)c_i)
       <=sqrt(n log(m_n/m_1))=o(log m_n),            (VFS2)

because log m_n/n tends to infinity. Set ell_n=eps_n/m_n.
The closed intervals of radius ell_n centered at solutions of

    m_n v+k_n x=theta_n mod 2 pi

are spaced by 2 pi/m_n. Choose one sufficiently late interval
contained in U, and at every later generation retain all such
intervals contained in a retained parent. Each parent at level n-1
contains between c eps_(n-1) r_(n-1) and
C eps_(n-1) r_(n-1) children, with absolute positive constants,
once n is sufficiently large. The lower bound tends to infinity.
The resulting nonempty compact nested intersection K satisfies
VFS1, because eps_n tends to zero.

Give each parent's children equal conditional mass. Every level-n
cylinder has mass at most

    C exp(S_n)/m_n,
    S_n=C_0 n+sum_(i<n)b_i=o(log m_n).              (VFS3)

The constants absorb the finite initial levels. An interval of
length r meets at most C(r m_n+1) level-n cylinders. For
ell_n<=r<=ell_(n-1), split into two cases. If r<=1/m_n,

    mu(I)/r^d <=C exp(S_n+d b_n-(1-d)log m_n).

If r>=1/m_n, the estimate C r exp(S_n), maximized after division
by r^d at r=ell_(n-1), gives

    mu(I)/r^d
       <=C exp(S_(n-1)+d b_(n-1)-(1-d)log m_(n-1)).

Here C_0 can be enlarged to make the relation between successive
S_n exact up to a harmless absolute additive constant. Both
right-hand sides remain bounded for every fixed d<1, by VFS2
and b_n=o(log m_n). The elementary mass distribution principle
therefore gives dim_H K>=d for every d<1. As K is a subset of R,
its dimension is exactly one. No theorem about the actual kinetic
law is used in this deterministic construction.

## VFS2. The HGR Cesaro carrier has maximal fiber dimension

Let r_1>0 be the limiting phase bias in HGR, and use its selected
subsequence of frequencies. Choose any sequence of angles theta_n
with

    N^(-1)sum_(n<=N)e^(i theta_n) ->r_1.

For example, choose angles plus/minus arccos(r_1) with equal
asymptotic frequencies. Applying VFS1, for every fixed x and every
open U there is a dimension-one compact set K contained in U on
which

    N^(-1)sum_(n<=N)e^(i[k_n x+m_n v]) ->r_1.

HGR proves that the set defined by this nonzero Cesaro limit has
Lebesgue-null velocity fibers. VFS1 proves those same fibers have
full Hausdorff dimension one in every open interval. Consequently
the LLN carrier itself is very far from a monokinetic graph.

This conclusion concerns the carrier defined by that test. It does
not imply that the actual conditional occupation law gives mass
to all, or even most, of this deterministic fiber.

## VFS3. Recording all fixed-block empirical moments does not repair it

Let chi be any probability law on the circle, including HGR's
unique biased angle law. Choose a sequence theta_n that is generic
for the product law chi^N: for every fixed K and every continuous
function g on the K-dimensional torus,

    N^(-1)sum_(n<=N)g(theta_n,...,theta_(n+K-1))
                                      ->integral g d chi^K.

Such sequences exist: take independent chi-distributed angles,
apply the strong law to each of the K residue classes of a
K-block observable, and intersect the probability-one conclusions
for a countable dense collection of trigonometric polynomials.
The bounded uniform approximation extends to all continuous g.

For every v in the VFS1 compact set associated with this theta
sequence, coordinatewise phase errors tend to zero. Uniform
continuity of each fixed-block g transfers all the displayed
empirical limits to the phases k_n x+m_n v. Therefore even the
carrier defined by ALL these fixed-block empirical tests has
Hausdorff dimension one in every fixed-x velocity interval.

This does not exclude decoding from increasing block sizes,
increasing character degrees, or additional non-asymptotic tests.
It identifies precisely why fixed-block phase independence plus
an LLN cannot by itself produce a unique velocity decoder.
