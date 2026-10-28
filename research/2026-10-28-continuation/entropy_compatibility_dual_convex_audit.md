# Independent audit of the dual convex binary-Hessian inclusion

Date: 2026-10-28. Auditor: /root/entropy_compatibility.
Source: minty_boundary_dual_convex_inclusion.md, Git blob 54f2330a98978762a751c44ca08bdbec4f8e2cc3.
Result: NO GAP FOUND in the stated auxiliary inclusion.

The partial-conjugacy calculation is exact: substituting the Moreau
infimum makes the two suprema commute; maximizing in s1 contributes
ht+h^2/2, and completing the y-square gives the full conjugate of
U+y^2/2 after the stated quadratic correction. The active-strip
condition confines maximizers to the finite s1 interval and supplies
the local finite-conjugate regime.

For the partial inverse, positive semidefiniteness of D2Psi gives
b=0 on a=0, so IHL's no-singular-mixed-derivative formula applies.
Concavity and the inherited eta-semiconvexity bound imply that
V_etaeta is an ordinary density between -1 and zero; no singular
etaeta part is omitted. On the area-noncritical inverse pieces,
V_etaeta=−det(D2Psi)/a, so MAR's rank-one/identity split gives exactly
the stated binary etaeta derivative. The critical image has zero area
because the Minty forward coordinate is Lipschitz. The possible
singular hh derivative is retained.

The ordinary R' block is also checked directly: r=1/a−1 and
u=−b/a, so r−u^2=(1−lambda)/a>=0 when lambda is the nonzero eigenvalue
of D2Psi. In physical coordinates this yields r=(1+A22)/A11 and
u=−A12/A11. Here u denotes the mixed scalar, as in the source.

The additional strict-pressure identity r-u^2=1/A11>0 on ordinary
R points is also exact; it follows from rank(A)=1 in the displayed
inverse formulas and retains the finite-A11 hypothesis.

The L2 estimate b^2/a<=d follows from positive semidefiniteness.
The L^{2+q} calculation correctly goes through the Lipschitz Minty
maps before using the physical area density; the factors 1+tr A cancel.
The collapsed part has u=0. Thus the actual inverse-gap premise gives
full W^{1,2+q} regularity of Phi_eta only, not of Phi_h or the entire
inverse gradient.

Finally the one-interface model has Hessian determinant
−g''(h)(eta−g(h)) on the ordinary side, so concavity of g is necessary.
The source correctly stops short of a general classification, weak-Sard
property, finite canonical boundary, or actual-law graph exclusion.
