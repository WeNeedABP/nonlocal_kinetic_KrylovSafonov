# Covariance aperture sides and the exact kinetic weight ledger

Date: 2026-11-17 UTC. Author: `/root/alternative_route`.
Identifier: **CAS27**, version 1.
Status: exact static side-flux tests and an auxiliary weighted current;
independent audit requested. No native rectangle closure is claimed.

Root requested an explicit check of MHD's covariance-domain lower faces
and of the sides introduced by a genuinely fine radial domain. The
following uses the same two-color geometry as HOC and then records the
terms produced by angular weights and kinetic rotation. The calculations
do not assert that the static priors are actual positive-age native laws.

## 1. An exact compact-aperture slice

Work in two phase dimensions, write coordinates (x,v), and take the
physical map L=e_v. Let the two original latent states be (0,0) and
(a,0), each of mass 1/2, with a>0. Give them fixed positive scalar labels
a_0,a_1 in [lambda,Lambda]. As in HOC these can be restrictions of one
smooth bounded phase coefficient, so the original row q(z,w)=a(z) is
increment-even and not tag-defined.

Use ACTUAL Gaussian covariance 2C, where

    C=diag(c_x,c_v),  c_x,c_v>0,
    H(C)=(1/2)exp[-a^2/(16c_x)],
    M(C)=D_a H(C), D_a=(a_0+a_1)/2.                  (CAS1)

The likelihood ratio is independent of v. Thus the complete original
even-mark current and the shrinking physical copy current are zero,
exactly as in HOC; the statement includes every original mark. At this
observation family,

    Div_L M=partial_(c_v) M=0.                     (CAS2)

Fix 0<alpha0<beta0 and consider the diagonal covariance aperture

    epsilon<c_x<R0, alpha0 c_x<c_v<beta0 c_x.        (CAS3)

This is a legitimate two-parameter observation family. Its relevant
covariance vector field is (0,M), since the physical heat varies only
c_v. On the lower side c_v=alpha0 c_x, the outward normal times line
measure is `(alpha0,-1) dc_x`; on the upper side it is
`(-beta0,1) dc_x`. Therefore

    lower flux = -D_a int_epsilon^R0 H(c_x) dc_x,
    upper flux = +D_a int_epsilon^R0 H(c_x) dc_x.     (CAS4)

The two radial faces c_x=epsilon,R0 have ZERO physical flux. The lower
radial observation is genuinely fine in both coordinates and its H
vanishes exponentially as epsilon decreases. Nevertheless the adverse
side in `-(1/2)Div_L M` has the strictly positive limit

    (D_a/2) int_0^R0 H(c_x) dc_x >0.                (CAS5)

Its cancellation is with the other SIDE, not with the fine radial face.
Dropping only the adverse side would falsely produce a strictly
negative integrated divergence, although CAS2 is identically zero.

This is not a replacement of the full covariance-space divergence
theorem by a diagonal theorem. On this observation family the physical
generator and the vector field are tangent to the diagonal variables,
and the elementary two-variable divergence is exactly the derivative
appearing in the current. It suffices to test a proposed radial-only
argument on this allowed family.

The presence of an adverse side is also stable in a full open covariance
domain. Write C=[[c_x,b],[b,c_v]] and choose eta0^2<alpha0. The cone

    epsilon<c_x<R0, alpha0 c_x<c_v<beta0 c_x,
    |b|<eta0 c_x                                   (CAS6)

is positive definite. On its lower c_v side the outward normal has a
strictly negative vv component, whereas `L M L^T` has a positive vv
entry. Restricting that face to R0/2<c_x<R0 and, for example,
|b|<eta0 c_x/2 gives a fixed positive adverse flux independent of
epsilon, since the two-atom Hellinger density is uniformly positive
on that compact face. In this full domain the two side fluxes need
not be equal; CAS4's exact equality is asserted only on the diagonal
slice. The genuinely fine lower radial face still does not by itself
bound the adverse side.

## 2. Why a smooth angular weight has its own exact term

Let H and M have the MHD conventions, and put

    T(C)=L M(C)L^T >=0.

For any nonnegative smooth compactly supported covariance weight w,

    int w Div_L M dC = -int T:grad_C w dC.           (CAS7)

The weight derivative is not zero simply because w is nonnegative.
Write r=tr C and S=C/r, and take

    w(C)=chi(r) rho(S).

For every symmetric B,

    D w[B]=chi'(r)rho(S) tr B
      +chi(r)/r D rho(S)[B-S tr B].                (CAS8)

Consequently CAS7 has both a radial term and an angular term. The
matrix in brackets is tangent to the trace-one shape section; it has
trace zero and no positive-semidefinite sign. If rho cuts off before
the rank-deficient boundary, its derivative must be retained. Bounding
it absolutely gives a leverage-scale term of the form
`C chi(r) H/r`, with its actual angular constant, rather than a fine
boundary. Taking rho constant all the way to the boundary instead
restores that boundary's flux; it is not a compactly supported use of
CAS7.

For the diagonal HOC family in CAS1, every compactly supported weight
w(c_x,c_v) satisfies the stronger exact identity

    int D_a H(c_x) partial_(c_v)w(c_x,c_v) dc_x dc_v=0.
                                                        (CAS9)

Thus its radial and angular contributions in CAS8 cancel after
integration. A choice of a smooth angular density cannot retain a
nonzero favorable radial payment while deleting its cancelling angular
term for this same prior. This says nothing against a joint estimate
using the actual time evolution; it identifies what such an estimate
must use beyond static positivity.

