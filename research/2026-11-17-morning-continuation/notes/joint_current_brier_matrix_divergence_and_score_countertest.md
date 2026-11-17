# A positive Brier matrix divergence and its exact score obstruction

Date: 2026-11-17 UTC. Author: `/root/joint_current`.
Identifier: **BMD27**, version 1.
Status: proved auxiliary matrix identity and integrated static countertest;
independent audit requested. No positive-age native example is asserted.

MHD27 has a Brier counterpart whose potential is bounded by the SAME
linear ambiguity B, not its square root. This preserves SFF's strong
fine normalization and the ordinary Brier width budget. Its remaining
total-density score cannot, however, be paid by `C kappa B` at the
coefficient forced by exact gradient cancellation. A same-prior Gaussian
two-atom calculation exhibits that obstruction.

## 1. The canonical positive matrix potential

Use MHD's common Gaussian observation with ACTUAL covariance 2C,
original bit, physical derivative map L, and bounded SPD latent label.
Set

    P=P_0+P_1, u=P_1/P, U=u(1-u), b=P U, B=int b,
    A=(1-u)A_0+u A_1, Delta=A_1-A_0,
    D_rev=u A_0+(1-u)A_1,
    M_B(C)=int [N_0 u^2+N_1(1-u)^2]=int b D_rev.    (BMD1)

This is the actual coefficient-weighted first variation of the Brier
risk. It is a symmetric positive matrix, with

    lambda B Id <=M_B(C)<=Lambda B Id.              (BMD2)

Every coefficient is the original latent label conditioned through the
same Gaussian. There is no independently sampled coefficient and no
change of the original bit.

## 2. Exact common heat and physical current

Let `partial^L_kl` be the heat derivative with generator D_k D_l,
exactly as in MHD. Common heat of all linear numerators gives

    partial^L_kl (M_B)_ij
      =int P [2U(D_k Delta_ij D_l u+D_l Delta_ij D_k u)
                      +(4D_rev,ij-2A_ij)D_k u D_l u]. (BMD3)

For a direct check in one direction, use the posterior equations and
differentiate `int N_0 u^2+N_1(1-u)^2`. The coefficient-gradient term
is `4 int P U Delta' u'`; the remaining square has coefficient
`4D_rev-2A`. Polarization yields BMD3.

The covariance divergence is consequently

    Div_L M_B=sum_ij partial^L_ij (M_B)_ij
      =int P [4U div_D Delta dot D u
                          +(4D_rev-2A):D u tensor D u]. (BMD4)

For the full local matrix flux and backward copy Theta, the exact Brier
current is

    J_B=-2 int P [U(div_D Delta+Delta g) dot D u
                              +D u^T(D_rev-Theta)D u],
    g=D log P.

Combining the two equalities gives the useful signed cancellation

    J_B+(1/2)Div_L M_B
       =-2 int P U g^T Delta D u
                        -int P D u^T(A-2Theta)D u.   (BMD5)

Thus all derivatives of the posterior coefficient difference have
cancelled, and the matrix potential is positive and of size B. The
remaining score in BMD5 is the ORDINARY total-density score. Replacing
it by the ambiguity-density score changes the negative square:

    J_B+(1/2)Div_L M_B
       =-2 int b (D log b)^T Delta D u
                -int P D u^T(3A-2D_rev-2Theta)D u.   (BMD6)

AFI's bound on `int b|D log b|^2` is valid, but the matrix in BMD6
need not be positive at large contrast. That loss is not just an
artifact of a separately applied Young estimate, as the next example
shows.

## 3. An integrated same-prior Gaussian countertest

Work in one physical dimension, with unit Gaussian variance and
constant color coefficients `a_0<a_1`. Put one original atom at 0
and the other at L. Choose their mass ratio

    w_1/w_0=exp[-(h-1/2)L^2], 0<h<1,
    w_0+w_1=1.

The ordinary posterior then has

    u(y)=[1+exp(-L(y-hL))]^(-1),
    u'=L U, g=L(u-h)-log(u/(1-u))/L.                 (BMD7)

The actual covariance, and hence Gaussian leverage kappa, is one.
Exactly as in BSC's overlap change of variables, the probability
measure with density b/B becomes, in posterior u coordinates,

    const_L exp[-log(u/(1-u))^2/(2L^2)]
                           u^(-h)(1-u)^(h-1) du.

It converges to the Beta(1-h,h) probability measure. Its logarithmic
moments are uniformly integrable by the same integrable beta weight;
all polynomial posterior factors below are bounded. Therefore the
following are rigorous limits, not saddle-point heuristics.

