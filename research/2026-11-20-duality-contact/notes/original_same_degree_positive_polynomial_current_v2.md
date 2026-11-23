# NPG35 — Positive polynomials need no degree doubling

20 November 2026. Author: `/root/original_law`.
The same-degree positive-polynomial mechanism was proposed by `/root`
and is reconstructed here. **Version 2. Auxiliary theorem and a fixed-stage dual
compactness consequence; independent audit requested.**

Exact input: PGM35,
`original_finite_polynomial_current_and_kinetic_gramian.md`,
`b79e4fc2a191ef0c2410b651815750ed7eb91d9e`.
The full original far-receiver F debit in the DMT/PGM application remains
unchanged. Polynomial operators here use the declared bounded mark radius.

## N1. A same-degree source inequality on the positive polynomial cone

Fix an integer N, `0<sigma<2`, R>0, and an even original source row
`lambda<=k(a,w)<=Lambda`. Let P be a globally nonnegative phase
polynomial of degree at most N. Define

    J_R(P;a)=integral_(R/2<|w|<R) P(a+(0,w))nu(dw),
    nu(dw)=|w|^(-d-sigma)dw.

There are constants depending only on N,d,sigma,lambda,Lambda such that

    L_(k,<R)P(a)>=(lambda/2)J_R(P;a)
                                  -C_N R^(-sigma)P(a).       (N1)

To prove this, regard `Q(w)=P(a+(0,w))` as a polynomial in w.
Finite-dimensional polynomial norm equivalence on an annulus gives

    sup_(|w|<R/2)|D_w^2 Q(w)|
          <=C_N R^(-d-2) integral_(R/2<|w|<R)|Q(w)|dw
          <=C_N R^(sigma-2) J_R(P;a).                       (N2)

The absolute value in the integral is Q itself because P is
nonnegative. The statement is uniform in the phase source a and every
coefficient of P. For degrees zero or one the Hessian term is zero.

Split the original paired operator at `epsilon R`, where epsilon<1/2.
The inner marks have lower bound

    L_(k,<epsilon R)P(a)
                         >=-C_N Lambda epsilon^(2-sigma)J_R(P;a). (N3)

On the finite outer annulus, evenness permits the exact first-difference
form. Every receiving value is nonnegative, so

    L_(k,epsilon R<|w|<R)P(a)
       >=lambda J_R(P;a)
                   -C Lambda epsilon^(-sigma)R^(-sigma)P(a).   (N4)

Choose epsilon once so the coefficient in N3 is at most lambda/2.
This proves N1. No bound on a Hessian of P by P(a) was used; it is
the positive RECEIVING annular integral which pays the inner error.

## N2. Same-degree kinetic moment domination

Assume the positive probabilities mu_t satisfy PGM's genuine moment
identity G4 for every polynomial of degree at most N, start from a
Dirac mass at a_0, and have the finite moments/uniform integrability
needed to read those identities. No complete all-test current or
actual path-law realization is added.

For a globally nonnegative P of degree at most N, its freely transported
versions and all translated receiving versions remain globally
nonnegative and have the SAME degree. Apply N1, then repeat exactly
the two time-ordered receiving insertions in PGM G5--G7. This gives

    <mu_T,P>
       >=c_N theta^2 exp(-C_N theta)
                       average_(B_(T,R)(E_Ta_0)) P,
    theta=T/R^sigma.                                      (N5)

The kinetic box has spatial width TR and velocity width R, as in PGM.
Polynomial L1 norm equivalence transfers the common insertion box to
that centered box; positivity turns its L1 norm into the displayed
integral. The constants are uniform in the coefficients of P, but
not in its degree.

In particular the degree-N moment functional is strictly positive on
every nonzero globally nonnegative degree-N polynomial. This is
interiority against the corresponding positive polynomial cone.
For a square `P=Q^2`, N5 of course requires degree `2 deg Q`.
Thus N5 improves the dual-cone statement; it does not falsely claim
covariance of degree N from degree N moments.

## N3. A fixed-stage polynomial multiplier consequence

Here is one precise use of that distinction. Let Psi be the vector of
all nonconstant phase monomials through degree N. Consider genuine
optimizers with support equation

    q(a)+F(a)+eta_j.Psi(a)-p_j.a=c_j.                     (N6)

Assume:

* q and F are fixed, finite at every fixed phase point, with q>=0 and
  F>=0, and the operator/source hypotheses needed elsewhere are kept;
* `E_mu_j(q+F)`, `|p_j|`, and `E_mu_j|a|` are uniformly bounded;
* their moment vectors `b_j=E_mu_j Psi` converge to a moment vector b
  satisfying the strictly positive cone estimate N5;
* the global support inequality associated with N6 holds at every
  fixed phase point.

Then the polynomial multiplier eta_j is bounded. Indeed, otherwise
pass to `eta_j/|eta_j| -> eta_*`, with `|eta_*|=1`. Averaging N6
over its genuine optimizer shows

    c_j/|eta_j| -> eta_*.b.

Dividing its global support inequality by |eta_j| at each fixed phase
point gives the globally nonnegative polynomial

    P(a)=eta_*.Psi(a)-eta_*.b>=0.                         (N7)

Because constants were omitted from Psi, P is nonzero. Its b-moment
is zero by construction, contradicting N5. This proof uses the
same-degree positive cone and does not require covariance of every
degree-N feature.

The argument remains valid for varying F_j when
`F_j(a)/|eta_j| ->0` at every fixed point (or on a fixed dense set,
followed by continuity of the limiting polynomial). Uniform local
bounds for F_j suffice. A uniformly bounded additional non-polynomial
multiplier term may also be included, since it vanishes after division.

This is a qualitative fixed-stage compactness bound, not an explicit
uniform native estimate. If, in addition, q uniformly dominates the whole bounded-multiplier
polynomial term and the bounded linear term at infinity, the genuine
support equation gives fixed-stage all-atom compactness. PGM's cost
of degree 2N+2 has that property for degree-N features. Mere coercivity
of q alone is insufficient: a bounded quadratic multiplier could
cancel a quadratic q completely.

## N4. The two native obstructions which remain

The native original harmonic field can be of order `1/alpha` on a
fixed compact even when its ACTUAL contact expectation stays bounded.
Consequently `F_alpha/|eta_alpha| ->0` is not supplied by an original
mean-height bound. A multiplier sequence comparable to `1/alpha`
can leave a nonzero original-height obstacle in N7. The limiting
function is then not the nonnegative polynomial used by N5.

Likewise, if a separate native-label multiplier is unbounded, the
normalized obstacle contains a term proportional to ell. Its limit
need not be a polynomial, and a finite polynomial moment theorem
does not test it. Restriction to a plateau only gives an inequality
on that original plateau; N1 requires the relevant polynomial to be
globally nonnegative at all its receiving points.

Thus N5 genuinely removes degree doubling for a GLOBAL polynomial
dual-cone test, and N3 closes the fixed-stage polynomial-multiplier
compactness argument. It does not remove the native raw-height or
label obstacle by averaging, nor does it complete PCM's uniform
native all-multiplier bound. The next executable task is to exploit
the actual original source/birth to pay precisely one of those two
normalized residual terms, while retaining the same genuine carrier.
