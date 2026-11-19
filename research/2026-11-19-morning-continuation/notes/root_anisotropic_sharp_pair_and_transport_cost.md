# Anisotropic sharp-pair selection and the zero-birth transport gate

Date: 19 November 2026 UTC. Author: `/root`.
Identifier: **ASP32**, version 1.1.
Status: elementary geometric selection bound and a scoped barrier-cost
calculation. This is not a new velocity Holder theorem or a completed
native sharp-profile normalization.

## 1. Exact motivation and inherited reduction

VM25, blob `5ac0e9e16884740a83678312b98953d597b4e08d`, and VSI,
blob `4369b44379c4f9cd1d0c30fc3977f2fce97babfa`, already show that a
uniform velocity Holder estimate for the original classical equation
implies the full requested estimate. The complete proofs and the VSI
review `8d3a208f07f08073c8e95e14aa990a0c092e12e0` were reread.
VSI's spatial constant can be uniform as its velocity exponent tends
to zero. It is not a constant 1+O(alpha), and its proof explicitly
retains this distinction.

The new SER32 receiving mechanism is being checked for exact native
anchors with identical positions. The question here is whether an
anisotropic sharp selection can force a general bad pair sufficiently
close to that geometry without losing its original source budget.

## 2. A quantitative selection lemma

Write q=1+sigma. At one time assume a field f has the two seminorm
bounds

    |f(x,v)-f(x,w)| <= M |v-w|^alpha,
    |f(x,v)-f(y,v)| <= C M |x-y|^(alpha/q),

where M>0, C>=1, 0<alpha<1. The domains must contain the intermediate
point used in these two comparisons. Fix an integer N>=2 and A>=1,
and define

    d_A((x,v),(y,w))
        =(|v-w|^N+A^N |x-y|^(N/q))^(1/N).

Consider a pair with separation r=d_A>0 and quotient at least M.
Set p=|v-w|/r and z=A|x-y|^(1/q)/r. Then p^N+z^N=1 and

    1 <= p^alpha+C A^(-alpha)z^alpha.

Since `1-(1-u)^(alpha/N)>=alpha u/N` for 0<=u<=1,

    z^(N-alpha) <= (N C/alpha) A^(-alpha).             (ASP1)

The same assertion with a fixed small additive error in the quotient
retains that error on the right before dividing by z^alpha. Thus an
arbitrary approximate maximizer cannot be treated as exact unless its
accuracy is chosen on the stated scale.

In particular,

    |x-y|/r^q
      <= A^(-q)[(N C/alpha)A^(-alpha)]^(q/(N-alpha)). (ASP2)

This conclusion is independent of the equation. For example, at fixed
N, taking log A=K log(1/alpha)/alpha^2 makes the factor in brackets
in (ASP2) exponentially small in log(1/alpha)/alpha. Consequently one
can algebraically force the normalized spatial gap below

    h=A^(-q) exp[-D log(1/alpha)/alpha]

whenever K q/N>D, for all sufficiently small alpha. Such a small h
is permissible only after every relevant classical limit is specified.
This selection calculation supplies no new source bound at that h.

## 3. The unsheared barrier has a real transport cost

For the classical barrier claims in Sections 3--4, take N=8 (or a
larger fixed smooth power). The geometric selection lemma in Section 2
holds for every N>=2; that alone does not give C1 spatial regularity
of the barrier away from its inner gauge smoothing when N/(1+sigma)<=1.
With N=8 and sigma<2 the spatial power exceeds two, as needed here.

Take the usual smoothed alpha-power barrier based on d_A, equal to
d_A^alpha away from its fixed inner smoothing region. Its velocity
stable action can remain O(alpha), because the spatial anisotropy is
a parameter in that one velocity operator. Its material derivative
is different.

For an anchor moving with velocity v_i, the barrier

    B_alpha(x-x_i-t v_i,v-v_i)

has material derivative `(v-v_i).grad_x B_alpha`. In dimension one,
evaluate at `x-x_i-t v_i=A^(-q)` and `v-v_i=1`, away from the inner
smoothing region. Direct differentiation of
`(|v|^N+A^N|x|^(N/q))^(alpha/N)` gives a positive multiple of

                         alpha A^q.                 (ASP3)

The multiple stays bounded away from zero as alpha decreases in a
fixed small interval. Thus the generic pointwise MAP-type material
source cannot be declared O(alpha) uniformly in A. A short duration
h integrates this cost to O(alpha A^q h), but a receiving cohort of
mass comparable to h still incurs normalized cost of order A^q.
This is a statement about that global barrier certificate, not an
actual lower bound on every native path's source occupation.

## 4. Compatible shearing changes the missing premise

The compatible barrier

    B_alpha(x-x_i-t v,v-v_i)

has material derivative exactly zero. In normalized spatial
coordinates X=A^q x, its velocity jump acts in direction
`(-A^q t w,w)`. On a block with A^q|t| bounded, the same smooth
barrier's full stable action is O(alpha), with constants depending
on that bound and the fixed structural parameters.

However, using it as an exact zero-birth opposite-anchor majorant
requires the appropriate sharp control in the evolving metric

    d_(A,t)(z,z')=d_A(x-x'-t(v-v'),v-v').

The ordinary velocity-to-spatial interpolation does not supply that
unit sharp modulus. Nor does a selection in the unsheared d_A
automatically supply it. A shear is not uniformly Lipschitz in the
same-time kinetic snowflake metric at arbitrarily small velocity
increments, so a global metric-equivalence assertion would itself
need qualification.

Adding a positive birth correction or a large material source to
repair this issue changes the source divided by the actual receiving
mass. Those terms cannot be omitted simply because h is very small.
The focus time, sharp-pair selection and actual future source strip
must be chosen in one valid chronology.

## 5. Remaining executable question

Establish a sharp-pair selection in a compatible moving metric with
the needed future strip, exact zero-birth majorants, and a source
constant independent of the anisotropy. Alternatively use a paired
native cancellation to pay the material term (ASP3) on the actual
receiving cohorts. The geometric bound (ASP1) alone proves neither.

The original unrestricted problem and the fixed 13:15:45 UTC deadline
are unchanged. No conclusion about all positive Holder exponents is
drawn from this diagnostic.
