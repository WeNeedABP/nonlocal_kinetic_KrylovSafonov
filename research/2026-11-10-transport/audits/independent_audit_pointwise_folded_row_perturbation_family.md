# Independent audit of the pointwise folded row-perturbation family

Date: 2026-11-10 UTC. Auditor: /root/old_prior_current.
Abbreviation: **RRP-A**.
Result: **NO_GAP_FOUND** in the stated pointwise and actual-law scope.

## 1. Exact source and evidence

This audit binds the complete v2 source

- notes/pointwise_folded_comparison_uniform_row_perturbations.md,
  af4902ae2fb3a7182a5275638cf8fa503bb8298c.

Version 1, 7978aef8a32b6a7c415db34ab3af4cb37647951b, is preserved
at the source's stated version path. The v2 change only repairs
the SOT citation delimiter and records that version.

I read both source versions completely, reconstructed the algebra
against the complete CPB source
9c264371414cff9e6206dfe9c9abb6c36147c00d, and checked the temporal
diagnostic against the complete ATB source
623312c6bb0bf48c287845dcfa4021af76c008e1.
The native counted consequences use the complete CWF source
41e902b8db9f8a77f6255e2abbb16c97e4156c9e and its established inputs.

The audit covers the structural perturbation ball, its actual
continuous-generator realization, native estimates on each new law,
and the precise limitation on iteration. It does not prove SOT's
actual/reference adjoint comparison or a new communication theorem.

## 2. Sign and coefficient reconstruction

At the original classical comparison point,

    T W + L_(k*) W = g,    |g|<=h_j,

with lambda<=k*<=Lambda and k* increment-even. If

    H=min(W,1-W),
    D_H=delta_w^2 H,
    R_w=s delta_w^2 W-D_H>=0,

then the generator expression before its paired factor one half is

    (q-k*)D_H-k*R_w.

Thus CPB's inequality RRP2 has exactly the required sign. In
particular, the nonnegative crossing remainder R_w is multiplied
by the original comparison coefficient k*, not by a new copied
or receiving coefficient.

For an even perturbation b with |b|<=lambda/4, its entire additional
term is b D_H. The elementary bound

    b D_H <= (lambda/4)|D_H|

reduces the original lambda/2 margin to lambda/4. The R_w term
retains its coefficient lambda. After the generator's factor one
half, the losses are therefore

    (lambda/8) int |D_H| dnu
      +(lambda/2) int R_w dnu.

Since |delta_w^2 W|<=|D_H|+R_w, these losses dominate
(lambda/8) A_W. This verifies RRP5--7, including all numerical
factors.

The row bounds also have the stated values:

    q+b >= lambda/2-lambda/4 = lambda/4,
    q+b <= Lambda+lambda/2+lambda/4
          =Lambda+3lambda/4.

At the fold cusp, RRP does not presume an absolutely integrable
unpaired generator. The CPB localized concave Tanaka formula and
finite-annulus pairing retain nonnegative losses and justify the
annulus limit. Any residual bounded above by h_j is absorbed in
the increasing folded clock with the correct orientation.

## 3. The new law and its own exit are necessary

For the specified subclass, b is bounded, even, and continuous
in the phase/time base at each nonzero mark. For a smooth compact
test, the centered small-mark remainder is dominated by
C min(|w|^2,1), which is nu-integrable. Dominated convergence
therefore gives the continuous smooth-test generator required
by CPB's realization argument.

The additive lambda/4 baseline and finite remainder outside an
inner cutoff give actual approximating processes. Uniform
structural upper-row moments and increment estimates provide
tightness; the smooth-test generator error tends to zero at
fixed classical j. The cutoff is removed before using the exact
new generator and then before the classical j-limit.

RRP correctly invokes CPB's all-birth conditioning/pasting and
common Hunt selection in this same continuous-generator class.
The selected law is common to the two tags. No existence claim
is made for an arbitrary history-dependent perturbation without
its own actual-law construction.

The new law has its own first exit from the SAME original CPB
box. Its actual overshoot is retained. It would be incorrect to
keep the old occupation, old exit, or old compensator while
changing the row; RRP explicitly does none of these.

The original sharp range envelope is a pointwise statement
about W_j, and the upper-row maximal moment estimates are
uniform in the new structural interval. They therefore yield
the same O(alpha) overshoot norm and O(alpha^2) overshoot square
on every one of these new laws. This is a fresh application
of the pointwise bounds, not a change-of-measure argument.

## 4. Native work on every new law

Taking expectation of the new folded identity pays its raw
curvature by C_T alpha+o_j(1). Independently of the new law,
the original pointwise comparison gives

    |T W|<=h_j+(Lambda/2)A_W.

Evenness and the new row upper bound give the analogous
collision bound. Both absolute contributions are therefore
paid on that same new occupation.

