# Convex heat potentials for both relative-power diffusion coefficients

Date: 2026-10-30. Author: /root/age_entropy.
Status: complete finite-dimensional Hessian and entropy calculation;
independent reconstruction requested. These are coefficient-gradient
payments under a common heat observation. They do not supply the missing
spatial gradient estimate or a joint observation-limit theorem.

## PCH1. Variables and common-heat convention

Fix 1<p<2 and set a=p-1. Let n,m>0 and

    H=n^p m^(1-p),      r=n/m,      L=grad log r.

Coefficient numerators g_n and g_m take values in a finite-dimensional
Euclidean space; symmetric matrices use their Frobenius norm. Put

    A=g_n/n,           B=g_m/m.

Each numerator and its population is passed through the SAME auxiliary
heat observation, partial_s f=Delta f, in any chosen common coordinates.
For a degree-one convex density F of these linear variables,

    -d/ds integral F = integral sum_j
                         Hess F[partial_j U,partial_j U].      (PCH1)

For heat generator Delta/2 multiply every displayed dissipation by one
half. The algebra below is pointwise and so can first be used with compact
cutoffs and strictly positive regularization. Boundary terms and physical
source terms are not part of (PCH1) and must be retained separately.

## PCH2. Numerator coefficient: the exact convex perspective

The density

    F_n=|g_n|^2 n^(p-2)m^(1-p)=H|A|^2             (PCH2)

is jointly convex in (n,m,g_n). Indeed it is the perspective
m f(n/m,g_n/m) of f(u,z)=|z|^2 u^(p-2). Direct differentiation gives
the exact common-heat dissipation

    D_n=H[2|grad A+a A tensor L|^2
                          +a(2-p)|A|^2|L|^2].     (PCH3)

Equivalently the bracket is
2|grad A|^2+4a sum_j (A.partial_j A)L_j+p a|A|^2|L|^2.
The second square coefficient in (PCH3) is nonnegative precisely in
the asserted range. Completing the other square, or minimizing in L,
also proves

    D_n >=[2(2-p)/p] H|grad A|^2.                 (PCH4)

For a vector A, the minimization uses
(A.partial_j A)^2<=|A|^2|partial_j A|^2; the same constant follows.
Thus this potential pays the recent coefficient gradient without a
small a loss. No common old/recent coefficient was assumed.

## PCH3. Why the direct old quadratic is not convex

The analogous density H|B|^2 is the perspective of u^p|B|^2. Already
for a scalar B its Hessian determinant is

    -2p(p+1)u^(2p-2)B^2<0   when B is nonzero.     (PCH5)

It therefore cannot be assigned a favorable common-heat derivative.
The following two replacements use the KNOWN bounded coefficient range.

## PCH4. A convex inverse-barrier replacement for the old coefficient

Assume |B|<=B_*. Fix C>=2B_*^2 with C>0, and put

    D=C-|B|^2,
    psi(B)=(1-|B|^2/C)^(-a),
    F_old=H psi(B).                                (PCH6)

This is a jointly degree-one convex density in (n,m,g_m) on the convex
cone m>0, n>0, |g_m|<sqrt(C)m. Its exact heat dissipation is

    D_old=H psi(B) {
       p a |L+2(B:grad B)/D|^2
                         +(2a/D)|grad B|^2 }.      (PCH7)

Here the j-th coordinate of B:grad B is B.partial_j B. For a direct
Hessian verification, write F_old=m f(u,B), u=n/m. The scalar prefactor
f=u^p psi has

    grad_B log psi=2a B/D,
    Hess_B psi/psi=(2a/D)I+(4ap/D^2)B tensor B.

Substitution in its Hessian quadratic form gives exactly (PCH7), with
the perspective eliminating the common grad m direction. This also
proves convexity without an appeal to a formal entropy analogy.

Since 1<=psi<=2^a and D<=C,

    H<=F_old<=2^a H,
    0<=F_old-H<=(2^a-1)H=O(a)H,
    D_old >=(2a/C)H|grad B|^2.                    (PCH8)

Minimizing the same Hessian over grad B also gives

    D_old >=[p a/(1+2p)]H|L|^2.                   (PCH9)

For (PCH9), the exact coefficient before this last lower bound is
p a psi/[1+2p|B|^2/D], and |B|^2/D<=1. The potential therefore pays
both the old coefficient gradient and a relative heat Fisher term,
each with the expected factor a=p-1.

## PCH5. A simpler quadratic perturbation on the retained coefficient cone

One can alternatively choose C>=2(p+1)B_*^2, C>0, and use

    F_quad=H[1+a|B|^2/C].                          (PCH10)

It is convex throughout the retained convex cone |B|<=B_*. Its exact
heat Hessian is

    D_quad=H{(2a/C)|grad B+p B tensor L|^2
                   +p a[1-(p+1)|B|^2/C]|L|^2}.   (PCH11)

