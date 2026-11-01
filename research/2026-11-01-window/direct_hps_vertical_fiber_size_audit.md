# Independent audit of full-dimensional superlacunary velocity fibers

Date: 2026-11-01. Auditor: `/root/direct_route/audit_ock`.
Candidate: `direct_hps_vertical_fiber_size.md`, blob
`7268c9a7f27f34d1e2f84ad8f75a222f5a4ba25f`.

Verdict: **PASS.** The error-width choice, child counts, both Frostman
scale regimes, and generic fixed-block phase prescription are valid.
The theorem is deterministic and does not assert positive dimension
of an actual conditional velocity distribution.

## 1. The error sequence pays all necessary losses

Write r_n=m_(n+1)/m_n and discard a finite prefix so r_n and m_n exceed
e^4. The tail infimum c_n=inf_(j>=n)log r_j is nondecreasing and tends
to infinity. Thus b_n=min(sqrt(c_n),sqrt(log m_n)) also tends to
infinity, while b_n/log m_n<=1/sqrt(log m_n)->0.

Since c_n<=log r_n,

    log(eps_n r_n)=log r_n-b_n
                         >=log r_n-sqrt(log r_n)->infinity.

This proves the diverging child-count scale. Cauchy--Schwarz gives

    sum_(i<n)b_i<=sqrt(n sum_(i<n)c_i)
                 <=sqrt(n log(m_n/m_1)).

Because log r_i tends to infinity, its Cesaro average does too, so
log m_n/n->infinity. Dividing the preceding inequality by log m_n
proves the required little-o estimate. These arguments do not require
monotonicity of the individual ratios r_n; the tail infimum handles
their fluctuations.

## 2. Nested grids and mass distribution

At generation n, the target centers form a translated grid of spacing
2pi/m_n, with child radius ell_n=eps_n/m_n. A parent of radius
ell_(n-1) contains all centers whose distance from its center is at
most ell_(n-1)-ell_n. Its number of fully contained children is

    eps_(n-1) r_(n-1)/pi + O(1),

with an additional uniformly bounded correction from eps_n. The
main term tends to infinity. This proves the two-sided child-count
estimate uniformly in the arbitrary phase translations k_n x-theta_n.
The child intervals are disjoint, since eps_n is small compared with
their grid spacing. A sufficiently late target interval can be
placed inside any prescribed nonempty open U, independently of its
grid translation.

Multiplying the inverse child-count lower bounds gives a maximum
level-n cylinder mass at most

    C m_n^(-1) exp[C0 n+sum_(i<n)b_i].

The finite initial levels are absorbed into C. Equal conditional
weights define a probability on the nested compact intersection.
Its maximum cylinder mass tends to zero, although non-atomicity is
not needed separately for the dimension argument.

## 3. Both intermediate-scale Frostman bounds are correct

Let S_n=C0 n+sum_(i<n)b_i and fix 0<d<1. An interval of length r
meets at most C(r m_n+1) level-n cylinders, because all their centers
lie on the same translated grid. For ell_n<=r<=ell_(n-1), there are
two regimes.

If r<=1/m_n, at most a bounded number of cylinders are met. Dividing
their mass bound by r^d and using r>=ell_n gives

    mu(I)/r^d<=C exp[S_n+d b_n-(1-d)log m_n].

If r>=1/m_n, the grid-count bound gives mu(I)<=C r exp(S_n).
Since 1-d>0, its ratio to r^d is largest at r=ell_(n-1). Using
the exact relation

    S_n=S_(n-1)+C0+b_(n-1)

then gives

    mu(I)/r^d
      <=C exp[S_(n-1)+d b_(n-1)-(1-d)log m_(n-1)].

This conversion is the fragile step: the contribution b_(n-1) in
S_n cancels the corresponding part of the parent interval length,
leaving precisely the displayed d b_(n-1) term. It does not leave
an uncontrolled loss involving log m_n at the parent scale.

Both exponents are bounded above, since S_n and b_n are o(log m_n).
The finitely many initial scales and intervals larger than the first
parent are paid by increasing the constant. Thus mu(I)<=C_d |I|^d
for every interval. The elementary mass distribution principle gives
dim_H K>=d for every d<1, hence dim_H K=1.

Every point of K has phase error at most eps_n at all retained levels.
Those errors tend to zero. This verifies the prescribed phase limit
for every point of K, not merely for mu-almost every point.

## 4. The LLN and fixed-block consequences have the stated scope

For HGR's nonzero real bias r_1, a sequence alternating the angles
plus and minus arccos(r_1) has average character r_1. Asymptotic
phase matching transfers that Cesaro limit to every point of K.
Applying the construction separately at every fixed x and every open
velocity interval proves the asserted full fiber dimension. There is
no need to choose these compact sets measurably in x for this
pointwise Hausdorff-dimension conclusion.

HGR independently gives zero velocity Lebesgue measure for those
fibers. A null set of Hausdorff dimension one is consistent, so the
two statements do not conflict.

For an arbitrary circle law chi, a product-generic target sequence
exists. For each fixed K, split the overlapping K-block average into
its K residue classes; within one class the iid blocks are disjoint.
The strong law applies to each bounded trigonometric polynomial.
There are countably many K and a countable uniformly dense family
of such polynomials. Their probability-one intersection and uniform
approximation give all fixed continuous block observables. Coordinatewise
phase errors tending to zero transfer every fixed-block average by
uniform continuity.

The resulting deterministic set satisfying all those empirical tests
still has dimension one in every velocity interval. This proves a
limitation of that collection of constraints. It does not assert that
the actual occupation law satisfies every such empirical constraint
without its own probabilistic argument, nor that an actual conditional
velocity law charges all or a positive-dimensional part of the
deterministic fiber. The candidate keeps this distinction explicit.
