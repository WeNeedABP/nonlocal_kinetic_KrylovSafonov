# Independent audit: all-mark low-amplitude harmonic-mean test

Date: 2026-11-18 UTC. Auditor: `/root/material_time`.
Identifier: **LHM28 audit**, version 1.
Verdict: **NO_GAP_FOUND in the stated one-time source-current scope.**

Audited source:
`../notes/root_low_amplitude_all_mark_harmonic_mean_test.md`,
version 1, blob `cf74daa22f8bcb06fd119c48394acf1e1a721c1c`.

## 1. Receiver field and actual decision

The two equal-mass, equally weighted Gaussian sources have their actual
minimum decision on the complementary bisecting half-spaces. Their
backprojections are exactly Phi(-A+bh) and Phi(-A-bh); each sender
backprojection is c=Phi(-A). The total observed minimum is
(u_s/delta)^2 c, including both initial factors 1/2.

The declared receiver is a single smooth function of the physical mark.
Its reflected value satisfies u_plus+u_minus=2u_s exactly. Both lie
strictly between zero and 2u_s<=delta. At h=0 the value is u_s.
Thus the full paired curvature at either sender is zero for every
physical mark, and not merely after a cancellation across marks.
The two spatial slices can be joined by a smooth raw field in [0,1];
because delta<1/3 its two raw endpoint hinges remain disjoint.
No output-dependent receiver has entered the construction.

## 2. Complete paired current and sign

Direct substitution gives

    (c_plus u_plus^2+c_minus u_minus^2)/2
             =2u_s^2 c_plus c_minus/(c_plus+c_minus).

The half-space first variation is linear on the two coordinates away
from their null bisector. Combining the two source masses therefore
gives exactly LHM5, with its stated factor (u_s/delta)^2.
The zero material jet and the pointwise-in-mark zero paired curvature
make the native sender drift zero for every even row. In particular
the SAC inequality at these senders holds with both sides zero.
The full convex square birth is already contained in the receiving
squares and has not been omitted.

The proof of strict log-concavity of Phi is correct:
m=phi/Phi obeys (log Phi)''=-m(x)[x+m(x)], and for x<0
the integral identity for phi implies m(x)>-x. Hence the geometric
mean of the two receiving backprojections is strictly smaller than c
for nonzero h; their harmonic mean is no larger. This proves strict
negativity with every positive actual row.

## 3. Full stable legality and rate

Near zero, the harmonic mean is an even smooth function of h whose
first derivative vanishes. Its difference from c is O(h^2), so the
small-mark integral is finite for sigma<2. Its value stays in [0,c],
so the full large-mark integral is finite for sigma>0.

For the uniform upper rate, write kappa_0=b(A+1) and restrict
|h|<=kappa_0^(-1). On this interval the logarithmic first and second
derivatives of Phi at -A plus the bounded displacement are respectively
O(A+1) and O((A+1)^2). Symmetric Taylor expansion of the harmonic
mean gives a loss at most C c kappa_0^2 h^2. The complementary loss is
at most c. Stable integration gives C kappa_0^sigma, including the
upper row bound.

For the lower rate, put bh=t/A with t in [1,2]. The Mills inequalities
A<m(-A)<A+1/A, and the same inequalities at A+O(1/A), give uniformly

    Phi(-A+t/A)/Phi(-A) -> exp(t).

Thus the normalized harmonic mean converges uniformly to 1/cosh(t).
It stays below 1 by a fixed positive amount on this compact band for
all sufficiently large A. The positive lower row bound and the
stable mass of the two reflected bands give c(bA)^sigma.
Both sides of LHM7 are therefore justified.

## 4. Scope retained

This is an all-mark instantaneous current configuration. It is not a
whole-strip classical solution, an actual near-cap initial law, or a
construction meeting every stopped BSH hypothesis globally. In
particular the equality of SAC at the two source points is not silently
extended to their future reachable states. Its valid conclusion is
that a low-amplitude term of negative fractional-score size survives
all-mark integration and cannot be erased from NFS28.

The source explicitly retains these distinctions. It does not refute
a time-integrated estimate using native future slack or the original
initial-color law, and it does not refute the target.

Supporting sources read in full for this review:
FSC28 v1 `4b8eaa03182ebb940a753563da674428693d82cf`;
NFS28 v1 `9495f8d5f316ed7a139eb4075090b355b61a8dbe`;
SAC28 v1 `0a22dbb8a01d3f61706da22733dc219b4af7ee5f`.
No repair requested.
