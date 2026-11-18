# Independent audit of PFL30

**18 November 2026.** Source audited:
d82cc1b6a1083f7ba11a179e35ec535f50dea0cd,
notes/communication_periodic_average_constant_row_stripe_lifetime.md.

**Verdict: NO_GAP_FOUND in the explicit constant-row, future-free-periodic
scope.** The positive periodic average gives a genuine lifetime restriction,
but the variable-row covariance is not paid by this argument.

## 1. Free coordinates and the averaged equation

For \(Y(t,b,v)=W(t,b+tv,v)\), the material derivative becomes
\(\partial_tY\), and a true velocity mark at fixed physical position
becomes \((b,v)\mapsto(b-tw,v+w)\). The opposite mark has the opposite
spatial sign. The stated future velocity periodicity therefore permits
the substitution \(v\mapsto v+w\) inside the positive period average
and gives exactly
\[
 \partial_t\overline Y+\lambda t^\sigma L_\sigma^b
                  \overline Y=\overline e.
\]
The \(t^\sigma\) factor follows from the full stable change of variables,
with no division by it at time zero. The paired small-mark and bounded
large-mark integrands justify Fubini for all \(0<\sigma<2\).

The future Galilean lattice is an explicit assumption. It is not deduced
from a one-time material jet, nor from mere initial periodicity for a
general rough coefficient.

## 2. Full-mark contraction and the backward sign

On the unit spatial circle, the two periodized terms \(n=\pm1\) give
\(K_\sigma\ge2(3/2)^{-1-\sigma}=j_\sigma\).
Subtracting this constant leaves a nonnegative translation-invariant
Lévy kernel. Its Markov semigroup preserves constants and commutes with
the uniform averaging operator. The displayed decomposition of the
forward stable semigroup, and the oscillation contraction (8), follow
with the exact coefficient \(j_\sigma\).

For the backward equation, differentiating \(P_{s(t)}F(t)\) yields
\(P_{s(t)}\overline e(t)\). This proves the minus sign in (9).
The forcing price in oscillation is at most
\(2\int\|e(u)\|_\infty du\), giving (10).

## 3. Lifetime and the covariance boundary

The two future lattice representatives have physical differences
\(|\Delta v|\le P\), \(|\Delta x|\le\epsilon+tP\).
The sharp upper modulus consequently bounds their oscillation by
\(D_t^\alpha\). Taking logarithms in the zero-source contraction and
using \(-\log(1-z)\le2z\) for \(z\le1/2\) gives (13).
The initial velocity average of MNO's two cosine profiles is precisely
(14); substituting the effective time and the fixed polynomial horizon
bound yields (15). The constants and order of limits are retained.

For a variable even row, decomposing it into its velocity-period mean
and its fluctuation gives the exact finite-annulus covariance (16).
Symmetric pairing makes its full small-mark limit legitimate, but does
not remove its sign or size. The positive torus average is not the
actual native occupation measure. No inference from the original-path
\(E\int A_W\) bound to that covariance is valid without a further
comparison, and the source does not make one.

Thus the note supplies a valid constant-row future-strip diagnostic.
It does not turn a negative initial snapshot into a bound on an evolving
native-current integral, and it leaves the variable-row actual-time
mechanism open.
