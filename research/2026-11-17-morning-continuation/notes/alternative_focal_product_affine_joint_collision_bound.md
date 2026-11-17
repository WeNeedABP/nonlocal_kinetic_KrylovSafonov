# The complete focal affine collision has a uniform clock on a literal product source

Date: 2026-11-17 UTC. Author: /root/alternative_route.
Identifier: **FPJ27**, version 1.
Status: complete auxiliary candidate; independent audit requested.

APF27 supplies a positive original-color focal affine face at actual
positive-aged product births. This note pays the COMPLETE joint
velocity/observation collision at that same literal product prior,
uniformly as the added observation noise tends to zero. It does not
transfer that bound to the correlated ordinary parent or to a recent
mixture. That remaining change of prior is substantive.

## 1. Same product prior, full features and full natural row

Let

    B(dX,dV,di)=mu(dX,di)eta_D(V)dV,
    eta_D(V)=Z_g^(-1)g(V)^2,
    g(V)=c<V>^(-(D+sigma)), 0<sigma<2,

be one genuine product source, normalized to total mass one for the
displays. I=i is the original immutable bit. Retained source records
such as the original birth S are permitted as parameters. Assume
D+2sigma>2, so the receiver has a finite second moment.

Use the complete natural velocity generator of NLA,

    Q(t,X,V,W)=q(t,X,V,W)g(V+W)/g(V),
    lambda<=q<=Lambda, q(W)=q(-W).                   (FPJ1)

Keep its canonical drift and all receiving tails. At a fixed physical
time observe

    Y=PX+tau PV+epsilon Z_m,  0<epsilon<infinity,     (FPJ2)

where P:R^D->R^m is a fixed coordinate projection and Z_m has the
chosen bounded positive smooth Student density. Tau is any fixed
finite real number; constants below do not grow with tau or epsilon.

Regress I affinely on the FULL V with coefficients depending on Y:

    F(y,v)=A(y)+B(y) dot v,
    e=I-F(Y,V),  R=E_B e^2.                         (FPJ3)

At every positive epsilon the conditional affine Gram is positive
definite and the predictor is smooth locally in y: the observation
kernel is positive with bounded fixed-epsilon derivatives and eta has
finite second moments. No uniform covariance lower bound is required.

A physical velocity mark acts on the focal variables by

    (y,v)->(y+tau PW,v+W).

Write L_Q^tau and Gamma_Q^tau for this COMPLETE joint generator and
jump-square operator. Then

    BOX:
    ||L_Q^tau F||_(L2(B x noise)) <=C sqrt(R),
    E_B Gamma_Q^tau F <=C R.                        (FPJ4)

In particular the immutable focal collision current obeys

    C_B=2E_B[e L_Q^tau F]-E_B Gamma_Q^tau F,
    |C_B|<=C R,
    C_B<=C R-E_B Gamma_Q^tau F.                     (FPJ5)

The last line simply retains the full favorable square after bounding
the cross term. All constants are structural and independent of
epsilon, tau, the spatial/color measure mu, rare original color
masses, and individual row derivatives. The estimates are homogeneous
for finite B and can be integrated over retained original records.

## 2. Exact translated projection, not a transferred derivative

For h in R^D define

    F_h(y,v)=F(y+tau Ph,v+h),
    rho_h(v)=eta_D(v+h)/eta_D(v).                    (FPJ6)

Fix the OLD output y and its conditional law. Changing variables
v'=v+h in the normal equations at output y+tau Ph leaves

    y+tau Ph-PX-tau P(v+h)=y-PX-tau Pv.

Thus the observation factor, X, I and noise coordinate are unchanged.
The only new density factor is rho_h. The translated feature vector
(1,v+h) spans exactly the same affine space as (1,v). Therefore

    F_h = Pi_(aff,rho_h,y) I.                       (FPJ7)

This is an exact conditional-prior identity at a TRUE product source.
It is false for a general correlated ordinary phase prior, whose
velocity translation changes an unknown X/I-dependent factor.

For |h|<=1, the Student receiver gives uniform equivalence

    c<=rho_h<=C,
    |partial_h rho_h|<=C rho_h,
    |partial_h^2 rho_h|<=C rho_h.                    (FPJ8)

Use the fixed feature basis phi(v)=(1,v) and the unnormalized
rho_h-weighted normal equations. Differentiation gives

    partial_j F_h
       =Pi_(aff,rho_h,y)[(I-F_h) partial_j log rho_h].             (FPJ9)