## 3. The actual physical-time weighted current

At a fixed Gaussian covariance C, write J_H(s,C) for copy-minus-physical
with Theta=0. Then the actual physical derivative is
`partial_s H=-J_H`. For the local matrix flux of MHD, its proved bound
gives

    partial_s H >= (1/2)Div_(L_s) M
       +(lambda/32)int h|d|^2
       -C_(lambda,Lambda) tr(Kappa_s) H.           (CAS10)

Every nonlocal Taylor remainder, outside-cutoff mark, and moving label
must be appended when using this as the small-mark part of the actual
row. CAS10 itself is the fixed-label local auxiliary calculation.

For a smooth time-dependent compactly supported w_s(C), define
`E(s)=int w_s(C)H(s,C)dC`. Combining CAS7 and CAS10 gives

    E'(s) >= int [H partial_s w_s
                      -(1/2)T_s:grad_C w_s]dC
       +(lambda/32)int w_s int h|d|^2 dC
       -C_(lambda,Lambda)int w_s tr(Kappa_s)H dC.   (CAS11)

On H>0 set A_eff(s,C)=M(s,C)/H(s,C). It is a genuine matrix in
[lambda Id,Lambda Id]. The first line is exactly

    int H [partial_s w_s
           -(1/2)L_s A_eff(s,C)L_s^T:grad_C w_s]dC.
                                                        (CAS12)

A weight solving this coefficient-dependent adjoint transport can
cancel this line. Such a choice requires its own construction, support,
coarse mass, and fine-face bounds. Neither arbitrary positivity of w
nor a radial cutoff proves those properties.

## 4. Kinetic rotation adds a shear term, with no assigned sign

In free kinetic coordinates, let

    F_s=[[Id,s Id],[0,Id]], B0=[[0,Id],[0,0]],
    L_s=(-s Id,Id)^T, E_v=(0,Id)^T.

Then `F_s L_s=E_v`, `F_s'=B0 F_s`, and det F_s=1. Pull covariance
to physical coordinates by `C_hat=F_s C F_s^T`, and write
`w_s(C)=w_hat_s(C_hat)`. The exact chain rule is

    partial_s w_s
      =partial_s w_hat_s
         +(B0 C_hat+C_hat B0^T):grad_(C_hat)w_hat_s,

    T_s:grad_C w_s
      =H E_v A_eff E_v^T:grad_(C_hat)w_hat_s.       (CAS13)

The covariance-space volume is unchanged: congruence by F_s on Sym(2d)
has determinant `(det F_s)^(2d+1)=1`. Thus the residual in CAS12
becomes exactly

    partial_s w_hat_s
      +[B0 C_hat+C_hat B0^T
                     -(1/2)E_v A_eff E_v^T]:grad w_hat_s.
                                                        (CAS14)

This is the required shear current when an aperture is made to rotate
with physical time. At a diagonal two-by-two C_hat, the shear matrix
has nonzero off-diagonal entries and zero diagonal entries. Its flux
through the two correlation sides has opposite signs. It is not a
negative-semidefinite boundary velocity and cannot be set to zero by
working in the moving frame.

## 5. A narrow obstruction to a coefficient-uniform weight shortcut

Even the scalar covariance transport distinguishes a fixed universal
weight from a weight built from the actual coefficient. Suppose w>=0
is smooth on the whole real covariance coordinate c, vanishes for c<=0,
has terminal support in [0,epsilon], and satisfies

    partial_s w-(a/2)partial_c w >=0
            for EVERY constant a in [lambda,Lambda].       (CAS15)

Along c_s=c-a s/2, w is nondecreasing. Therefore w(0,c)>0 requires
both `c-lambda T/2` and `c-Lambda T/2` to lie in [0,epsilon]. If

    epsilon < (Lambda-lambda)T/2,

these requirements are incompatible. Hence w(0,.) is identically zero.
The same conclusion holds with non-strict support and continuous w by
the displayed characteristic argument.

This is only a test of the stated UNIVERSAL compact terminal-weight
shortcut, including its zero extension at c=0. It does not exclude
coefficient-dependent weights, weights with a priced boundary inflow,
or a jointly signed matrix/time identity. It explains why a universal
radial weight with all-fine terminal support cannot simply be assumed
to have a positive coarse mass at nonzero contrast.

## Provenance and next executable step

- HOC27 v1, `joint_current_hellinger_heat_orientation_countertest.md`,
  `64ab80bffccc82b75bd37881726c4b0992c20ee4`, supplies the static
  two-color geometry and all-mark invariance used in CAS1--2.
- MHD27 v1, `joint_current_matrix_hellinger_covariance_divergence.md`,
  `c2e0d07b80642e25a6ac6931f9572e9bb28002da`, supplies the exact
  divergence and the scalar Gaussian score payment used in CAS10.
- SFF27 v1, `alternative_unkilled_selected_gaussian_power_fine_face.md`,
  `320742338a112dfbad318460c9729acc6d46aacc`, supplies an all-direction
  fine face; it does not state a low-rank or angular-side fine face.

The remaining concrete action is to construct an actual coefficient-
dependent covariance weight in CAS12/14, or another joint current,
and prove its coarse/fine mass and all side costs. The static side test
does not decide whether that construction exists. The exact repository
target remains unresolved.

Fixed project window: 2026-11-17 08:04:46--18:04:46 UTC.