The new raw drift is controlled by its own folded clock.
The CPB clock-square calculation uses only this domination,
the bounded-above fold, the sharp true-overshoot square, and
the fixed source. These inputs remain available uniformly.
The two convex clipping identities likewise use the new
law's own compensators. The usual paired remainder inequality
then pays A_f. This reconstructs all terms in RRP9.

A fixed sufficiently small even Student source lies below
lambda/4 nu and hence below every new row. Its old rate is
uniformly bounded, and its even receiving identity uses the
same new native A_f and G. Consequently CWF's counted products
apply separately, with uniform structural constants. The
natural ground-state transform can then also be constructed
separately on each new common law.

None of these steps transports a posterior or a compensator
between two mutually singular path laws. They repeat the
pointwise and stopped calculation for each actual law.

## 5. What iteration really proves

The source's lambda/4 ball is a convenient uniform choice.
More generally, write B for a TOTAL even perturbation of the
original selector q. The same algebra gives

    (q+B-k*)D_H-k*R_w
      <=-(lambda/2-||B||_infinity)|D_H|
         -lambda R_w + source.

Thus a direct extension is possible while

    ||B||_infinity < lambda/2.

Its raw-curvature coercivity is at most

    (lambda/2-||B||_infinity)/2,

and the positive row lower bound also deteriorates as that
boundary is approached. Uniform constants require a fixed
strict margin. At the boundary the displayed proof does not
give full raw-curvature coercivity.

If several perturbations are applied successively, their
cumulative sum is B. One may bound its norm by the sum of
their norms, but the important quantity is the actual
cumulative perturbation. Repeating the proof does not reset
the original lambda/2 margin after each step. A sequence of
small steps cannot therefore reach an arbitrary reference row
while retaining the same argument and constants.

Likewise, merely knowing RRP8--9 for a new row does not supply
a new copy of CPB's selector identity centered at that row.
A new selector based on a different Pucci interval would be
a different explicit construction and would have to be
analyzed from the original pointwise equation. It is not an
iteration consequence of the integrated native budget.

For the displayed interpolation toward a fixed reference row,

    q_theta=(1-theta)q+theta q_ref,

the verified condition is precisely
theta ||q_ref-q||_infinity<=lambda/4. Unless the endpoint
already lies within that ball, theta=1 is not supplied.

RRP therefore establishes a genuine uniform open family of
actual native laws, but no argument in the source enlarges
that family to arbitrary homogeneous rows or the unbounded
selected-channel multiplier R^(sigma+2).

## 6. The finite-jump warning and adjoint scope

A finite additional jump operator contributes its literal JH.
Controlling only the positive part of that folded action
does not by itself control the field's changed drift or
quadratic jump work. The elementary 0-to-1 field jump has
Delta H=0 and |Delta W|=1. RRP correctly uses this example
only to identify the missing implication.

In the actual/reference comparison, RRP8 pays the curvature
of the native classical W. It does not pay the curvature of
a distinct backward adjoint extension of a spatial test.
Pointwise knowledge of the equation for W cannot be inserted
as an estimate for that other test. The source retains this
limitation explicitly.

## 7. The initial tangent diagnostic

For the stated DNC/RFA initial profile,

    W(0,x,v)=b(x)+c alpha^2 phi(v),

the spatial part disappears from every velocity second
difference. Bounded C^2 phi and the full stable tail give
|L_(k*)W|<=C alpha^2 uniformly in phase. Hence the original
pointwise equation necessarily gives

    partial_t W(0,x,v)
       =-v b'(x)+O(alpha^2+h_j).

This applies at transition points even if the chosen initial
population assigns those points zero mass.

ATB chooses its angle constant near zero. On that initial
time interval its localized modification vanishes identically,
so W=b(x)+c alpha^2 phi(v) there and partial_t W=0.
At a central transition point with fixed nonzero compact
velocity, |T W| is of size a_(alpha,tau)/tau. On the DNC
diagonal alpha log(1/tau)->0, this is of order 1/tau, while
the full velocity curvature remains O(alpha^2).
It therefore violates the original pointwise comparison
on that interval. Its separately proved integrated short-time
work theorem is not contradicted.

Conversely, prescribing the displayed initial time derivative
would repair a one-time jet. It would not give a controlled
extension interval: the source correctly makes no uniform
future-time conclusion without further classical derivative
control. In particular this tangent observation is not a
counterexample to the full native hypotheses and not a
universal temporal lower bound.

## 8. Conclusion

The sign, coercivity, actual-law realization scope, fresh
native estimates and counted extension are consistent.
The iteration limitation is real: the original folded margin
must be tracked cumulatively. No mathematical correction to
the frozen v2 source was needed by this audit.

The original target, the actual/reference source comparison,
and the retained heterogeneous copied current remain unresolved.

This audit was written and preserved through the functioning
GitHub connector during the local executor outage. No local
numerical execution is claimed.
