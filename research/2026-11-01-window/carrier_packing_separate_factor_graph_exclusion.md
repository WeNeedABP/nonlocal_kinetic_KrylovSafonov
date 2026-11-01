# Whole-graph exclusion from separately measurable continuous factorization

Date: 2026-11-01. Author: `/root/carrier_packing`, building on `/root`'s
time-independent and additive-time graph argument.
Status: complete auxiliary candidate; independent audit requested.
This is an actual-law chronological theorem. It allows arbitrary Borel
factors in both time and space, with no modulus or BV estimate. It does
not cover every jointly Borel spacetime graph or a proper singular
occupation component.

## SFG1. Statement

Let I be an open time interval, let X be real-valued and absolutely
continuous, and let V be cadlag with

    X_t-X_s=integral_s^t V_u du.

Assume the velocity jump measure has a predictable compensator
`K_t(w)dw dt`. On every compact time interval and every fixed finite
annulus this compensator has a finite deterministic upper bound, and
for some lambda,R_*>0, `0<sigma<2`,

    K_t(w)>=lambda |w|^(-1-sigma),  0<|w|<R_* .             (SFG1)

The target's stable row assumptions imply these hypotheses. Evenness,
zero drift, a Markov property, and absence of a continuous velocity
martingale are NOT used by this theorem.

Let A:I->E and B:R->F be Borel maps into separable metric spaces E,F.
Let `Phi:E times F->R` be continuous and finite valued, and put

    b(t,x)=Phi(A(t),B(x)).                                  (SFG2)

Then the identity

    V_t=b(t,X_t) for dt dP-almost every (t,omega)             (SFG3)

is impossible on I. In particular the conclusion applies to every
finite sum

    b(t,x)=sum_(k=1)^m a_k(t)b_k(x)

with arbitrary finite-valued Borel scalar factors a_k,b_k, and to
`a(t)+beta(x)` without any regularity of either summand.

## SFG2. Fixed exceptional sets for approximate continuity

A Borel map from a Euclidean interval into a separable metric space
is approximately continuous at almost every point. Here is a proof
that does not need completeness of the target metric. For each
positive integer m, partition the target into countably many Borel
sets of diameter at most 1/m, using a countable cover by small balls
and successive differences. Almost every source point is a Lebesgue
density point of the preimage of the partition cell containing its
image. Intersect these full-measure sets over m and over bounded
source intervals. Two images in the same cell are within 1/m,
which proves approximate continuity and gives a fixed null
exceptional set. Lusin compact approximation gives the same result
for the complete function-space examples below.

Apply this separately to A and B. There are deterministic Lebesgue-null
Borel sets T0 subset I and N0 subset R such that A is approximately
continuous at every `t notin T0` and B is approximately continuous at
every `x notin N0`. The usual completed-measure null exceptional sets
can be enlarged to Borel null sets without changing the conclusion.

Approximate continuity means that for every epsilon>0 the relative
measure of points failing the metric epsilon-ball test tends to zero
in symmetric intervals. The same is true in either one-sided interval,
since its bad fraction is at most twice the symmetric bad fraction.

## SFG3. Deterministic time and spatial null sets cannot carry the relevant jumps

All velocity jumps avoid T0 almost surely. To see this first restrict
to a fixed annulus and compact time interval. Its expected count at
times in T0 is zero by the dt compensator and its annular upper bound.
Use a countable collection of annuli and time intervals to cover all
nonzero interior jumps.

For every compact interval I0 subset I, the AC area formula gives
pathwise

    integral_(I0) 1_(N0)(X_t)|V_t|dt=0.                    (SFG4)

Indeed the right side in the one-dimensional area formula is the
integral over N0 of the path multiplicity, hence zero. Localization
handles any pathwise bound needed in that formula; a cadlag V is
bounded on compact intervals in any case.

Consequently, for each c>0,

    integral_(I0) 1_(N0)(X_t)1_(|V_(t-)|>c)dt=0.           (SFG5)

V and its left limit differ at only countably many times pathwise.
The displayed integrand is predictable because X is continuous and
V_- is predictable. Compensation on any fixed annulus now proves:
almost surely no jump in that annulus can have both
`X_tau in N0` and `|V_(tau-)|>c`.

This is the step for which separate spatial measurability matters:
N0 is one fixed spatial null set. A null set in spacetime would not
be excluded by (SFG4).

## SFG4. A good source point admits no same-sign velocity jump

Work on a probability-one set where the graph identity holds for
almost every time, the kinetic identity holds, and the jump exclusion
statements of SFG3 hold for rational c and countably many annuli.

Suppose tau is a nonzero jump with

    tau notin T0,   X_tau notin N0,
    V_(tau-) and V_tau nonzero and of the same sign.          (SFG6)