For second derivatives, the exact moment-matrix equation is

    M_h partial_jk theta_h
       =E_y[(I-F_h)phi partial_jk rho_h]
          -E_y[(partial_j F_h)phi partial_k rho_h]
          -E_y[(partial_k F_h)phi partial_j rho_h].              (FPJ10)

The conditional affine projection contracts its weighted L2 norm.
Moreover the optimized weighted residual is at most the weighted
loss of the old candidate F_0, hence at most C R(y). Equivalence
in FPJ8, FPJ9 and FPJ10 consequently give, for every |h|<=1,

    E_y|partial_h F_h|^2+E_y|partial_h^2 F_h|^2
                                                   <=C R(y).   (FPJ11)

This argument uses only Gram-metric projection bounds; it never
divides by a small ordinary covariance eigenvalue. Smoothness and
differentiation can first be checked on compact output sets and then
integrated using these bounds.

At h=0, these are the joint physical-direction derivatives

    D_tau=grad_v+tau P^T grad_y.

The fundamental theorem of calculus along h gives the global bounds

    ||F_W-F_0||_2 <=C |W| sqrt(R),
    ||F_W+F_(-W)-2F_0||_2 <=C |W|^2 sqrt(R),
                                                   |W|<=1.     (FPJ12)

The norms are under the unchanged product source and its noise.
The spatial scaling tau has disappeared because the derivative is
in the ACTUAL joint jump direction, not in grad_y alone.

## 3. The complete small-mark generator, with natural drift retained

Put r_W(V)=g(V+W)/g(V). For |W|<=1,
|r_W-1|<=C|W| and r_W is bounded above and below. The complete
ground-transformed generator can be written in paired form because
the ORIGINAL q is increment-even:

    L_Q^tau F
       =(1/2)int q(W)[r_W(F_W-F_0)
                         +r_(-W)(F_(-W)-F_0)]nu_D(dW).         (FPJ13)

This is g^(-1)L_q(gF)-F g^(-1)L_q g in the joint focal direction.
It includes exactly the canonical natural drift. No symmetry of Q
itself or of the source-subtracted row is asserted.

On |W|<=1 split the bracket in FPJ13 into

    [F_W+F_(-W)-2F_0]
       +(r_W-1)(F_W-F_0)+(r_(-W)-1)(F_(-W)-F_0).

Each term has L2 norm at most C|W|^2 sqrt(R) by FPJ12. Minkowski
and int_(|W|<=1)|W|^2nu_D(dW)<infinity therefore give

    ||L_(Q,small)^tau F||_2<=C sqrt(R).             (FPJ14)

Similarly FPJ12 and the bounded small-mark Q give

    E_B Gamma_(Q,small)^tau F<=C R.                 (FPJ15)

The argument permits arbitrary measurable state dependence of q
within its bounds. A derivative of q has not been taken.

## 4. Full large receiving tails are paid by the same residual

For fixed X,I and external noise z define the function of velocity

    e_(X,I,z)(v)=I-F(PX+tau Pv+epsilon z,v).

Because I does not change with a receiver mark,

    F_W-F_0=-(e(v+W)-e(v)).

The exact product weight has the useful identity

    eta_D(v)Q(t,X,v,W)
                    =Z_g^(-1)g(v)g(v+W)q(t,X,v,W).              (FPJ16)

The full large-mark row bound is

    sup_v int_(|W|>1) Q(t,X,v,W)nu_D(dW)<=C.

After interchanging v and v+W, the corresponding weighted column
bound follows from the SAME full receiving-tail estimate with q
bounded above by Lambda. No symmetry of q under that interchange
is assumed. Explicitly the geometric weight g(v)g(v+W) is symmetric,
and the resulting integral g(v)/g(v+W) is GHC6 at the receiver.

Hence

    int_B int_(|W|>1)Q |e(v+W)|^2nu_D(dW)<=C R,
    int_B int_(|W|>1)Q |e(v)|^2nu_D(dW)<=C R.        (FPJ17)

The complete X/I/noise measure stays attached during this change
of velocity variables; its independence from the product velocity
is essential. It follows that

    E_B Gamma_(Q,large)^tau F<=C R,
    ||L_(Q,large)^tau F||_2<=C sqrt(R),              (FPJ18)

