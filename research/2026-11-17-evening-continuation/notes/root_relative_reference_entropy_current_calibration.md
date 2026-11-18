# Relative-reference binary entropy: exact heat calibration and coarse dilation

Date: 2026-11-18 UTC. Author: /root.
Identifier: **RRC28**, version 1.
Status: exact auxiliary identities and a coarse-face countercheck. This is
a common-heat benchmark, not a claimed stable kinetic current estimate.

## 1. The potential under consideration

Let positive smooth integrable scalar densities P0 and P1 evolve under
the one-dimensional heat generator d_yy (not d_yy/2). Set

    P=P0+P1, u=P1/P, U=u(1-u), g=(log P)_y.

Let F be C2 on (0,1), and assume enough integrability and boundary decay
for the displayed integrations by parts. All formulas also hold with
compact cutoffs and their actual boundary terms retained. The motivating
choice is F(u)=U^theta, 0<theta<1, with pure-color faces defined by zero.

For a positive reference R(y,h), put

    s=log(P/R), k=(log R)_y,
    Q(h)=int P F(u) log(P/R) dy.

This potential is signed. An explicit reference may escape a local
potential ansatz depending only on P0,P1, but its derivative is part of
the actual current and cannot be discarded.

## 2. Exact same-speed reference identity

If R_h=R_yy as well as (Pi)_h=(Pi)_yy, then

    -Q_h=int P [ F(u)(g-k)^2
                   +2 F'(u)(g-k)u_y
                   +s F''(u)u_y^2 ] dy.                 (RRC1)

Proof. The quotient and weighted color satisfy

    u_h=u_yy+2g u_y,
    (P F(u))_h=(P F(u))_yy-P F''(u)u_y^2,
    s_h=(g_y+g^2)-(k_y+k^2).

Differentiate Q. Integrating the first second derivative twice gives
int P F s_yy. Combine this with s_h, then integrate the resulting
2s_yy once. Since (P F)_y=P(Fg+F'u_y) and s_y=g-k, the result is RRC1.
No inequality or approximation enters this computation.

If instead R_h=a R_yy for a constant a, the exact formula is

    -Q_h=(right side of RRC1)
                  +(a-1)int P F R_yy/R dy,               (RRC2)

and the additional term can also be written

    -(a-1)int P [F(g-k)k+F' u_y k] dy.                   (RRC3)

Indeed R_yy/R=k_y+k^2 and one integration by parts proves RRC3.
Thus a faster or slower reference restores a leading mixed score term;
its evolution is not a harmless scalar normalization.

## 3. A constant density ceiling supplies a radial square

For R=M constant in both variables, RRC1 reduces to

    -Q_h=int P [F g^2+2F' g u_y+s F''u_y^2] dy,
    s=log(P/M).                                         (RRC4)

For F=U^theta one has

    F'^2/(-F F'')
       =theta(1-2u)^2 /
          [(1-theta)(1-2u)^2+2U]
       <=theta/(1-theta).                               (RRC5)

Consequently the quadratic form in RRC4 is positive semidefinite when
s<=-theta/(1-theta). This does give a genuine radial square under a
sufficiently large declared ceiling. Its potential is negative there,
and this calculation alone supplies neither the physical finite-factor
current nor a favorable boundary contribution.

In particular, making a reference follow the actual density,
R=M P, has s=-log M and g-k=0. Then the radial square disappears
exactly. Domination of P by a reference is not by itself the needed
control of the raw density score g in the physical covariance current.

## 4. Constant-reference coarse dilation does not vanish

Let K_h be a probability family with a scalar self-similar dilation

    K_h(y)=h^{-D} K_1(D_h^{-1}y), det D_h=h^D,

and finite integral K_1 |log K_1|. Here D is the homogeneous density
dimension. In a perfectly flat posterior experiment, take

    P_i=m pi_i K_h, pi0+pi1=1, 0<pi_i<1.

Then u=pi1 exactly, and direct change of variables gives

    Q(h)=m F(pi1)[log(m/M)+int K_1 log K_1-D log h].

For any fixed a>0,

    Q(a h)-Q(h)=-m D F(pi1) log a.                       (RRC6)

This is nonzero for a!=1, regardless of how broad the observation
becomes. It is already present when the posterior is constant and the
coarse experiment contains no information about the original color.
Multiplication by a fixed nonzero conditional coefficient variance
retains the same defect.

Thus a flattening argument for degree-one posterior functionals cannot
be applied to this constant-reference potential. A reference that
transforms with the observation can remove RRC6, but then its exact
evolution terms RRC1--3, or their genuine jump counterparts, are
mandatory. No stable-kernel analogue is claimed by these heat formulas.

## 5. Remaining obligation

An explicitly observation-dependent potential would need all of:
(i) a signed physical current estimate for the actual finite-factor law;
(ii) its complete reference evolution and paired stable jump terms;
(iii) actual coarse and fine boundary control. RRC28 supplies a precise
calibration for testing such candidates and rules out discarding either
the constant-reference dilation term or the evolving-reference score.