The cadlag property gives a neighborhood of tau on which V keeps
that sign and its magnitude is bounded above and below by positive
constants. The map t->X_t is therefore locally bi-Lipschitz and
strictly monotone. In particular, as h decreases to zero, its image
of either half interval at tau is a spatial one-sided interval at
X_tau whose length is comparable to h; its inverse is Lipschitz.

The approximate continuity of B at X_tau consequently implies the
approximate continuity of `t->B(X_t)` at tau. More explicitly, the
bad spatial set occupies o(h) length in each image interval, and the
inverse Lipschitz bound makes its preimage occupy o(h) time. A is
approximately continuous at tau as well. Intersect the two
density-one sets and use continuity of Phi at
`(A(tau),B(X_tau))`. This proves that

    t -> Phi(A(t),B(X_t))

is approximately continuous at tau, with value
`Phi(A(tau),B(X_tau))`. The graph identity transfers this property
to V, since its exceptional time set is null.

But a cadlag function with unequal pre- and post-jump values cannot
be approximately continuous at its jump time: on sufficiently short
left and right intervals it is uniformly close to those two different
limits. Thus (SFG6) is impossible.

One can allow opposite nonzero signs by applying the same argument
separately to the two half intervals. The same-sign version already
suffices for the stable lower-bound contradiction and avoids needing
any global monotonicity convention at a turning point.

## SFG5. Stable activity forces the contradiction

Fix c>0 and a nonempty finite annulus A_c contained in
`0<|w|<min(c/2,R_*)`. Every jump with prevelocity magnitude larger
than c and increment in A_c has nonzero same-sign postvelocity. By
SFG3 its time avoids T0 and its spatial point avoids N0, almost
surely. SFG4 therefore rules it out.

Compensation and (SFG1) give, for every compact I0 subset I,

    0=E number{tau in I0: |V_(tau-)|>c, Delta V_tau in A_c}
      >=lambda integral_(A_c)|w|^(-1-sigma)dw
                         E integral_(I0)1_(|V_(t-)|>c)dt.

The prefactor is positive. Exhausting c>0 and compact I0 shows
`V=0` for dt dP-almost every time. Right continuity then makes V
identically zero at every interior time on almost every path.
This contradicts the positive compensator count on any fixed
annulus over any positive-length interior time interval.

## SFG6. Complementary corollary: continuous temporal sections

Suppose the GIVEN Borel representative b(t,x) has a continuous
temporal section `t->b(t,x)` on I for Lebesgue-almost every x. No
spatial regularity or temporal modulus uniform in x is assumed.
Then the whole-graph identity (SFG3) is again impossible.

On a compact time interval I1 inside I, regard

    B(x)=b(.,x)|_(I1) in C(I1),
    A(t)=t,     Phi(t,g)=g(t).

C(I1) with the uniform norm is separable; evaluations at countably
many dense times show that B is a Borel C(I1)-valued map on its
good spatial set. Extend it by zero on the exceptional spatial null
set N1. The evaluation map Phi is continuous. The SFG proof applies
locally at all same-sign jumps away from N1. Such jumps avoid N1
by (SFG4)--(SFG5), and their nearby nonzero-speed intervals spend
zero time in N1, so the representative change there does not alter
the graph identity used in the local proof.

Exhaust compact time intervals. This proves the stated corollary
without assuming a global equality after changing the field on N1.
The qualification about the given representative is material:
membership only in an equivalence class such as C_t L-infinity_x
does not control arbitrary changes on time-dependent spatial null
sets, which a singular kinetic occupation could sample.

## SFG7. Boundary of the result

Not every jointly Borel field has the continuous separate
factorization (SFG2). For example the diagonal indicator
`b(t,x)=1_(t=x)` cannot have such a representation on uncountable
real intervals. If it did, each t would satisfy
`Phi(A(t),B(t))=1`, while every x different from t satisfies
`Phi(A(t),B(x))=0`. Continuity supplies a neighborhood of B(t)
containing no B(x) for x different from t. Thus the image B(I)
would be an uncountable discrete subset of a separable metric space,
which is impossible. (This diagonal example is only a separation of
function classes; it is not an admissible kinetic law.)

Likewise, identifying a general temporal section with an element of
L0 or L1 does not help: point evaluation is not a continuous map on
those spaces, and equivalence-class changes on a spacetime carrier
cannot be ignored. The factorization theorem must not be extended
to all Borel b by that argument.

Finally, a graph constraint confined to a proper occupation carrier
does not give (SFG3) on the short path intervals used in SFG4. The
ordinary fixed-law Borel return lemmas do not upgrade that missing
whole-interval premise. The arbitrary Borel, time-dependent singular
carrier exclusion and the authoritative Holder target remain open.