the latter by pointwise Cauchy--Schwarz against the bounded large
jump rate. Combining FPJ14--15 and FPJ18 proves FPJ4. Cauchy--Schwarz
with ||e||_2=sqrt(R) then proves FPJ5.

## 5. A useful general-field jump-energy extension

The uniform generator bound above uses the immutable target I, which
is unchanged by velocity translation. It is NOT automatically a
generator bound for a live U(X,V). A jump-energy estimate does extend.

Let G(X,V,I) be any square-integrable target on the same product
source, let F^G be its conditional affine predictor, and let
R_G=E_B|G-F^G|^2. If the complete physical jump energy of G is finite,
then

    BOX:
    E_B Gamma_Q^tau F^G
                    <=C[R_G+E_B Gamma_Q G].         (FPJ19)

To prove this, at the old output y the translated predictor F_h^G
is the rho_h-weighted affine projection of G_h=G(X,V+h,I).
Insert the intermediate projection of G_0 under that same weight.
Projection contraction and FPJ8 give an L2 bound for its change of
target by C||G_h-G_0||_2. The change of weight alone, tested against
the old residual and using its affine orthogonality, is bounded by
C|h|sqrt(R_G(y)). Therefore, for |h|<=1,

    E_B|F_h^G-F_0^G|^2
                  <=C E_B|G_h-G_0|^2+C|h|^2R_G.     (FPJ20)

The upper/lower small-mark bounds of Q permit integration against
nu_D and bound this by the small physical energy of G plus C R_G.
For large marks, write F^G=G-e_G, use the squared-increment triangle
inequality, and use the row/column bound FPJ17 on e_G. This proves
FPJ19 with the complete tail.

The right side E_B Gamma_Q U for a live field is a TRUE product
receiving-prior energy. NLA's ordinary energy or receiving value
fidelity does not automatically pay it at that different prior.
This note does not identify those budgets or assert a live generator
clock from FPJ19 alone.

## 6. The exact focal ledger and its remaining prior mismatch

For an actual evolving ordinary family with immutable I, fixed
epsilon and tau'(t)=-1, free physical transport in Y cancels.
The exact affine-risk velocity part is

    -dR/dt=2E[e L_Q^tau F]-E Gamma_Q^tau F,

with any actual source or changing-noise derivative appended separately.
At an instant when that SAME law is the literal product source B,
FPJ5 pays its complete collision by C R while retaining its negative
square. Combined with APF27 this gives a well-defined positive aged
source face and a uniform product-prior collision clock.

An ordinary positive-age law is generally correlated in X,I,V.
At that law FPJ7 acquires an unknown translated conditional prior;
FPJ16 no longer has the product X/I factor needed in FPJ17. Thus
FPJ4 cannot be inserted under the ordinary measure by renaming it B.
Likewise a finite reset source is already a component of the complete
physical row; its negative refit square cannot be added again without
subtracting that channel and recomputing the remaining current.

This is the same type of source-versus-parent obstruction made
explicit for scalar product posteriors in FBC. The present result
extends the useful source-side calculation to unpenalized FULL
velocity affine predictors, partial focal position observations and
the complete natural non-even row. It does not supply the needed
transfer of that calculation through positive physical source age.

## Sources and scope

- NLA v2, a0b78dd9cf86ae5c47327a3028c7754b878fd8e9, and NML v2,
  4e3c82f3e99140dcb5623cce6f500514d923e758: literal product
  receiver, complete natural row and unchanged physical chronology.
- GHC27 v1, 8c9abb0ca55891f7939345b1d1786cb199bdbc34:
  the full receiving-tail row bound, also proved directly there.
- APF27 v1, 0c17c5fd76a6e7e9bb614d4ed0eb8770851c277a:
  the positive aged product focal affine face, separately audited.
- FBC v2, fresh_product_comparisons_and_exact_terminal_residual.md,
  f365163bbcd0e11eee275c8eab692cdbf229a6d2: inherited scalar
  product-posterior calculation, exact receiving refit and the
  separate ordinary-parent cross term. Its full content was read.
- ZAF26 v2, d2c5c15fb8a85feff665ae64adb598835bb55ad9:
  affine orthogonality and complete physical square convention.

No target-level conclusion, propagated receiving score, or novelty
claim beyond the stated auxiliary calculation is made.
Fixed project window: 2026-11-17 08:04:46--18:04:46 UTC.