Thus F_quad-H<=a H/[2(p+1)], and separately

    D_quad >=(p a/2)H|L|^2,
    D_quad >=[2a/(C(p+1))]H|grad B|^2.             (PCH12)

The second estimate follows by minimizing in L and using
2p|B|^2/[C+a|B|^2]<=p/(p+1). Half of each lower bound may be added if
a simultaneous sum is wanted. Although H|B|^2 alone is indefinite,
its sufficiently small a-weighted perturbation of H is convex on the
known bounded range. The inverse-barrier version in PCH4 is convex
on its whole displayed open cone and avoids a range-specific Hessian
threshold.

Common positive observation preserves |B|<=B_* whenever the original
coefficient has that bound, since B is the corresponding conditional
average. Thus the cone restriction is stable under the heat operation.
If the physical coefficient has an age-dependent scalar size, one may
normalize it at each FIXED age before this heat calculation. Any later
age derivative of that normalization is a separate term, not zero.

There is a second way to retain the small endpoint factor. The EXCESS

    Q_old=F_quad-H=(a/C)H|B|^2

is nonnegative and at most (a B_*^2/C)H, but is not convex. Its exact
heat Hessian nonetheless has the controlled lower bound

    D_excess=(a/C)H[2|grad B|^2
                 +4p sum_j(B.partial_j B)L_j+p a|B|^2|L|^2]
       >=(a/C)H|grad B|^2
                         -(4p^2 a B_*^2/C)H|L|^2.  (PCH12a)

Thus the coefficient-gradient cost can be exchanged for a SMALL O(a)H
potential endpoint plus an O(a) relative-Fisher debit, if that debit
can be paid elsewhere in a complete rectangle. This is a controlled
indefinite-potential statement, not heat monotonicity of Q_old.

Conversely, using only convex F_old and discarding this distinction
loses the desired absorption automatically: its old-gradient curvature
has size a, while the physical old-gradient error also has size a.
Dividing the latter by the former cancels the small factor and leaves
an order-one H endpoint. Convexity alone therefore does not close a
power rectangle as p decreases to one. Formula (PCH12a) identifies the
extra relative-Fisher term that a valid improved argument must retain
and absorb; no such absorption is asserted here.

## PCH6. Exact physical relative-power diffusion identity

For clarity, suppose the isolated velocity-diffusion pieces of the two
forward equations are

    partial_t n=partial_i partial_j(n A_n,ij),
    partial_t m=partial_i partial_j(m A_m,ij),

with symmetric A_n,A_m. All integrals below retain the appropriate
boundaries or are first made with cutoffs. Let D_A=A_n-A_m and
L=grad_v log(n/m). Pair the equations with p r^(p-1) and -(p-1)r^p.
Two integrations by parts, followed by one product expansion, give

    C_diff
      =-p a integral H [ A_n:(L tensor L)
             +L.(div_v D_A+D_A grad_v log m) ].     (PCH13)

An intermediate check is

    C_diff=p a integral H [D_A:Hess_v log r
                              +(a A_n-p A_m):(L tensor L)].

Using grad log H=grad log m+pL turns that expression into (PCH13).
Thus when the coefficients agree, all coefficient derivatives cancel
and the remaining term is exactly favorable. For different coefficients,
EVERY derivative error still has the factor p(p-1); none has an
unpaid order-one prefactor.

If velocity observation itself gives

    |grad_v log m|<=C/R,
    |grad_v A_n|+|grad_v A_m|<=C A_*/R,
    A_n>=lambda_* I,  |A_n|+|A_m|<=C A_*,

then Young's inequality yields

    C_diff<=-(p a lambda_*/2) integral H|L|^2
                      +C p a A_*^2/(lambda_* R^2) integral H. (PCH14)

The relative derivative bounds follow directly from IMO's kernel scores
when the coefficient numerators are convolutions of bounded coefficients
against the same latent populations. For a small-mark matrix of size
(delta R)^(2-sigma), the last coefficient is of order

    p(p-1) delta^(2-sigma)R^(-sigma),               (PCH15)

with the fixed ellipticity constants included. The higher Taylor
remainder is not proved here and must be supplied separately.

## PCH7. What is and is not paid

PCH2 and PCH4 repair BOTH finite-matrix coefficient-gradient potentials:
the recent quadratic perspective is convex, and the old coefficient has
a convex bounded-range replacement comparable to H_p. Equations
PCH13--PCH14 retain an actual positive velocity Fisher term while paying
the score-controlled velocity coefficient errors at the small factor
p-1. These statements remain valid for different actual history rows.

They do not supply a spatial Fisher term, an estimate of
grad_x log(n/m), or a singular conditional-current trace. A common heat
rectangle that uses these potentials must retain its endpoints and all
physical/age/source terms, and must justify its order of observation
limits. In particular a source estimate known only after fixed-age
zero-base-blur removal cannot be inserted on a heat trajectory without
a separate argument. No such substitution is made in this note.
