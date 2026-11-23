# Independent audit: binary Bessel carrier versus logarithmic base risk

Date: 22 November 2026. Auditor: `/root/original_communication`.
Identifier: **BCL35 independent audit**.
Verdict: **NO_GAP_FOUND in the stated static scope**.

Audited complete source:
`contact_binary_bessel_carrier_logscale_diagnostic.md`, exact Git blob
**a10b10e816d787e734afb8a63f0d93abfb0840e8**.

No source repair is requested. The positive harmonic-weight identity and
the one-fixed-prior countertest both reconstruct. Neither an actual
kinetic law nor an adverse signed entropy-current conclusion is inferred.

## 1. Harmonic-weight payment

For a two-vector a with total mass A and posterior p, B(a)=Ap(1-p).
Expanding B(a+b) gives exactly

    B(a+b)-B(a)-B(b)=AB/(A+B) (p-q)^2.

There is no covariance-factorization assumption in this identity. A common
velocity probability convolution leaves the incoming base coordinate
unchanged, and the base marginal of additive joint Gaussian noise is
independent of incoming velocity. Therefore a base-only classifier has
identical error for u and m, even with a Gaussian cross block. Since
`B(a)<=min(a0,a1)` and its integral is bounded by the error of any such
classifier, B3 follows with its literal factor two. Dropping B(u) and B(m)
only enlarges the right side. The retained weight um/(u+m) is indispensable
to this calculation.

## 2. Fixed prior and finite logarithmic base cost

With p=2/sigma>0, h_n=4^(-n), delta_n=h_n^(1+p/2), and
w_n=exp[-(2^(-p)/10)h_n^(-p)], both sums

    sum_n w_n,       sum_n w_n log(1/delta_n)

converge. The measure at x=0 has label zero; every label-one atom is at
strictly positive x. The fact that its support accumulates at zero does
not create label-one mass at zero. Both label masses remain positive.

The overlap of a unit Gaussian atom and a weight-w atom at distance delta
is at most both w and their Hellinger overlap
`sqrt(w)exp[-delta^2/(8 epsilon^2)]`. Splitting the logarithmic epsilon
integral at delta gives B9: the upper part is bounded by
`w log(1/delta)`, and the lower part by a universal multiple of sqrt(w).
Summation is legitimate because all terms are nonnegative. The additional
unit atom at x=1 contributes a finite constant. Thus B10 holds for this
single fixed pair, not only for a scale-dependent family.

Every subcoupling has its first spatial coordinate at zero and its second
marginal dominated by the stated label-one measure. Its logarithmic cost
is therefore at most the convergent second sum above. This verifies the
stronger static TAR-type condition claimed in the source.

## 3. Actual cross-covariance factorization

For the covariance B4,

    Var(X)=2h^(p+2),
    E[V|X=x]=-x/(2h),
    Var(V|X)=h^p/2.

This gives B13 exactly. Translating by (delta_n,1) gives B14. Writing
A=v+x/(2h), D=1+delta_n/(2h), the ratio of the velocity factors has
logarithm `(2AD-D^2)/h^p`; the spatial ratio contributes
`(2x delta_n-delta_n^2)/(4h^(p+2))`. Thus B15 has the correct cross-block
sign and variance factors.

On h in [h_n,2h_n],

    log w_n>=-h^(-p)/10,
    delta_n<=h^(1+p/2).

On A_h the spatial logarithmic ratio is bounded below by a constant,
while A is in [2-o(1),3+o(1)] and D=1+o(1). In particular
`2AD-D^2>=2` for all sufficiently small h, uniformly over the whole
band. Hence the n-th opposite atom alone makes u1/u0 diverge uniformly
on A_h, and pi tends to one there. Other label-one atoms cannot weaken
this lower bound.

## 4. The uniform potential-posterior estimate

Convolution by J acts only on the conditional velocity density, giving
B16. On A_h its argument for m0 stays in a fixed compact neighborhood of
[2,3], so the positive Bessel kernel and approximate-identity convergence
give a uniform positive lower bound.

For label-one atoms with delta<=h/4, the conditional velocity argument
lies, for small h, in a compact interval contained in (3/4,9/4). It is
uniformly away from zero. The convolved Bessel factor is consequently
uniformly bounded above. The spatial Gaussian ratio is at most
`exp[x^2/(4h^(p+2))]`, bounded uniformly on A_h. The total weight of this
shrinking group tends to zero because the fixed label-one measure has
no atom at zero.

For delta>h/4, one has |x|=o(h) uniformly on A_h. For small h,
`2x delta-delta^2<=-delta^2/2`, so the spatial ratio is at most

    exp[-delta^2/(8h^(p+2))]<=exp[-h^(-p)/128].

The probability-convolution bound gives the velocity factor at most
C h^(-p/2). The entire group's mass, including the atom at x=1, is
bounded. Its relative contribution therefore tends uniformly to zero
as well. This proves B17 without presuming a product Gaussian covariance.

Finally, the x-window in A_h has a fixed positive Gaussian mass, and the
v-window [2,3] has a uniformly positive m0 conditional integral. Thus the
m0 mass of A_h is bounded below. Uniform pi->1 and theta->0 give B11.
The bands [h_n,2h_n] are disjoint and each has logarithmic width log 2,
so B18 follows by summing a fixed positive lower bound over the bands.

## 5. Scope retained

The test disproves a proposed all-prior estimate of the full m-weighted
posterior mismatch by static logarithmic base Bayes risk, even after
adding exact spatial purity, compact velocities, positive color masses,
and a finite all-subcoupling logarithmic distance cost. It leaves B3's
harmonic-weight payment intact.

It supplies no actual PRR/RNA process, no original global PDE source, and
no assertion about the sign or divergence of the complete Hessian-current
pairing. Those evolution-specific quantities may have cancellations or
additional payments absent from this static norm. The source's final
limitations are mathematically necessary and correctly retained.

