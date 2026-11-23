# Audit — PGM35 finite polynomial currents and NPG35 v2 positive-cone coercivity

20 November 2026. Auditor: `/root/envelope`.

Candidates read in full:
- `../notes/original_finite_polynomial_current_and_kinetic_gramian.md`,
  `b79e4fc2a191ef0c2410b651815750ed7eb91d9e`;
- `../notes/original_same_degree_positive_polynomial_current_v2.md`,
  `6b90f51f0d2f73a055e7b095ad4dac4c11de7c99`.

**Verdict: NO_GAP_FOUND within the declared finite-moment and
conditional controlled-law scopes.** The earlier NPG support sentence
needed a stronger effective-obstacle growth premise; v2 states it.
The actual native multiplier and all-test-current obligations remain.

## 1. The finite-degree square source inequality

The paired polynomial increment has no constant or linear term.
On its finite-dimensional even-polynomial space, both the weighted
L1 and L2 integrals over the unit ball are finite norms for sigma<2.
Their equivalence gives G1 after rescaling, including the factor
`R^(-sigma/2)`. The bound
`integral |delta_w^2P|^2nu<=4Gamma_0P` is correct.

The product identity is exact under the original increment-even row:

    L_k(P^2)=2P L_kP+Gamma_kP.

Young's inequality and the lower row bound retain at least
`lambda Gamma_0P/2`, giving G2. Keeping the outer annulus in
Gamma_0 and using
`|P_receiver-P_source|^2>=P_receiver^2/2-P_source^2`
gives G3 with the stated positive receiving coefficient. Infinite
small-mark mass never multiplies an uncompensated constant.

## 2. Two genuine moment insertions and the kinetic box

For `P_s=P composed with E_(T-s)`, the material derivative of P_s
and its square is zero. Applying the genuine degree-2n moment
identity gives G5 by the integrating factor. Repeating it at the
earlier time produces exactly

    E_T a_0+((T-u)w_1+(T-s)w_2,w_1+w_2),

with overall exponential factor `exp(-c_nT)`.
Only squares and translates of polynomials of degree at most n
occur, so no moment identity beyond degree 2n has been imported.

On separated fixed-fraction time windows, the map from the two
velocity marks to phase displacement has determinant
`(s-u)^d`. Mark balls within the fixed annulus produce a common
phase box with scales TR and R. The resulting coefficient is
`T^(2-d)R^(-2d-2sigma)`, as in G7. Multiplying by the comparison
box volume `C T^d R^(2d)` gives
`(T/R^sigma)^2`, confirming the normalization in G8.

Finite-dimensional polynomial norm equivalence transfers between
these fixed normalized boxes uniformly in polynomial coefficients.
Taking the infimum over a constant in G8 gives G9. This is a
polynomial Gramian/covariance statement, not a lower bound on
arbitrary measurable-set masses.

## 3. Polynomial DMT growth and translation closure

The transported cost of degree 2m+2 is convex and dominates the
degree-m features and the linear phase term. Jensen and the phase
Moreau infimum give G11. Its bounded-mark operator is bounded by
`C_(m,R)(1+q)`; the convex Moreau baseline has nonnegative
velocity operator. Together with the true full far-F debit, this
gives G13 on a center compact, with constants independent of kappa.

The controlled moment of degree 2m+2 is sufficient for the feature
drift and squared jump increment bounds G14 and their uniform
integrability. The asserted fixed-kappa support exponent is
consistent with balancing
`|a|^(2m+2)` against
`sqrt(kappa)|a|^m`: it is
`kappa^(1/(2m+4))`. This is not a uniform support bound.

For all monomials through degree m, the binomial formula gives
the affine translation action G15. Hence all optimizers with the
same feature mean have exactly the same physical increment G16.
The row-dependent drift still need not be a function of that mean.
The candidate correctly retains its genuine row occupation and
keeps the separate native-label jump control when it is not closed.

Once the stated finite-moment limit is identified, centering by
the common kinetic center uses only those same polynomial identities:
the translated moments cancel at each shared jump, and the remaining
paired generator is the residual row. No assertion about an
unidentified whole-probability jump is needed for this finite
calculation. The initial degree-two moments force a Dirac entrance.

The controlled-law passage is explicitly conditional; G15 alone
does not construct an arbitrary original Borel-row feedback law.

## 4. Same-degree nonnegative polynomials

For NPG's globally nonnegative P, the annular polynomial L1 norm
controls its Hessian on the smaller ball. Scaling gives exactly
`R^(sigma-2)J_R(P)` in N2. The small inner marks then cost at most
`C Lambda epsilon^(2-sigma)J_R(P)`.

On the finite outer annulus, evenness permits the first-difference
formula. Nonnegativity of every receiving P value permits discarding
all positive receiving terms except the chosen shell. The negative
source term is at most
`C Lambda epsilon^(-sigma)R^(-sigma)P_source`.
Choosing epsilon once proves N1.

Transport and translation preserve global positivity and degree.
The same two insertions therefore prove N5 using only degree-N
moment identities. L1 norm equivalence is legitimate because P
is nonnegative. For a square, its true degree is still doubled;
the candidate correctly distinguishes the dual positive-cone
improvement from a covariance statement.

## 5. The polynomial multiplier argument and repaired support premise

Normalize an allegedly unbounded multiplier sequence by its norm.
Averaging the genuine support equality and using the stated
expectation/linear bounds yields
`c_j/|eta_j| -> eta_*.b`. Dividing the global support inequality
at each fixed point then gives N7. Its b-moment is zero, while
it is a nonzero globally nonnegative polynomial because constants
were omitted from the feature vector. N5 rules this out.

For varying native obstacles, the term
`F_j(a)/|eta_j|` need not vanish. The candidate retains this
requirement and the separate unbounded-label-multiplier obstruction.

The earlier sentence that mere coercivity of q implied all-atom
compactness after bounding polynomial multipliers was too broad.
For example, `q=x^2` and a multiplier `eta.Psi=-x^2` leave a
flat effective obstacle and allow tiny escaping atoms with a fixed
second moment. Version 2 explicitly requires q to dominate the
bounded polynomial and linear multiplier terms; PGM's degree-2m+2
cost has that property. This repairs the stated support consequence
without changing the multiplier-boundedness theorem.

## 6. Remaining mathematical obligations

The results prove fixed-degree polynomial moment positivity and
honest finite translation closure. They do not yield density,
conditional velocity spread at an exact position, a native
all-multiplier bound, or common physical occupation of the two
colours. The degree hierarchy for covariance remains explicit.
The separate positive-cone argument avoids degree doubling only
when its GLOBAL normalized obstacle is actually polynomial.
