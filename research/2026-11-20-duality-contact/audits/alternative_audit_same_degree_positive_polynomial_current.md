# Independent audit — NPG35 version 2

20 November 2026. Reviewer: /root/duality_alternative.

Audited exact file:
notes/original_same_degree_positive_polynomial_current_v2.md,
blob 6b90f51f0d2f73a055e7b095ad4dac4c11de7c99.

Exact supporting source read in full:
notes/original_finite_polynomial_current_and_kinetic_gramian.md,
blob b79e4fc2a191ef0c2410b651815750ed7eb91d9e.

**Result: NO_GAP_FOUND in the same-degree positive-polynomial receiving
inequality, its finite-moment kinetic consequence, and the stated
fixed-stage multiplier compactness theorem.** The native height/label
obstacles in N4 remain. This is not a full-phase density theorem or a
uniform native all-multiplier bound.

## 1. Source inequality N1--N4

For Q(w)=P(a+(0,w)), finite-dimensional norm equivalence gives the
Hessian bound on the inner ball from the annular L1 norm. Global
nonnegativity is used exactly to replace |Q| by Q. The scaling is

    ||D^2 Q||_inner <=C R^(-d-2) int_annulus Q dw
                    <=C R^(sigma-2) J_R(P;a).

Integrating the quadratic paired increment over |w|<epsilon R yields
the negative contribution C Lambda epsilon^(2-sigma) J_R. No derivative
of the rough source row is taken. On the finite remaining annulus,
evenness gives the first-difference form; receiving positivity permits
discarding all but R/2<|w|<R, while the source subtraction is
C Lambda epsilon^(-sigma)R^(-sigma)P(a).

Choosing epsilon with C Lambda epsilon^(2-sigma)<=lambda/2 gives
the claimed positive annular coefficient. All constants may depend on
degree and ellipticity contrast. No estimate of Hess P by P(a) is used.

The statement also handles degree zero or one: the Hessian part
vanishes, and a globally nonnegative affine polynomial is constant.

## 2. Finite moment use and the two insertions

The genuine degree-N moment identity applies to freely transported
copies of P and to all their translated receiving versions. These
remain nonnegative polynomials of the SAME degree. Thus the scalar
integrating-factor inequality can be iterated twice without introducing
a square or requiring degree 2N moments.

After restricting the two insertion times to fixed separated windows,
the map from their velocity marks to final phase has determinant
|s-u|^d. Its normalized spatial/velocity scales are TR and R.
The restricted mark balls lie inside the paid receiving annulus.
Their image contains a common phase box, uniformly over the restricted
times. Finite-dimensional L1 norm equivalence then compares that box
with the centered kinetic box; positivity makes both L1 norms the
ordinary integrals of P.

This reconstructs c_N theta^2 exp(-C_N theta) times the centered-box
average. It is a polynomial moment domination statement only. Degree
dependence is retained, and no positive path sublaw or arbitrary
measurable-set lower bound follows.

For nonzero globally nonnegative P, its integral on an open box is
strictly positive. Therefore the limiting moment vector is interior
against the stated global nonnegative polynomial cone. The result
does not supply a covariance matrix for ALL degree-N features: that
different claim requires their degree-2N products.

## 3. Multiplier normalization

Averaging the genuine support equality gives

    c_j=E_mu_j(q+F)+eta_j.b_j-p_j.E_mu_j a.

Under the listed bounds, division by |eta_j| and convergence of the
normalized finite-dimensional coefficients yield c_j/|eta_j| ->eta_*.b.
At every fixed phase point the remaining q,F,linear terms disappear.
The global support inequality therefore gives

    P(a)=eta_*.Psi(a)-eta_*.b>=0 everywhere.

This is a polynomial of degree at most N. It is nonzero because the
monomial list excludes the constant and eta_* has norm one. Its
limiting moment is exactly zero, contradicting the positive-cone
estimate. The proof uses no hidden higher moment identity.

For varying F_j the explicitly stated pointwise (or dense-set)
vanishing after normalization is necessary. A bound only on the
contact EXPECTATION of F_j does not imply it. Likewise an unbounded
non-polynomial label multiplier survives normalization and cannot be
tested by this polynomial cone.

## 4. Repaired compact-support corollary

The initial version's last sentence used mere coercivity of q to infer
all-atom compactness after eta was bounded. That inference is false:
q=x^2 can be canceled by the bounded multiplier -x^2, leaving a
constant effective obstacle and allowing arbitrarily remote atoms of
vanishing mass at a fixed positive second moment.

Version 2 explicitly requires q to dominate the COMPLETE bounded
polynomial multiplier block and bounded linear term at infinity.
PGM's degree-2N+2 cost over degree-N features has this property.
With that correction, the support equation and bounded contact level
give the stated fixed-stage compactness.

The audit does not remove the 1/alpha native height term or an
unbounded native label multiplier. Their normalized residuals are
precisely why this fixed-stage argument is not yet the target closure.