Write

    A_h=h a_0+(1-h)a_1,
    D_h=(1-h)a_0+h a_1.

The exact physical current and the potential heat satisfy

    J_B/(L^2 B) -> -h(1-h)(A_h-theta),
    partial_C M_B/(L^2 B) -> h(1-h)D_h.              (BMD8)

Here `partial_C` means unit heat, i.e. increasing the ACTUAL Gaussian
variance by 2tau. To verify the first limit, insert BMD7 in the full
Brier current; the bracket simplifies to `A_h-theta` and
`E_beta U=h(1-h)/2`. For the second, BMD3 with constant coefficients
gives `L^2 B E_beta[U(4D_rev-2A)]`. Using
`E_beta[Uu]=h(1-h)(2-h)/6` gives exactly the second expression.

Consequently

    [J_B+(1/2)partial_C M_B]/(L^2 B)
         ->h(1-h)[D_h/2-A_h+theta].                 (BMD9)

This is positive for a suitable fixed h sufficiently close to one
whenever `a_1>2(a_0-theta)`. For example,

    a_0=1, a_1=100, theta=1/8, h=9/10

give the strictly positive limit 3.08475. Thus no finite constant C
depending only on these coefficient bounds and the fixed covariance
can make the integrated estimate

    J_B<=-(1/2)Div_L M_B+C kappa B                   (BMD10)

hold for all such priors. Adding an additional favorable negative
posterior Fisher term only strengthens the failed right side.

This is an integrated static Gaussian observation test. The label can
be extended from the two atoms to one smooth bounded common state
coefficient, as in HOC; it is not a separately tag-defined row. No
uniform compact core as L grows, true birth chronology, or actual
positive-age family is asserted. BSC records how analogous static
tests can be balanced or rescaled, but those additions are unnecessary
for BMD10's stated unrestricted-prior countertest.

## 4. Why the coefficient one half is not arbitrary

Among coefficient-linear scalar potentials of the form

    M=int[N_0 F_0(u)+N_1 F_1(u)],

exact cancellation of the coefficient-gradient term in
`J_B+c partial_C M` forces

    c F_0'(u)=u, c F_1'(u)=-(1-u).

Thus, up to heat-conserved constants times the original coefficient
masses, `c M=(1/2)M_B`. The pure-color-vanishing choice removes
those constants. Reducing the multiplier in BMD10 would leave a
coefficient-gradient term; it is not a repair of the same exact
cancellation. Nonlinear coefficient potentials or joint currents
remain possible and are not excluded by this observation.

## 5. Native fine faces, labels and complete marks

Since M_B is bounded above by Lambda B, SFF's selected family gives
the normalized fine face `M_B/(p-1)->0` in its actual averaged sense.
This is stronger for that normalization than the square-root bound
on MHD's Hellinger potential. A pure bounded latent label derivative
of operator norm at most M1 contributes at most `M1 B` to M_B;
the same ordinary width budget can therefore retain its integrated
absolute value. None of these boundary facts proves BMD10.

The covariance-space vector field `L M_B L^T` obeys the same exact
divergence theorem and signed Loewner-boundary formula as MHD. Its
native kinetic amplitude is still a different direction. All
covariance sides, moving domains and physical time faces remain.

When A is a normalized small-mark matrix of the original stable row,
the local calculation has its exact scale factor. The complete
Taylor remainder and every other original mark must still be paired
with the Brier first variations. Their contribution has not been
estimated or removed in this note, and the derivative of a changing
cutoff label is not a derivative of an unrelated refitted matrix.

## Provenance and next action

- MHD27 v1 `c2e0d07b80642e25a6ac6931f9572e9bb28002da` for the matrix
  covariance-divergence geometry and Hellinger comparison.
- BSC27 v1 `e75cb8bc2feddc02a91a5f5df781fd7a7b57de7f` for the
  exact two-Gaussian beta-overlap method reconstructed in Section 3.
- AFI27 v1 `33bb6c600413908b6c9309a34a7afc7cbd3fc0ea` for the
  ambiguity Fisher correction retained in BMD6.
- SFF27 v1 `320742338a112dfbad318460c9729acc6d46aacc` for the
  same-law selected fine face and its frozen branch normalization.

The next meaningful test is a nonlinear coefficient potential or a
joint score/current that preserves M_B's linear B fine scale while
using additional actual chronology. BMD10 cannot be supplied merely
by static Gaussian semiconvexity and the original coefficient interval.

Fixed project window: 2026-11-17 08:04:46--18:04:46 UTC.
