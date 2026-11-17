# Audit of the actual remote-reward joint-current decay

Date: 2026-11-17 UTC. Reviewer: `/root`.

```text
CANDIDATE_VERSION: RJC27 v1, Git blob 857dbab3ae369a86b0799dde8533363034efccc9
REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate worker authored the note;
 root reconstructed the proof and checked the stated inherited interfaces.
 The author sent its conclusion before review; this was not a blind audit.
SCOPE_CHECKED_AND_NOT_CHECKED: Same OAF/ORD full q=1 natural law in d=1,
 sigma>3/2, fixed positive Student width, 1<beta<2sigma-2, actual fixed-gap
 spatial reward. Absolute joint-pressure integral and its ratio to risk.
 No uniform zero-noise theorem, original two-color communication or target
 regularity theorem is reviewed or inferred.
VERDICT: NO_GAP_FOUND
```

## Reconstruction of the new estimate

Put P=1+2sigma and S=1+sup_{0<=s<=2.1}|V_s|. NML9 supplies
P(S>L)<=C L^(-P) for the actual product-born natural law. Compact initial
position and the remote payoff support imply H_D>0 only if S>=cD.
For every p<P, direct tail integration gives

    E[H_D S^p]<=C_p D^(p-P).

Since S_1 is measurable at time one and U_D=E[H_D|F_1], the same bound
holds for E[U_D S_1^p]. This is an equality of the actual conditional
reward expectations followed by a positive estimate, not a change of
the ordinary prior or a future-conditioned law.

At the FIXED observation width, the Student translate comparison and a
uniform compact-position mass give k(y-X)/m(y)<=C<X>^beta. Therefore
beta+3<P implies sup_y E_y<V>^3<infinity. Retaining U_D in this very same
comparison yields E_y[U_D<V>^ell]<=C D^(beta+ell-P) for beta+ell<P.
The constants are permitted to depend on the fixed width; the theorem
does not take that width to zero.

The exact regression score identity is

    b'_D=Sigma^(-1) E_y[e_D A s_y],

where A=V-E_yV and the centered Student score is uniformly bounded at
this width. The full score formula is verified by differentiating
Sigma b=Cov_y(U_D,V); the derivatives of both conditional means cancel.
The normal equations E_y e_D=E_y(e_D A)=0 are retained. In particular
there is no missing derivative of the actual row or harmonic field.

The fixed-width covariance lower bound and uniform third moment imply

    |b_D|<=C E_y[U_D<V>],
    |b'_D|<=C E_y[U_D<V>],
    |E_y[e_D A^2]|<=C E_y[U_D<V>^2].

For the last identity the exact expansion is
E_y[U_D A^2]-(E_yU_D)Sigma-b_D E_yA^3; both subtraction terms remain.
Thus sup_y|b'_D|<=C D^(beta+1-P), while integration of the last display
against the actual m gives at most C D^(2-P). Multiplication yields

    2 int m |E_y[e_D A^2] b'_D|
          <=C D^(beta+3-2P)=C D^(-P-delta),
    delta=P-beta-3>0.

This proves finiteness of the absolute integral as well as the stated
decay. No cancellation between nonintegrable terms occurs. The only
use of OAF's lower-risk theorem is R_D>=cD^(-P), giving the ratio
at most C D^(-delta). The current estimate itself does not require
HVL or OAF's three-rectangle nonaffinity argument.

## Source interfaces checked

The following complete source texts were read, at these exact versions:

- NML v2, `4e3c82f3e99140dcb5623cce6f500514d923e758`: NML5--10,
  full original maximal inequality and stopped natural likelihood.
- MAL26 v2, `339fb2fb8f461747a991a78c011f0af2b1660066`: the full
  fixed-width original-law covariance floor and its positive-age scope.
- ARS26 v2, `1d6a1b228045c2575974a15936762c43e79e1c7d`: the exact
  residual-score projection, independently differentiated above.
- OAF26 v2, `276cefb0132555929a2162d4cd1ed17e960a2e15`: the finite-D
  minorant, arbitrary-optimizer three-block lower bound and upper risk.
- ORD26 v1, `3e06d21687b49c4e3a911c4e287428366727c9b3`, and this
  window's complete ORD review `audit_pressure_ordinary_damping_refinement.md`,
  `f13ab04ab17cf4875ef282c05bb61a6600976b58`.

The HVL semigroup theorem remains OAF's separately reviewed inherited
dependency; this review did not reproduce its full stochastic limit.
Its precise fixed-gap consequence is explicitly isolated in OAF5--6.
The comparison to ORD uses the narrower profile range, which lies
strictly inside ORD's declared range. The constants need not be uniform
at beta=P-3, and that endpoint is excluded.

## Consequence and surviving gate

The large weighted-pressure remainder in ORD does not make this joint
current large: on this nonempty profile range the latter is o(R_D).
The immutable bit is still I=0, so its own current is exactly zero.
Neither the positive coarse observation nor the shrinking-noise bound
for a genuinely two-color law follows. This is a scoped written review,
not formal verification or a whole-target audit.
